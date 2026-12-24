# QuantFunc/Minimax-H3-Image-Quantfunc-4bit

## Resumen

MiniMax-H3-Image-QuantFunc-4bit es una version cuantizada a 4 bits del modelo de generacion de imagen MiniMax-H3-Image (20.000 millones de parametros) publicado por Comfy-Org. La cuantizacion la desarrolla QuantFunc y aplica un esquema A4W4 real (activaciones y pesos en 4 bits durante toda la ejecucion, no A8W4), con dos variantes segun la arquitectura de GPU: INT4 v3 para SM75/SM86/SM89 y NVFP4 para Blackwell SM120. El modelo base es un modelo nativo de 6 pasos que no requiere LoRA de aceleracion externa.

El problema que resuelve es el consumo de memoria y el tiempo de inferencia del modelo original: segun los datos del autor, reduce el tamano de los pesos entre un 40,2% y un 45,9% respecto a la carga nativa INT8 ConvRot de ComfyUI, rebaja el pico de VRAM en 9,0-9,3 GiB y permite ejecutar tareas de texto-a-imagen y edicion con multiples referencias en GPUs donde la version nativa agota la memoria, como una Tesla T4 de 15 GB o una RTX 5060 Ti de 8 GB. El repositorio ocupa 23,9 GB e incluye pesos en formato diffusers para la pipeline MiniMaxH3ImagePipeline.

Es relevante ahora porque el modelo se publica el 24 de diciembre de 2026 y llega con soporte declarado para ComfyUI mediante el nodo ComfyUI-QuantFunc y un SDK de Python, lo que facilita su integracion en flujos de generacion de imagen de alta resolucion (hasta 4K, 2176x3840) en hardware de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica DiT, es decir, diffusion transformer; no se detalla la arquitectura interna) |
| Parametros totales | 20B (modelo base MiniMax-H3-Image; no se indica si la cuantizacion cambia el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; es un modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | INT4 v3 (SM75/SM86/SM89) y NVFP4 (SM120); A4W4 real (4 bits en activaciones y pesos) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license-agreement (etiquetada como "other" en Hugging Face) |
| Formato de pesos | diffusers (MiniMaxH3ImagePipeline); no se indica disponibilidad de GGUF |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3-Image es un modelo de difusion de 20.000 millones de parametros con un bloque DiT (diffusion transformer) que, segun el autor, funciona de forma nativa en 6 pasos de muestreo sin necesidad de LoRA de aceleracion. La informacion disponible no detalla el numero de capas, la dimension del modelo, el mecanismo de atencion ni la composicion del conjunto de datos de entrenamiento; tampoco se indica si hubo fases de ajuste con RLHF, DPO o similares.

La innovacion de esta variante es exclusivamente de cuantizacion: QuantFunc aplica un esquema A4W4 real (4 bits en activaciones y en pesos durante toda la ejecucion) con dos implementaciones especificas por arquitectura, INT4 v3 para GPUs Turing, Ampere y Ada (SM75/SM86/SM89) y NVFP4 para Blackwell (SM120). El autor afirma que el resultado conserva detalle fotorrealista, tipografia nitida y fidelidad de identidad con multiples referencias en generacion de 1K, 2K y hasta 4K. Los pesos resultantes ocupan entre 10,57 y 11,68 GiB segun la variante.

## Capacidades

- Generacion de texto a imagen (text-to-image) en resoluciones de 1K, 2K nativo y hasta 4K (el autor muestra ejemplos a 2176x3840, 8,36 MP).
- Edicion de imagen condicionada por texto (image-editing).
- Generacion con multiples imagenes de referencia (multi-reference), con fidelidad de identidad segun el autor.
- Muestreo nativo en 6 pasos con CFG = 1.0.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso, lo cual es coherente con un modelo generativo de imagen.
- No se indica un modo "thinking" ni etiquetas think.
- Capacidades multilingues: no disponibles; la model card no documenta idiomas de los prompts.

## Casos de uso

- Generacion de arte conceptual de alta resolucion: con 6 pasos y soporte hasta 4K, se puede usar para producir keyframes o ilustraciones 2176x3840 en estaciones de trabajo con GPUs Ampere o Ada, donde el autor reporta tiempos de 0,51-1,84 s en texto-a-imagen a 1K y 2K.
- Edicion de imagen con multiples referencias para productos: la capacidad multi-reference permite mantener la identidad de un objeto o personaje a partir de varias imagenes de entrada, util en catalogos de e-commerce o diseno de packaging.
- Flujos de ComfyUI en equipos con poca VRAM: el autor reporta que la version 4-bit cabe en una Tesla T4 de 15 GB (pico de 12,9-13,2 GiB) y en una RTX 5060 Ti de 8 GB (pico de 5,91 GiB), escenarios donde la carga nativa INT8 ConvRot agota la memoria; sirve para talleres, prototipado local o infraestructura antigua.
- Generacion por lotes en servidores con A10 o L40S: con reducciones de latencia del 1,41x al 2,23x frente a la carga nativa, es adecuado para pipelines que necesitan generar muchas variantes de una misma escena o prompt.
- Prototipado rapido en portatiles o equipos de escritorio con RTX 40/50: el formato NVFP4 en SM120 y el INT4 v3 en SM89 permiten iterar sobre prompts y estilos sin depender de la nube.
- Integracion en aplicaciones propias mediante SDK de Python o nodos de ComfyUI: el autor publica un SDK y un nodo ComfyUI dedicados, lo que simplifica incrustar el modelo en herramientas internas de diseno o en flujos de automatizacion creativa.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor, medidos frente a la carga nativa de ComfyUI con INT8 ConvRot, a 6 pasos y CFG = 1.0.

| GPU (arquitectura) | Formato | t2i_1k | t2i_2k | edit_1ref_1k | edit_3ref_2k | Pico VRAM (nativo -> 4-bit) |
|---|---|---:|---:|---:|---:|---:|
| Turing SM75 (RTX 20 / T4 15 GB) | INT4 v3 | OOM nativo -> 3,93 s | OOM nativo -> 15,30 s | OOM nativo -> 15,91 s / 13,28 s | OOM nativo -> 51,82 s / 39,30 s | >14,6 GiB (OOM) -> 12,9-13,2 GiB |
| Ampere SM86 (RTX 30 / A10 24 GB) | INT4 v3 | 1,66x (2,50 s -> 1,51 s) | 1,78x (10,65 s -> 5,97 s) | 1,74x / 2,09x (5,13 s) | 1,67x / 2,23x (15,24 s) | 21,8 -> 12,7-13,1 GiB (-9,1 GiB) |
| Ada SM89 (RTX 40 / L40S 48 GB) | INT4 v3 | 1,61x (0,82 s -> 0,51 s) | 1,65x (3,04 s -> 1,84 s) | 1,63x / 1,93x (1,60 s) | 1,58x / 2,12x (4,61 s) | 22,2 -> 12,9-13,3 GiB (-9,3 GiB) |
| Blackwell SM120 (RTX 50 / RTX PRO 6000) | NVFP4 | 1,41x (0,53 s -> 0,38 s) | 1,53x (1,83 s -> 1,20 s) | 1,52x / 1,78x (1,04 s) | 1,49x / 2,00x (2,96 s) | 22,4 -> 13,4-13,8 GiB (-9,0 GiB) |
| Consumer SM120 (RTX 5060 Ti 8 GB) | NVFP4 | 2,76x (119,48 s -> 43,22 s) | no disponible | 2,57x (49,01 s) / 2,74x (45,91 s) | no disponible | 6,13 -> 5,91 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score u otros) en la informacion disponible. Los datos anteriores son medidas de tiempo de inferencia y VRAM frente a la variante nativa de ComfyUI.

## Requisitos de hardware

- Peso en disco: repositorio de 23,9 GB; los pesos cuantizados ocupan 10,57-11,68 GiB segun la variante segun el autor.
- Pico de VRAM en ejecucion: 12,7-13,8 GiB en SM86/SM89/SM120 y 12,9-13,2 GiB en SM75; en una RTX 5060 Ti de 8 GB el pico medido es de 5,91 GiB (con el modelo cargado en memoria gestionada por el sistema, segun los datos disponibles).
- GPUs recomendadas: Ampere o superior (A10 24 GB, L40S 48 GB, RTX PRO 6000) para el mejor equilibrio entre latencia y memoria; RTX 30 y 40 con INT4 v3; RTX 50 y Blackwell con NVFP4; Turing (RTX 20 o Tesla T4 15 GB) funciona con INT4 v3, donde la version nativa no cabe.
- Cabe en GPU consumer: si, segun el autor en RTX 5060 Ti 8 GB (5,91 GiB de pico) y en RTX 30/40/50 de gama media-alta con 12 GB o mas.
- Opciones de despliegue: pipeline diffusersMiniMaxH3ImagePipeline; nodos ComfyUI-QuantFunc; SDK de Python de QuantFunc; no se indica soporte de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM y no se mencionan para este modelo).
- Latencia segun los datos del autor: en Ada, 0,51 s para texto-a-imagen 1K y 1,84 s para 2K con 6 pasos; en Blackwell, 0,38 s (1K) y 1,20 s (2K); en RTX 5060 Ti 8 GB, 43,22 s (1K) y 45,91-49,01 s en edicion con referencias.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Image-QuantFunc-4bit (este) | 20B (modelo base) | hasta 4K (2176x3840), 6 pasos | 1,41x-2,23x sobre nativo INT8 ConvRot en SM86-SM120; 2,76x en RTX 5060 Ti 8 GB | minimax-h3-image-community-license-agreement | Hugging Face (QuantFunc), ComfyUI-QuantFunc, SDK Python |
| Comfy-Org/MiniMax-H3-Image (nativo, INT8 ConvRot) | 20B | hasta 4K, 6 pasos nativo | linea base de la comparativa; no cabe en T4 15 GB ni RTX 5060 Ti 8 GB | misma licencia comunitaria (modelo base) | Hugging Face (Comfy-Org), ComfyUI |
| MiniMaxAI/MiniMax-H3-Image (original) | 20B | no disponible | no disponible | minimax-h3-image-community-license-agreement | Hugging Face (MiniMaxAI) |

No se dispone de datos de otros modelos de texto-a-imagen cuantizados a 4 bits en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La informacion publicada se centra en rendimiento y memoria; no hay datos de calidad percibida (FID, CLIP score, evaluaciones humanas) ni comparativas con modelos de imagen de otros fabricantes.
- Los datos de speedup y VRAM proceden del autor y de su banco de pruebas frente a la variante nativa de ComfyUI; no hay verificacion independiente en la informacion disponible.
- La licencia es una licencia comunitaria propia (minimax-h3-image-community-license-agreement), no una licencia permisiva tipo Apache 2.0 o MIT; antes de uso comercial hay que revisar el texto completo enlazado en la model card.
- El modelo depende de la arquitectura de GPU: INT4 v3 para SM75/SM86/SM89 y NVFP4 para SM120; usar el formato incorrecto puede impedir la ejecucion o degradar el rendimiento.
- La cuantizacion a 4 bits puede introducir perdidas de calidad frente a la version BF16 o INT8 en casos extremos; no hay evaluaciones de calidad publicadas que lo cuantifiquen.
- No se documentan idiomas de los prompts ni sesgos conocidos; como modelo de difusion de imagenes, existe riesgo de generar contenido estereotipado o inapropiado segun el prompt, y el filtrado debe gestionarse en la aplicacion.
- No se especifica si el modelo es seguro para produccion con datos sensibles ni si incorpora filtros de contenido.
- El repositorio se publico el 24 de diciembre de 2026 y no tiene descargas ni "likes" en el momento de la consulta, por lo que la validacion de la comunidad es todavia inexistente.
- El modelo se distribuye como pipeline diffusers con un nombre de pipeline personalizado (MiniMaxH3ImagePipeline), lo que puede requerir versiones recientes de diffusers o los nodos de QuantFunc para cargarlo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/QuantFunc/Minimax-H3-Image-Quantfunc-4bit
- Modelo base en Hugging Face (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Modelo original MiniMax: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- ComfyUI-QuantFunc (GitHub): https://github.com/QuantFunc/ComfyUI-QuantFunc
- Quantfunc Python SDK (GitHub): https://github.com/QuantFunc/Quantfunc-Python-SDK
- Web de QuantFunc: https://www.quantfunc.com/
- Perfil de QuantFunc en Hugging Face: https://huggingface.co/QuantFunc
- Perfil de QuantFunc en ModelScope: https://www.modelscope.cn/profile/QuantFunc
- Perfil de QuantFunc en Civitai: https://civitai.com/user/quantfunc
- Discord de QuantFunc: https://discord.gg/jCp9TpFWcn
