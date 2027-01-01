# netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit

## Resumen
`netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit` es una build cuantizada a 3 bits de `google/gemma-4-31B-it`, el modelo denso de 31.000 millones de parámetros de Google DeepMind con capacidad de entrada de texto e imágenes, orientado a generación de texto, programación y razonamiento. La publica `netprojects`, un proyecto comunitario que aplica su técnica LayerFit (TCQ, trellis-coded quantization) para comprimir pesos preservando fidelidad respecto al original en BF16.

El repositorio ocupa 13,0 GB, de los cuales 11,8 GB corresponden al modelo de texto (11,0 GiB). La cuantización usa 3 bits por peso en las capas del modelo de lenguaje, 4 bits en los embeddings y la cabeza de salida, y mantiene el torre de visión en bfloat16. El objetivo es ejecutarlo en Mac con Apple Silicon mediante MLX, no en pipelines de GPU CUDA.

Su relevancia es doble: aúna una ventana habitual de razonamiento en un modelo multimodal (procesamiento de imágenes y texto), y lo hace desplegable en un Mac con 24 GB o más de memoria unificada. La build usa una librería de decodificación propia (`gemma_trellis.py`) incluida en el repo, lo que requiere `trust_remote_code=True` en MLX-VLM u oMLX, o bien el paquete dedicado `mlx-tcq`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión); pesos de 31B tras cuantización TCQ |
| Parámetros totales | 31B (según el modelo base declarado por el autor; descuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits por peso (TCQ trellis-coded) en capas de lenguaje; embeddings y cabeza de salida a 4 bits; vision tower en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base, enlace a ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | MLX safetensors (librería `mlx`), decodificador personalizado `gemma_trellis.py` |

## Arquitectura y entrenamiento
El modelo base es `google/gemma-4-31B-it`, un transformer denso multimodal de 31.000 millones de parámetros que procesa texto e imágenes y genera texto, con especialización en código y razonamiento. El autor de la build no aporta datos adicionales sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; la model card remite a la original de Google para ese detalle.

La innovación de esta build es LayerFit TCQ: en lugar de cuantizar cada peso aisladamente, codifica conjuntamente los pesos de cada capa de lenguaje sobre una red de trellis a 3 bits por peso, y después ajusta las escalas de cuantización contra las respuestas del modelo original. Los textos de ajuste empiezan con el token de inicio del modelo, que cuenta de forma especial al redondear los pesos de atención. Los embeddings y la cabeza de salida quedan a 4 bits y el vision tower permanece en bfloat16. El proceso se realizó partiendo de la revisión `842da379` de Google y los detalles están en `layerfit-recipe.json`.

## Capacidades
- Generación de texto y razonamiento de un modelo denso de 31B.
- Entrada de imagen y texto (`image-text-to-text`, pipeline `vision`), con el torre de visión en bfloat16.
- Llamada a herramientas y funciones (`--tool-calling`), aplicable a agentes.
- Generación de código y matemáticas.
- Modo pensamiento según la model card original de Google (no detallado aquí).
- Ejecutable vía `mlx-tcq`, MLX-VLM y oMLX; servidor compatible con OpenAI en los tres.
- Idiomas soportados: no detallados.

## Casos de uso
- Asistencia de desarrollo en Mac local: generar y refactorizar código con un modelo de 31B sin salir del Apple Silicon, usando `mlx-tcq generate` o el servidor de completado.
- Chat con vision sobre capturas, diagramas o documento escaneado: el torre en bfloat16 permite entrada de imagen.
- Agentes con tool calling: el servidor compatible con OpenAI permite exponer herramientas a frameworks de agentes que consuman una API estándar.
- Procesamiento de documentos extensos: con 4.096 tokens de prompt la memoria pico sube a 17,0 GB, lo que permite razonar sobre ficheros más largos que la ventana típica de chat.
- Inferencia offline en MacBook M5 Max: 26-31 tok/s de generación y 400-610 tok/s de prefill, útil para prototipado rápido sin GPU externa.
- Evaluación comparativa de cuantizaciones: sirve como build de referencia de 3 bits para medir KL frente a BF16 en tareas de programación y matemáticas (GSM8K 194/200).

## Benchmarks y rendimiento
El autor publica métricas de fidelidad de la cuantización, no benchmarks generales de MMLU o HumanEval. Datos disponibles:

| Métrica | Valor |
|---|---|
| Fidelidad (% mismo siguiente token, respuestas propias) | 93,4 % |
| KL en respuestas propias | 0,101 |
| Fidelidad en documentos | 79,0 % |
| KL en documentos | 0,391 |
| GSM8K (200 preguntas, greedy) | 194/200 |
| KL QuantMark (28 dic 2026, 210 filas) | 0,099 (fidelidad 90,6 %, no verificada por QuantMark) |

Comparativa dentro de la familia LayerFit TCQ del autor:

| Build | Tamaño | % mismo token (propio) | KL propio | % documentos | KL documentos | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|---|
| 4-bit TCQ | 16,6 GB | 96,5 % | 0,026 | 85,3 % | 0,234 | 194/200 | 18,7 GB |
| 3-bit TCQ (esta) | 13,0 GB | 93,4 % | 0,101 | 79,0 % | 0,391 | 194/200 | 15,1 GB |
| 2,5-bit TCQ | 11,1 GB | 90,2 % | 0,216 | 73,7 % | 0,582 | 194/200 | 13,3 GB |
| 2,5-bit LayerFit | 14,1 GB | 88,4 % | 0,289 | 64,8 % | 1,087 | 194/200 | 16,1 GB |

Mediciones realizadas en MacBook Pro M5 Max (128 GB) en dicembre de 2026 contra el BF16 de Google ejecutado en MLX.

## Requisitos de hardware
- Apple Silicon exclusivamente (MLX); no hay runners CUDA estándar en el repo.
- Memoria unificada mínima recomendada por el autor: 24 GB. Memoria pico medida: 13,5 GB con prompt de 64 tokens y 17,0 GB con prompt de 4.096 tokens.
- Descarga: 13,0 GB (modelo de texto 11,8 GB / 11,0 GiB).
- Soporte de despliegue: `mlx-tcq` (recomendado, servidor OpenAI-compatible), MLX-VLM >= 0.8.6 con `trust_remote_code=True`, y oMLX con Trust Remote Code activado.
- No cabe en LM Studio; el autor indica usar la build 3-bit LayerFit para ese cliente.
- Velocidad en M5 Max: 26-31 tok/s de generación, 400-610 tok/s de prefill.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible para este formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-LayerFit-TCQ-MLX-3bit (esta) | 31B | no disponible | 3-bit TCQ (MLX) | Apache 2.0 | HF, 13,0 GB, 127 descargas |
| gemma-4-31B-it-LayerFit-TCQ-MLX-4bit | 31B | no disponible | 4-bit TCQ (MLX) | Apache 2.0 | HF, 16,6 GB, fidelidad 96,5 % |
| gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit | 31B | no disponible | 2,5-bit TCQ (MLX) | Apache 2.0 | HF, 11,1 GB, fidelidad 90,2 % |
| google/gemma-4-31B-it | 31B | no disponible | BF16 | Apache 2.0 | HF, original de Google |

La build de 3 bits se sitúa entre la de 2,5 bits y la de 4 bits: frente a la de 2,5 bits reduce el KL a menos de la mitad en respuestas propias y un 33 % en documentos a cambio de 1,9 GB extra; frente a la de 4 bits duplica aproximadamente el KL y mantiene el mismo GSM8K (194/200). Frente a la build 2,5-bit LayerFit sin TCQ es más pequeña (13,0 vs 14,1 GB) y con KL muy inferior.

## Limitaciones y advertencias
- Requiere `trust_remote_code=True` para el decodificador `gemma_trellis.py`: conviene auditar ese código antes de usarlo en producción.
- La fidelidad cae en documentos (79,0 %) respecto a respuestas generadas (93,4 %); el KL sube de 0,101 a 0,391. Es un riesgo real de deriva al procesar corpus ajenos al entrenamiento.
- El resultado de QuantMark es comunitario y no verificado; el propio autor advierte de que su KL no es comparable con el de su tabla.
- Idiomas soportados no declarados; no hay evidencia de cobertura multilingüe más allá de la del modelo base.
- La cuantización a 3 bits puede degradar tareas sensibles a precisión; el autor no publica MMLU ni HumanEval para esta build.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google; el texto exacto de las condiciones de uso del modelo base debe revisarse antes de uso comercial.
- El contexto no está declarado en la información disponible; la memoria pico crece con la longitud del prompt (17,0 GB a 4.096 tokens).
- Es una build en formato MLX: no funciona en GPU NVIDIA estándar sin conversión.

## Enlaces
- Repositorio: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Bibliografía del método LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Repositorio `mlx-tcq`: https://github.com/internet-projects/mlx-tcq
- Build 3-bit LayerFit (LM Studio): https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-3bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-4bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-TCQ-MLX-2.5bit
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/gemma-4-31B-it-LayerFit-MLX-2.5bit
- Cliente oMLX: https://github.com/jundot/omlx
- Tablero QuantMark: https://kindlingai.github.io/quantmark/models/gemma4-31b/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
