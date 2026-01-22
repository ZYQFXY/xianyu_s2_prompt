# 在这里，您可以通过 'args'  获取节点中的输入变量，并通过 'ret' 输出结果
# 'args' 已经被正确地注入到环境中
# 下面是一个示例，首先获取节点的全部输入参数params，其次获取其中参数名为'input'的值：
# params = args.params; 
# input = params['input'];
# 下面是一个示例，输出一个包含多种数据类型的 'ret' 对象：
# ret: Output =  { "name": '小明', "hobbies": ["看书", "旅游"] };

async def main(args: Args) -> Output:
    params = args.params
    input_array = params['input']  # 获取输入的字符串数组
    join_str = "1.一定要包含画外音，语言为美式英语。\n2. 输出的所有视频内容均为「纯净无杂质的画面」，严禁出现任何形式的图标、文字、水印、字幕。\n3.不能出现静态图片画面。\n4.所给图片是参考图，而不是首尾帧。"  # 固定的字符串
    
    # 将jion字符串添加到input数组中每个元素的最后
    prompt2 = [item + join_str for item in input_array]
    
    # 构建输出对象
    ret: Output = {
        "prompt2": prompt2
    }
    return ret