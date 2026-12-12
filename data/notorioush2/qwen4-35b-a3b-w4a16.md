# NotoriousH2/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantización weight-only en INT4 del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario NotoriousH2. Se trata de una build orientada a servir el modelo en una única GPU de 48 GB (probada en una NVIDIA A40) mediante vLLM 0.35.0, manteniendo en BF16 todas las componentes sensibles (atención, atención lineal, expertos compartidos, routers, hiper-conexiones, embeddings, LM head y torre de visión) y cuantizando únicamente los expertos enrutados del MoE.

El modelo base es un transformer MoE con capacidades de imagen-texto (pipeline image-text-to-text), y esta versión conserva esa arquitectura con la peculiaridad de que la tabla de embeddings n-gram (PLE) se mantiene en FP8 E4M3, idéntica byte a byte a la del release oficial Qwen4-35B-A3B-FP8. El checkpoint ocupa 45,7 GB en disco, de los cuales unos 22,4 GiB de pesos van a la GPU y 20,5 GB de la tabla n-gram se mantienen en memoria de host fijada (pinned) mediante el mecanismo Engram de vLLM.

La relevancia de esta ficha es práctica: demuestra que es posible ejecutar un MoE multimodal de más de 56.000 millones de parámetros totales en hardware de gama profesional de 48 GB con una pérdida de calidad medida y acotada (94,69 % de acuerdo top-1 frente al FP8 de referencia), a un throughput de 117 tok/s en un solo stream y 514 tok/s con 8 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención lineal, hiper-conexiones y capa MTP; clase `Qwen4ExpForConditionalGeneration` |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | No disponible (el nombre del modelo sugiere ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en la configuración de referencia probada; máximo nativo no disponible |
| Tipos de cuantizacion | INT4 simétrico weight-only, group size 32, formato compressed-tensors `pack-quantized` (solo expertos enrutados); resto en BF16; tabla n-gram PLE en FP8 E4M3 |
| Idiomas soportados | No disponible (la evaluación se hizo con prompts en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora atención lineal además de atención estándar, expertos compartidos, routers, hiper-conexiones y una capa MTP (multi-token prediction) usada para decodificación especulativa. La torre de visión permite entrada image-text-to-text. Esta build no entrena nada: es una cuantización post-entrenamiento del checkpoint oficial.

El proceso de cuantización consistió en cuatro pasos documentados por el autor. Primero, se dividió el tensor fusionado BF16 `experts.gate_up_proj` [256, 1024, 2048] de cada capa en `gate_proj` (filas 0–511) y `up_proj` (filas 512–1023), validando la división contra los pesos FP8 por experto del release oficial (coseno de 0,9996 tanto en el modelo principal como en la capa MTP). Segundo, se aplicó redondeo al más cercano (round-to-nearest) a INT4 sin datos de calibración, con escala por grupo de 32 pesos igual a `r × max|w| / 7`, donde `r` se elige entre 51 ratios de recorte entre 1,0 y 0,5 minimizando el error cuadrático; la escala se redondea a BF16 antes de puntuar. Tercero, se copiaron del release FP8 oficial la tabla n-gram, su escala y los tensores de índice PLE. Cuarto, se ajustó `config.json` para fijar la arquitectura a `Qwen4ExpForConditionalGeneration`, añadir `quantization_config` y establecer `text_config.ple_embedding_dtype` a `float8_e4m3fn` (sin esa clave, vLLM asigna la tabla como BF16 y consume unos 41 GB de memoria de host).

La innovación técnica destacable es la combinación de cuantización selectiva (solo expertos enrutados) con el uso del mecanismo Engram de vLLM para mantener la tabla PLE en memoria de host fijada, más decodificación especulativa MTP con 2 tokens especulativos y una longitud media de aceptación de 2,22.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable o desactivable mediante `chat_template_kwargs` (`enable_thinking`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión se incluye sin probar y los comandos de referencia ejecutan el modelo solo en modo texto.
- Tool calling / function calling: soportado vía `--enable-auto-tool-choice` con el parser `qwen3_coder`, que lee el mismo formato de etiquetas tool_call que Qwen3.
- Razonamiento multi-paso y uso como agente, gracias al parser de razonamiento `qwen3` y al formato de etiquetas think.
- Decodificación especulativa MTP integrada en vLLM para acelerar la generación.
- Capacidades multilingües: no documentadas explícitamente; la evaluación del autor usa coreano.
- Extracción de JSON estructurado y resumen de documentos (evaluados en el conjunto de pruebas coreano).

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y unos 397.000 tokens de caché KV a 0,9 de utilización, el modelo puede mantener conversaciones multi-turno largas con historial extenso en una sola A40.
- Extracción de información estructurada: el autor evaluó tareas de extracción JSON sobre documentos coreanos; el modelo es adecuado para pipelines que convierten texto libre en JSON validable, con tool calling para encadenar validaciones.
- Resumen de documentos: incluido en el conjunto de evaluación del autor (document QA y summarization), aprovechando la ventana de 32k para documentos largos.
- Asistente de código con agentes: el soporte de tool calling con parser `qwen3_coder` y razonamiento multi-paso permite integrarlo en flujos de agente que invocan herramientas y ejecutan pasos encadenados.
- Despliegue en infraestructura de gama profesional: al caber en una GPU de 48 GB (A40, A6000, L40S), es viable para equipos que no disponen de A100/H100 y necesitan servir un MoE grande con throughput agregado de 514 tok/s a 8 peticiones concurrentes.
- Prototipado multimodal: la torre de visión está incluida, de modo que sirve como base para experimentar con entrada image-text-to-text, aunque el autor advierte que no la probó.
- Servicio con decodificación especulativa: la configuración MTP con 2 tokens especulativos eleva el rendimiento de 79 a 117 tok/s en un solo stream, útil en aplicaciones interactivas sensibles a latencia.

## Benchmarks y rendimiento

Evaluación de calidad frente al FP8 oficial, con 120 prompts en coreano (QA de documentos, resumen, extracción JSON y chat general), 24.664 tokens de respuesta puntuados por teacher forcing y KL aproximada a partir de las top-20 log-probabilidades:

| Modelo | NLL | Acuerdo top-1 | KL aprox. vs FP8 |
|---|---|---|---|
| Qwen4-35B-A3B-FP8 (referencia) | 0,1334 | 100 % | 0 |
| Qwen4-35B-A3B-W4A16 (este modelo) | 0,1718 | 94,69 % | 0,0552 |
| INT4 RTN solo expertos (otra build pública) | 0,1716 | 94,62 % | 0,0556 |
| AWQ INT4 con atención también cuantizada (otra build pública) | 0,2107 | 93,25 % | 0,0948 |

Rendimiento en una A40 con vLLM 0.35.0, `--gpu-memory-utilization 0.9`, contexto de 32k, MTP con 2 tokens especulativos, prompts en coreano, respuestas de 512 tokens y thinking desactivado:

| Métrica | Valor |
|---|---|
| Un solo stream | 117 tok/s (79 tok/s sin MTP) |
| 8 peticiones concurrentes | 514 tok/s totales |
| Longitud media de aceptación MTP | 2,22 |
| Caché KV a 0,9 | 16,0 GiB, unos 397k tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: unos 22,4 GiB de pesos en GPU más 16,0 GiB de caché KV a 0,9 de utilización, lo que encaja en una GPU de 48 GB.
- Memoria de host: unos 20,5 GB de memoria fijada (pinned) para la tabla n-gram PLE, adicionales a la VRAM; contenedores con límites ajustados (por ejemplo 50 GB) dejan poco margen.
- GPU recomendadas: NVIDIA A40 (probada por el autor), y por capacidad de 48 GB también A6000 y L40S; no se documenta funcionamiento en GPUs de consumo de 24 GB.
- No cabe en GPUs de consumo de 24 GB o menos según los requisitos declarados (22,4 GiB de pesos más caché KV y memoria de host).
- Opciones de despliegue: vLLM 0.35.0 con transformers 5.25.1; requiere plantilla de chat Jinja propia en `tokenizer-compat/` y los parsers de Qwen3, ya que vLLM 0.35.0 no incluye renderer ni parsers de Qwen4.
- Alternativa de memoria: `--engram-config '{"disk_offload":true}'` libera la memoria de host a costa de una caída de throughput del 6–12 % en NVMe local y de aproximadamente el 50 % en almacenamiento en red.
- Latencia y throughput: 117 tok/s en un stream con MTP (79 tok/s sin MTP) y 514 tok/s agregados con 8 peticiones concurrentes en una A40.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa (NLL / top-1 vs FP8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16 (este) | 56,8 B totales | 32k probado | 0,1718 / 94,69 % | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-FP8 (referencia) | 56,8 B totales | No disponible | 0,1334 / 100 % | Apache 2.0 | Hugging Face |
| INT4 RTN solo expertos (build pública sin identificar) | No disponible | No disponible | 0,1716 / 94,62 % | No disponible | Hugging Face |
| AWQ INT4 con atención cuantizada (build pública sin identificar) | No disponible | No disponible | 0,2107 / 93,25 % | No disponible | Hugging Face |

No se dispone de datos para comparar con modelos de otras familias de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Cuantización sin calibración: es round-to-nearest puro; métodos calibrados pueden obtener mejores resultados en algunas tareas.
- Pérdida de calidad medible: 94,69 % de acuerdo top-1 y KL de 0,0552 frente al FP8, con NLL de 0,1718 frente a 0,1334.
- Visión no probada: la torre de visión se incluye sin modificar, pero el autor no la validó y los comandos de referencia ejecutan el modelo solo en texto.
- Consumo de memoria de host: 20,5 GB fijados para la tabla n-gram, con riesgo en contenedores de memoria limitada; el offload a disco reduce el throughput entre un 6 y un 50 % según el almacenamiento.
- Dependencia de versiones concretas: vLLM 0.35.0 y transformers 5.25.1; requiere plantilla de chat y parsers de Qwen3 porque no existen renderer ni parsers nativos de Qwen4 en esa versión.
- Idiomas: no se documentan los idiomas soportados y la evaluación se limita a coreano; el comportamiento en castellano no está verificado.
- Sesgos y alucinación: el autor advierte de que el modelo puede producir salidas incorrectas o sesgadas y que aplican las limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Contexto: la configuración probada es de 32k tokens; el máximo nativo del modelo base no se especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotoriousH2/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
