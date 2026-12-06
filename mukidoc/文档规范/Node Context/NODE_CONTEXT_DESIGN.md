---
trust: VERIFIED
---
# Node Context Design

Node Context 记录开发者对项目中具体部分的设计决定，Agent 开发这一部分时以它为依据。

## 节点

节点是架构树上的一项，可以嵌套。项目整体是顶节点，它的文档放在 `mukidoc/` 根目录，加 `TOP_` 前缀；其余节点各是一个文件夹，文件夹与架构树的对应是可选的。

架构树里写了、但还没认真设计的部分，不建文件夹。开发者没有要求时，什么都不写，以免污染。

节点里的 DESIGN、IMPLEMENTATION、EVALUATION 按需建立。

## DESIGN Design

DESIGN 记录对功能外在表现的设计。

## IMPLEMENTATION Design

IMPLEMENTATION 记录对功能实现方式的设计决定，核心在于实现的设计决定，不是对于实现的描述。

## EVALUATION Design

EVALUATION 记录对如何进行评估验证的决定。



需要区分 DESIGN、IMPLEMENTATION 文档与具体实现。例如，笔记软件中，笔记支持 Markdown 格式属于 DESIGN，使用 XX 技术开发界面，使用 XX 方式存储笔记则属于 IMPLEMENTATION，代码则是具体实现。