# Renesas/Qwen2.5-VL-7B-Instruct-GGUF

## Resumen

Repositorio publicado por Renesas para ejecutar Qwen2.5-VL-7B-Instruct, un modelo de vision-lenguaje de 7.000 millones de parametros desarrollado por Alibaba Qwen, sobre la NPU NPX6 del System-on-Chip R-Car X5H de Renesas. El repositorio no contiene pesos: actua como punto de entrada documentado para el SDK propietario NPX_Toolkit (una bifurcacion de llama.cpp con backend de NPU) y enlaza el GGUF FP16 publicado por ggml-org en un commit concreto, ademas del mmproj con el codificador de vision.

El modelo resuelve tareas de image-text-to-text (descripcion de imagenes, preguntas visuales, extraccion de informacion de capturas y documentos) en entornos de automocion y embebido donde no hay GPU dedicada. Su relevancia radica en que demuestra la ejecucion de un VLM de 7B en una NPU de 12 nucleos a 1066 MHz con decodificacion de 4,64 tok/s en FP16 y 6,82 tok/s en W8A8, con una divergencia KL frente a CPU F32 de 9,8e-05 y 0,015 respectivamente, y con una coincidencia del token top-1 del 99,3% (FP16) y 94,1% (W8A8).

La licencia heredada del modelo base es Apache 2.0, lo que permite uso comercial sin restricciones de atribucion mas alla de las del propio Qwen2.5-VL. Para el despliegue es necesario, sin embargo, descargar el SDK desde el portal seguro de Renesas con cuenta myRenesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen2.5-VL): LLM + codificador de vision separado en mmproj |
| Parametros totales | 7B (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; el contexto nativo del modelo base no se documenta en esta ficha |
| Tipos de cuantizacion | FP16 (archivo GGUF) y W8A8 (cuantizacion al cargar con NPX_W8A8=1; no es un archivo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16) + mmproj F16 para el codificador de vision |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-VL-7B-Instruct, un modelo vision-lenguaje de tipo transformer que combina un decoder de lenguaje con un codificador de imagenes. En el ecosistema llama.cpp, el codificador de vision se distribuye en un archivo separado (mmproj-Qwen2.5-VL-7B-Instruct-f16.gguf) que se carga junto al GGUF principal mediante la herramienta llama-mtmd-cli.

Esta ficha no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo relevante en este repositorio es la integracion: NPX_Toolkit ejecuta la inferencia sobre una instancia de NPU NPX6 (12 nucleos a 1066 MHz) con batch 1, activando el soporte de attention flash (`-fa on`) y ofreciendo cuantizacion W8A8 al vuelo. Los benchmarks comparan precision FP16 frente a W8A8 mediante divergencia KL contra una ejecucion en CPU en F32 sobre 6 secuencias de 256 tokens, reportando tambien la tasa de coincidencia del token top-1.

## Capacidades

- Generacion de texto y dialogo instructivo (modelo Instruct del base Qwen2.5-VL).
- Comprension de imagenes: descripcion y respuesta a preguntas sobre fotografias mediante el codificador mmproj.
- Inferencia multimodal extremo a extremo con llama-mtmd-cli, pasando la imagen con `--image`.
- API compatible con OpenAI a traves de llama-server del SDK (cliente HTTP estandar).
- Medida de rendimiento con llama-bench (prefill pp512 y decode tg64) y evaluacion de calidad con llama-perplexity --kl-divergence.
- Soporte multi-turno limitado por la ventana configurada (`-c 4096` en los ejemplos).

## Casos de uso

- Descripcion automatica de imagenes en sistemas de vision para automocion o robotica embebida: el modelo, ejecutado en NPX6 con el mmproj cargado, genera una descripcion de una fotografia en un equipo con SoC R-Car X5H sin GPU, con 4,64 tok/s (FP16) o 6,82 tok/s (W8A8) de decodificacion.
- Asistente de cabina o HMI con entrada visual: integracion del SDK llama-server (API compatible con OpenAI) permite que la interfaz en el vehiculo envie imagenes de camaras y reciba respuestas del modelo dentro del propio SoC, evitando enviar datos a la nube.
- Prototipado rapido de aplicaciones VLM en placas Renesas: el repositorio fija commit y SHA-256 del GGUF y del mmproj, de modo que los resultados reproducen exactamente los medidos en la tabla de rendimiento.
- Evaluacion comparativa de NPU frente a CPU: llama-bench y llama-perplexity --kl-divergence permiten medir cuantos tokens por segundo se obtienen y cuanto se degrada la calidad (KL 9,8e-05 en FP16; 0,015 en W8A8) antes de decidir la precision de despliegue.
- Inspeccion de contenidos visuales en entornos industriales o de campo: control de calidad con capturas de camara donde la ventana de 4096 tokens es suficiente para una imagen y una instruccion concisa.
- Despliegue de un asistente visual multilingue en vehiculo o dispositivo embebido: el base Qwen2.5-VL-7B-Instruct es multilingue segun el autor original, aunque aqui no se especifican los idiomas soportados; conviene validarlo antes de produccion.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del repositorio, medidos en una instancia NPX6 NPU (12 nucleos, 1066 MHz), batch 1, con llama-bench (pp512 y tg64):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL vs CPU F32 | Top token igual |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,64 | 267 | 9,8e-05 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 6,82 | 238 | 0,015 | 94,1% |

Con 2048 tokens ya en cache: FP16 prefill 222 tok/s y decode 4,11 tok/s; W8A8 prefill 210 tok/s y decode 5,72 tok/s.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: SoC Renesas R-Car X5H con una instancia NPX6 (12 nucleos a 1066 MHz); el SDK se probo en xOS v4.32 y requiere cargar el driver de la NPU.
- Memoria reservada a la NPU en los comandos de ejemplo: 18432 MB mediante `NPX_MEMORY_MB=18432`.
- Pesos: GGUF FP16 de Qwen2.5-VL-7B-Instruct (7B parametros) mas mmproj F16; no estaban disponibles pesos en este repositorio, se descargan de ggml-org en el commit 508edd0.
- Consumo y VRAM estimada en GPUs dedicadas: no disponible. Este repositorio no documenta ejecucion en A100, H100 ni RTX 4090.
- Opciones de despliegue: NPX_Toolkit (llama-cli, llama-server con API OpenAI, llama-bench, llama-mtmd-cli para vision) sobre NPU; al ser GGUF, los ficheros son tambien compatibles con el ecosistema llama.cpp.
- Latencia: prefill de 267 tok/s (FP16) y 238 tok/s (W8A8) con prompt de 512 tokens; decode de 4,64 y 6,82 tok/s respectivamente. Con cache llena (2048 tokens) baja a 4,11 y 5,72 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible en esta ficha | Referencia upstream del modelo aqui integrado | Apache 2.0 | Hugging Face |
| Renesas/Qwen2.5-VL-7B-Instruct-GGUF | 7B | 4096 en ejemplos | 4,64 tok/s FP16 / 6,82 tok/s W8A8 en NPX6 | Apache 2.0 | Repositorio del SDK en portal Renesas + GGUF en ggml-org |
| Otros modelos visuales de 7B en GGUF | no disponible | no disponible | no disponible | varian | no disponible |

No se dispone de resultados de benchmarks que permitan una comparativa cuantitativa honesta con modelos equivalentes; la unica referencia publicada es el panel Renesas AI Dashboard, enlazado en la model card.

## Limitaciones y advertencias

- El repositorio no contiene pesos: hay que descargar el GGUF y el mmproj de ggml-org en el commit 508edd0 y verificar los SHA-256 documentados antes de ejecutar.
- El SDK NPX_Toolkit no es de acceso publico: requiere cuenta myRenesas y permiso sobre el portal seguro "Gen5 R-Car X5x SW AI", y su redistribucion esta sujeta a los terminos de Renesas.
- El despliegue esta acotado a la NPU NPX6 del R-Car X5H; los datos de rendimiento no son extrapolables a otras plataformas.
- Decodificacion lenta en la NPU (4,64-6,82 tok/s en batch 1): poco adecuado para conversaciones largas o generacion masiva.
- La cuantizacion W8A8 reduce la coincidencia del token top-1 al 94,1% y aumenta la KL a 0,015; conviene validar la calidad en aplicaciones sensibles.
- No se documentan sesgos especificos ni tasa de alucinacion en la informacion disponible; son aplicables los sesgos propios del modelo base Qwen2.5-VL-7B-Instruct, especialmente en tareas visuales con imagenes de baja calidad.
- Los idiomas soportados no estan declarados en este repositorio; debe comprobarse la calidad por idioma antes de usar en produccion multilingue.
- Las instrucciones de ejemplo limitan el contexto a 4096 tokens; valores superiores pueden no estar validados en esta integracion.
- En produccion, verificar que la licencia Apache 2.0 del base y los terminos del SDK se cumplen para la distribucion elegida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Qwen2.5-VL-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- GGUF FP16 en ggml-org (commit 508edd0): https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/blob/508edd0afaa66bb9e9f40587acc2184f02daf1f6/Qwen2.5-VL-7B-Instruct-f16.gguf
- mmproj F16 en ggml-org (commit 508edd0): https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF/blob/508edd0afaa66bb9e9f40587acc2184f02daf1f6/mmproj-Qwen2.5-VL-7B-Instruct-f16.gguf
- Panel Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Renesas Electronics: https://www.renesas.com/en
