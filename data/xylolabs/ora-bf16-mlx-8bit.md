# Xylolabs/Ora-BF16-MLX-8bit

## Resumen

Ora-BF16-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9B parametros orientado al control de robots. Lo publica Xylolabs, que parte del checkpoint BF16 de Amazon FAR (revision `88b958391a`) y aplica una cuantizacion afina de 8 bits con `group_size=64`, manteniendo intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones del modelo original.

El modelo resuelve la tarea de percibir una escena mediante imagen, razonar en lenguaje natural y emitir acciones de control para dos brazos roboticos a 30 Hz. Su arquitectura deriva de Qwen3.5-9B, por lo que hereda las capacidades de un modelo de conversacion multimodal (pipeline `image-text-to-text`) junto con el decodificador de acciones propio de Ora.

Su relevancia ahora radica en que permite ejecutar en hardware Apple Silicon un modelo VLA de 9B con una perdida de calidad medida muy baja respecto a su referencia BF16: la cuantizacion de 8 bits obtiene un KL medio de 0,000518 y un 98,64 % de acuerdo Top-1, con un peso de 10,460 GB, lo que lo hace viable en Mac con memoria unificada moderada sin requerir GPUs con aceleracion de FP8 o NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (VLA), derivado de Qwen3.5-9B; codificador de vision mas decodificador de acciones |
| Parametros totales | 9B (segun la model card del modelo base Ora-BF16) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine de 8 bits con `group_size=64`; disponibles tambien variantes 6-bit, 4-bit, 3-bit y formatos GGUF y NVFP4 en el mismo autor |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,6 GB; ficheros de pesos en 3 shards) |

## Arquitectura y entrenamiento

El modelo parte de Amazon-FAR/Ora-BF16, un VLA de 9B construido sobre Qwen3.5-9B que razona en palabras y controla dos brazos roboticos a 30 Hz. Incluye procesador de camara, tokenizador de texto y tokenizador de acciones. Xylolabs exporto la politica a 8 bits mediante cuantizacion afina MLX (`group_size=64`), preservando sin modificar los 333 tensores del codificador de vision y los archivos del tokenizador de acciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni tecnicas de RLHF/DPO del modelo base; la model card del upstream indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion.

La innovacion tecnica destacable de esta version es la evaluacion de fidelidad de la cuantizacion frente a la referencia BF16, medido en terminos de divergencia KL y acuerdo Top-1 sobre ventanas de 512 tokens de WikiText-2, chat y datos retenidos. Para la variante de 8 bits se uso una ejecucion en FP16 para conservar las escalas de cuantizacion, mientras que las variantes de menor bit usaron BF16.

## Capacidades

- Razonamiento en lenguaje natural y emision de acciones de control de robot a partir de entradas visuales.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Control de dos brazos roboticos a 30 Hz mediante tokenizador de acciones especifico.
- Razonamiento conversacional multi-turno heredado de Qwen3.5-9B.
- Capacidad multilingue: no disponible (idiomas no listados).
- Soporte de tool calling, agentes y reasoning multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica de dos brazos a 30 Hz: el modelo procesa imagenes de camara y texto de instruccion para generar acciones de control destinadas al tokenizador de acciones, lo que permite integrarlo en un bucle de control en tiempo real.
- Inferencia local en Apple Silicon para prototipos roboticos: la cuantizacion MLX de 8 bits con 10,46 GB de peso permite ejecutar el VLA en un Mac con memoria unificada sin GPU dedicada ni aceleracion FP8/NVFP4.
- Investigacion VLA con fidelidad alta: al mantener un 98,64 % de acuerdo Top-1 frente a BF16, es adecuado para experimentos de comportamiento robotico donde la perdida de precision afectaria a la trayectoria de control.
- Descripcion de escenas y prediccion de siguiente accion: el ejemplo de quickstart (`"Describe the scene and next robot action."`) ilustra su uso en tareas de interpretacion visual y planificacion de accion.
- Evaluacion y benchmarking de cuantizacion: los datos de KL medio y Top-1 sobre WikiText-2, chat y datos retenidos permiten comparar politicas de cuantizacion en vectorizadores de politica robotica.
- Despliegue multimodal en entornos con restricciones de memoria: con 10,46 GB en 8 bits y versiones 4/3 bits de 5,97/4,85 GB, se puede ajustar la huella de memoria a la capacidad del dispositivo, aunque la card advierte de la degradacion asociada (Top-1 89,75 % en 4 bits y 80,76 % en 3 bits).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del autor publica metricas de fidelidad de cuantizacion KL y acuerdo Top-1 frente a la referencia BF16:

| Repo | Bits | Grupo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64 % |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06 % |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75 % |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76 % |

## Requisitos de hardware

- VRAM/memoria: la version de 8 bits ocupa 10,460 GB de pesos; con overhead de ejecucion conviene disponer de aproximadamente 12-16 GB de memoria unificada o VRAM. Versiones alternativas: 6-bit 8,214 GB, 4-bit 5,968 GB, 3-bit 4,845 GB.
- GPU: al estar en formato MLX, el objetivo principal es Apple Silicon; no se indican GPUs NVIDIA/AMD recomendadas para esta variante concreta (para esas existe la variante NVFP4 y GGUF del mismo autor).
- Consumer GPU: no hay datos especificos; el formato MLX esta orientado a Apple Silicon. Para GPUs NVIDIA consumer habria que usar GGUF o NVFP4, pero no se aportan requisitos concretos.
- Despliegue: `mlx-vlm` (ejemplo `python -m mlx_vlm.generate --model Xylolabs/Ora-BF16-MLX-8bit --image scene.jpg --prompt ...`); se mencionan tambien GGUF y NVFP4 como formatos alternativos del mismo autor.
- Latencia y throughput: no disponible; el modelo base se describe como capaz de controlar dos brazos roboticos a 30 Hz, pero no se proporcionan metricas de latencia de esta variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Bits | Tamano | Mean KL | Top-1 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Ora-BF16-MLX-8bit (este) | 9B | 8 | 10,460 GB | 0,000518 | 98,64 % | Apache 2.0 |
| Ora-BF16-MLX-6bit | 9B | 6 | 8,214 GB | 0,003243 | 97,06 % | Apache 2.0 |
| Ora-BF16-MLX-4bit | 9B | 4 | 5,968 GB | 0,040135 | 89,75 % | Apache 2.0 |
| Ora-BF16-MLX-3bit | 9B | 3 | 4,845 GB | 0,162524 | 80,76 % | Apache 2.0 |

No se dispone de comparativas con otros modelos VLA externos (por ejemplo, de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Alucinacion: no se reportan datos especificos; al ser un modelo de lenguaje derivado de Qwen3.5-9B, existe el riesgo habitual de generacion de contenido incorrecto, aunque no se cuantifica.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan disponibles, lo que limita la planificacion de despliegues multilingues.
- Licencia: Apache 2.0 (permite uso comercial con obligaciones de atribucion y aviso). Debe conservarse el aviso de modificacion de Xylolabs sobre el modelo base de Amazon FAR.
- Caveat de produccion: en los shards 2 y 3 de 3 se corrigieron los nombres de los tensores de vision el 2026-12-22; descargar de nuevo si se tiene una copia anterior.
- El modelo base es una politica robotica de proposito especifico (control de dos brazos a 30 Hz), no un LLM general; su uso fuera de ese dominio no esta documentado.
- El paper, el codigo de entrenamiento y la infraestructura de RL del modelo base no estan publicados, lo que limita la reproducibilidad y la auditoria del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Variantes MLX: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit , https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit , https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Otros formatos: https://huggingface.co/Xylolabs/Ora-BF16-GGUF , https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio GitHub del upstream: https://github.com/amazon-far/Ora
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Checkpoint Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
