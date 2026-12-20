# Xylolabs/Ora-BF16-MLX-8bit

## Resumen

Ora-BF16-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros desarrollado por Amazon FAR. El modelo original esta disenado para razonar en lenguaje natural y controlar dos brazos roboticos a 30 Hz, combinando percepcion visual, comprension textual y generacion de acciones motoras en un unico modelo. La version aqui descrita ha sido producida por Xylolabs mediante cuantizacion afina de 8 bits con `group_size=64` sobre los pesos BF16 de referencia, manteniendo intactos los 333 tensores del codificador visual y los ficheros del tokenizador de acciones.

La relevancia de esta variante radica en que permite ejecutar un modelo VLA de 9B en hardware Apple Silicon mediante la libreria MLX, reduciendo el peso de los pesos de aproximadamente 18 GB en BF16 a 10,460 GB en 8 bits, con una degradacion de calidad muy baja (KL media de 0,000518 y 98,64% de acuerdo top-1 frente a BF16). El modelo base se apoya en la arquitectura Qwen3.5-9B y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action basada en Qwen3.5-9B |
| Parametros totales | 9.000 millones (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX (`group_size=64`); el autor publica tambien variantes de 6, 4 y 3 bits, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 10,6 GB |

## Arquitectura y entrenamiento

Ora-BF16 es un modelo vision-language-action de 9B construido sobre Qwen3.5-9B. El modelo integra un codificador visual (333 tensores, preservados sin modificar en esta cuantizacion), un backbone de lenguaje y un tokenizador de acciones especifico que permite emitir comandos motores a 30 Hz para dos brazos roboticos. El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo recibe imagenes y texto y produce texto, ademas de las acciones discretizadas a traves del tokenizador de acciones.

La cuantizacion aplicada por Xylolabs es una cuantizacion afina de 8 bits con tamano de grupo 64 sobre los pesos del backbone. La evaluacion de fidelidad se realizo en PyTorch frente a BF16 sobre tres particiones (WikiText-2 80x512, chat nativo 39x512 y held-out 40x512), obteniendo una KL media de 0,000518 y un 98,64% de acuerdo top-1. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el paper y el codigo de entrenamiento estan anunciados como "coming soon" en la model card.

## Capacidades

- Razonamiento en lenguaje natural combinado con generacion de acciones motoras para control robotico.
- Control de dos brazos roboticos a 30 Hz mediante un tokenizador de acciones dedicado.
- Comprension de imagenes (pipeline `image-text-to-text`) y generacion de texto conversacional.
- Generacion de texto y conversacion multi-turno (etiqueta `conversational`).
- Capacidades de vision-lenguaje-accion (VLA) orientadas a robotica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Control de brazos roboticos en laboratorio: el modelo recibe la imagen de la camara y la instruccion textual y emite acciones a 30 Hz para dos brazos, lo que permite pilotar manipuladores en tareas de pick-and-place o ensamblaje sin un controlador especifico por tarea.
- Investigacion en robotica de proposito general: al ser un VLA de 9B con pesos abiertos bajo Apache 2.0, sirve como punto de partida para fine-tuning en dominios concretos (cocina, almacen, laboratorio) y para reproducir experimentos de politicas VLA.
- Prototipado en Apple Silicon: la cuantizacion MLX de 8 bits (10,46 GB) permite ejecutar el modelo en Mac con chip de la familia M para desarrollo y depuracion de politicas antes de desplegar en GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1, lo que permite seleccionar el compromiso tamano-fidelidad adecuado para cada presupuesto de memoria.
- Generacion de descripciones de escena para supervision: la tarea `image-text-to-text` permite usar el modelo para anotar imagenes de robot con descripciones textuales y acciones siguientes, util para construir datasets de entrenamiento.
- Integracion en pipelines de robotica con runtime MLX: mediante `mlx_vlm.generate` se puede invocar el modelo desde Python en un bucle de control, siempre que la latencia del runtime MLX cumpla el requisito de 30 Hz.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la fidelidad de la cuantizacion frente a BF16, no a benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no estan disponibles en la informacion proporcionada.

| Repo | Bits | Grupo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6 | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4 | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3 | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

## Requisitos de hardware

- VRAM/RAM unificada estimada para inferencia: 10,460 GB de pesos en 8 bits, mas la cache KV y el codificador visual; se recomienda al menos 16 GB de memoria unificada en Apple Silicon para margen operativo.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones con 16 GB o mas de memoria unificada) para el formato MLX; el modelo base BF16 requiere GPU con al menos 24 GB de VRAM (A100, H100, RTX 4090) si se usa el formato original.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de 16 GB o mas; en GPU NVIDIA de consumo (RTX 4090, 24 GB) cabe la version BF16 con cuantizacion adicional o las variantes GGUF/NVFP4 publicadas por el autor.
- Opciones de despliegue: `mlx_vlm.generate` (runtime MLX) para esta variante; para el modelo base, vLLM/TGI si el soporte de Qwen3.5-9B esta disponible; llama.cpp/Ollama mediante la variante GGUF publicada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo base esta disenado para control a 30 Hz, pero no se han publicado mediciones de latencia para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-MLX-8bit | 9B | no disponible | MLX safetensors 8-bit (10,46 GB) | Apache 2.0 | Hugging Face |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Ora-BF16-MLX-4bit | 9B | no disponible | MLX safetensors 4-bit (5,97 GB) | Apache 2.0 | Hugging Face |
| Ora-BF16-GGUF | 9B | no disponible | GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de Ora frente a otros modelos VLA de la misma categoria (por ejemplo, modelos roboticos de 7B-9B), por lo que la comparativa se limita a variantes del mismo modelo base y sus formatos de cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de lenguaje de 9B, es esperable riesgo de alucinacion en descripciones de escena y en razonamiento textual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se debe asumir soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; se deben respetar los ficheros LICENSE y NOTICE del repositorio.
- Caveat de cuantizacion: la evaluacion de fidelidad se realizo en PyTorch frente a BF16, no en el runtime MLX; el rendimiento real en MLX puede diferir. La variante de 8 bits mantiene un 98,64% de acuerdo top-1, pero las variantes de 4 y 3 bits degradan notablemente (89,75% y 80,76%).
- Caveat de despliegue: el modelo esta orientado a robotica y control a 30 Hz; la latencia del runtime MLX en Apple Silicon no esta medida y puede no cumplir el requisito de tiempo real.
- El paper, el codigo de entrenamiento y la infraestructura de RL estan anunciados como "coming soon", por lo que no hay documentacion completa del entrenamiento ni de las capacidades exactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variante 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio GitHub upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
