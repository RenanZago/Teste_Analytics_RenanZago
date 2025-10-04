import os
import shutil


itens_a_remover = [
    "data",          
    "figures"        
]

def remover_item(caminho):
    """
    Remove um arquivo ou uma pasta de forma segura.
    """
    try:
        if os.path.exists(caminho):
            if os.path.isdir(caminho):
                shutil.rmtree(caminho)
                print(f"🗑️  Pasta removida: {caminho}")
            else:
                os.remove(caminho)
                print(f"🗑️  Arquivo removido: {caminho}")
        else:
            print(f"👍 Arquivo/pasta não encontrado, nada a fazer: {caminho}")
            
    except OSError as e:
        print(f"❌ ERRO: Não foi possível remover {caminho}. Motivo: {e}")
        
if __name__ == "__main__":
    print("🧹 Iniciando o reset do projeto...")
    
    for item in itens_a_remover:
        remover_item(item)
        
    print("-" * 50)
    print("✨ Projeto resetado com sucesso!")
    print("Você pode executar o 'run_pipeline.py' novamente.")