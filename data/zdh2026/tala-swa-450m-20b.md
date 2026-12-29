# zdh2026/TALA-SWA-450M-20B

## Resumen

TALA+SWA es un modelo de lenguaje base de 468.279.008 parametros desarrollado por zdh2026, publicado junto al articulo arXiv:2611.39694 titulado "Breaking the KV Cache Bottleneck in Looped Transformers with Shared Token Latents". Se trata de un transformer con pesos compartidos entre recursiones (looped transformer): 18 capas fisicas se ejecutan cuatro veces, lo que reduce el numero de parametros unicos frente a un modelo equivalente de profundidad efectiva mayor.

El modelo introduce dos innovaciones tecnicas: TALA, que deriva una representacion Base compacta a partir de la representacion inicial de cada token y calcula una representacion Stage en cada ejecucion de capa, y SWA (sliding window attention), que emplea una ventana local de 64 tokens en cada recursion posterior a la primera, mientras que la primera recursion conserva el historial completo bajo una softmax causal conjunta. El objetivo es mitigar el cuello de botella de memoria del KV cache en transformers con recurrencia.

Es relevante ahora porque propone una arquitectura alternativa para escalar profundidad efectiva sin multiplicar parametros ni el coste del KV cache, con contexto de 4.096 tokens y resultados publicados en tareas de recuperacion de agujas (NIAH) a 4K. El modelo se distribuye en safetensors bajo licencia Apache 2.0 y esta pensado para completado de siguiente token, no como modelo de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (18 capas fisicas, 4 recursiones) con TALA y sliding window attention (SWA) |
| Parametros totales | 468.279.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible (entrenado sobre FineWeb-Edu, predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.873.144.088 bytes) |

## Arquitectura y entrenamiento

TALA+SWA es un transformer de pesos compartidos que ejecuta 18 capas fisicas en cuatro recursiones. En cada recursion, el modelo deriva una representacion Base de la representacion inicial del token y calcula una representacion Stage de 272 dimensiones a partir del estado oculto actual; el ancho de Base es de 1.088. La primera recursion usa el historial completo, mientras que las recursiones posteriores emplean una ventana local de 64 tokens bajo una softmax causal conjunta. El modelo tiene 32 dimensiones posicionales y un vocabulario de 50.257 tokens basado en la codificacion GPT-2 (ID de fin de texto 50.256).

El entrenamiento se realizo sobre FineWeb-Edu con atencion causal empaquetada por documentos y reinicio de posiciones. El checkpoint corresponde al decaimiento WSD final en el paso 38.147, tras procesar 20.000.014.336 posiciones. No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion; el modelo se presenta como base para completado de siguiente token. La contribucion principal es reducir el coste del KV cache en transformers con recurrencia mediante representaciones compartidas por token, con almacenamiento logico persistente en BF16 a 4K context.

## Capacidades

- Generacion de texto y completado de siguiente token (modelo base, no instruct).
- Razonamiento de contexto hasta 4.096 tokens.
- Recuperacion de informacion en contexto largo: se reportan resultados en seis tareas de needle retrieval de RULER a 4K (NIAH6).
- Evaluacion zero-shot en nueve tareas (CS9), incluyendo ambas variantes de LAMBADA y MMLU en formato continuacion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio, modo thinking ni otras modalidades.

## Casos de uso

- Investigacion sobre eficiencia de KV cache: el modelo sirve como referencia reproducible para medir el ahorro de memoria del KV cache en transformers looped frente a modelos densos de profundidad equivalente, con configuracion y manifiesto de liberacion incluidos.
- Experimentacion academica en arquitecturas looped: permite validar variantes de TALA y SWA con 94 checkpoints publicos adicionales y scripts de reproduccion de las tablas del articulo.
- Completado de texto en dominios educativos o tecnicos en ingles: al estar entrenado sobre FineWeb-Edu, es adecuado para prototipos de completado de articulos, apuntes o documentacion tecnica en ese registro.
- Evaluacion de recuperacion en contexto largo: con 4K de contexto y resultados NIAH6 del 78,01 %, se puede usar como banco de pruebas para tareas de extraccion de hechos en documentos largos.
- Base para ajuste fino ligero: al ser un modelo base de 468M parametros con licencia Apache 2.0, es viable adaptarlo con LoRA o ajuste completo en GPUs de gama alta para tareas especificas.
- Despliegue en CPU para pruebas rapida: el repositorio incluye un comando de referencia `tala-complete` que ejecuta completado corto en CPU, util para integracion en pipelines de evaluacion sin GPU.
- Comparativa de arquitecturas en papers: puede emplearse como baseline frente a transformers densos de tamano similar en tareas zero-shot y de recuperacion.

## Benchmarks y rendimiento

Resultados publicados en las tablas 2 y 6 del articulo arXiv:2611.39694:

| Modelo | EFLOPs de entrenamiento | NLL de validacion | CS9 % | NIAH6 % |
|---|---:|---:|---:|---:|
| Looped TALA+SWA | 218,705 | 2,505 | 51,91 | 78,01 |

CS9 es la media de nueve tareas zero-shot, incluyendo ambas variantes de LAMBADA y MMLU en formato continuacion. NIAH6 es la media de seis tareas de recuperacion de agujas de RULER a 4K. No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (468M parametros) mas el KV cache logico persistente a 4K context; la cifra exacta de KV cache no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; el checkpoint cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el repositorio oficial proporciona `tala-complete` (referencia en CPU con recomputacion completa del prefijo en cada paso). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La implementacion de referencia en CPU recomputa el prefijo completo en cada paso, por lo que la latencia real dependera de la implementacion y del hardware.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks con modelos de tamano o categoria similar en la informacion proporcionada. Como referencia estructural, un transformer denso de 18 capas con ancho 1.088 tendria del orden de varios cientos de millones de parametros, pero no se han publicado en esta ficha resultados de modelos concretos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TALA+SWA (looped) | 468.279.008 | 4.096 | Apache 2.0 | Hugging Face (zdh2026/TALA-SWA-450M-20B) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base para completado de siguiente token: no esta ajustado para instrucciones ni para conversacion, por lo que puede producir continuaciones incoherentes si se usa como asistente.
- Riesgo de alucinacion inherente a modelos base entrenados solo con prediccion de siguiente token sobre FineWeb-Edu.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre FineWeb-Edu, heredara sesgos del corpus web filtrado.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento en FineWeb-Edu es predominantemente en ingles.
- Contexto limitado a 4.096 tokens; no se documenta extension mediante RoPE scaling ni tecnicas similares.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni alineacion de seguridad.
- Caveat de produccion: la implementacion de referencia en CPU recomputa el prefijo completo en cada paso, lo que degrada la latencia; no hay integracion documentada con motores de inferencia optimizados como vLLM o llama.cpp.
- Las etiquetas think no aparecen en la model card; no se documenta modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/zdh2026/TALA-SWA-450M-20B
- Coleccion de checkpoints: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints
- Indice por tabla del articulo: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/INDEX.md
- Configuracion del modelo: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints/blob/main/SETTINGS.md
- Inicio rapido en CPU: https://huggingface.co/zdh2026/TALA-Paper-Checkpoints#run-a-real-checkpoint-on-cpu
- Articulo: https://arxiv.org/abs/2611.39694
- Pagina del proyecto: https://ddshif.github.io/TALA/
- Codigo: https://github.com/ddshif/TALA
- Guia de E/S del modelo: https://github.com/ddshif/TALA/blob/main/docs/model_io.md
- Guia de evaluacion: https://github.com/ddshif/TALA/blob/main/docs/evaluation.md
- Configuracion resuelta de arquitectura y receta de preentrenamiento: https://github.com/ddshif/TALA/blob/main/configs/paper/fixed_depth/resolved/tala_swa_l18_20b.json
- Resultados v1 y scripts de figuras: https://github.com/ddshif/TALA/tree/main/reproducibility/v1
- Coleccion de modelos TALA: https://huggingface.co/collections/zdh2026/tala-research-models
