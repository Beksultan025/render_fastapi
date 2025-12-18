import ast
import io
from contextlib import redirect_stdout
from backend.data.models import UserCase, TaskResult, Tasks

def check_code(user_case: UserCase, tasks: Tasks) -> TaskResult:
    count_passed = 0
    data = user_case.code
    
    if not is_safe_code(data):
        return TaskResult(
            passed=False,
            countPassed=count_passed,
            message="Код содержит запрещенные конструкции"
        )
    
    try:
        ast.parse(data)
    except SyntaxError as e:
        return TaskResult(
            passed=False,
            countPassed=count_passed,
            message=f"Синтаксическая ошибка: {str(e)}"
        )
    
    try:
        local_namespace = {}
        exec(data, {}, local_namespace)
        
        function_obj = None
        for name, obj in local_namespace.items():
            if callable(obj) and not name.startswith('_'):
                function_obj = obj
                break
        
        if function_obj is None:
            return TaskResult(
                passed=False,
                countPassed=count_passed,
                message="Функция не найдена в коде"
            )
        
        total_tests = len(tasks.task_cases)
        
        for i, test_case in enumerate(tasks.task_cases, 1):
            try:
                input_str = test_case.input
                try:
                    input_value = eval(input_str)
                except:
                    input_value = input_str
                
                if isinstance(input_value, (list, tuple)):
                    input_args = [input_value]
                else:
                    input_args = [input_value]
                
                buffer = io.StringIO()
                with redirect_stdout(buffer):
                    result = function_obj(*input_args)
                
                output = buffer.getvalue().strip()
                buffer.close()
                
                actual_result = output if output else str(result)
                
                if actual_result == test_case.expected_output:
                    count_passed += 1
                else:
                    return TaskResult(
                        passed=False,
                        countPassed=count_passed,
                        message=f"Тест {i}/{total_tests} не пройден. Входные данные: {test_case.input}. Ожидалось: {test_case.expected_output}, Получено: {actual_result}"
                    )
                    
            except Exception as e:
                return TaskResult(
                    passed=False,
                    countPassed=count_passed,
                    message=f"Ошибка в тесте {i}/{total_tests}: {str(e)}"
                )
        
        return TaskResult(
            passed=True,
            countPassed=count_passed,
            message=f"Все тест пройден!"
        )
            
    except Exception as e:
        return TaskResult(
            passed=False,
            countPassed=count_passed,
            message=f"Ошибка выполнения: {str(e)}"
        )


def is_safe_code(code: str) -> bool:
    forbidden = ['import', 'open', 'eval', 'exec', '__', 'os', 'sys', 'file']
    
    code_lower = code.lower()
    for word in forbidden:
        if word in code_lower:
            return False
    
    return True