# sho0501/Lumine2-EN-4bit-W4A16

## Resumen

Lumine2-EN-4bit-W4A16 es una cuantización de 4 bits del modelo Lumine2-EN, desarrollada por el usuario sho0501 a partir del checkpoint original de LumineResearch. Se trata de un modelo multimodal de tipo image-text-to-text orientado especificamente a la actuacion autonoma en videojuegos mediante control de teclado y raton (game-agent), con una arquitectura basada en Qwen 3.5 y aproximadamente 10.670 millones de parametros totales. El objetivo del autor es hacer viable la inferencia en tiempo real de un agente de juego en GPUs consumer de 12 GB de VRAM, en particular la RTX 4070 y la RTX 3060, incluyendo entornos nativos de Windows sin necesidad de compilar CUDA.

La relevancia de esta ficha radica en que el checkpoint emplea una cuantizacion GPTQ simetrica INT4 con `group_size=128` para las capas lineales del LLM, acelerada mediante kernels CUDA Marlin, mientras que el ViT, `embed_tokens` y `lm_head` se mantienen en W8A16. Ademas, el autor publica un repositorio de runtime con launchers para Windows, Linux/WSL2 y Google Colab, junto con optimizaciones de poda de tokens de vision (GeoPrune + STC-Pruner) y cacheo de parches invariantes entre fotogramas (STC-Cacher), que reducen la latencia de prefill en torno a un 25 por ciento.

El modelo hereda la licencia Apache-2.0 del checkpoint base y se distribuye en formato safetensors con `compressed-tensors`, con un tamano de repositorio de 15,1 GB y unos 6,1 GB de pesos efectivos en disco segun la model card. Esta pensado para pipelines de percepcion visual de baja latencia por fotograma, no para generacion de texto generalista de proposito multiple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen 3.5, con ViT para vision y LLM para decodificacion de acciones |
| Parametros totales | 10.670.223.088 (aproximadamente 10,67 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16384 tokens (`MAX_LEN=16384` en los launchers) |
| Tipos de cuantizacion | GPTQ simetrica INT4 W4A16 (`group_size=128`) en capas lineales del LLM; W8A16 en ViT, `embed_tokens` y `lm_head`; FP8 para KV cache en prefill |
| Idiomas soportados | no disponible (el sufijo EN sugiere ingles, pero la model card no lo confirma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (Marlin-compatible) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base LumineResearch/Lumine2-EN, que segun los tags corresponde a la familia `qwen3_5`. La arquitectura es multimodal: un codificador visual (ViT) procesa los fotogramas del juego y un LLM basado en transformer genera las acciones de teclado y raton. La cuantizacion aplica GPTQ simetrica INT4 con `group_size=128` exclusivamente a las capas lineales del LLM, manteniendo el ViT, los embeddings de tokens y la cabeza de salida en W8A16 para preservar calidad en la parte perceptiva. Los kernels de inferencia son Marlin para las capas INT4, con un modo de prefill FP8 en streaming o residente segun plataforma.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la referencia a `LumineResearch/Lumine2-data`) ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. Las innovaciones tecnicas documentadas en esta ficha corresponden al runtime de cuantizacion, no al entrenamiento: decodificacion con Marlin, prefill FP8, poda de tokens de vision con GeoPrune y STC-Pruner (ratio 0.50, `sink_alpha=0.15`), y STC-Cacher con ratio activo 0.60 para reutilizar parches ViT sin cambios entre fotogramas. El paper asociado es el informe tecnico arXiv:2612.02332.

## Capacidades

- Percepcion visual de fotogramas de videojuego en resolucion 720p y generacion de acciones de teclado y raton en bucle continuo.
- Control de agente de juego de un solo paso por fotograma, con gramatica de acciones validada (Action Grammar 100 por ciento en las pruebas del autor).
- Razonamiento multimodal de corto plazo sobre el estado visual del juego para decidir la siguiente accion.
- Soporte de instrucciones en lenguaje natural para dirigir el comportamiento del agente (por ejemplo, "Explore nearby area").
- Compatibilidad con decodificacion especulativa MTP (Multi-Token Prediction) segun la model card (MTP 97 por ciento en la prueba con L4).
- Ejecucion en GPUs Ampere y Ada (sm80, sm86, sm89) mediante kernels Marlin precompilados.
- Capacidad de reduccion de latencia mediante poda de tokens visuales y cacheo de parches invariantes.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso generales, audio ni modo thinking explicito.

## Casos de uso

- Agentes autonomos en videojuegos de mundo abierto: el modelo recibe fotogramas 720p y emite acciones de teclado y raton en bucle, adecuado para tareas de exploracion, recoleccion o navegacion en titulos como Genshin Impact, con latencias de 197 a 350 ms en RTX 4070.
- Automatizacion de pruebas de QA en videojuegos: un agente controlado por Lumine2 puede recorrer escenarios de forma repetible y generar trazas de acciones para detectar regresiones visuales o de colisiones, aprovechando la gramatica de acciones validada.
- Investigacion en agentes visuales: el checkpoint sirve como banco de pruebas de bajo coste para estudiar politicas de control por imitacion en entornos 3D, con la ventaja de caber en una GPU consumer de 12 GB.
- Creacion de contenido y demos automatizadas: grabacion de gameplay guiado por instrucciones de lenguaje natural para generar material de marketing o tutoriales sin intervencion manual.
- Despliegue en estaciones de trabajo con Windows nativo: el launcher `start_windows.bat` permite arrancar el servidor sin Visual Studio ni CUDA Toolkit, lo que facilita su uso en equipos de desarrollo no especializados.
- Prototipado en Google Colab o instancias L4/A100: el notebook incluido permite validar el pipeline completo en la nube antes de invertir en hardware local.
- Evaluacion comparativa de tecnicas de compresion visual: la posibilidad de alternar poda y STC-Cacher permite medir el impacto de estas optimizaciones en la calidad de las acciones generadas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y VRAM del autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Configuracion | Plataforma | Latencia media en caliente | Notas | VRAM pico |
|---|---|---:|---|---:|
| RTX 4070 12 GB (Streaming FP8 Prefill + Marlin) | Windows nativo, sin compilacion | 348,6 ms (mejor 328,9 ms) | decode = 49,0 ms, `MAX_LEN=16384` | 11,0 GB (9,0 GB con `EMBED_TOKENS_CPU=1`) |
| RTX 4070 12 GB + Prune 0.50 + STC-Cacher 0.60 | Windows nativo | 197,6 ms (mejor 190,1 ms) en escenas estaticas; 260-275 ms en movimiento | escenas de alto movimiento medidas en 261,9-287,9 ms | 11,0 GB (9,0 GB con `EMBED_TOKENS_CPU=1`) |
| Modal L4 24 GB (Resident FP8 Prefill + Marlin) | Linux | 366,7 ms (P50 368,3 ms) | decode = 81,8 ms, MTP 97 por ciento, Action Grammar 100 por ciento | 16,4 GB |
| RTX 5090 D v2 oficial (Upstream FP8) | Linux | 136 ms | baseline oficial | 14,1 GB |

Mediciones adicionales de las optimizaciones en Modal L4 (FP8 KV, segmentos de alto movimiento, 40 pasos): prefill total de 406,9 a 302,9 ms (-25,6 por ciento), ViT de 72,4 a 47,7 ms (-34 por ciento), KL 0,0526, Key F1 1.000, Exact 1.000, gramatica de acciones 40/40.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,0 GB en RTX 4070 12 GB con prefill FP8 en streaming; baja a unos 9,0 GB activando `EMBED_TOKENS_CPU=1`. En L4 24 GB el pico medido es de 16,4 GB con prefill FP8 residente.
- Pesos en disco: aproximadamente 6,1 GB segun la model card; el repositorio completo ocupa 15,1 GB.
- GPUs recomendadas: RTX 4070 12 GB, RTX 3060 12 GB, L4 24 GB, A100; arquitecturas sm80, sm86 y sm89 (Ampere y Ada). La RTX 5090 se cita como baseline oficial.
- Cabe en GPU consumer: si, en RTX 4070 y RTX 3060 de 12 GB, con la advertencia de que al co-ejecutar el juego conviene activar `EMBED_TOKENS_CPU=1` para bajar el pico a unos 9,0 GB.
- Opciones de despliegue: runtime propio del autor (`Lumine2-sm80-4bit`) con launchers `start_windows.bat`, `start_linux.sh` y notebook de Colab; kernels Marlin precompilados (`lumine2_marlin_win64.dll`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 197,6 ms (mejor 190,1 ms) en escenas estaticas y 260-275 ms en movimiento con las optimizaciones activas en RTX 4070; 348,6 ms sin compresion; 366,7 ms en L4; 136 ms en RTX 5090 D v2. El decode medido es de 49,0 ms en RTX 4070 y 81,8 ms en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Lumine2-EN-4bit-W4A16 (esta ficha) | 10,67 mil millones | 16384 | Agente de juego multimodal, cuantizado INT4 | Apache-2.0 | Hugging Face + runtime propio |
| LumineResearch/Lumine2-EN (base) | no disponible | no disponible | Agente de juego multimodal en FP8 | Apache-2.0 | Hugging Face |
| Modelos de agente visual genericos (p. ej. familias VLM de proposito general) | variable | variable | Vision-language generalista | variable | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks comparables con alternativas de la misma categoria, por lo que la comparativa se limita a parametros, contexto y licencia. No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en control de videojuegos; su utilidad fuera de ese dominio no esta documentada y probablemente sea limitada.
- El sufijo EN sugiere un enfoque en ingles, pero la model card no confirma los idiomas soportados; no se garantiza un buen rendimiento en castellano.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad; el uso en produccion requiere validacion propia.
- Riesgo de alucinacion y de acciones erroneas en el juego: la gramatica de acciones valida la forma de la salida, pero no garantiza que la accion sea correcta en el contexto del juego.
- La cuantizacion INT4 puede degradar la precision respecto al checkpoint base; el autor reporta KL 0,0526 y Exact 1.000 en sus pruebas, pero no se ofrecen comparaciones completas contra el modelo sin cuantizar.
- Las optimizaciones de poda de vision y STC-Cacher estan activadas por defecto en los launchers; para recuperar precision al 100 por ciento hay que fijar `VISION_PRUNE_KEEP_RATIO=1.0` y `STC_CACHER_ENABLE=0`, lo que aumenta la latencia.
- Dependencia de kernels Marlin precompilados y de arquitecturas sm80/sm86/sm89; no se garantiza funcionamiento en GPUs fuera de ese rango.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del checkpoint original y del dataset `LumineResearch/Lumine2-data`.
- El uso de agentes que controlan juegos puede contravenir los terminos de servicio de las plataformas; es responsabilidad del usuario evaluarlo.
- El modelo tiene muy poca traccion (110 descargas, 1 like) y fue creado en diciembre de 2026; la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/sho0501/Lumine2-EN-4bit-W4A16
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Repositorio de runtime: https://github.com/sho0501/Lumine2-sm80-4bit
- Notebook de Colab: https://github.com/sho0501/Lumine2-sm80-4bit/blob/main/colab/test_lumine2_sm80_colab.ipynb
- Paper (informe tecnico): https://arxiv.org/abs/2612.02332
- Documentacion de uv: https://docs.astral.sh/uv/
