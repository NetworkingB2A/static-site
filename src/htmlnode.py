from typing import Dict, List

class HTMLNode():
    def __init__(self, tag: str|None = None, value:str|None = None, children:List|None = None, props: Dict|None = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Must override this method")
    
    def props_to_html(self) -> str:
        props_string = ''
        for k, v in self.props.items():
            props_string += f'{k}="{v}" '
        return props_string.strip()
    
    def __repr__(self):
        return f'HTMLNode({self.tag=}, {self.value=}, {self.children}, {self.props})'
    


