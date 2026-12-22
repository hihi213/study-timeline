---
original_title: "헷갈리는 main() 나중에 고민할것"
original_path: "02_Inbox/헷갈리는 main() 나중에 고민할것.md"
moved_to: "20_지식/CS·운영체제/헷갈리는 main() 나중에 고민할것.md"
original_paths:
  - "02_Inbox/헷갈리는 main() 나중에 고민할것.md"
  - "02_Inbox/[Seed] 헷갈리는 main() 나중에 고민할것.md"
---
public class UTF_8_Validation {  
    public static void main(String[] args) {  
        System.out.println(1);  
        main(new String[]{"src"});  
    }  
}

이러면 1이 무한 생성됨


public class UTF_8_Validation {  
    public static void main(String[] args) {  
        System.out.println(1);  
        UTF_8_Validation obj = new UTF_8_Validation();  
        obj.main(new String[]{"!"});  
    }  
}

1이 무한생성됨 그러다 에러뜸
