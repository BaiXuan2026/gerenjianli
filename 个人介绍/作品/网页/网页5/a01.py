a01_css = """#a{num}{{ 
            position: absolute;
            left: 0px;
            top: 0px;
            width: 0px;
            height: 0px;
            display: flex;
            -webkit-transform: rotate(0deg);
            background-color: rgba(255, 255, 255, 0);
            box-sizing: border-box;
            border: 2px solid rgb(0, 0, 0);
            border-radius: 0 0 0 0;
            }}"""

for num in range(1, 84):
    print(a01_css.format(num=num))