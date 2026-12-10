# veripazari/TabiBERT

## Resumen

TabiBERT es un modelo de lenguaje encoder-only de tipo BERT, construido sobre la arquitectura ModernBERT-base y especializado en turco con soporte para ingles, codigo y matematicas. Lo desarrolla TABILAB (Bogazici University) con el apoyo de VNGRS, y esta archivado en Hugging Face bajo el identificador veripazari/TabiBERT. El modelo resuelve tareas de comprension del lenguaje (masked language modeling, clasificacion, QA extractivo, retrieval y NLI), no generacion autoregresiva.

Con 149,5 millones de parametros y una ventana de contexto nativa de hasta 8192 tokens, TabiBERT incorpora las mejoras de ModernBERT: embeddings posicionales rotatorios (RoPE), atencion alterna local-global, unpadding y Flash Attention. Esto lo hace especialmente adecuado para recuperacion semantica y clasificacion de documentos largos en turco, un idioma con relativamente pocos modelos fundacionales de calidad.

La relevancia actual del modelo radica en que establece un estado del arte entre los modelos monolingues turcos en TabiBench (28 datasets, 8 categorias), con una puntuacion media de 77,58 y mejoras notables en QA extractivo. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-only Transformer (ModernBERT-base), Pre-Norm, activaciones GeGLU, RoPE, atencion alterna local-global |
| Parametros totales | 149.507.584 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens (preentrenado a 1024 y extendido a 8192) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

TabiBERT es un transformer encoder-only con normalizacion Pre-Norm y activaciones GeGLU, derivado de ModernBERT-base. Incorpora embeddings posicionales rotatorios (RoPE) para soportar contexto largo, atencion alterna local-global para eficiencia en secuencias extensas, y tecnicas de unpadding y Flash Attention para acelerar la inferencia. El preentrenamiento se realizo con objetivo de masked language modeling (MLM).

El modelo se entreno sobre aproximadamente 86 mil millones de tokens (la model card menciona 1 billon de tokens en el resumen y 86 mil millones en la seccion de datos; se refleja la discrepancia sin resolver). La composicion es mayoritariamente turca (literatura, noticias, redes sociales, Wikipedia y textos academicos), con aproximadamente un 13% de tokens no turcos que incluyen ingles, codigo con comentarios en ingles y problemas matematicos en ingles. Se uso el optimizador StableAdamW con scheduling trapezoidal de learning rate y decaimiento 1-sqrt, sobre 8 GPUs H100. La secuencia se entreno inicialmente a 1024 tokens y luego se extendio a 8192.

## Capacidades

- Masked language modeling (prediccion de tokens enmascarados) en turco e ingles.
- Comprension de texto para clasificacion, analisis de sentimiento y NLI.
- Question answering extractivo.
- Retrieval y busqueda semantica, incluida recuperacion de codigo.
- Razonamiento matematico y simbolico basico (entrenado con problemas matematicos en ingles).
- Comprension de contexto largo (hasta 8192 tokens) para clasificacion y recuperacion de documentos extensos.
- Capacidades multilingues limitadas a turco e ingles.
- No soporta generacion autoregresiva, tool calling ni razonamiento multi-paso agentico (es un modelo MLM, no un modelo causal).

## Casos de uso

- Busqueda semantica en corpus turcos: generar embeddings de documentos y consultas para un motor de recuperacion; el contexto de 8192 tokens permite indexar pasajes largos sin truncamiento agresivo.
- Clasificacion de documentos legales o academicos en turco: aprovechar la ventana extendida para clasificar contratos o articulos completos en una sola pasada.
- Question answering extractivo sobre bases documentales: extraer respuestas a preguntas en turco a partir de pasajes de contexto, con buen rendimiento medido en TabiBench.
- Analisis de sentimiento y moderacion de contenido en redes sociales turcas: el modelo esta entrenado con datos de redes sociales y puede ajustarse finamente para clasificacion de toxicidad o polaridad.
- Recuperacion de codigo en repositorios con documentacion en turco e ingles: el entrenamiento con codigo y comentarios en ingles permite construir indices de busqueda de fragmentos de codigo.
- Deteccion de entailment (NLI) para verificacion de afirmaciones: usar el modelo como base para tareas de inferencia textual en turco.
- Rellenado asistido en editores de texto turcos: pipeline fill-mask para sugerencias de palabras enmascaradas.

## Benchmarks y rendimiento

TabiBERT se evaluo en TabiBench (28 datasets, 8 categorias de tarea). Los datos disponibles en la model card son agregados:

| Metrica | Resultado |
|---|---|
| Puntuacion media TabiBench | 77,58 |
| Mejora sobre el mejor modelo turco previo | +1,62 puntos |
| QA (F1) | 69,71 |
| Mejora en QA sobre el siguiente mejor modelo turco | +9,55 puntos (16% relativo) |
| Categorias lideradas | 5 de 8 (incluye retrieval de codigo e information retrieval) |

No se han publicado en la informacion disponible los resultados desglosados por dataset individual (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos (149,5 M de parametros); en fp16 alrededor de 0,3 GB. Margen adicional para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para uso en fp16 con batches moderados; H100/A100 no son necesarias para inferencia, solo se usaron para entrenamiento.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, e incluso en CPU para cargas ligeras.
- Opciones de despliegue: transformers (v4.48.0+), con soporte de Flash Attention 2 si la GPU lo permite; pipeline fill-mask; integrable en servidores de inferencia compatibles con transformers (TGI, etc.). No se documentan pesos GGUF ni soporte nativo en llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TabiBERT | 149,5 M | 8192 | tr, en | Apache 2.0 | SOTA en TabiBench entre modelos turcos |
| ModernBERT-base | ~149 M | 8192 | en (principalmente) | Apache 2.0 | Arquitectura base; no especializado en turco |
| BERTurk (BERT-base turco) | ~110 M | 512 | tr | MIT/Apache (segun variante) | Baseline turco clasico, sin contexto largo |

No se dispone de datos comparativos numericos detallados frente a estas alternativas en la informacion proporcionada, salvo la mejora agregada de +1,62 puntos sobre el mejor modelo turco previo en TabiBench.

## Limitaciones y advertencias

- Es un modelo encoder-only (MLM): no genera texto de forma autoregresiva ni soporta conversacion, tool calling o agentes.
- La model card indica `inference: false` en los metadatos, lo que puede reflejar que el autor no habilito la inferencia alojada en Hugging Face; no impide el uso local.
- Existe una discrepancia en la documentacion sobre el volumen de entrenamiento (1 billon frente a 86 mil millones de tokens); conviene contrastar con el paper.
- Cobertura limitada a turco e ingles; no se garantiza buen rendimiento en otros idiomas.
- Riesgo de sesgos presente en los corpus de origen (redes sociales, noticias, Wikipedia) que puede reflejarse en tareas de clasificacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir predicciones erroneas en fill-mask y QA extractivo.
- Aunque la licencia es Apache 2.0, el repositorio es un archivo de terceros (VeriPazari) del modelo original de boun-tabilab; para produccion conviene referenciar el repositorio original.
- El contexto de 8192 tokens requiere atencion eficiente (Flash Attention 2) para rendimiento optimo; sin ella, el coste computacional en secuencias largas aumenta.

## Enlaces

- Hugging Face (archivo): https://huggingface.co/veripazari/TabiBERT
- Repositorio original: https://huggingface.co/boun-tabilab/TabiBERT
- Paper: https://arxiv.org/abs/2512.23065
- Codigo: https://github.com/boun-tabi-LMG/TabiBERT
- Benchmark TabiBench: https://huggingface.co/collections/boun-tabilab/tabibench
- TABILAB: https://tabilab.cmpe.bogazici.edu.tr/
- Plataforma compiladora: https://veripazari.com.tr
