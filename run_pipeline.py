import subprocess
import sys
import os

scripts_a_executar = [
    os.path.join("src", "simulate_dataset.py"),
    os.path.join("src", "cleaning.py"),
    os.path.join("src", "analysis.py"),
    os.path.join("src", "forecasting.py"),
    os.path.join("sql", "test_sql.py")

]

def executar_script(caminho_script):
    """
    Executa um script Python usando o mesmo interpretador
    que está rodando este script.
    """
    try:
        print("-" * 50)
        print(f"▶️  Executando: {caminho_script}")
        
        # Garante que o mesmo executável do Python seja usado
        python_executable = sys.executable
        
        resultado = subprocess.run(
            [python_executable, caminho_script],
            check=True,
            capture_output=True, 
            text=True 
        )
        
        print(resultado.stdout)
        print(f"✅ Sucesso: {caminho_script} concluído.")
        
    except FileNotFoundError:
        print(f"❌ ERRO: O script '{caminho_script}' não foi encontrado.")
        sys.exit(1) 
        
    except subprocess.CalledProcessError as e:
        print(f"❌ ERRO: Falha ao executar o script '{caminho_script}'.")
        print("Saída do erro:")
        print(e.stderr) 
        sys.exit(1)

if __name__ == "__main__":
    print("🚀 Iniciando o pipeline de dados...")
    
    for script in scripts_a_executar:
        executar_script(script)
        
    print("-" * 50)
    print("🎉 Pipeline concluído com sucesso!")
    print("Os arquivos 'data_raw.csv', 'data/data_clean.csv' e as visualizações foram gerados.")