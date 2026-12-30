# NeuralNotwerk/strands-decider-2B-hobson-v21-Glint-d1q

## Resumen

Strands Decider 2B (hobson-v21) Glint d1q es una build cuantizada en enteros de 8 bits del modelo de decisión Strands Decider 2B, publicada por NeuralNotwerk para el Glint Decision Server (`gds`). No es un modelo generativo de propósito general: responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, es decir, actúa como cabezal de decisión y clasificación. Se distribuye con pipeline `text-classification` y licencia Apache 2.0.

El modelo parte de un adaptador LoRA de rango 16 más una cabeza de puntero sobre Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`). El adaptador se fusionó sobre la base en float32 y, a continuación, 150 matrices del tronco fusionado (almacenadas como 156 capas lineales enteras) se recodificaron en códigos enteros de 8 bits. El repositorio incluye además el vision tower y el proyector de la base sin cuantizar (`--vision` para imágenes) y los ficheros de configuración y tokenizador que lee `gds`.

Su relevancia es acotada pero concreta: demuestra una ruta de cuantización calibrada de un modelo de decisión de 2B a formatos integer de 8 bits (`w8a8`) y FP4/NVFP4, con métricas de deriva frente a float32 sobre 699 respuestas. El formato `d1q` solo se ejecuta en Glint; no es un checkpoint utilizable por vLLM, llama.cpp ni transformadores estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.5-2B-Base) con adaptador LoRA de rango 16 fusionado y cabeza de puntero; tronco re-encoded a lineales enteras (156) |
| Parametros totales | 2B (según nombre del modelo y base); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (`w8a8`), FP8, int4, w4a8, MXFP4 (`mxfp4`, `mxfp4-ffn`), NVFP4 (`nvfp4`, `nvfp4-ffn`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`d1q.safetensors`); vision en safetensors sin cuantizar; tokenizer.json y JSON de config |
| Tamano del repo | 24,1 GB |
| Pipeline | text-classification |
| Descargas / likes | 0 / 0 |

Ficheros principales:

| Fichero | Contenido | Tamano |
|---|---|---|
| `strands-decider-2b-hobson-v21-w8a8.d1q.safetensors` | Pesos 8 bits x activaciones 8 bits | 2,4 GB |
| `strands-decider-2b-hobson-v21.vision.safetensors` | Vision tower y proyector de Qwen3.5-2B-Base, sin cuantizar | 663 MB |
| `release/tokenizer.json`, `release/strands_decider_config.json` | Ficheros que lee `gds` | No disponible |
| `RECIPE.md` | Comandos de construcción | No disponible |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3.5-2B-Base (transformer) sobre la que el autor original, StrandsAgents, añadió un adaptador LoRA de rango 16 y una cabeza de puntero para producir decisiones tipadas. NeuralNotwerk fusiona el adaptador en la base en float32 y cuantiza de forma calibrada el tronco: 150 matrices (156 lineales enteras), con los parámetros de cuantización para cada nivel de 4 bits repartidos de la última capa hacia atrás.

La cuantización se eligió con un conjunto de 699 respuestas, del cual 296 (metadatos) se reservaron para elegir el reparto. La cuantización de 4 bits afecta a una fracción del trabajo de multiplicación: atención en `int4` (33% del trabajo de multiplicación, con la última capa de feed-forward a 8 bits), `mxfp4`/`nvfp4` (33% en 4 bits), `mxfp4-ffn`/`nvfp4-ffn` (66%, todas las matrices feed-forward en 4 bits), `w4a8` (4 bits pesos y 8 bits activaciones en todas las matrices) e `int4-all` (todas las matrices en 4 bits, desaconsejado).

Los conjuntos de datos, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada; el README solo documenta el proceso de cuantización, no el de entrenamiento del modelo original.

## Capacidades

- Clasificación y decisión tipada de estado: preguntas `noul`, `choice` y `score` dentro del Glint Decision Server (`gds`).
- Pipeline declarado `text-classification`; no se documenta generación de texto libre en la model card.
- Soporte de imagen mediante el vision tower y proyector de Qwen3.5-2B-Base incluidos sin cuantizar y activados con `--vision`.
- Ejecución con matrices enteras en GPUs Intel, AMD y NVIDIA, o en CPU, a través de `gds`.
- Variantes cuantizadas disponibles como alternativa de precisión/rendimiento: int8 (`w8a8`), FP8, int4, `w4a8`, MXFP4 y NVFP4, con la última capa feed-forward en 8 bits por defecto en las variantes int4.
- Tool calling, agentes, razonamiento multi-paso y multilingüismo: no documentados en la información disponible.

## Casos de uso

- Enrutado de solicitudes en un servidor de decisiones: el modelo devuelve una `choice` o un `score` sobre el estado recibido, lo que permite clasificar peticiones entrantes y enviarlas al pipeline adecuado sin un LLM generativo.
- Filtrado y scoring de candidatos: usar la pregunta `score` para asignar una puntuación a cada estado candidato y ordenar resultados en un sistema de recomendación interno.
- Clasificación de texto en el borde con CPU: la build `w8a8` (2,4 GB) y las variantes de 4 bits reducen el coste de ejecución, y `gds` permite desplegar en servidores sin GPU dedicada.
- Verificación de políticas en una puerta de acceso: preguntar al modelo si un estado cumple una condición booleana (`noul`) antes de dejar pasar una operación, con la latencia predecible de una inferencia de 2B en enteros.
- Clasificación multimodal con `--vision`: alimentar el vision tower y proyector de la base para decisiones que dependen de una imagen además del texto del estado.
- Evaluación de impacto de cuantización en producción: la tabla de distancias frente a float32 y el número de respuestas cambiadas permite decidir entre `w8a8`, `mxfp4`, `nvfp4` o `int4` según el presupuesto de error tolerable.
- Comparación de build en laboratorio: los ficheros `int4-all` y las variantes de 46% y 56% existen para pruebas, no para producción, según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de deriva de la cuantización frente a float32 (media / percentil 99 / máxima distancia, y respuestas cambiadas) sobre 699 respuestas y sobre las 296 reservadas. Los límites fijados por el autor son 0,012 / 0,055 / 0,11 y 3% de respuestas cambiadas.

**int4 x int4, resto int8**

| Trabajo en 4 bits | Todas las respuestas | Reservadas |
|---|---|---|
| 0% (`w8a8`) | 0,0049 / 0,023 / 0,033; 5 (0,7%) | 0,0041 / 0,023 / 0,033; 2 (0,7%) |
| 19% | 0,0158 / 0,054 / 0,070; 17 (2,4%) | 0,0146 / 0,054 / 0,066; 7 (2,4%) |
| 19%, última capa a 8 bits | 0,0080 / 0,031 / 0,043; 6 (0,9%) | 0,0073 / 0,032 / 0,043; 2 (0,7%) |
| 33% | 0,0210 / 0,062 / 0,075; 18 (2,6%) | 0,0214 / 0,063 / 0,073; 5 (1,7%) |
| 33%, última capa a 8 bits (`int4`) | 0,0157 / 0,055 / 0,107; 7 (1,0%) | 0,0165 / 0,058 / 0,107; 3 (1,0%) |
| 46% | 0,0281 / 0,099 / 0,138; 26 (3,7%) | 0,0283 / 0,096 / 0,120; 13 (4,4%) |
| 46%, última capa a 8 bits | 0,0240 / 0,089 / 0,146; 13 (1,9%) | 0,0227 / 0,085 / 0,119; 8 (2,7%) |
| 56% | 0,0344 / 0,135 / 0,216; 31 (4,4%) | 0,0337 / 0,168 / 0,216; 10 (3,4%) |
| 66% | 0,0404 / 0,140 / 0,223; 39 (5,6%) | 0,0386 / 0,165 / 0,223; 12 (4,1%) |

**MXFP4 pesos, resto FP8**

| Trabajo en 4 bits | Todas las respuestas | Reservadas |
|---|---|---|
| 0% (`fp8`) | 0,0096 / 0,044 / 0,059; 10 (1,4%) | 0,0075 / 0,038 / 0,059; 6 (2,0%) |
| 33% (`mxfp4`) | 0,0099 / 0,042 / 0,060; 11 (1,6%) | 0,0077 / 0,037 / 0,050; 6 (2,0%) |
| 46% | 0,0125 / 0,055 / 0,068; 13 (1,9%) | 0,0100 / 0,050 / 0,059; 6 (2,0%) |
| 66% (`mxfp4-ffn`) | 0,0152 / 0,074 / 0,105; 22 (3,1%) | 0,0121 / 0,065 / 0,074; 8 (2,7%) |

**NVFP4 pesos y activaciones, resto FP8**

| Trabajo en 4 bits | Todas las respuestas | Reservadas |
|---|---|---|
| 0% (`fp8`) | 0,0096 / 0,044 / 0,059; 10 (1,4%) | 0,0075 / 0,038 / 0,059; 6 (2,0%) |
| 19% | 0,0129 / 0,050 / 0,086; 8 (1,1%) | 0,0105 / 0,045 / 0,086; 5 (1,7%) |
| 33% (`nvfp4`) | 0,0132 / 0,057 / 0,072; 12 (1,7%) | 0,0109 / 0,055 / 0,063; 6 (2,0%) |
| 46% | 0,0180 / 0,068 / 0,083; 16 (2,3%) | 0,0152 / 0,068 / 0,076; 7 (2,4%) |
| 56% | 0,0214 / 0,086 / 0,129; 18 (2,6%) | 0,0179 / 0,093 / 0,129; 12 (4,1%) |
| 66% (`nvfp4-ffn`) | 0,0236 / 0,102 / 0,121; 26 (3,7%) | 0,0196 / 0,102 / 0,121; 10 (3,4%) |

Notas del autor: `mxfp4` queda a la par de `fp8` en la mitad reservada (6 respuestas cambiadas en ambos casos) y dentro de los límites; `nvfp4` iguala a `fp8` en respuestas cambiadas (6 de 296) pero supera el límite de distancia; ningún nivel de 4 bits entero iguala a int8 (3 de 296 frente a 2); `w4a8` cambia 15 de 699 respuestas (2,1%) y 6 de 296 reservadas (2,0%) y supera el límite de distancia; `int4-all` cambia 79 de 699 respuestas (11,3%), motivo por el que se desaconseja.

## Requisitos de hardware

- VRAM aproximada: la build `w8a8` pesa 2,4 GB en pesos; el resto de variantes de número no detallan su tamaño en la información disponible. El vision tower y proyector suman 663 MB sin cuantizar si se activa `--vision`.
- Ejecución validada sobre tarjetas Intel Arc Pro con SYCL según el README; el servidor `gds` declara soporte para matrices enteras en GPUs Intel, AMD y NVIDIA, así como en CPU.
- Encaje en GPU de consumo: no confirmado en la información disponible para tarjetas concretas (RTX 4090, etc.); por el tamaño de pesos de `w8a8` (2,4 GB), la huella de pesos cabe en cualquier GPU con 4 GB o más si el runtime `gds` la soporta.
- Opciones de despliegue: únicamente el Glint Decision Server (`gds`) con formato `d1q`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformadores estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Strands Decider 2B (hobson-v21) Glint d1q (este) | 2B | No disponible | int8, FP8, int4, MXFP4, NVFP4 | Apache 2.0 | Glint `gds` |
| StrandsAgents/strands-decider-2B-hobson-v21 | 2B (LoRA r16 + cabeza) | No disponible | float32/adaptador original | No disponible | No disponible |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible | formato estándar | No disponible | No disponible |

La comparativa con modelos de decisión alternativos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El formato `d1q` solo se ejecuta en Glint Decision Server (`gds`); no es cargable por runtimes de propósito general.
- Sin benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.); solo hay métricas de deriva frente a float32, lo que no informa sobre la precisión intrínseca del modelo.
- `int4-all` no se recomienda: cambia 79 de 699 respuestas (11,3%). Las variantes de 46% y 56% de trabajo en 4 bits superan los límites del autor en varios casos.
- `nvfp4` y `w4a8` superan el límite de distancia máxima fijado por el autor (0,11), aunque su tasa de respuestas cambiadas sea baja.
- Idiomas soportados no documentados; no se puede asumir multilingüismo.
- Longitud de contexto no documentada; el comportamiento con estados largos no está caracterizado.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no aplica en el mismo sentido que en un generativo, pero las decisiones erróneas de clasificación pueden comportar consecuencias operativas; no hay datos de precisión/recall frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B-Base y el adaptador original tienen condiciones propias no detalladas en esta información; conviene verificarlas antes de producción.
- El tamaño del repo (24,1 GB) es muy superior al de los pesos `w8a8` (2,4 GB) por incluir todas las variantes de cuantización y el vision tower.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; sin validación de la comunidad ni soporte activo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/strands-decider-2B-hobson-v21-Glint-d1q
- Modelo base original: https://huggingface.co/StrandsAgents/strands-decider-2B-hobson-v21
- Base subyacente: https://huggingface.co/Qwen/Qwen3.5-2B-Base (revisión `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`)
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
