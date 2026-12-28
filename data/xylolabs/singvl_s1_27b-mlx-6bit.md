# Xylolabs/SingVL_S1_27B-MLX-6bit

## Resumen

SingVL_S1_27B-MLX-6bit es una cuantización en 6 bits para MLX del modelo multimodal SingVL_S1_27B de inclusionAI, publicada por Xylolabs. No es un modelo generativo al uso: se trata de un modelo de decisión multimodal construido sobre Qwen3.5-27B que responde preguntas de opción múltiple (choice), de sí/no (noul) y de puntuación ordinal (score) sobre texto, JSON y hasta cuatro imágenes. Cada pregunta se codifica como un prompt completo y el modelo puntúa las etiquetas candidatas en la última posición de entrada.

La versión publicada pesa 22,78 GB en safetensors y mantiene la torre de visión en BF16 para su uso con `mlx-vlm`. Es relevante porque ofrece una alternativa cuantizada y ejecutable en Apple Silicon (y también validada en CUDA con MLX) de un modelo de decisión de 27B paramétricos, con una precisión medida del 91,7% en 900 decisiones de ocho conjuntos de datos públicos cuando se usa atención bidireccional mediante `decide.py`, frente al 89,6% con atención causal en los comandos estándar de `mlx-vlm`.

La ficha describe la cuantización de Xylolabs; los datos de arquitectura y entrenamiento del modelo original provienen de la model card de inclusionAI/SingVL_S1_27B referenciada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal sobre Qwen3.5-27B: atención bidireccional completa y Gated DeltaNet (GDN) causal en la codificación de preguntas; torre de visión en BF16 |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el repositorio de Xylolabs ofrece también 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 22,78 GB) |

## Arquitectura y entrenamiento

SingVL_S1_27B es un modelo de decisión multimodal basado en Qwen3.5-27B. En lugar de generar texto libre, codifica cada pregunta como un prompt completo y puntúa las etiquetas candidatas en la última posición de entrada. La codificación combina atención bidireccional completa con Gated DeltaNet (GDN) causal, lo que permite leer el prompt entero en una sola pasada. Soporta tres modalidades de pregunta: choice (selecciona una opción y devuelve probabilidad por candidato), noul (probabilidad de que una proposición de sí/no sea verdadera) y score (puntuación en 2-10 niveles ordenados, con probabilidad por nivel y nivel esperado indexado desde cero).

El modelo acepta texto o JSON y hasta cuatro imágenes por petición. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La cuantización de Xylolabs aplica 6 bits a los pesos del modelo base (revisión `4e42b47570d4`) y conserva la torre de visión en BF16; no se documenta el método de cuantización empleado más allá de la etiqueta `quantized` y la referencia al repositorio `tensix-bfp-gptq`.

## Capacidades

- Decisión de opción múltiple (choice) con probabilidad por cada etiqueta candidata.
- Decisión de sí/no (noul) con probabilidad de veracidad de la proposición.
- Puntuación ordinal (score) en 2-10 niveles, con nivel esperado indexado desde cero.
- Entrada multimodal: texto, JSON y hasta cuatro imágenes por petición, con un límite de 1.638.400 píxeles por imagen en la ejecución pública de visión.
- Codificación de prompt completo en una sola pasada con atención bidireccional mediante `decide.py`.
- Uso con `mlx-vlm` 0.8.6 (comandos `generate`, `chat`, `server`) con atención causal.
- Capacidades evaluadas en benchmarks de visión: CV-Bench, BLINK, RealWorldQA, CharXiv, InfographicVQA, Mind2Web, Winoground, KIE (CORD+FUNSD), Hateful Memes, R-Bench-M y MMMU-Pro.
- Capacidades evaluadas en benchmarks de texto: BFCL (function calling), ToolRet, API-Bank, BANKING77 y CLINC150+OOS.
- No se documentan tool calling generativo, agentes multi-paso ni modo de razonamiento extendido; el modelo es de decisión, no de generación libre.

## Casos de uso

- Clasificación de mensajes de clientes: `request.json` del repositorio plantea una pregunta de opción múltiple y una de sí/no sobre un mensaje de cliente; el modelo devuelve probabilidades por etiqueta, útil para enrutado de tickets o detección de intenciones.
- Moderación de contenido multimodal: el benchmark Hateful Memes (85,49 de precisión) muestra que el modelo puntúa memes e imágenes con texto para decidir si son dañinos, integrable en pipelines de moderación.
- Extracción de información de documentos (KIE): con 96,55 de precisión en CORD+FUNSD, puede decidir si un campo extraído de un recibo o formulario es correcto o seleccionar entre etiquetas candidatas.
- Evaluación de calidad de respuestas: la modalidad score (2-10 niveles) permite puntuar salidas de otros modelos o respuestas de agentes con probabilidad por nivel y nivel esperado.
- Enrutado de herramientas en agentes: con 97,70 de precisión en BFCL y 86,42 en API-Bank, puede decidir qué función o API corresponde a una petición dada antes de invocar un LLM generativo.
- Comprensión de gráficos e infografías: InfographicVQA (99,59) y CharXiv (88,16) respaldan su uso para responder preguntas de sí/no o elección sobre figuras y paneles.
- Verificación de afirmaciones sobre imágenes: RealWorldQA (87,27) y Winoground (95,50) permiten decidir si una descripción textual se corresponde con una imagen.
- Clasificación de intenciones en diálogo: BANKING77 (94,09 macro-F1) y CLINC150+OOS (97,71 macro-F1) lo hacen adecuado para clasificadores de dominio en asistentes conversacionales.

## Benchmarks y rendimiento

Precisión de la cuantización de Xylolabs en 900 decisiones de ocho conjuntos de datos públicos, con prompts del código de inclusionAI:

| Cuantizacion | Tamano | Correctas, causal | Correctas con `decide.py` |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 13,93 GB | 88,6% | 90,6% |
| Xylolabs MLX 4-bit | 16,05 GB | 89,4% | 91,6% |
| Xylolabs MLX 6-bit | 22,78 GB | 89,6% | 91,7% |
| Xylolabs MLX 8-bit | 29,50 GB | 89,6% | 91,9% |

Public Decision Index 0.3 del modelo base:

| Panel | Indice publico | Peticiones correctas | Salida del scorer oficial |
|---|---:|---:|---|
| Text | 75,76 | 140.178 / 140.178 | scores.json |
| Vision | 84,3352 | 12.210 / 12.210 | vision-scores.json |

Resultados por benchmark de visión (precisión / skill):

| Benchmark | Precision | Skill |
|---|---:|---:|
| CV-Bench | 90,48 | 84,30 |
| BLINK | 88,66 | 82,44 |
| RealWorldQA | 87,27 | 79,19 |
| CharXiv | 88,16 | 84,21 |
| InfographicVQA | 99,59 | 99,45 |
| Mind2Web | 95,79 | 94,38 |
| Winoground | 95,50 | 91,00 |
| KIE (CORD+FUNSD) | 96,55 | 94,32 |
| Moderation (Hateful Memes) | 85,49 | 70,98 |
| R-Bench-M | 63,61 | 56,32 |
| MMMU-Pro vision | 61,04 | 55,32 |

Resultados por benchmark de texto (métrica original / raw / skill):

| Benchmark | Metrica original | Raw | Skill |
|---|---|---:|---:|
| BFCL | case exact accuracy | 97,70 | 96,89 |
| ToolRet | nDCG@10 | 73,14 | 68,98 |
| API-Bank | accuracy | 86,42 | 86,16 |
| BANKING77 | macro-F1 | 94,09 | 94,01 |
| CLINC150+OOS | macro-F1 | 97,71 | no disponible |

No se han publicado resultados de benchmarks KL frente al original en BF16 en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 22,78 GB en safetensors; el requisito de memoria para inferencia es al menos ese tamaño más los buffers de activación, no cuantificados en la información disponible.
- Ejecución validada en NVIDIA H200 con MLX CUDA 0.33.0; no consta validación en Mac en la model card.
- No cabe en GPU de consumo de 24 GB en la variante de 6 bits; las variantes de 3 bits (13,93 GB) y 4 bits (16,05 GB) son las candidatas para GPUs de consumo y Mac con memoria unificada amplia.
- Despliegue con `mlx-vlm` 0.8.6 (`decide.py`, `generate`, `chat`, `server`); no se documentan vLLM, TGI ni llama.cpp para esta variante MLX.
- El modelo base se evaluó en PPU-ZW810E: 16 workers para texto (PyTorch 2.9.0, Transformers 5.2.0) y 8 workers para visión (PyTorch 2.10.0, Transformers 5.13.1, flash-linear-attention 0.5.2), con una petición por dispositivo en visión.
- Latencia y throughput de esta cuantización: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (esta ficha) | 27B | no disponible | 91,7% con `decide.py`; 89,6% causal | Apache-2.0 | Hugging Face, 22,78 GB |
| Xylolabs MLX 4-bit | 27B | no disponible | 91,6% con `decide.py`; 89,4% causal | Apache-2.0 | Hugging Face, 16,05 GB |
| Xylolabs MLX 8-bit | 27B | no disponible | 91,9% con `decide.py`; 89,6% causal | Apache-2.0 | Hugging Face, 29,50 GB |
| inclusionAI/SingVL_S1_27B (BF16) | 27B | no disponible | Public Decision Index: Text 75,76; Vision 84,3352 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de decisión, no de generación libre: no produce texto abierto, solo probabilidades sobre etiquetas candidatas, proposiciones sí/no o niveles ordinales.
- Los comandos estándar de `mlx-vlm` 0.8.6 (`generate`, `chat`, `server`) usan atención causal y pierden precisión frente a `decide.py` (89,6% frente a 91,7% en la prueba de 900 decisiones).
- Ejecución validada solo en NVIDIA H200 con MLX CUDA 0.33.0; no hay validación documentada en Apple Silicon pese a ser un formato MLX.
- El límite de 1.638.400 píxeles por imagen se aplicó en la ejecución pública de visión; no se documenta el comportamiento fuera de ese límite.
- El recuento de parámetros (27B) proviene del nombre del modelo y no está verificado.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de puntuación, el riesgo se traslada a la calibración de probabilidades, no medida en la información disponible.
- No se documentan idiomas soportados ni longitud de contexto.
- Licencia Apache-2.0, sin restricciones de uso comercial documentadas.
- El archivo `request.json` de ejemplo solo cubre preguntas sobre mensajes de cliente; para imágenes hay que insertar la etiqueta de imagen en `state` y añadir `--image` hasta cuatro veces.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B
- Revision del modelo base: https://huggingface.co/inclusionAI/SingVL_S1_27B/tree/4e42b47570d43d46cb45b5e1e5f11a3caa2c8920
- Variante 3-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/SingVL_S1_27B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/singvl_s1_27b-mlx-6bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados del Public Decision Index (texto): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/text
- Resultados del Public Decision Index (vision): https://huggingface.co/datasets/echoxvf/SingVL_S1_27B-DI-results/tree/ced7ce0232967486f5fb47061e25158c186dc188/runs/vision
