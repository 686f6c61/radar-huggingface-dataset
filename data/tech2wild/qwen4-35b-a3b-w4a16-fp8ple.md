# Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-FP8PLE es una compilacion cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Tech2wild el 4 de diciembre de 2026. El objetivo es permitir la inferencia de un modelo MoE de gran tamano en dos GPU de consumo de 24 GB (RTX 3090), algo imposible con los pesos originales en BF16. Para ello, los expertos enrutados del MoE se cuantizan a INT4 (W4A16) y la tabla de embeddings n-gram (PLE/Engram) se mantiene en FP8, reutilizando byte a byte la version oficial FP8 de Qwen.

El modelo base es un transformer MoE multimodal (texto e imagen) con 56.800 millones de parametros totales segun los safetensors, aunque la model card desglosa 33.000 millones en expertos enrutados, 20.500 millones en la tabla n-gram y 3.300 millones en el resto de componentes (embeddings, atencion lineal Gated DeltaNet, atencion dispersa, expertos compartidos, torre de vision, MTP). El checkpoint resultante ocupa 45,7 GB (42,6 GiB) y se sirve con vLLM en tensor parallel 2.

La relevancia actual radica en que demuestra una receta reproducible de cuantizacion dia-0 para hardware Ampere de gama alta de consumo, con resultados de velocidad medidos (hasta 172-174 tok/s en un solo stream con NVLink y decodificacion especulativa MTP=1) y una calidad cercana al FP8 oficial (NLL medio de 0,979 frente a 0,987). Es una ficha util para quien quiera desplegar un MoE multimodal grande en un rig de dos tarjetas sin acceso a A100/H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion lineal Gated DeltaNet, atencion dispersa con indexer, hyper-connections, tabla de embeddings n-gram (PLE/Engram) y torre de vision |
| Parametros totales | 56.823.261.843 (56,8B segun safetensors) |
| Parametros activos | No disponible (el nombre indica 3B activos, pero la model card no lo confirma explicitamente) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-model-len 262144`) |
| Tipos de cuantizacion | Expertos enrutados INT4 W4A16 (grupo 32, simetrico, escalas BF16); tabla n-gram FP8 E4M3; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`) para los expertos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text). La model card del autor detalla la composicion interna: 40 capas con 256 expertos enrutados cada una mas una capa MTP, una tabla de embeddings n-gram de 128 shards (denominada PLE/Engram), atencion lineal Gated DeltaNet, atencion dispersa con indexer, expertos compartidos, routers, hyper-connections, proyecciones y normas PLE, torre de vision y pesos no-expertos del modulo MTP. No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion disponible.

La innovacion tecnica de esta compilacion concreta es el proceso de cuantizacion. Los expertos enrutados se cuantizan a INT4 mediante round-to-nearest sin datos de calibracion, eligiendo la escala por busqueda de MSE sobre 11 ratios de clip (de 1,0 a 0,75) con la escala redondeada a BF16 antes de puntuar. El `gate_up_proj` fusionado en BF16 se separa en `gate_proj` (filas 0-511) y `up_proj` (filas 512-1023), verificando el emparejamiento contra los pesos FP8 por experto de Qwen (coseno 0,9996 en el emparejamiento correcto, ~0 en el intercambiado). El RMSE relativo medio de los expertos INT4 frente a BF16 es 0,090 (rango 0,088-0,099 sobre 123 tensores). La tabla n-gram se copia sin cambios desde `Qwen/Qwen4-35B-A3B-FP8` porque es una tabla de consulta, no una multiplicacion de matrices, y en BF16 ocuparia 41 GB. Se anade `quantization_config` de compressed-tensors apuntando a `.experts.` y `text_config.ple_embedding_dtype: "float8_e4m3fn"` para que vLLM lea la tabla como FP8.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo thinking (por defecto) que responde correctamente a preguntas tipo bat-and-ball y conteo de letras.
- Comprension de imagenes: la model card valida entradas visuales sinteticas (circulo rojo, cuadrado azul, numero 43) con resultado "pass".
- Tool calling / function calling: validado con una llamada `get_weather` para Tokio en celsius; el lanzador de vLLM activa `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Agentes y razonamiento multi-paso: soportado por el parser de razonamiento (`--reasoning-parser qwen4`) y el modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa MTP (multi-token prediction) integrada, con MTP=1 como valor optimo medido.
- Offload de la tabla n-gram a disco NVMe (`--engram-config.disk_offload`), leyendo solo las filas necesarias en cada paso.
- Soporte de hasta 4 imagenes por prompt (`--limit-mm-per-prompt '{"image":4,"video":0}'`); video deshabilitado en la configuracion probada.

## Casos de uso

- Despliegue de un MoE multimodal de 56,8B en un rig de dos RTX 3090: la compilacion cabe con 12,0 GiB de pesos por GPU en TP2 y permite servir un modelo que en BF16 no entraria en 48 GB de VRAM. Adecuado para laboratorios con hardware Ampere de consumo.
- Asistente conversacional con contexto largo: la ventana de 262.144 tokens permite gestionar conversaciones multi-turno o documentos extensos sin truncar, con TTFT de 0,29 s a 2,3K tokens y 1,16 s a 9,1K en la configuracion NVLink+MTP.
- Atencion al cliente automatizada con tool calling: el modelo puede invocar funciones externas (consultas de clima, APIs internas) mediante el parser `qwen4`, integrándose en un backend vLLM con API compatible OpenAI.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, formularios o diagramas, con hasta 4 imagenes por prompt.
- Razonamiento con modo thinking para tareas analiticas: util en pipelines donde se requiere cadena de razonamiento explicita, con el parser de razonamiento separando el contenido de las etiquetas think.
- Prototipado e investigacion de cuantizacion: la receta (INT4 sin calibracion + FP8 reutilizado + offload de tabla n-gram) sirve como referencia reproducible para cuantizar otros MoE con tablas de embeddings grandes.
- Servicio de inferencia por lotes en un solo nodo: con 4 streams concurrentes alcanza 495 tok/s totales (NVLink, MTP=1), adecuado para tareas de generacion masiva en local sin cloud.

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor en 2x RTX 3090 con TP2 y vLLM (cada peticion incluye un run id aleatorio para invalidar la cache de prefijo):

| Configuracion | Decode 1 stream | 4 concurrentes por stream | 4 x 512 tokens total | TTFT corto / 2,3K / 9,1K |
|---|---|---|---|---|
| NCCL P2P off, MTP off | 113 tok/s | 84-86 tok/s | 330 tok/s | 0,04 / 0,59 / 2,33 s |
| NCCL P2P off, MTP=1 | 151 tok/s | 113 tok/s | n/a | 0,05 / 0,64 / 2,46 s |
| NVLink P2P, MTP off | 118 tok/s | 98-99 tok/s | 388 tok/s | 0,04 / 0,30 / 1,15 s |
| NVLink P2P, MTP=1 | 172-174 tok/s | 135-141 tok/s | 495 tok/s | 0,05 / 0,29 / 1,16 s |

Calidad frente a Qwen4-35B-A3B-FP8 (temperatura 0, thinking off):

| Comprobacion | Esta build | Qwen4-35B-A3B-FP8 |
|---|---|---|
| Chat (capital de Australia + 17 x 23) | pass | pass |
| Imagen (circulo rojo, cuadrado azul, numero 43) | pass | pass |
| Tool call (`get_weather`, Tokio, celsius) | pass | pass |
| NLL medio, 6 textos fijos, 885 tokens | 0,979 (PPL 2,66) | 0,987 (PPL 2,68) |
| Acuerdo top-1 con FP8 | 92,7% | n/a |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. MTP=3 (valor de la receta de Qwen) midio 147 tok/s en un stream con P2P off, ligeramente por debajo de MTP=1.

## Requisitos de hardware

- VRAM: 12,0 GiB de pesos por GPU en TP2; pico de 22,4 de 24 GiB por tarjeta bajo carga con `--gpu-memory-utilization 0.94` (el resto para KV cache, activaciones y CUDA graphs).
- GPU: 2x 24 GB NVIDIA Ampere (probado en RTX 3090 con driver 580.178.04 y CUDA 13.0). No cabe en una sola GPU de consumo de 24 GB.
- Almacenamiento: NVMe local obligatorio para el checkpoint, ya que la tabla FP8 de 20,5 GB se lee de disco en tiempo de ejecucion.
- RAM del host: no es un cuello de botella; probado en una maquina con 31 GB totales.
- Despliegue: imagen Docker `vllm/vllm-openai:qwen4` (digest `sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`, commit de vLLM f247de72). El soporte de Qwen4 (PR vllm-project/vllm#71659) no estaba en una release de vLLM cuando se creo la build.
- Red entre GPU: NVLink bridge recomendado (`NCCL_P2P_LEVEL=NVL`) para maximizar throughput; sin NVLink, usar `NCCL_P2P_DISABLE=1` y `NCCL_CUMEM_ENABLE=0`.
- Latencia y throughput: ver tabla de benchmarks (hasta 172-174 tok/s en un stream y 495 tok/s totales con 4 streams en la mejor configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 56,8B totales | 262.144 | INT4 expertos + FP8 tabla n-gram, safetensors compressed-tensors | Apache 2.0 | 2x 24 GB Ampere |
| Qwen/Qwen4-35B-A3B | 56,8B totales | No disponible en la informacion | BF16 | Apache 2.0 | No cabe en 2x 24 GB (tabla n-gram sola son 41 GB en BF16) |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales | No disponible en la informacion | FP8 | Apache 2.0 | Requiere mas VRAM que la build INT4; no probado en 2x 3090 |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion INT4 de los expertos introduce perdida de calidad: NLL medio 0,979 frente a 0,987 del FP8 y 92,7% de acuerdo top-1, lo que implica divergencias en tareas sensibles a la precision.
- El modelo base es de diciembre de 2026 y el soporte en vLLM no estaba en release; depende de una imagen Docker concreta y de un commit especifico, con riesgo de rotura en actualizaciones.
- Requiere NVMe local para la tabla n-gram; sin disco rapido el TTFT puede degradarse notablemente.
- La configuracion probada deshabilita video (`"video":0`) y limita a 4 imagenes por prompt.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado; conviene validar en el dominio de produccion antes de desplegar.
- El rendimiento medido corresponde exclusivamente a 2x RTX 3090 con TP2; no hay datos para otras GPU ni para tensor parallel distinto de 2.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base (origen de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio con scripts de cuantizacion, lanzador y benchmarks: https://github.com/tonyd2wild/Qwen4-35B-A3B-RTX3090
- Pull request de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
