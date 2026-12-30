# SWARM-Lab/ALICE

## Resumen

ALICE (Amortized Learning for Invariance-aware Causal Estimation) es un modelo preentrenado de 5,85 millones de parametros desarrollado por SWARM-Lab (UT Austin) para el descubrimiento de grafos causales directamente a partir de tablas numericas. A diferencia de los enfoques clasicos de descubrimiento causal, que ajustan un modelo independiente para cada conjunto de datos, ALICE aprende de forma amortizada: una sola red predice la estructura causal de cualquier tabla de entrada sin reentrenamiento.

El modelo se presenta en el articulo aceptado en ICLR 2027 y utiliza perdidas auxiliares de invarianza para reducir la variabilidad de las predicciones entre vistas equivalentes, apoyandose en votacion de subgrafos para estabilizar la estimacion. Su arquitectura es una red neuronal de 256 dimensiones ocultas con tres bloques a nivel de fila y dos bloques con pooling, entrenada sobre grafos causales sinteticos con supervision de aristas.

Su relevancia radica en que ofrece inferencia rapida en CPU y CUDA sobre datos tabulares, con cinco modos de inferencia y un decodificador de grafo ajustado, lo que lo convierte en una herramienta practica para investigacion en estabilidad de descubrimiento causal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con hidden size 256, head rank 128, tres bloques a nivel de fila y dos bloques con pooling |
| Parametros totales | 5.851.544 (5,85 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tablas de hasta 30 variables por subconjunto en la configuracion por defecto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada numerica tabular) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` y `decoder.json` |

## Arquitectura y entrenamiento

ALICE es una red neuronal disenada especificamente para datos tabulares, no un transformer de lenguaje. Segun la model card, emplea un hidden size de 256, head rank de 128, tres bloques que operan a nivel de fila y dos bloques con pooling, lo que le permite procesar matrices de observaciones (filas) y variables (columnas) y producir matrices de puntuaciones dirigidas y grafos binarios decodificados.

El entrenamiento se realiza sobre grafos causales sinteticos con prediccion de aristas supervisada y perdidas auxiliares de invarianza. Estas perdidas buscan reducir la variabilidad de las predicciones entre realizaciones, mecanismos y subconjuntos de variables equivalentes, y la estimacion final se estabiliza mediante votacion de subgrafos. La inferencia por defecto utiliza 64 subconjuntos aleatorios de hasta 30 variables con objetivos variables, y un decodificador de grafo ajustado (`decoder.json`) se aplica tras la agregacion.

## Capacidades

- Estimacion de grafos causales dirigidos a partir de tablas numericas, devolviendo puntuaciones dirigidas (`score[i, j]` para i -> j) y una matriz de adyacencia binaria.
- Inferencia amortizada: no requiere ajustar un modelo por conjunto de datos.
- Cinco modos de inferencia: objetivo nulo, objetivo especificado, permutacion de objetivos, permutacion de subgrafos con objetivo nulo y permutacion de subgrafos consciente del objetivo (modo por defecto).
- Soporte de entrada en arrays numericos de NumPy o DataFrames de pandas, preservando el orden de columnas de entrada.
- Ejecucion en CPU y CUDA.
- Estabilidad de prediccion entre vistas equivalentes gracias a las perdidas de invarianza y a la votacion de subgrafos.

## Casos de uso

- Descubrimiento causal exploratorio en datos cientificos: aplicar ALICE sobre matrices de observaciones experimentales para obtener un grafo causal candidato y priorizar hipotesis antes de disenos experimentales costosos.
- Analisis de datos tabulares en bioinformatica o epidemiologia: estimar relaciones dirigidas entre variables clinicas o geneticas sin ajustar un modelo por estudio, aprovechando la inferencia amortizada.
- Evaluacion de estabilidad de metodos causales: usar los cinco modos de inferencia y las permutaciones de subgrafos para medir la variabilidad de las estimaciones bajo distintas vistas de los mismos datos.
- Investigacion en aprendizaje causal: servir como linea base preentrenada para comparar con metodos clasicos (PC, GES, NOTEARS) en los conjuntos de evaluacion publicados.
- Integracion en pipelines de analisis en produccion: la inferencia en CPU permite incorporar la estimacion de grafos en flujos de analisis de datos sin GPU dedicada.
- Generacion de caracteristicas para modelos posteriores: usar la matriz de adyacencia estimada como estructura previa para modelos de prediccion o de seleccion de variables.
- Docencia y prototipado: el paquete de inferencia y los modos configurables facilitan experimentos reproducibles sobre grafos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,85 M de parametros en precision completa (float32) los pesos ocupan aproximadamente 23 MB, y en float16 unos 12 MB, mas el coste de las matrices intermedias de la tabla de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: paquete de inferencia oficial `alice` instalable desde el repositorio de GitHub (`pip install git+https://github.com/UTAustin-SwarmLab/ALICE.git`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la inferencia por defecto agrega 64 subconjuntos de hasta 30 variables, lo que determina el coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALICE (SWARM-Lab) | 5,85 M | Tablas de hasta 30 variables por subconjunto (por defecto) | Descubrimiento causal tabular amortizado | No disponible | Hugging Face y GitHub |
| Metodos clasicos (PC, GES, NOTEARS) | No aplica (no neuronales) | Tablas completas | Descubrimiento causal tabular | Variable segun implementacion | Bibliotecas de investigacion |
| Modelos causales neuronales especificos por dataset | No disponible | Tablas completas | Descubrimiento causal tabular | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre ALICE y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente sobre grafos causales sinteticos, por lo que su comportamiento en datos reales con ruido, variables ocultas o mecanismos no representados en la distribucion de entrenamiento no esta garantizado.
- Riesgo de alucinacion: en el contexto de descubrimiento causal, puede producir aristas espurias o invertir la direccion de relaciones; la votacion de subgrafos reduce pero no elimina esta variabilidad.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la configuracion por defecto limita los subconjuntos a 30 variables, lo que puede afectar a tablas de mayor dimensionalidad.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, por lo que debe verificarse antes de cualquier uso en produccion.
- Caveats para produccion: el modelo esta orientado a investigacion; la model card indica explicitamente que su uso previsto es la investigacion en descubrimiento causal y estabilidad de predicciones, no la toma de decisiones automatizadas en entornos criticos.
- Dependencia de un paquete de inferencia externo (`alice`) instalado desde GitHub, lo que introduce un riesgo de mantenimiento y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SWARM-Lab/ALICE
- Paper (OpenReview): https://openreview.net/forum?id=5O06exJifK
- Codigo: https://github.com/UTAustin-SwarmLab/ALICE
- Datasets de evaluacion: https://huggingface.co/datasets/SWARM-Lab/ALICE-Eval
- Coleccion ALICE: https://huggingface.co/collections/SWARM-Lab/alice-6b303db3d933f0dccb28ae7e
