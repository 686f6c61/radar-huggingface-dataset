# Urdatorn/KainoBERT-sphragis

## Resumen

KainoBERT es un modelo de lenguaje enmascarado (masked language model) para griego antiguo desarrollado por Urdatorn. Se trata de un encoder ModernBERT-base entrenado desde inicialización aleatoria, sin heredar pesos de `answerdotai/ModernBERT-base`, sobre un corpus derivado de `Urdatorn/AncientGreek-no-sphragis`. Con 136.120.832 parámetros y una ventana de 1.024 tokens, su propósito principal es servir como encoder de la tercera edición del leaderboard Sphragis, una evaluación de atribución de autoría en textos griegos antiguos.

La relevancia de esta versión radica en su metodología de limpieza del corpus: se eliminaron por completo las obras y autores de los benchmarks Sphragis y Sphragis-Metre mediante identificadores TLG, ventanas de seis palabras y líneas normalizadas, de modo que las puntuaciones de atribución de autoría no puedan proceder de haber memorizado las frases de test durante el preentrenamiento. Esta versión sustituye a una primera KainoBERT retirada el 24 de septiembre de 2026 tras detectarse que había leído las frases de test en otras ediciones de las mismas obras.

El coste de esa limpieza es un modelo de lenguaje más débil: la pérdida de validación es de 2,38 (perplejidad 10,8) frente a 2,19 del modelo retirado, y sus filas en el leaderboard quedan tres o cuatro puntos macro-F1 por debajo en la pista de frases dentro de la misma obra. El modelo está pensado para investigación filológica y evaluación de atribución de autoría, no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT base (encoder transformer), 22 capas, hidden size 768, 12 cabezas |
| Parametros totales | 136.120.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (bloques de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | griego antiguo (código `grc`) |
| Licencia | other (compilación de corpus con licencias mixtas; consultar el campo `license` de cada registro fuente) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT base con 22 capas, dimensión oculta de 768 y 12 cabezas de atención, entrenado desde cero sin pesos heredados. El objetivo es modelado de lenguaje enmascarado con máscaras dinámicas del 30 % en entrenamiento y del 15 % en validación, sobre bloques de 1.024 tokens y un lote efectivo de 512 secuencias. El vocabulario es un BPE a nivel de byte de 32.768 tokens entrenado específicamente sobre el corpus limpio.

El entrenamiento se dividió en dos fases. La primera duró 4 épocas con AdamW fusionado, learning rate máximo de 3e-4 con 5 % de warmup, 2.528 pasos y 1,33B tokens presentados, alcanzando una pérdida de validación de 2,706. La segunda fase continuó desde esos pesos con learning rate de 3e-5 sin warmup y parada temprana tras seis evaluaciones sin mejora de 0,002: 11.500 pasos adicionales y 6,03B tokens presentados, con una pérdida de validación óptima de 2,380 (perplejidad 10,8). En total se presentaron 7,35B tokens.

La innovación principal no está en la arquitectura sino en la construcción del corpus: se excluyeron 67 obras y 20 autores completos de los benchmarks por identificador TLG, 628 obras adicionales por contener al menos tres unidades de benchmark como ventanas de seis palabras, y todos los registros restantes que contuvieran ventanas de seis palabras de una unidad de benchmark (55.222 registros en el nivel prístino, 243.925 en el reparado). Un reescaneo del corpus final no encuentra ventanas ni líneas coincidentes. El texto se normaliza a minúsculas y sin puntuación, y un 20 % determinista de los registros se transforma con `grc_utils.only_bases` conservando límites de palabra.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre griego antiguo con diacríticos politónicos y sin ellos.
- Extracción de representaciones contextuales para tareas de atribución de autoría, clasificación de autor y estilometría.
- Evaluación en las pistas del leaderboard Sphragis y Sphragis-Metre, incluidas las de obra retenida.
- Procesamiento de texto normalizado en minúsculas y sin puntuación, con vocabulario BPE a nivel de byte.
- No soporta generación de texto libre, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Cobertura monolingüe: únicamente griego antiguo.

## Casos de uso

- Atribución de autoría en corpus griegos: el modelo genera embeddings por frase o pasaje que alimentan clasificadores de autor; su corpus de preentrenamiento excluye deliberadamente las obras de test, lo que permite medir generalización real en lugar de memorización.
- Evaluación de benchmarks filológicos: sirve como encoder de referencia en el leaderboard Sphragis, de modo que investigadores pueden comparar sus propios modelos contra una línea base con contaminación controlada.
- Análisis estilométrico de obras de autoría disputada: la ventana de 1.024 tokens permite procesar pasajes completos y extraer representaciones para estudiar variación de estilo dentro de una misma tradición textual.
- Fill-mask para restauración de texto: permite predecir tokens enmascarados en ediciones fragmentarias o con lagunas, útil en crítica textual y reconstrucción de pasajes corruptos.
- Normalización y preprocesamiento de corpus: al haberse entrenado sobre texto en minúsculas y sin puntuación, con y sin diacríticos, es adecuado como componente en pipelines de limpieza y tokenización de corpus griegos.
- Investigación sobre contaminación de benchmarks: el contraste documentado entre esta versión y la retirada (0,329 frente a 0,460 de precisión en sonda de memorización) lo convierte en un caso de estudio para diseñar protocolos de limpieza de datos en evaluaciones de NLP histórico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento y de la sonda de memorización de tokens enmascarados:

| Metrica | KainoBERT-sphragis | KainoBERT retirado |
|---|---|---|
| Pérdida de validación | 2,380 | 2,19 |
| Perplejidad de validación | 10,8 | no disponible |
| Precisión en sonda, frases de test | 0,329 | 0,460 |
| Precisión en sonda, texto no visto | 0,388 | 0,434 |
| Precisión en sonda, texto visto | 0,380 | 0,463 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (136M parámetros), alrededor de 0,3 GB en fp16 y unos 0,15 GB en int8; el repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060 funcionan sin problema.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes de tamaño moderado.
- Opciones de despliegue: transformers (librería nativa), vLLM y TGI para servir embeddings o fill-mask, ONNX Runtime para CPU; llama.cpp y Ollama no son adecuados porque el modelo no está pensado para generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 22 capas y 1.024 tokens de contexto, el coste por secuencia es bajo en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KainoBERT-sphragis | 136M | 1.024 | griego antiguo | other | Hugging Face |
| KainoBERT (retirado) | 136M | 1.024 | griego antiguo | other | retirado, pesos eliminados |
| ModernBERT-base | 149M | 8.192 | ingles principalmente | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. La comparación con ModernBERT-base es únicamente arquitectónica: KainoBERT usa la misma familia de encoder pero con vocabulario propio de 32.768 tokens, contexto de 1.024 tokens y entrenamiento desde cero sobre griego antiguo.

## Limitaciones y advertencias

- La exclusión de benchmark elimina obras completas, ventanas de seis palabras y líneas exactas, pero no puede descartar paráfrasis, citas de menos de seis palabras ni escolios y comentarios que incrusten texto de benchmark con otras palabras.
- Al eliminar las obras de los autores evaluados, el modelo ha leído menos precisamente de los autores sobre los que pregunta el benchmark, lo que reduce su calidad como modelo de lenguaje en ese dominio.
- Riesgo de sesgo derivado de la composición del corpus fuente y de las decisiones de normalización (minúsculas, eliminación de puntuación, 20 % sin diacríticos), que pueden afectar a tareas sensibles a la ortografía politónica.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones fill-mask incorrectas en pasajes fragmentarios o de autores poco representados.
- Licencia `other` sobre una compilación de corpus de licencias mixtas: es obligatorio consultar el campo `license` de cada registro fuente antes de redistribuir o usar el modelo en productos derivados.
- Cobertura monolingüe del griego antiguo; no es utilizable para griego moderno ni para otras lenguas sin reentrenamiento.
- Contexto máximo de 1.024 tokens, insuficiente para obras completas o pasajes muy largos sin segmentación previa.
- Modelo de investigación para filología y evaluación; no está diseñado para generación de texto, agentes ni aplicaciones de producción conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/KainoBERT-sphragis
- Dataset de preentrenamiento: https://huggingface.co/datasets/Urdatorn/AncientGreek-no-sphragis
- Leaderboard Sphragis: https://huggingface.co/spaces/Urdatorn/sphragis-leaderboard
- Código de entrenamiento: https://github.com/Urdatorn/sphragis_models
