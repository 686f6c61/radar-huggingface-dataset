# sho0501/Lumine2-EN-4bit-W4A16

## Resumen

Lumine2-EN-4bit-W4A16 es una cuantizacion de 4 bits del modelo multimodal LumineResearch/Lumine2-EN, un modelo de tipo image-text-to-text especializado en actuar como agente de videojuegos mediante control de teclado y raton. El checkpoint lo publica el usuario sho0501 y su objetivo es permitir inferencia en tiempo real sobre GPU NVIDIA de arquitecturas Ampere y Ada (RTX 30 y 40, L4, A100), incluyendo Windows nativo sin necesidad de compilar CUDA ni instalar Visual Studio. El modelo base esta desarrollado por LumineResearch y descrito en el informe tecnico arXiv:2612.02332.

El modelo cuenta con 10.670.223.088 parametros totales (aproximadamente 10,7 mil millones) y el repositorio ocupa 15,1 GB, aunque los pesos cuantizados en disco suman unos 6,1 GB segun la model card. La cuantizacion aplica GPTQ simetrico INT4 con group_size=128 a las capas lineales del LLM mediante kernels CUDA Marlin, mientras que el ViT, embed_tokens y lm_head se mantienen en W8A16. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia actual radica en que demuestra un flujo completo de agente visual de videojuegos ejecutandose en una GPU de consumo de 12 GB (RTX 4070) con latencias de 348,6 ms en bucle 720p y hasta 197,6 ms con poda de tokens de vision y cacheo temporal activados. Es un caso practico de cuantizacion agresiva combinada con optimizaciones de prefill para cargas multimodales de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con ViT y LLM; tag qwen3_5 |
| Parametros totales | 10.670.223.088 |
| Parametros activos | no disponible |
| Longitud de contexto | MAX_LEN=16384 en los lanzadores del autor |
| Tipos de cuantizacion | GPTQ simetrico INT4 (group_size=128) en lineales del LLM via Marlin; W8A16 en ViT, embed_tokens y lm_head |
| Idiomas soportados | no disponible (el sufijo EN sugiere ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que combina un codificador de vision (ViT) con un modelo de lenguaje para producir acciones de teclado y raton a partir de capturas de pantalla y una instruccion en lenguaje natural. La cuantizacion de este checkpoint aplica GPTQ simetrico INT4 con tamano de grupo 128 a las capas lineales del LLM, ejecutadas mediante kernels CUDA Marlin, y mantiene en W8A16 el ViT, la tabla de embeddings y la cabeza de salida. El checkpoint se distribuye en formato compressed-tensors sobre safetensors.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque referencia LumineResearch/Lumine2-data como conjunto de datos. Tampoco se especifica si hubo RLHF o DPO. Entre las innovaciones tecnicas descritas destacan el prefill FP8 en modo streaming o residente, la poda de tokens de vision (GeoPrune con STC-Pruner y compensacion tipo DriveSink), el cacheo temporal de parches del ViT (STC-Cacher) y el uso de MTP (multi-token prediction) y una gramatica de acciones que restringe la salida a acciones validas.

## Capacidades

- Generacion de acciones de teclado y raton a partir de imagenes de pantalla y una instruccion textual.
- Comprension de imagen y texto en pipeline image-text-to-text.
- Razonamiento multi-paso orientado a agentes (la model card menciona multi-token prediction con MTP al 97% en L4).
- Salida restringida por gramatica de acciones (action grammar 100% en las pruebas del autor).
- Soporte de conversacion multi-turno mediante API compatible con /v1/chat/completions.
- Control de videojuegos en tiempo real con ventana de contexto de hasta 16384 tokens.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso

- Agente de videojuegos en tiempo real: el modelo recibe capturas de pantalla a 720p y emite acciones de teclado y raton; con 348,6 ms de latencia media en una RTX 4070 permite bucles de control continuos.
- Automatizacion de tareas de exploracion en juegos de mundo abierto: con instrucciones como "Explore nearby area" y contexto de 16384 tokens, mantiene coherencia de objetivos durante secuencias largas.
- Investigacion en agentes visuales: sirve como banco de pruebas reproducible en GPU de consumo para estudiar poda de tokens de vision y cacheo temporal sin infraestructura de datacenter.
- Despliegue en Windows nativo para prototipado: el lanzador start_windows.bat instala dependencias y arranca el servidor sin Visual Studio ni CUDA Toolkit, lo que facilita entornos de desarrollo no Linux.
- Evaluacion de tecnicas de cuantizacion: al comparar configuraciones con y sin poda (VISION_PRUNE_KEEP_RATIO de 0,50 y STC-Cacher a 0,60) se puede medir el impacto en latencia y fidelidad de acciones.
- Ejecucion en Colab o instancias L4/A100: el notebook incluido permite validar el checkpoint en la nube con 16,4 GB de VRAM pico y latencias de 366,7 ms.
- Coexistencia con el juego en la misma GPU: con EMBED_TOKENS_CPU=1 el pico de VRAM baja a unos 9,0 GB, dejando margen en una RTX 4070 de 12 GB.

## Benchmarks y rendimiento

| Configuracion | Plataforma | Latencia media en caliente | Notas | VRAM pico |
|---|---|---:|---|---:|
| RTX 4070 12 GB (prefill FP8 streaming + Marlin) | Windows nativo | 348,6 ms (mejor 328,9 ms) | decode 49,0 ms, MAX_LEN=16384 | 11,0 GB (9,0 GB con EMBED_TOKENS_CPU=1) |
| RTX 4070 12 GB + poda 0,50 + STC-Cacher 0,60 | Windows nativo | 197,6 ms (mejor 190,1 ms) estatico; 260-275 ms en movimiento | escenas estaticas y de bajo movimiento | 11,0 GB (9,0 GB con EMBED_TOKENS_CPU=1) |
| Modal L4 24 GB (prefill FP8 residente + Marlin) | Linux | 366,7 ms (P50 368,3 ms) | decode 81,8 ms, MTP 97%, action grammar 100% | 16,4 GB |
| RTX 5090 D v2 oficial (FP8 upstream) | Linux | 136 ms | baseline oficial | 14,1 GB |

En Modal L4 con poda y cacheo, el prefill total pasa de 406,9 a 302,9 ms (-25,6%) y el ViT de 72,4 a 47,7 ms (-34%), con KL 0,0526, Key F1 1,000 y Exact 1,000.

## Requisitos de hardware

- VRAM estimada: 11,0 GB pico en RTX 4070 con MAX_LEN=16384; 9,0 GB si se descargan los embeddings a CPU; 16,4 GB en L4 con prefill residente.
- GPU recomendadas: RTX 4070 12 GB, RTX 4090, L4, A100; arquitecturas sm80, sm86 y sm89. La RTX 5090 aparece solo como baseline oficial con FP8 upstream.
- Cabe en GPU de consumo: si, en RTX 4070 de 12 GB y superiores de las series 30 y 40.
- Opciones de despliegue: servidor propio del repositorio sho0501/Lumine2-sm80-4bit con kernels Marlin precompilados (lumine2_marlin_win64.dll), lanzadores start_windows.bat y start_linux.sh basados en uv, y notebook de Colab. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 348,6 ms por paso en RTX 4070 sin optimizaciones y 197,6 ms con poda y cacheo; 366,7 ms en L4; 136 ms en RTX 5090 con FP8 upstream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-EN-4bit-W4A16 (este) | 10,67 mil millones | 16384 | Agente visual de videojuegos cuantizado INT4 | Apache-2.0 | Hugging Face, repo de runtime propio |
| LumineResearch/Lumine2-EN | no disponible | no disponible | Modelo base multimodal de agente de juegos | Apache-2.0 | Hugging Face |
| Modelos de agente visual genericos | no disponible | no disponible | Uso general image-text-to-text | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de agente de videojuegos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 puede degradar la precision de las acciones frente al modelo base; la model card no reporta una comparacion de fidelidad frente a Lumine2-EN sin cuantizar.
- Las latencias de 197,6 ms solo se alcanzan en escenas estaticas o de bajo movimiento; en movimiento normal suben a 260-275 ms.
- La poda de tokens de vision al 50% y el cacheo STC estan activados por defecto en los lanzadores; desactivarlos restaura la precision pero aumenta la latencia.
- El modelo esta orientado a ingles (sufijo EN) y no se documentan idiomas soportados; el uso en castellano no esta verificado.
- Riesgo de alucinacion de acciones o de interpretacion erronea de la pantalla en escenas complejas; no se reportan tasas de error fuera de las pruebas del autor.
- Dependencia de kernels CUDA Marlin precompilados y de la arquitectura sm80/sm86/sm89; no hay soporte documentado para otras plataformas.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de LumineResearch/Lumine2-EN y del dataset Lumine2-data.
- El checkpoint tiene muy poca traccion (62 descargas, 1 like) y no ha pasado una validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sho0501/Lumine2-EN-4bit-W4A16
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Repositorio de runtime: https://github.com/sho0501/Lumine2-sm80-4bit
- Notebook de Colab: https://github.com/sho0501/Lumine2-sm80-4bit/blob/main/colab/test_lumine2_sm80_colab.ipynb
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Paper: https://arxiv.org/abs/2612.02332
- uv: https://docs.astral.sh/uv/
