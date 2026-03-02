#!/bin/bash
# Axon Reporting API Skill 一键安装脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 函数：打印带颜色的消息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 函数：检查命令是否存在
check_command() {
    if ! command -v $1 &> /dev/null; then
        print_error "命令 '$1' 未找到，请先安装"
        exit 1
    fi
}

# 函数：检查Python环境
check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python3 未安装，请先安装Python3"
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 --version | awk '{print $2}')
    print_info "检测到 Python $PYTHON_VERSION"
}

# 函数：检查OpenClaw环境
check_openclaw() {
    if ! command -v openclaw &> /dev/null; then
        print_warning "OpenClaw 未在PATH中找到，请确保已安装OpenClaw"
        read -p "是否继续安装技能？(y/n): " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 1
        fi
    else
        OPENCLAW_VERSION=$(openclaw --version 2>/dev/null || echo "未知")
        print_info "检测到 OpenClaw $OPENCLAW_VERSION"
    fi
}

# 函数：获取OpenClaw技能目录
get_skills_dir() {
    # 尝试多种方法获取技能目录
    local skills_dir=""
    
    # 方法1：检查环境变量
    if [ -n "$OPENCLAW_WORKSPACE" ]; then
        skills_dir="$OPENCLAW_WORKSPACE/skills"
    fi
    
    # 方法2：检查默认位置
    if [ -z "$skills_dir" ] && [ -d "$HOME/.openclaw/workspace/skills" ]; then
        skills_dir="$HOME/.openclaw/workspace/skills"
    fi
    
    # 方法3：检查其他可能位置
    if [ -z "$skills_dir" ]; then
        possible_dirs=(
            "$HOME/.openclaw/skills"
            "/usr/local/share/openclaw/skills"
            "/opt/openclaw/skills"
        )
        
        for dir in "${possible_dirs[@]}"; do
            if [ -d "$dir" ]; then
                skills_dir="$dir"
                break
            fi
        done
    fi
    
    # 方法4：询问用户
    if [ -z "$skills_dir" ]; then
        print_warning "无法自动找到OpenClaw技能目录"
        read -p "请输入技能目录路径: " skills_dir
    fi
    
    echo "$skills_dir"
}

# 函数：安装Python依赖
install_dependencies() {
    print_info "安装Python依赖..."
    
    local req_file="$1/requirements.txt"
    
    if [ ! -f "$req_file" ]; then
        print_error "未找到 requirements.txt 文件"
        return 1
    fi
    
    # 检查pip是否可用
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 未安装，请先安装pip3"
        return 1
    fi
    
    # 安装依赖
    if pip3 install -r "$req_file"; then
        print_success "Python依赖安装完成"
    else
        print_warning "部分依赖安装失败，尝试使用 --user 标志"
        pip3 install --user -r "$req_file" || {
            print_error "依赖安装失败"
            return 1
        }
    fi
}

# 函数：复制技能文件
copy_skill_files() {
    local source_dir="$1"
    local target_dir="$2"
    
    print_info "复制技能文件到 $target_dir"
    
    # 创建目标目录
    mkdir -p "$target_dir"
    
    # 复制所有文件
    cp -r "$source_dir"/* "$target_dir/"
    
    # 设置权限
    chmod -R 755 "$target_dir"
    
    print_success "技能文件复制完成"
}

# 函数：创建配置文件
create_config() {
    local skill_dir="$1"
    
    print_info "创建配置文件..."
    
    # 检查是否已有config.py
    if [ -f "$skill_dir/config.py" ]; then
        print_warning "config.py 已存在，跳过创建"
        return
    fi
    
    # 复制示例配置
    if [ -f "$skill_dir/config.example.py" ]; then
        cp "$skill_dir/config.example.py" "$skill_dir/config.py"
        print_success "配置文件已创建: $skill_dir/config.py"
        print_warning "请编辑配置文件并设置您的API密钥"
    else
        print_warning "未找到 config.example.py，跳过配置文件创建"
    fi
}

# 函数：设置环境变量
setup_environment() {
    print_info "设置环境变量..."
    
    local shell_rc=""
    
    # 检测当前shell
    if [ -n "$ZSH_VERSION" ]; then
        shell_rc="$HOME/.zshrc"
    elif [ -n "$BASH_VERSION" ]; then
        shell_rc="$HOME/.bashrc"
    else
        shell_rc="$HOME/.profile"
    fi
    
    # 询问是否设置环境变量
    read -p "是否设置 AXON_API_KEY 环境变量？(y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "请输入您的Axon API密钥: " api_key
        if [ -n "$api_key" ]; then
            echo "" >> "$shell_rc"
            echo "# Axon Reporting API 配置" >> "$shell_rc"
            echo "export AXON_API_KEY=\"$api_key\"" >> "$shell_rc"
            print_success "环境变量已添加到 $shell_rc"
            print_info "请运行 'source $shell_rc' 或重新打开终端使配置生效"
        fi
    fi
}

# 函数：运行测试
run_tests() {
    local skill_dir="$1"
    
    print_info "运行单元测试..."
    
    if [ -f "$skill_dir/test_axon_reporting.py" ]; then
        cd "$skill_dir"
        if python3 -m pytest test_axon_reporting.py -v; then
            print_success "单元测试通过"
        else
            print_warning "单元测试失败，但技能可能仍可使用"
        fi
    else
        print_warning "未找到测试文件，跳过测试"
    fi
}

# 函数：显示安装完成信息
show_completion() {
    local skill_dir="$1"
    
    echo ""
    echo "========================================="
    print_success "Axon Reporting API Skill 安装完成！"
    echo "========================================="
    echo ""
    echo "📦 安装位置: $skill_dir"
    echo ""
    echo "🚀 快速开始:"
    echo "1. 设置API密钥:"
    echo "   export AXON_API_KEY=\"your_api_key_here\""
    echo ""
    echo "2. 测试技能:"
    echo "   cd $skill_dir"
    echo "   python3 examples.py"
    echo ""
    echo "3. 在OpenClaw中使用:"
    echo "   - 查询campaign数据"
    echo "   - 分析ROAS表现"
    echo "   - 生成投放报告"
    echo ""
    echo "📚 文档:"
    echo "   - 查看 SKILL.md 获取详细使用说明"
    echo "   - 查看 examples.py 获取代码示例"
    echo ""
    echo "🐛 问题反馈:"
    echo "   如有问题，请查看 PACKAGE.md 中的故障排除部分"
    echo ""
    echo "Happy Analyzing! 🚀"
    echo ""
}

# 主安装函数
main() {
    echo ""
    echo "========================================="
    echo "  Axon Reporting API Skill 安装程序"
    echo "========================================="
    echo ""
    
    # 检查必要命令
    print_info "检查系统环境..."
    check_command "curl"
    check_command "python3"
    check_openclaw
    
    # 获取当前脚本目录
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    
    # 获取技能名称
    SKILL_NAME="axon-reporting-api"
    
    # 获取OpenClaw技能目录
    SKILLS_DIR=$(get_skills_dir)
    
    if [ -z "$SKILLS_DIR" ]; then
        print_error "无法确定技能安装目录"
        exit 1
    fi
    
    print_info "技能将安装到: $SKILLS_DIR/$SKILL_NAME"
    
    # 确认安装
    read -p "是否继续安装？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_info "安装已取消"
        exit 0
    fi
    
    # 目标目录
    TARGET_DIR="$SKILLS_DIR/$SKILL_NAME"
    
    # 如果目录已存在，询问是否覆盖
    if [ -d "$TARGET_DIR" ]; then
        print_warning "技能目录已存在: $TARGET_DIR"
        read -p "是否覆盖？(y/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            rm -rf "$TARGET_DIR"
        else
            print_info "安装已取消"
            exit 0
        fi
    fi
    
    # 执行安装步骤
    copy_skill_files "$SCRIPT_DIR" "$TARGET_DIR"
    install_dependencies "$TARGET_DIR"
    create_config "$TARGET_DIR"
    setup_environment
    run_tests "$TARGET_DIR"
    
    # 显示完成信息
    show_completion "$TARGET_DIR"
}

# 运行主函数
main "$@"