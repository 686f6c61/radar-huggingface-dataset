# srikarjv/Enzyme_Baseline

## Resumen

Enzyme_Baseline es un modelo de referencia (baseline) publicado por el usuario srikarjv en Hugging Face para la tarea de recuperación de números EC (Enzyme Commission) dentro del reto Leak CURBER. No se trata de un modelo de lenguaje ni de una red neuronal entrenada con pesos publicados: el repositorio tiene un tamaño de 0.0 GB y la model card describe un baseline trivial que ignora la entrada y predice, para cada reacción SMILES, el número EC más frecuente del conjunto de entrenamiento.

El problema que aborda es la clasificación de reacciones químicas representadas como SMILES en una de las clases EC del vocabulario oficial de ExPASy ENZYME (release 02-Sep-2026). La evaluación se realiza sobre un fichero Parquet con columnas `id` y `rxn_smiles`, y la salida es JSON Lines con los campos `id` y `prediction`, donde la predicción es una lista ordenada de hasta 10 números EC. Solo la primera predicción cuenta para la métrica top-1 a niveles L4, L3, L2 y L1, y el ranking se ordena por L4.

Su relevancia es la de un punto de partida reproducible para participantes del leaderboard: permite validar el pipeline completo (descarga de datos, inferencia en contenedor Docker, formato de salida, envío al leaderboard) antes de sustituir el baseline por un modelo real. No aporta capacidades de generación, razonamiento ni procesamiento de lenguaje natural; es una heurística estadística empaquetada como repositorio de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Baseline estadístico: predicción de la clase EC más frecuente del conjunto de entrenamiento (sin red neuronal) |
| Parametros totales | no disponible (el repositorio pesa 0.0 GB; los pesos se generan en `weights/baseline.json`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no procesa texto libre; la entrada es una reacción SMILES) |
| Tipos de cuantizacion | no disponible (no procede) |
| Idiomas soportados | no disponible (la tarea no es lingüística) |
| Licencia | no disponible |
| Formato de pesos | JSON (`weights/baseline.json`); el repositorio incluye `Dockerfile`, `predict.py`, `train.py`, `inputs.py` y `requirements.txt` |

## Arquitectura y entrenamiento

El baseline no emplea una arquitectura de aprendizaje profundo. La lógica descrita en la model card consiste en contar la frecuencia de cada número EC en `train.parquet` y predecir siempre la clase más frecuente, independientemente de la reacción de entrada. El script `train.py` genera el fichero `weights/baseline.json` a partir del split de entrenamiento; `predict.py` lo carga y emite las predicciones en el formato JSON Lines exigido. No hay datos de entrenamiento en el sentido habitual (tokens, composición del corpus, RLHF/DPO), ni innovaciones técnicas como decodificación especulativa o atención lineal.

El pipeline de evaluación impone restricciones de ejecución relevantes: el modelo se ejecuta solo en CPU, con 2 vCPUs, 16 GB de RAM y un límite de 15 minutos para todos los inputs, sin GPU ni red. La imagen Docker debe construirse en menos de 30 minutos, el repositorio no puede superar 4 GiB y ningún fichero escrito por `predict.py` puede exceder 16 MiB. El punto de entrada es siempre `python /app/predict.py --input INPUT --output OUTPUT` sobre Linux x86-64, con Python en `/usr/local/bin/python` y directorio de trabajo `/app`.

## Capacidades

- Clasificación de reacciones SMILES en números EC mediante una heurística de frecuencia (no aprende de la entrada).
- Generación de salida en JSON Lines con las claves `id` y `prediction`, con hasta 10 números EC ordenados por preferencia.
- Agrupación de inputs idénticos dentro de cada split: se conserva el primer ID y se puntúa una sola vez por input único.
- Ejecución offline en CPU dentro de un contenedor Docker, sin acceso a red.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Punto de partida para participantes del leaderboard Leak CURBER: permite verificar de extremo a extremo el flujo de descarga de datos, entrenamiento del baseline, inferencia y envío de la submission antes de invertir en un modelo real.
- Validación del formato de salida: sirve para comprobar que el JSON Lines cumple las restricciones del evaluador (claves exactas, sin duplicados, sin ECs fuera de `ec_vocabulary.json`, sin IDs repetidos ni ausentes).
- Prueba de integración del contenedor Docker: al ser un modelo trivial, aísla los fallos de empaquetado, rutas, permisos y límites de recursos de los fallos del propio modelo.
- Referencia mínima de rendimiento: establece la cota inferior de accuracy top-1 en L4, L3, L2 y L1 contra la que medir cualquier mejora.
- Docencia y divulgación: ejemplo sencillo de cómo estructurar un repositorio de modelo con `Dockerfile`, `predict.py` y `README.md` para un leaderboard público.
- Pruebas de robustez del evaluador: al predecir siempre la misma clase, permite comprobar el comportamiento de la métrica con entradas con múltiples ECs registrados (puntuación 1/n por coincidencia en los primeros L componentes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de accuracy del baseline ni del leaderboard; solo describe la métrica (top-1 a niveles L4, L3, L2 y L1, con ranking por L4) y el criterio de desempate (a igual puntuación, gana la submission anterior).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta exclusivamente en CPU.
- GPU recomendadas: ninguna; el evaluador no proporciona GPU.
- Cabe en cualquier máquina: el baseline es un fichero JSON de frecuencias y no requiere aceleración por hardware.
- Recursos del entorno de evaluación: 2 vCPUs, 16 GB de RAM, 15 minutos para todos los inputs, sin red.
- Opciones de despliegue: contenedor Docker construido a partir del `Dockerfile` del repositorio, con entrada `python /app/predict.py --input INPUT --output OUTPUT`; también ejecución local con `python predict.py --input ../data/val_inputs.parquet --output predictions.jsonl`.
- Latencia y throughput estimados: no disponibles; al ser una búsqueda en un diccionario de frecuencias, el coste dominante es la lectura del Parquet de entrada y la escritura del JSON Lines.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de recuperación de enzimas ni resultados de leaderboard que permitan una comparación cuantitativa. Como referencia cualitativa, cualquier modelo entrenado (por ejemplo, un transformer sobre SMILES o un modelo de grafos moleculares) superaría previsiblemente a este baseline, que ignora la entrada por diseño.

## Limitaciones y advertencias

- El baseline ignora por completo la reacción de entrada: predice siempre el mismo número EC, por lo que su utilidad predictiva es mínima.
- No se especifica licencia en la información disponible; conviene verificar los términos antes de cualquier uso comercial.
- Los datos de validación y test son privados; solo `train.parquet` incluye etiquetas `ec_number`.
- La puntuación solo considera la primera predicción; listar hasta 10 ECs no mejora la métrica.
- Las reacciones no deben canonicalizarse; hacerlo puede romper la agrupación de inputs idénticos y la correspondencia de IDs.
- El entorno de evaluación es muy restrictivo (CPU, 2 vCPUs, 16 GB, 15 minutos, sin red); modelos pesados o dependencias que requieran descarga en tiempo de inferencia fallarán.
- Límites de submission: 2 envíos por día y 20 en total por tarea; los fallos cuentan.
- Solo un envío puede estar activo a la vez; las submissions quedan fijadas al commit en el momento del envío.
- Riesgo de alucinación y sesgos lingüísticos: no aplica, al no ser un modelo generativo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/srikarjv/Enzyme_Baseline
- Dataset del reto: https://huggingface.co/datasets/starkAhmed43/leak-curber-enzyme-retrieval
- Repositorio starter: https://huggingface.co/starkAhmed43/leak-curber-enzyme-retrieval-starter
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignación de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
- Vocabulario EC (ExPASy ENZYME, CC BY 4.0): https://enzyme.expasy.org/
