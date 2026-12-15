# NotoriousH2/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion weight-only en INT4 del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario NotoriousH2. El modelo original es un transformer MoE (mixture of experts) multimodal de Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para tareas de image-text-to-text. Esta version cuantizada reduce el checkpoint a 45,7 GB para que pueda servirse en una unica GPU de 48 GB (probado en NVIDIA A40) con vLLM 0.35.0.

La particularidad del build es que solo se cuantizan los expertos enrutados del MoE (gate, up y down de cada experto, en el modelo principal y en la capa MTP), mientras que atencion, atencion lineal, expertos compartidos, routers, hyper-connections, proyecciones PLE, embeddings, LM head y vision tower permanecen en BF16. La tabla de embeddings n-gram (PLE) se copia en FP8 E4M3 desde la release oficial FP8 de Qwen, byte a byte identica.

Es relevante porque demuestra que una cuantizacion INT4 selectiva sobre los expertos enrutados permite desplegar un MoE multimodal de 35B en hardware de 48 GB con una perdida de calidad estadisticamente no significativa frente al modelo FP8 de referencia en el benchmark coreano KMMLU-Pro-2026 (-1,26 pp, McNemar z = -1,53).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion lineal, hyper-connections, capa MTP y embeddings n-gram (PLE); arquitectura registrada en config como `Qwen4ExpForConditionalGeneration` |
| Parametros totales | 35B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | 32.768 tokens en la configuracion de referencia de vLLM; el modelo base puede soportar mas, no disponible |
| Tipos de cuantizacion | INT4 simetrico weight-only, group size 32, formato compressed-tensors `pack-quantized` (solo expertos enrutados); BF16 para el resto; FP8 E4M3 para la tabla PLE |
| Idiomas soportados | no disponible (la evaluacion se hizo con prompts en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 45,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion lineal, hyper-connections, una capa MTP (multi-token prediction) para decodificacion especulativa y una tabla de embeddings n-gram denominada PLE. Incluye un vision tower, lo que lo habilita para pipeline image-text-to-text. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta version cuantizada se construyo en cuatro pasos: (1) separar el tensor fusionado BF16 `experts.gate_up_proj` [256, 1024, 2048] de cada capa en `gate_proj` (filas 0-511) y `up_proj` (filas 512-1023), verificando el split contra los pesos FP8 por experto de la release oficial (cosine 0,9996 en modelo principal y capa MTP); (2) cuantizar a INT4 con round-to-nearest sin datos de calibracion, usando por grupo de 32 pesos una escala `r x max|w| / 7` con `r` elegido entre 51 ratios de recorte entre 1,0 y 0,5 por minimo error cuadratico, redondeando la escala a BF16 antes de puntuar; (3) copiar la tabla n-gram FP8, su escala y los tensores de indice PLE desde la release oficial FP8; (4) ajustar `config.json` para fijar la arquitectura a `Qwen4ExpForConditionalGeneration`, anadir `quantization_config` y establecer `text_config.ple_embedding_dtype` a `float8_e4m3fn` (sin esa clave vLLM asigna la tabla como BF16, unos 41 GB de memoria de host).

## Capacidades

- Generacion de texto y razonamiento en modo thinking (activable o desactivable mediante `chat_template_kwargs` con `enable_thinking: false`).
- Procesamiento multimodal image-text-to-text gracias al vision tower en BF16.
- Tool calling y function calling: la model card indica usar el parser `qwen3_coder` con `--enable-auto-tool-choice`.
- Razonamiento multi-paso y agentes: soporta el formato de etiquetas think y de tool call de Qwen3.
- Decodificacion especulativa mediante la capa MTP incluida en el checkpoint (2 tokens especulativos, longitud media de aceptacion 2,22).
- Capacidades multilingues: la evaluacion se realizo con prompts en coreano; el conjunto completo de idiomas no esta disponible.
- Filtrado opcional de tokens de escrituras extranas (Han, Kana, cirilico, arabe, indico, thai) mediante el logits processor `no_cjk.py` incluido en el repo.

## Casos de uso

- Atencion al cliente automatizada en coreano: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto y modo thinking desactivable para respuestas rapidas, con el filtro `no_cjk.py` para evitar cambios a caracteres chinos a mitad de frase.
- Extraccion estructurada de informacion (JSON) sobre documentos: la model card evalua explicitamente tareas de JSON extraction y document QA en coreano; el tool calling con parser `qwen3_coder` permite integrarlo en pipelines que devuelven objetos estructurados.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text con vision tower en BF16, puede hacer QA sobre capturas, formularios o paginas escaneadas combinadas con texto.
- Asistente de codigo con tool calling: el soporte de function calling y agentes multi-paso permite integrarlo en entornos de desarrollo que invocan herramientas externas.
- Despliegue en infraestructura de una sola GPU de 48 GB: con 22,4 GiB de pesos en GPU y la tabla PLE de 20,5 GB en memoria de host fijada, es adecuado para entornos con A40, L40S o similares donde no hay presupuesto para nodos multi-GPU.
- Servicio de inferencia de alto rendimiento: en una A40 con vLLM 0.35.0 y MTP logra 117 tok/s en un solo stream y 514 tok/s totales con 8 peticiones concurrentes, con una cache KV de 16,0 GiB que admite unos 397.000 tokens.
- Evaluacion academica o de licencias profesionales en coreano: el build mantiene 65,88% en KMMLU-Pro-2026 frente al 67,14% del FP8, lo que lo hace util para prototipos de QA sobre examenes oficiales sin acceso a hardware de mayor capacidad.

## Benchmarks y rendimiento

Evaluacion frente al modelo oficial FP8 de referencia (respuestas greedy, thinking off, hasta 400 tokens, 120 prompts en coreano; 24.664 tokens de respuesta puntuados con teacher forcing; KL aproximada con top-20 log-probabilities):

| Modelo | NLL | Top-1 agreement | KL aprox. vs FP8 |
|---|---|---|---|
| Qwen4-35B-A3B-FP8 (referencia) | 0,1334 | 100% | 0 |
| Este modelo | 0,1718 | 94,69% | 0,0552 |
| Experts-only INT4 RTN (otro build publico) | 0,1716 | 94,62% | 0,0556 |
| AWQ INT4 con atencion tambien cuantizada (otro build publico) | 0,2107 | 93,25% | 0,0948 |

Benchmark KMMLU-Pro-2026 (3.124 preguntas de examen profesional coreano, 15 licencias; thinking off, greedy, hasta 6.144 tokens nuevos, ponderado por `score`):

| Modelo | Precision | vs FP8 | McNemar z (pareado, vs FP8) |
|---|---|---|---|
| Qwen4-35B-A3B-FP8 (referencia) | 67,14% | - | - |
| Este modelo | 65,88% | -1,26 pp | -1,53 (no significativo) |
| AWQ INT4 con atencion cuantizada (otro build) | 65,19% | -1,95 pp | -2,31 (p < 0,05) |
| Experts-only INT4 RTN (otro build) | 64,63% | -2,51 pp | -3,00 (p < 0,01) |

Rendimiento en una A40 con vLLM 0.35.0, `--gpu-memory-utilization 0.9`, contexto de 32k y MTP con 2 tokens especulativos (prompts en coreano, respuestas de 512 tokens, thinking off):

| Metrica | Valor |
|---|---|
| Un solo stream | 117 tok/s (79 tok/s sin MTP) |
| 8 peticiones concurrentes | 514 tok/s totales |
| Longitud media de aceptacion MTP | 2,22 |
| Cache KV a 0.9 | 16,0 GiB, unos 397.000 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 22,4 GiB de pesos en GPU; con cache KV de 16,0 GiB a `--gpu-memory-utilization 0.9` el total encaja en una GPU de 48 GB.
- Memoria de host: 20,5 GB para la tabla n-gram FP8 en memoria fijada (vLLM la descarga a CPU por defecto con `cpu_offload`); sin la clave `ple_embedding_dtype` a `float8_e4m3fn` la tabla se asignaria como BF16 y consumiria unos 41 GB de host.
- GPU recomendadas: NVIDIA A40 (probado), L40S, A100 80GB, H100; cualquier GPU con 48 GB o mas.
- Cabe en consumer GPU: no en GPUs de 24 GB como la RTX 4090; el checkpoint completo ocupa 45,7 GB.
- Opciones de despliegue: vLLM 0.35.0 (libreria declarada en el repo), con `transformers==5.25.1` y Python 3.12. Requiere el template Jinja de `tokenizer-compat/` y los parsers de Qwen3 (`--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder`), ya que vLLM 0.35.0 no incluye renderer ni parsers de Qwen4. Otros motores (llama.cpp, Ollama, TGI) no estan soportados de forma documentada en la informacion disponible.
- Latencia y throughput: 117 tok/s en un stream con MTP (79 tok/s sin MTP) y 514 tok/s totales con 8 peticiones concurrentes en una A40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision KMMLU-Pro-2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (referencia oficial) | 35B totales / 3B activos | no disponible | 67,14% | Apache 2.0 | Hugging Face (oficial) |
| Este modelo (W4A16 INT4) | 35B totales / 3B activos | 32.768 (config vLLM) | 65,88% | Apache 2.0 | Hugging Face |
| Experts-only INT4 RTN (otro build publico) | 35B totales / 3B activos | no disponible | 64,63% | no disponible | Hugging Face |
| AWQ INT4 con atencion cuantizada (otro build publico) | 35B totales / 3B activos | no disponible | 65,19% | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida de calidad medible frente al FP8: NLL 0,1718 vs 0,1334 y KL aproximada de 0,0552, con un 94,69% de acuerdo top-1. Aunque la diferencia en KMMLU-Pro-2026 no es estadisticamente significativa, si existe degradacion en la distribucion de probabilidad.
- En respuestas en coreano el modelo a veces cambia a chino a mitad de frase; el repo incluye `no_cjk.py` para bloquear tokens de escrituras extranas, pero es un parche opcional, no un comportamiento corregido en los pesos.
- La evaluacion se limita a prompts en coreano; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo es un LLM multimodal y comparte los riesgos habituales.
- Requiere vLLM 0.35.0 exacto, `transformers==5.25.1` y el template Jinja de compatibilidad; vLLM 0.35.0 no trae renderer ni parsers de Qwen4, por lo que hay que usar los de Qwen3.
- La clave `text_config.ple_embedding_dtype` debe ser `float8_e4m3fn`; si se omite, vLLM asigna la tabla PLE como BF16 y consume unos 41 GB de memoria de host.
- La arquitectura registrada en `config.json` es `Qwen4ExpForConditionalGeneration`, nombre que solo reconoce vLLM 0.35.0; otras versiones del motor pueden no cargar el modelo.
- El recuento de parametros (35B totales, 3B activos) proviene del nombre del modelo base y no ha sido verificado; no debe usarse para inferir tamano de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repo tiene 68 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/NotoriousH2/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del filtro CJK: https://github.com/NotoriousH2/vllm-qwen-cjk-filter
- Dataset KMMLU-Pro-2026: https://huggingface.co/datasets/HAERAE-HUB/KMMLU-Pro-2026
