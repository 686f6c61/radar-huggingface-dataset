# Renesas/LLaVA-1.6-Mistral-7B-GGUF

## Resumen

LLaVA-1.6-Mistral-7B-GGUF es un modelo de vision-lenguaje (VLM) publicado por Renesas en su variante GGUF de FP16, derivada directamente de `llava-hf/llava-v1.6-mistral-7b-hf`. El modelo combina un encoder visual con el modelo de lenguaje Mistral 7B (7.242.256.384 parametros segun los metadatos del Hub) para resolver tareas de image-to-text: descripcion de imagenes, respuesta visual a preguntas y conversaciones multimodales. 

La publicacion esta orientada a la plataforma automovilistica/embebida Renesas R-Car X5H, cuyo NPU NPX6 se integra mediante NPX_Toolkit, un SDK basado en llama.cpp con backend para NPU (llama-cli, llama-server con API compatible con OpenAI y llama-bench). El repositorio incluye una unica cuantizacion, FP16, ya que la variante W8A8 se genera en tiempo de carga con `NPX_W8A8=1`. Es relevante ahora porque demuestra la ejecucion local de un VLM de 7B sobre hardware NPU embebido de Renesas con metricas de rendimiento medidas y verificables (4,57 tok/s en decodificacion FP16 y 6,66 tok/s en W8A8 con una instancia NPX6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder visual + LLM Mistral 7B; inferencia con llama.cpp/llama-mtmd |
| Parametros totales | 7.242.256.384 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; no se declara limite maximo en la model card |
| Tipos de cuantizacion | FP16 (unico fichero publicado); W8A8 generado al cargar (NPX_W8A8=1) |
| Idiomas soportados | no disponible (la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LLaVA-1.6-Mistral-7B-F16.gguf) + mmproj-model-f16.gguf para el encoder visual |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo LLaVA 1.6 con backbone de lenguaje Mistral 7B. La parte de lenguaje se convirtio a GGUF con el script `convert_hf_to_gguf.py` de llama.cpp sin modificaciones adicionales respecto a los pesos originales. El encoder visual se distribuye como fichero separado de tipo mmproj en FP16, publicado por el usuario `cjpais`, y se ejecuta junto al modelo de lenguaje mediante `llama-mtmd-cli`.

La informacion disponible no detalla el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base `llava-hf/llava-v1.6-mistral-7b-hf`. La innovacion destacable de esta publicacion es de despliegue: el SDK NPX_Toolkit permite ejecutar el modelo sobre la NPU NPX6 del SoC R-Car X5H (directorio de un instancia con 12 nucleos a 1066 MHz) y cuantizar a W8A8 en el momento de la carga, con metricas de divergencia KL frente a CPU en F32. En los comandos de ejemplo se emplean `-at f16`, `-fa on` (flash attention activada), `-c 4096` y `NPX_MEMORY_MB=18432`.

## Capacidades

- Generacion de texto y conversacion multiturno con el backbone Mistral 7B.
- Comprension de imagenes: descripcion de imagenes, respuesta a preguntas visuales (image-text-to-text).
- Conversacion multimodal con contexto visual y texto intercalados.
- Ejecucion local sobre NPU embebida (Renesas R-Car X5H) mediante llama.cpp/NPX_Toolkit.
- Servidor con API compatible con OpenAI (`llama-server`) y CLI (`llama-cli`, `llama-mtmd-cli`).
- El soporte de tool calling, agentes, idiomas detallados y modos especiales no esta documentado en la informacion disponible.

## Casos de uso

- Descripcion automatica de imagenes en sistemas embebidos: con `llama-mtmd-cli --image photo.jpg -p "Describe the image in one sentence."` el modelo produce una descripcion en una sola frase en el propio SoC R-Car X5H, sin enviar la imagen a la nube.
- Asistente visual para cabina o interior de vehiculo: el modelo puede recibir una imagen y una pregunta de texto dentro de la variante hardware R-Car X5H, apropiada para prototipos que exigen inferencia local.
- Clasificacion y resumen de contenido visual con etiquetado de capturas: procesar imagenes en lotes (prefill a 246 tok/s FP16 y 278 tok/s W8A8) para generar resumenes textuales.
- QA visual en entornos con conectividad limitada: el GGUF FP16 y el mmproj suman un despliegue autocontenido que no necesita red externa una vez descargados y verificados con SHA-256.
- Evaluacion de rendimiento de NPU y comparacion de cuantizaciones: usar `llama-bench` con los comandos de la model card para medir prefill y decode en FP16 frente a W8A8 y comparar con otros modelos en el Renesas AI Dashboard.
- Integracion en pipelines de aplicaciones conversacionales con API OpenAI-compatible: levantar `llama-server` con el backend NPU y consumir el endpoint desde una aplicacion existente que ya hable el protocolo de OpenAI.
- Prototipado de pipelines RAG multimodal: usar el modelo sobre las 4096 tokens de contexto de los comandos de ejemplo para responder preguntas sobre imagenes con texto adjunto en un entorno de pruebas.

## Benchmarks y rendimiento

Metricas publicadas por el autor en R-Car X5H, una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, tokens por segundo:

| SDK | Precision | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | Divergencia KL vs CPU F32 |
|---|---|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4.57 | 246 | 0.00013 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6.66 | 278 | 0.0055 |

Con 2048 tokens ya en cache: FP16 prefill 191 tok/s y decode 3.56 tok/s; W8A8 prefill 212 tok/s y decode 4.70 tok/s. La precision se midio con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens). El autor reporta un 99,5 % de coincidencia del top token en FP16 y un 95,9 % en W8A8.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware principal soportado: Renesas R-Car X5H con NPU NPX6; el SDK se construyo y probo sobre xOS v4.32 y requiere el driver NPU cargado.
- Memoria: los comandos de ejemplo fijan `NPX_MEMORY_MB=18432`, es decir, 18 GB de memoria asignada al NPU.
- El repositorio pesa 14,5 GB, coherente con un GGUF FP16 de 7B mas el mmproj.
- GPU consumer: no se documenta soporte en GPU consumer ni en CUDA en la model card; el backends descrito es el NPU NPX6. El uso en otras plataformas requeriria llama.cpp compatible con el formato GGUF y el mmproj.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`start-llama-cli.sh`, `start-llama-mtmd-cli.sh`, `start-llama-bench.sh`, `llama-server` con API compatible con OpenAI).
- Latencia y throughput: decode 4,57 tok/s FP16 y 6,66 tok/s W8A8; prefill 246 tok/s FP16 y 278 tok/s W8A8 (prompt de 512 tokens). Con 2048 tokens en cache, el decode baja a 3,56 tok/s (FP16) y 4,70 tok/s (W8A8).

## Comparativa con modelos similares

En la informacion disponible solo aparece como comparable el modelo base no cuantizado:

| Modelo | Parametros | Formato | Licencia | Rendimiento |
|---|---|---|---|---|
| Renesas/LLaVA-1.6-Mistral-7B-GGUF | 7B | GGUF FP16 (+mmproj) | Apache 2.0 | 4,57/6,66 tok/s decode en NPX6 |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B | safetensors (no confirmado en la informacion) | Apache 2.0 | no disponible en esta ficha |

No hay datos publicados en la informacion disponible para comparar con otros VLM de 7B o con cuantizaciones GGUF de terceros.

## Limitaciones y advertencias

- La model card no declara idiomas soportados; no se puede asumir cobertura multilingue sin verificacion.
- No se publican benchmarks academicos ni tasas de alucinacion; riesgo de alucinacion no cuantificado en la informacion disponible.
- El modelo esta orientado y validado unicamente en hardware Renesas R-Car X5H y xOS v4.32; fuera de esa plataforma el funcionamiento del backend NPU no esta documentado.
- El SDK NPX_Toolkit se distribuye por el portal seguro de Renesas con login myRenesas; no es un paquete publico abierto.
- La cuantizacion W8A8 tiene una divergencia KL de 0,0055 frente a 0,00013 en FP16, con un 95,9 % de coincidencia del top token: puede degradar la calidad en tareas sensibles.
- El encoder visual (mmproj) no procede de este repositorio sino de un tercero (`cjpais/llava-1.6-mistral-7b-gguf`), cuya integridad debe verificarse con el SHA-256 documentado.
- El contexto usado en los comandos de ejemplo es de 4096 tokens; no se declara un maximo superior.
- La licencia Apache 2.0 se hereda del modelo base; cualquier uso comercial debe revisarse contra dicha licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/LLaVA-1.6-Mistral-7B-GGUF
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- mmproj (encoder visual): https://huggingface.co/cjpais/llava-1.6-mistral-7b-gguf/blob/6019df415777605a8364e2668aa08b7e354bf0ba/mmproj-model-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Renesas (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
