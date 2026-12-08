# stekien/Kumo-Tabular-mlx

## Resumen

Kumo-Tabular-mlx es una conversión no oficial a formato MLX de los pesos del modelo Kumo-Tabular desarrollado por NVIDIA en colaboración con Kumo.ai. Se trata de un modelo fundacional para datos tabulares que aborda tareas de clasificación y regresión sobre tablas estructuradas mediante aprendizaje en contexto (in-context learning), sin necesidad de reentrenamiento por cada nuevo conjunto de datos. La conversión la mantiene el usuario stekien y no está afiliada ni respaldada por NVIDIA ni por Kumo.ai.

El modelo original emplea una arquitectura en dos etapas: una pila de capas que codifica cada fila de la tabla y una pila de atención de contexto (ICL) que procesa el conjunto de entrenamiento como contexto para predecir sobre nuevas filas. Se distribuye en tres tamanos (small, medium y large) con 28,5M, 62,5M y 215,7M de parámetros respectivamente, cada uno en variantes de regresión y clasificación. Esta versión MLX está pensada para ejecución nativa en Apple Silicon, con pesos en float16 y soporte de cuantización int8 e int4.

La relevancia actual reside en que permite ejecutar un modelo tabular de alto rendimiento en hardware de consumo Apple sin dependencia de PyTorch ni de GPU dedicadas, con aceleraciones de entre 17x y 26x frente a PyTorch en CPU según el autor, y con una precisión verificada en el benchmark TabArena que lo sitúa entre los mejores modelos tabulares disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en dos etapas: codificador de filas + atención ICL (in-context learning) |
| Parametros totales | small: 28,5M (regresión) / 27,5M (clasificación); medium: 62,5M / 61,5M; large: 215,7M / 213,7M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 nativo, int8, int4 (soporte MLX nativo) |
| Idiomas soportados | no disponible (modelo tabular, no lingüístico) |
| Licencia | OpenMDW-1.1 (pesos); runtime mlx-tabularfm bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX nativo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos componentes. El primero es una pila de capas específica por tamano que codifica cada fila de la tabla: 4 capas de 128 dimensiones en small, 6 capas de 256 dimensiones en medium y large. El segundo es una pila de atención de contexto (ICL) que procesa el conjunto de ejemplos de entrenamiento como contexto: 12 capas de 512 dimensiones en small, 24 capas de 512 dimensiones con GQA-2 en medium y 24 capas de 1024 dimensiones con GQA-2 en large. La conversión a MLX preserva las frecuencias de celda de Fourier aprendidas en float32 para precisión de fase, divide la proyección qkv_lin fusionada en q_proj y kv_proj para ejecución sin slicing, y omite los buffers RoPE constantes para usar mx.fast.rope.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card indica que los pesos originales fueron publicados por NVIDIA en la versión v1.0.0 y que esta conversión mantiene paridad numérica exacta en float32 con el original (diferencia menor a 1e-4).

## Capacidades

- Clasificación tabular: predice etiquetas categóricas a partir de tablas estructuradas con aprendizaje en contexto.
- Regresión tabular: predice valores continuos, con intervalos de predicción derivados de 999 cuantiles predichos por el modelo.
- Aprendizaje en contexto: no requiere reentrenamiento por conjunto de datos; el conjunto de entrenamiento se pasa como contexto en tiempo de inferencia.
- Detección automática de tarea: el runtime distingue entre regresión y clasificación de forma automática.
- Compatibilidad de entrada: acepta datos en pandas, Polars o NumPy.
- Cuantización: soporte nativo de int8 e int4 en MLX, con pérdida prácticamente nula en int8.
- Sin dependencia de PyTorch: ejecución completa en MLX sobre Apple Silicon.

## Casos de uso

- Predicción de abandono de clientes (churn): el modelo puede clasificar clientes en riesgo a partir de tablas de características históricas, usando el conjunto etiquetado como contexto sin reentrenar. Adecuado por su capacidad de clasificación en contexto y su bajo coste de inferencia en portátiles Apple.
- Scoring de riesgo crediticio: la variante de regresión permite estimar probabilidades y generar intervalos de predicción al 90% con los 999 cuantiles, útil para decisiones que requieren bandas de confianza.
- Predicción de precios o demanda: la variante de regresión sobre tablas de series agregadas permite estimar valores continuos con cuantificación de incertidumbre, apropiada para planificación operativa.
- Análisis exploratorio en notebooks: al ejecutarse en Apple Silicon sin GPU dedicada y con integración en pandas y Polars, encaja en flujos de ciencia de datos locales sobre MacBooks.
- Detección de fraude en transacciones: la clasificación tabular en contexto permite incorporar ejemplos etiquetados recientes como contexto y adaptarse a cambios de distribución sin reentrenamiento completo.
- Prototipado rápido de modelos tabulares: con las tres tallas disponibles (desde 28,5M hasta 215,7M parámetros) se puede escalar la capacidad según el tamano del conjunto y los recursos del equipo, usando int4 para caber en MacBooks de 8-16 GB.
- Evaluación comparativa de modelos tabulares: la integración con el benchmark TabArena y la paridad numérica con PyTorch permiten usarlo como referencia reproducible en experimentos de investigación.

## Benchmarks y rendimiento

Resultados reportados por el autor en TabArena (Apple M5 Pro, 51 conjuntos curados, bagging de 8 folds):

| Modelo / variante | Rango global | Elo | Tasa de victoria | Notas |
|---|---|---|---|---|
| kumo-medium (153 splits) | #3 / 86 | 1934,9 | 93,2% | #1 en regresión (2409,9), medium (2083,1) y large n>=25K (2287,9); 13/51 primeros puestos |
| kumo-small (816 splits) | #4 / 85 | 1927,1 | 92,6% | Por delante de AutoGluon 1.6 extreme (1914,3) |
| TABFM (default) | — | 1916,0 | — | Referencia comparativa |
| AutoGluon 1.6 (extreme, 4h) | — | 1877,9 | — | Referencia comparativa |
| EXAONE-Tabular | — | 1864,3 | — | Referencia comparativa |
| TabPFN-3 | — | 1745,5 | — | Referencia comparativa |
| TabICLv2 | — | 1658,8 | — | Referencia comparativa |

Rendimiento de ejecución (10K x 20, M5 Pro frente a PyTorch CPU):

| Tamano | Aceleración | Tiempo | RAM pico |
|---|---|---|---|
| small | 17,0x | 2,85 s | 4,3 GB |
| medium | 22,9x | 5,76 s | 8,1 GB |
| large | 26,0x | 8,54 s | 16,1 GB (7,2 GB en int8) |

La cuantización int8 presenta una pérdida de 0,0001 a 0,0004 en datasets reales de TabArena. La evaluación completa de TabArena para kumo-large en MLX está pendiente de publicación según el autor.

## Requisitos de hardware

- VRAM/RAM estimada: small ~4,3 GB, medium ~8,1 GB, large ~16,1 GB en float16; large en int8 baja a ~7,2 GB; large en int4 ocupa unos 108 MB de pesos.
- GPU recomendadas: Apple Silicon (M1 en adelante); el autor reporta mediciones en M5 Pro. No se soportan GPU NVIDIA ni AMD en esta conversión.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada de 8-16 GB (large en int4 o int8; medium y small en float16).
- Opciones de despliegue: librería mlx-tabularfm (pip install mlx-tabularfm), ejecución nativa MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,85 s (small), 5,76 s (medium) y 8,54 s (large) para una tabla de 10K x 20 en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo TabArena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumo-Tabular-mlx (medium) | 62,5M | no disponible | 1934,9 | OpenMDW-1.1 | Hugging Face (MLX) |
| TABFM (default) | no disponible | no disponible | 1916,0 | no disponible | no disponible |
| TabPFN-3 | no disponible | no disponible | 1745,5 | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | 1658,8 | no disponible | no disponible |
| AutoGluon 1.6 (extreme) | no disponible | no disponible | 1877,9 | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por NVIDIA ni por Kumo.ai; el soporte y la validación dependen del autor de la conversión.
- Solo Apple Silicon: la ejecución requiere MLX y hardware Apple; no es desplegable en GPU NVIDIA, AMD ni en servidores x86 convencionales.
- Idiomas: al ser un modelo tabular, no procesa lenguaje natural; la fila de idiomas no aplica.
- Sesgos: no se documentan sesgos específicos en la información disponible; al aprender de los datos de contexto, puede heredar sesgos presentes en el conjunto de entrenamiento proporcionado por el usuario.
- Alucinación: en modelos tabulares el riesgo se manifiesta como predicciones mal calibradas fuera de la distribución de los datos de contexto; no se documentan garantías de calibración.
- Licencia OpenMDW-1.1: es una licencia "other" que debe revisarse antes de uso comercial; el runtime mlx-tabularfm es Apache 2.0.
- Evaluación incompleta: la evaluación TabArena de la variante large en MLX aún no se ha publicado; los resultados de medium y small provienen del autor.
- Contexto: la longitud máxima de contexto (número de filas de entrenamiento que se pueden pasar) no está documentada en la información disponible, lo que limita la planificación de memoria en conjuntos grandes.

## Enlaces

- Hugging Face: https://huggingface.co/stekien/Kumo-Tabular-mlx
- Modelo base: https://huggingface.co/nvidia/Kumo-Tabular
- Runtime MLX: https://pypi.org/project/mlx-tabularfm/
- Repositorio de modelos estructurados de NVIDIA: https://github.com/NVIDIA/structured-data-models
