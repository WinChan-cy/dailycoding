#include <stdio.h>
#include <stdlib.h> //头
struct Student
{
    int id;
    float scores;
    char name[20];
};
int main(void)
{
    int number;   // 选项
    int count;    // 计数
    count = 0;    // 初始值
    int capacity; // 容量
    capacity = 5; // 初始容量
    struct Student *p = malloc(capacity * sizeof(struct Student));
    if (p == NULL) // 验证
    {
        printf("错误\n");
        return 1;
    }
    else // 正常情况
    {
        printf("当前容量为:%d\n", capacity);
    }
    FILE *fp = fopen("student.txt", "r");
    if (fp == NULL)
    {
        printf("文件打开失败\n");
    }
    else
    {
        struct Student temp_student;
        while (fscanf(fp, "%d %19s %f", &temp_student.id, temp_student.name, &temp_student.scores) == 3)
        {
            printf("已读取学生学号:%d\n姓名:%s\n成绩:%.2f\n", temp_student.id, temp_student.name, temp_student.scores);
            if (count >= capacity) // 内存不足时
            {
                int new_capacity = capacity * 2; // 扩大两倍
                struct Student *temp = realloc(p, new_capacity * sizeof(struct Student));
                if (temp == NULL) // 临时指针
                {
                    printf("发生错误\n");
                    free(p);
                    fclose(fp);
                    return 1;
                }
                else
                {
                    p = temp;
                    printf("当前学生数为:%d\n", count);
                    capacity = new_capacity;
                    printf("容量不足,已自动扩容,当前容量为%d\n", new_capacity);
                }
            }
            p[count] = temp_student;
            count++;
        }

        fclose(fp);
    }

    while (1)
    {
        printf("欢迎进入学生管理系统,请选择:\n");
        printf("1.添加学生\n");
        printf("2.显示所有学生\n");
        printf("3.查询学生\n");
        printf("4.删除学生\n");
        printf("5.保存学生信息\n");
        printf("0.退出系统\n");
        printf("请输入选项:");
        scanf("%d", &number);
        if (number == 1)
        {
            int new_members;
            printf("请输入需要添加的学生数量");
            scanf("%d", &new_members);
            for (int i = 0; i < new_members; i++)
            {
                if (count >= capacity) // 内存不足时
                {
                    int new_capacity = capacity * 2; // 扩大两倍
                    struct Student *temp = realloc(p, new_capacity * sizeof(struct Student));
                    if (temp == NULL) // 临时指针
                    {
                        printf("发生错误\n");
                        free(p);
                        return 1;
                    }
                    else
                    {
                        p = temp;
                        printf("当前学生数为:%d\n", count);
                        capacity = new_capacity;
                        printf("容量不足,已自动扩容,当前容量为%d\n", new_capacity);
                    }
                }
                printf("请输入学号、姓名和成绩\n");
                scanf("%d %19s %f", &p[count].id, p[count].name, &p[count].scores);
                printf("新增的学生学号:%d\n姓名:%s\n成绩:%.2f\n", p[count].id, p[count].name, p[count].scores);
                count += 1;
                printf("当前学生数为:%d\n", count);
            }
        }
        else if (number == 2)
        {
            for (int i = 0; i < count; i++)
            {
                printf("第%d位学生的学号:%d\n姓名:%s\n成绩:%.2f\n", i + 1, p[i].id, p[i].name, p[i].scores);
            }
        }
        else if (number == 3)
        {
            int find_id;
            int found = 0;
            printf("请输入要查找的学生学号\n");
            scanf("%d", &find_id);
            for (int i = 0; i < count; i++)
            {
                if (p[i].id == find_id)
                {
                    printf("已查询到学生\n");
                    printf("学号为%d的学生\n姓名:%s\n成绩:%.2f\n", find_id, p[i].name, p[i].scores);
                    found = 1;
                    break;
                }
            }
            if (found == 0)
            {
                printf("无法找到目标学号学生\n");
            }
        }
        else if (number == 4)
        {
            int find_id;
            int index = -1;
            int choice;
            printf("请输入要删除的学生学号\n");
            scanf("%d", &find_id);
            for (int i = 0; i < count; i++)
            {
                if (p[i].id == find_id)
                {
                    printf("已查询到学生\n");
                    printf("学号为%d的学生\n姓名:%s\n成绩:%.2f\n", find_id, p[i].name, p[i].scores);
                    index = i;
                    printf("请确认是否需要删除该学生\n1.是 2.否\n");
                    scanf("%d", &choice);
                    if (choice == 1)
                    {
                        for (int i = index; i < count - 1; i++)
                        {
                            p[i] = p[i + 1];
                        }
                        count -= 1;
                        printf("已成功删除\n");
                    }
                    else
                    {
                        printf("取消删除\n");
                    }
                    break;
                }
            }
            if (index == -1)
            {
                printf("无法找到目标学生\n");
            }
        }
        else if (number == 5)
        {
            FILE *fp = fopen("student.txt", "w");
            if (fp == NULL)
            {
                printf("文件打开失败\n");
            }
            else
            {
                for (int i = 0; i < count; i++)
                {
                    fprintf(fp, "%d %s %.2f\n", p[i].id, p[i].name, p[i].scores);
                }
                fclose(fp);
                printf("保存完毕\n");
            }
        }
        else if (number == 0)
        {
            break;
        }
        else
        {
            printf("无效选项");
        }
    }
    free(p);
    p = NULL;
    return 0;
}