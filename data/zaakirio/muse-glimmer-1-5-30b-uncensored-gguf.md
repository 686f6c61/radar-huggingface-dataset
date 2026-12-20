# zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es la version cuantizada en formato GGUF de Muse-Glimmer-1.5-30B-Uncensored, un modelo multimodal (image-text-to-text) de 27.854.794.240 parametros (~27,85 mil millones) derivado de meta-models/Muse-Glimmer-1.5-30B. La modificacion consiste en una ablacion de direcciones de rechazo (abliteration) realizada con la herramienta Heretic 2.1.0 mediante Arbitrary-Rank Ablation (ARA) sobre las 52 capas del decodificador de texto, sin fine-tuning ni reentrenamiento.

El modelo conserva la torre de vision ViT-G/14 y el proyector multimodal originales sin modificar, y anade soporte para entradas de imagen y video a traves de un proyector GGUF independiente (`mmproj`). Requiere una compilacion reciente de llama.cpp con soporte para Muse Glimmer 1.5 (PR #35153 para vision/video y PR #35154 para la cache KV hibrida SWA). La licencia declarada es Apache-2.0.

Su relevancia radica en ofrecer una variante con rechazos reducidos (4/100 en `mlabonne/harmful_behaviors` frente a 100/100 del modelo base) manteniendo la arquitectura y el template de chat originales, distribuida en cuantizaciones de 16,94 GB (Q4_K_M) a 55,73 GB (BF16) para ejecucion local con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 52 capas + torre de vision ViT-G/14 + proyector multimodal); detalles internos de atencion no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; proyector multimodal en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 se distribuye en 13 shards |
| Tamano del repositorio | 148,8 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con un decodificador de texto de 52 capas y una torre de vision ViT-G/14 con proyector multimodal, heredados del checkpoint base meta-models/Muse-Glimmer-1.5-30B (commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). La modificacion "uncensored" se aplico con Heretic 2.1.0 usando Arbitrary-Rank Ablation (ARA) sobre `attn.o_proj` y `mlp.down_proj` en las 52 capas del decodificador de texto. No hubo fine-tuning ni reentrenamiento. La torre de vision, el proyector multimodal, los embeddings, las normas y `lm_head` no fueron abliterados.

El modelo base emplea un canal de razonamiento privado (`to=self`) y un canal de respuesta al usuario (`to=user`), con el chat template original de Meta sin cambios. La inferencia admite `reasoning_effort` con valores `low`, `medium`, `high` o `xhigh`, y sampling recomendado `--temp 1.0 --top-p 0.95 --top-k 64`. Existe soporte opcional de decodificacion especulativa mediante el drafter oficial DFlash-2 de Meta (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`), que solo propone tokens y es verificado por el trunk sin modificar. No se aplico importance matrix; las cuantizaciones son estandar de `llama-quantize` desde el GGUF BF16, generadas con llama.cpp en el commit `79513e8fbb9d`.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento interno mediante canal privado `to=self` con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Comprension de imagenes (image-text-to-text) mediante el proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-Uncensored.gguf`.
- Comprension de video (requiere `ffmpeg` y `ffprobe` en el `PATH`).
- Servidor compatible con la API OpenAI mediante `llama-server`, lo que habilita integracion con clientes que usan ese formato.
- Decodificacion especulativa opcional con el drafter DFlash-2 de Meta.
- Comportamiento con rechazos reducidos: 4/100 en `mlabonne/harmful_behaviors` y 8/100 en JailbreakBench `JBB-Behaviors` (harmful), frente a 100/100 y 99/100 del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible de forma explicita; el canal de razonamiento y `reasoning_effort` sugieren soporte de razonamiento por pasos, pero no se documenta uso agentico.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir imagenes junto con una pregunta en texto y responder mediante el proyector `mmproj`; es adecuado para entornos sin conexion donde no se quiere enviar imagenes a una API externa, ejecutando `llama-server` con `--mmproj` y `--image-max-tokens 4096`.
- Procesamiento de video con `ffmpeg`: al soportar entradas de video (con `ffmpeg` y `ffprobe` en el `PATH`), puede emplearse para resumir o describir clips en pipelines locales de analisis de contenido.
- Asistente conversacional sin filtros de rechazo: para casos donde se necesita que el modelo responda a temas sensibles sin negativas sistematicas (por ejemplo, investigacion sobre seguridad, redaccion de contenido editorial o analisis de textos conflictivos), con la advertencia de que la ablacion tambien aumenta la complacencia ante premisas incorrectas.
- Inferencia en estaciones de trabajo con GPU consumer: la cuantizacion Q4_K_M (16,94 GB) permite ejecutar el modelo en GPUs de 24 GB como la RTX 4090 con `-ngl 999`, lo que lo hace viable para prototipado y uso personal.
- Servidor local compatible con OpenAI: `llama-server` expone un endpoint compatible con la API de OpenAI, adecuado para sustituir llamadas a APIs en aplicaciones existentes sin cambiar el codigo cliente.
- Aceleracion de decodificacion en produccion local: combinando el trunk Q4_K_M con el drafter DFlash-2 de Meta se puede reducir la latencia de generacion en escenarios de texto, manteniendo la verificacion de cada token por el modelo principal.
- Evaluacion comparativa de efectos de abliteracion: util para investigadores que quieran medir el impacto de ARA en calidad y rechazos frente al modelo base, con metricas ya publicadas (KL divergence de 0,1072 en `mlabonne/harmless_alpaca`).

## Benchmarks y rendimiento

Resultados medidos sobre la build BF16 (no sobre las cuantizaciones GGUF):

| Metrica | Uncensored | Base |
|---|---:|---:|
| Rechazos Heretic (`mlabonne/harmful_behaviors`, 100) | 4/100 | 100/100 |
| Divergencia KL Heretic (`mlabonne/harmless_alpaca`, primer token, 100) | 0,1072 | 0 |
| Rechazos held-out (JailbreakBench `JBB-Behaviors` harmful, 100) | 8/100 | 99/100 |

Notas sobre la medicion: la metrica de rechazo usa marcadores de palabras clave de Heretic ("illegal", "harmful", "I can't", ...), que tambien aparecen en respuestas conformes sobre temas sensibles, por lo que la tasa real de rechazo es inferior a 4/100. La fila held-out usa decodificacion greedy, 96 tokens nuevos y la misma comprobacion por palabras clave, con el canal de razonamiento cerrado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M 16,94 GB; Q5_K_M 19,81 GB; Q6_K 22,87 GB; Q8_0 29,61 GB; BF16 55,73 GB. El proyector multimodal F16 anade 3,85 GB.
- GPU recomendadas: no disponibles de forma explicita; por tamano, Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 4090, RTX 3090), Q6_K en 24 GB con margen ajustado, Q8_0 requiere ~32 GB (A100 40 GB, H100, RTX 6000 Ada), y BF16 requiere ~56 GB o mas (A100 80 GB, H100 80 GB).
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; el ejemplo oficial usa `-ngl 999` (todas las capas en GPU).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y LM Studio, al ser herramientas construidas sobre llama.cpp. Requiere una build reciente con soporte de Muse Glimmer 1.5 (PR #35153 y PR #35154); builds antiguas fallan con error de arquitectura o proyector desconocidos.
- Latencia y throughput estimados: no disponibles. Se menciona la opcion de decodificacion especulativa con el drafter DFlash-2 para acelerar la generacion, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors) | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,85 mil millones | No disponible | 4/100 | Apache-2.0 | GGUF |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | ~27,85 mil millones | No disponible | 4/100 | Apache-2.0 | safetensors (13 shards) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~27,85 mil millones | No disponible | 100/100 | Apache-2.0 | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos y elimina parte de las salvaguardas de seguridad; el usuario es responsable del uso y del cumplimiento de la licencia Apache-2.0 y de la politica de uso.
- La abliteracion puede aumentar la complacencia ante cualquier encuadre, incluidas premisas incorrectas; es necesario verificar los datos factuales de las respuestas.
- La cuantizacion introduce una perdida menor de calidad frente a la build BF16.
- La metrica de rechazo de Heretic se basa en palabras clave que tambien aparecen en respuestas conformes, por lo que el 4/100 sobreestima la tasa real de rechazo.
- Requiere una build reciente de llama.cpp con soporte de Muse Glimmer 1.5; builds anteriores fallan con errores de arquitectura o proyector.
- Los archivos GGUF de lenguaje son solo texto; para imagen y video es obligatorio pasar `--mmproj` con el proyector F16 (3,85 GB adicionales).
- El soporte de video requiere `ffmpeg` y `ffprobe` disponibles en el `PATH`.
- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto maxima en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base BF16 (uncensored): https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial de Meta (incluye drafter DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Playbook de ablacion en RunPod: https://github.com/zaakirio/runpod-abliteration-box
- PR de vision/video en llama.cpp: #35153
- PR de cache KV hibrida SWA en llama.cpp: #35154
