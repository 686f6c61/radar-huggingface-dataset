# VNVSH-DA24B034/aura

## Resumen

Aura (identificador VNVSH-DA24B034/aura) no es un modelo de lenguaje, sino un sistema de prediccion de parametros cineticos enzimaticos empaquetado como repositorio de Hugging Face. Su tarea es predecir `log10_kcat` y `log10_km` a partir de una secuencia de enzima y un SMILES de sustrato, un problema central en biologia computacional y en el diseno de enzimas. Lo desarrolla el usuario VNVSH-DA24B034 y se publica bajo licencia MIT.

Tecnicamente es un ensemble de cuatro miembros, cada uno formado por un promedio equitativo de LightGBM y ExtraTrees (0,5/0,5), con un modelo independiente por cada uno de los dos objetivos. Todos los miembros comparten un bloque de caracteristicas que combina descriptores quimicos del sustrato calculados con RDKit (2048 bits Morgan de conteo con radio 2, 167 claves MACCS y la lista de descriptores RDKit) con caracteristicas de la enzima que incluyen composicion de aminoacidos y dipetidos, hidropatia, composicion por tercios de la secuencia y el embedding medio de ESM-2 35M en la capa 6.

La relevancia del proyecto es doble: por un lado, aborda la prediccion de kcat y Km con un enfoque de aprendizaje automatico clasico enriquecido con embeddings proteicos, lo que permite ejecucion en CPU; por otro, incorpora datos externos publicos (UniKP para Km y DLKcat para kcat) y priors calculados fuera de fold para evitar fuga de informacion. El repositorio ocupa 5,0 GB, mayoritariamente por los pesos de ESM-2 y las tablas de referencia de vecinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 4 miembros; cada miembro es 0,5 x LightGBM + 0,5 x ExtraTrees, un modelo por objetivo (kcat y Km) |
| Parametros totales | No disponible (modelos de arboles; el componente neuronal es ESM-2 35M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: secuencia de enzima + SMILES de sustrato) |
| Tipos de cuantizacion | No aplica; el repositorio incluye joblib y safetensors |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | joblib (LightGBM y ExtraTrees), safetensors (ESM-2), tablas de referencia en `weights/`, `meta.json` |

## Arquitectura y entrenamiento

El sistema es un ensemble por stacking simple: cuatro miembros que comparten el bloque base de caracteristicas y difieren en un bloque adicional. El miembro `base` no anade nada; `enzyme_neighbours` incorpora estadisticas de etiquetas de las 10 enzimas de entrenamiento mas similares por similitud coseno en espacio ESM; `similar_substrates` anade estadisticas de las 5 moleculas de sustrato mas similares por Tanimoto (excluyendo SMILES identicos); y `esm_mean_std` agrega la desviacion tipica por dimension del embedding ESM a lo largo de los residuos. Cada miembro recibe ademas dos priors calculados sobre filas externas: un prior de misma enzima (media, conteo, minimo y maximo de kcat y Km para la misma secuencia en los ficheros externos) y un prior de gemelo (estadisticas de las 5 enzimas mas similares en los ficheros externos, excluyendo la secuencia identica).

El entrenamiento usa `train.parquet` de la competicion (42.524 filas) mas datos externos publicos: filas de Km de UniKP (`Km_test_11722.pkl`) y filas de kcat de DLKcat (`Kcat_combination_0918_wildtype_mutant.json`). Los pares ya presentes en `train.parquet` se eliminan y los duplicados se combinan siguiendo el criterio de las etiquetas de competicion (kcat: maximo del valor bruto; Km: media de los valores brutos; log10 despues). Las filas externas se usan al ajustar cada miembro, pero la parada temprana se hace solo con clusters de enzimas retenidos de `train.parquet`. La validacion durante el desarrollo fue una validacion cruzada de 5 folds agrupada por clusters de enzimas (similitud coseno de 3-meros > 0,3), que imita el split de enzimas no vistas del leaderboard. Un detalle relevante: las filas externas no se filtran contra las entradas de validacion, de modo que aproximadamente el 5,5 % de las filas de validacion de Km y el 1,4 % de las de kcat tienen su par exacto enzima-sustrato en esos ficheros publicos, lo que puede inflar ligeramente las metricas reportadas.

## Capacidades

- Prediccion de `log10_kcat` y `log10_km` para un par enzima-sustrato a partir de secuencia proteica y SMILES.
- Extraccion de caracteristicas quimicas del sustrato mediante RDKit (Morgan count bits radio 2, MACCS keys, descriptores).
- Representacion de la enzima con ESM-2 35M (capa 6, media de residuos) ejecutado en CPU.
- Uso de priors de misma enzima y de enzimas gemelas calculados sobre datos externos.
- Busqueda de vecinos por similitud coseno en espacio ESM y por similitud Tanimoto en espacio de sustrato.
- Inferencia en CPU sin acceso a red (imagen Docker solo CPU, build de PyTorch CPU).
- Punto de entrada de evaluacion mediante `predict.py` con interfaz `--input X.parquet --output Y.csv`.
- Reentrenamiento reproducible mediante `train.py` (instrucciones en el docstring).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Priorizacion de enzimas en pipelines de ingenieria de proteinas: dado un panel de variantes de una enzima y un sustrato objetivo, el modelo estima kcat y Km para cada variante y permite ordenar candidatas antes de ensayos experimentales, reduciendo el numero de medidas de laboratorio necesarias.
- Filtrado de reacciones en diseno de rutas metabolicas: al integrar el predictor en un pipeline de retrosintesis, se pueden descartar pasos con kcat bajo o Km desfavorable sin necesidad de caracterizacion experimental previa.
- Anotacion de bases de datos enzimaticas: para pares enzima-sustrato sin parametros medidos, el ensemble genera estimaciones de log10_kcat y log10_km que pueden usarse como valores provisionales en modelos cineticos a escala de genoma.
- Analisis de especificidad de sustrato: variando el SMILES manteniendo fija la secuencia, el modelo permite explorar como cambia la afinidad estimada entre sustratos relacionados y detectar posibles promiscuidades.
- Docencia y prototipado en bioinformatica: al ejecutarse en CPU y con licencia MIT, es adecuado para cursos y entornos sin GPU donde se quiera ilustrar el uso de embeddings proteicos combinados con modelos de arboles.
- Integracion en pipelines de ML para biologia: el repositorio incluye `train.py` y `features.py`, lo que facilita reentrenar con datos propios o sustituir el bloque de caracteristicas por otro extractor.
- Evaluacion comparativa de representaciones: al separar el bloque base de los bloques de vecinos y de desviacion ESM, sirve como referencia para medir la ganancia de incorporar informacion de vecinos en la prediccion cinetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el esquema de validacion (5-fold CV agrupada por clusters de enzimas con similitud 3-meros > 0,3) pero no incluye valores numericos de error (por ejemplo, RMSE o MAE en log10) ni comparaciones con UniKP, DLKcat u otros predictores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la imagen Docker es solo CPU y no requiere GPU.
- GPU recomendadas: ninguna; el diseno es explicito en CPU (build de PyTorch CPU, sin red en inferencia).
- Cabe en GPU de consumo: no aplica, no usa GPU.
- Memoria RAM: no especificada; el repositorio ocupa 5,0 GB, por lo que se recomienda al menos 8-16 GB de RAM para cargar pesos, tablas de vecinos y ESM-2 35M.
- Opciones de despliegue: `predict.py` como entrypoint, imagen Docker incluida, ejecucion directa con Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependen del numero de pares a predecir y del coste de calcular embeddings ESM-2 en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aura (VNVSH-DA24B034) | Ensemble LightGBM + ExtraTrees con ESM-2 35M | No disponible (componente neuronal 35M) | No aplica | MIT | Hugging Face |
| UniKP | Predictor de kcat/Km basado en aprendizaje profundo | No disponible en la informacion | No aplica | No disponible | Publico (fuente de datos externos citada) |
| DLKcat | Predictor de kcat basado en red neuronal | No disponible en la informacion | No aplica | No disponible | Publico (fuente de datos externos citada) |

No se dispone de datos de rendimiento de UniKP ni DLKcat en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso fuera de la prediccion de kcat y Km es inadecuado.
- La validacion reportada puede estar optimista: aproximadamente el 5,5 % de las filas de validacion de Km y el 1,4 % de las de kcat tienen su par exacto enzima-sustrato en los ficheros externos usados para entrenar, segun reconoce la propia model card.
- Dependencia de datos externos publicos (UniKP y DLKcat): los sesgos y errores de esas fuentes se propagan al modelo.
- Los priors de misma enzima y de enzimas gemelas pueden dominar la prediccion cuando existe una enzima muy similar en los datos externos, lo que reduce la capacidad de generalizacion a enzimas realmente novedosas.
- El modelo predice log10 de kcat y Km; no proporciona intervalos de confianza ni estimaciones de incertidumbre en la informacion disponible.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de predicciones plausibles y erroneas en pares enzima-sustrato fuera de la distribucion de entrenamiento.
- Sin datos publicados de benchmarks, no es posible verificar el rendimiento frente a alternativas en el momento de la consulta.
- Licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de las fuentes de datos externas (UniKP, DLKcat y ESM-2) si redistribuye pesos o derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion independiente por la comunidad.
- El rendimiento en CPU puede ser limitado para lotes grandes, ya que el calculo de embeddings ESM-2 por secuencia es la parte mas costosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VNVSH-DA24B034/aura
- UniKP (fuente de datos de Km citada): no disponible enlace directo en la informacion
- DLKcat (fuente de datos de kcat citada): no disponible enlace directo en la informacion
- ESM-2 (componente de embeddings): no disponible enlace directo en la informacion
- RDKit (libreria de descriptores quimicos): no disponible enlace directo en la informacion
