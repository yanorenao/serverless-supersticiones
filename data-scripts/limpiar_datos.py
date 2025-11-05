import pandas as pd
import uuid
import os

# Nombre del archivo original (asegúrate que esté en la misma carpeta)
original_file = "Cultural_Superstitions.csv"
cleaned_file = "Cultural_Superstitions_Cleaned.csv"

print(f"Iniciando limpieza de {original_file}...")

# Verificar si el archivo original existe
if not os.path.exists(original_file):
    print(f"Error: No se encontró el archivo '{original_file}' en esta carpeta.")
    print("Por favor, descarga el archivo CSV original y colócalo en la misma carpeta que este script.")
else:
    try:
        df = pd.read_csv(original_file)
        initial_rows = len(df)
        print(f"Archivo original cargado. Filas iniciales: {initial_rows}")

        # 1. Eliminar duplicados
        df.drop_duplicates(inplace=True)
        duplicates_removed = initial_rows - len(df)
        print(f"Se eliminaron {duplicates_removed} filas duplicadas.")

        # 2. Manejar valores faltantes
        print("Rellenando valores faltantes...")
        
        # Columnas categóricas (incluyendo 'Country')
        categorical_cols = ['Superstition', 'Category', 'Origin', 'Belief_Strength', 'Still_Practiced', 'Country']
        for col in categorical_cols:
            if col in df.columns and df[col].isna().any():
                df[col] = df[col].fillna('Unknown') # Rellenar con "Unknown"

        # Columnas numéricas
        if 'Followers_Count' in df.columns and df['Followers_Count'].isna().any():
            df['Followers_Count'] = df['Followers_Count'].fillna(0) # Rellenar con 0

        # 3. Añadir ID único
        print("Generando IDs únicos...")
        df['unique_id'] = [str(uuid.uuid4()) for _ in range(len(df))]
        
        # Poner 'unique_id' como primera columna para más claridad
        cols = ['unique_id'] + [col for col in df.columns if col != 'unique_id']
        df = df[cols]

        # 4. Guardar el archivo limpio
        df.to_csv(cleaned_file, index=False, encoding='utf-8')
        
        print("-" * 30)
        print(f"¡Éxito! Archivo limpio guardado como: {cleaned_file}")
        print(f"Filas finales: {len(df)}")
        print("-" * 30)

    except Exception as e:
        print(f"Ocurrió un error durante el procesamiento: {e}")