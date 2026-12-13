# srikarjv/CNN_GNN_ensemble

## Resumen

CNN_GNN_ensemble es un repositorio de Hugging Face publicado por el usuario srikarjv que funciona como modelo de partida (starter) para la tarea de recuperación de números EC (Enzyme Commission) del leaderboard Leak CURBER. No se trata de un modelo de lenguaje ni de una red neuronal preentrenada de propósito general: el repositorio contiene el andamiaje necesario para entrenar, empaquetar y enviar un modelo propio que prediga el número EC de una reacción química a partir de su representación en SMILES.

La tarea consiste en recibir un fichero Parquet con las columnas `id` y `rxn_smiles` y emitir, para cada entrada única, una lista de números EC ordenados de mejor a peor, de los cuales solo el primero cuenta para la puntuación. La evaluación se realiza en cuatro niveles jerárquicos (L4, L3, L2 y L1) y el ranking se establece por precisión top-1 en L4. El repositorio incluye un baseline trivial que predice el EC más frecuente del conjunto de entrenamiento, scripts de inferencia y entrenamiento, y un Dockerfile para reproducir el entorno de evaluación.

El interés del repositorio es logístico y de competición más que científico: define el contrato de entrada/salida, los límites de cómputo (2 vCPU, 16 GB de RAM, 15 minutos, sin GPU ni red) y el procedimiento de envío. El nombre sugiere un ensemble de CNN y GNN, pero la model card no documenta la arquitectura real del modelo entregado, que en la práctica es el baseline de frecuencia. El tamaño del repositorio es de 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere ensemble CNN + GNN; la model card solo documenta un baseline de frecuencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe un modelo MoE) |
| Longitud de contexto | no aplica (tarea de clasificación sobre reacciones SMILES, no generación de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea no es lingüística) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el baseline usa `weights/baseline.json`; el resto queda a elección del participante) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo entregado. El repositorio se presenta como un "starter model" para la tarea de recuperación de enzimas del leaderboard Leak CURBER y su contenido funcional es un baseline que ignora la entrada y predice el EC más frecuente del conjunto de entrenamiento. El nombre del repositorio (CNN_GNN_ensemble) sugiere la intención de combinar una red convolucional y una red de grafos, pero no hay documentación técnica que confirme capas, dimensionalidad, función de pérdida ni esquema de entrenamiento.

Los datos de entrenamiento públicos consisten en `train.parquet`, con una fila por par entrada–EC y la etiqueta `ec_number`, y `val_inputs.parquet`, que solo contiene entradas. Las etiquetas de validación y los datos de test son privados. El vocabulario de EC permitido proviene de ExPASy ENZYME, release 02-Sep-2026, publicado por SIB bajo CC BY 4.0. El baseline se reentrena con `train.py` y se serializa en `weights/baseline.json`; no se documenta ningún proceso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Predicción de números EC (Enzyme Commission) a partir de reacciones codificadas en SMILES.
- Emisión de hasta 10 números EC distintos por entrada, ordenados de mejor a peor, aunque solo el primero contribuye a la puntuación.
- Puntuación parcial cuando una entrada tiene varios EC registrados: la primera predicción obtiene 1/n por cada EC registrado cuyos primeros L componentes coinciden.
- Evaluación jerárquica en cuatro niveles (L4, L3, L2, L1) con ranking por precisión top-1 en L4.
- Ejecución en CPU exclusivamente, sin GPU y sin acceso a red durante la inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Anotación automática de enzimas en bases de datos de reacciones: el modelo asigna un EC candidato a cada reacción SMILES, lo que permite priorizar la revisión manual en pipelines de curado.
- Participación en el leaderboard Leak CURBER: el repositorio sirve como plantilla para entrenar un modelo propio, empaquetarlo en Docker y enviarlo a la evaluación de validación y test.
- Prototipado rápido de clasificadores de reacciones: el contrato de entrada/salida y los scripts `inputs.py`, `predict.py` y `train.py` permiten iterar sobre representaciones químicas sin reescribir la infraestructura.
- Benchmarking interno de modelos de química computacional: el formato de evaluación jerárquica L1–L4 y la métrica de coincidencia parcial ofrecen una referencia objetiva para comparar enfoques CNN, GNN o basados en fingerprints.
- Enseñanza y reproducción de experimentos: el baseline de frecuencia y el entorno Docker con límites estrictos (2 vCPU, 16 GB, 15 minutos) sirven para demostrar el ciclo completo de entrenamiento, empaquetado y evaluación.
- Integración en herramientas de anotación funcional: dado un conjunto de reacciones, el modelo puede generar una lista corta de EC candidatos que un experto valide, reduciendo el espacio de búsqueda frente a la anotación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el baseline de frecuencia (predice el EC más frecuente del entrenamiento para toda entrada) y las métricas del leaderboard (top-1 accuracy en L4, L3, L2 y L1), sin aportar cifras numéricas.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: el evaluador proporciona 2 vCPU y 16 GB de RAM, sin GPU y sin red.
- Tiempo máximo de inferencia: 15 minutos para todas las entradas, incluyendo la descarga de la imagen, la carga del modelo y el cómputo.
- Límite de construcción de la imagen Docker: 30 minutos; tamaño máximo del repositorio: 4 GiB.
- Ningún fichero escrito por `predict.py` puede superar los 16 MiB.
- Plataforma obligatoria: Linux x86-64, Python en `/usr/local/bin/python`, directorio de trabajo `/app`.
- No cabe esperar aceleración por GPU; el despliegue se realiza mediante Docker con `--network none`.
- No se dispone de datos de latencia ni throughput más allá del límite global de 15 minutos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (recuperación de números EC) ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo entregado es un baseline trivial que ignora la entrada y predice siempre el EC más frecuente; su utilidad predictiva real es mínima.
- No se documenta la arquitectura, el tamaño ni el proceso de entrenamiento del supuesto ensemble CNN + GNN, por lo que no puede reproducirse tal cual.
- La licencia no está especificada; no se puede asumir uso comercial sin consultar al autor.
- El vocabulario EC proviene de ExPASy ENZYME (release 02-Sep-2026) bajo CC BY 4.0, con obligación de atribución si se redistribuye.
- La evaluación es estricta: una línea en blanco, claves incorrectas, IDs duplicados o ausentes, ECs repetidos, más de 10 ECs o ECs fuera del vocabulario provocan el fallo de la evaluación.
- Solo el primer EC predicho cuenta para la puntuación; el resto de la lista no mejora el resultado.
- No se deben canonicalizar las reacciones; el pipeline de evaluación agrupa entradas idénticas y puntúa cada entrada única una sola vez.
- Límites de envío: 2 envíos por día y 20 en total por tarea; los fallos de ejecución también consumen cuota.
- La inferencia no puede acceder a la red ni a GPU, lo que restringe el uso de modelos grandes o servicios externos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de predicciones incorrectas sin señal de confianza calibrada.
- No hay información sobre sesgos, cobertura taxonómica del vocabulario EC ni limitaciones idiomáticas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/srikarjv/CNN_GNN_ensemble
- Repositorio starter de referencia: https://huggingface.co/starkAhmed43/leak-curber-enzyme-retrieval-starter
- Dataset de la tarea: https://huggingface.co/datasets/starkAhmed43/leak-curber-enzyme-retrieval
- Leaderboard: https://huggingface.co/spaces/starkAhmed43/leak-curber-leaderboard
- Hoja de asignación de tareas: https://docs.google.com/spreadsheets/d/12c2PaYcNDpa6bA0JPmKi6tHsdV-EdFe2IYQ70RqpGRI/edit?usp=sharing
- Vocabulario EC (ExPASy ENZYME): https://enzyme.expasy.org/
