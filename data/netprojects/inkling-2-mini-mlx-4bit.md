# netprojects/Inkling-2-Mini-MLX-4bit

## Resumen

Inkling-2-Mini-MLX-4bit es una cuantizacion en 4 bits del modelo Thinking Machines Inkling-2-Mini, preparada por NetProjects especificamente para Apple Silicon mediante el framework MLX. El modelo base es un mixture-of-experts con 26,4B parametros totales y aproximadamente 3,4B parametros activos por token, con ventana de contexto de hasta 1M de tokens y entrada multimodal de texto e imagen.

La propuesta diferenciadora de esta build es el metodo LayerFit: en lugar de aplicar la misma cuantizacion a todas las capas, se mide la sensibilidad de cada capa y se asigna un formato y numero de bits por grupo. El resultado, segun la model card, es una cuantizacion de 16,5 GB que conserva el 98,6% de las predicciones del modelo original (KL 0,0023) frente al 95,9% de una cuantizacion 4-bit plana (KL 0,0291).

Es relevante para desarrolladores en Mac con 32 o 48 GB de memoria que quieran ejecutar un modelo de razonamiento y vision de nivel 26B con decodificacion especulativa integrada (borrador DSpark, 0,64 GB) usando MLX-VLM stock, sin runtime personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con capas en bucle (looped MoE); 24 capas, las 12 centrales se ejecutan 3 veces (48 pases de capa por token) |
| Parametros totales | 26,4B |
| Parametros activos | ~3,4B por token |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 4-bit LayerFit mixto: expertos enrutados de capas 0–19 en NVFP4 nativo (sin cambios), expertos de capas 20–23 en 5 o 6 bits afines (grupo 64), atencion/embeddings/salida en 8 bits, codificador de vision en 4 bits (afines, grupo 64). Receta completa en `quant-recipe.json` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con borrador de decodificacion especulativa `mtp.safetensors` (0,64 GB) |
| Tamano del repositorio | 17,2 GB (16,5 GB modelo + 0,64 GB borrador) |
| Biblioteca | MLX / MLX-VLM 0.8.1+ |
| Modelo base | thinkingmachines/Inkling-2-Mini (revision 6e7c824) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con una estructura poco habitual: 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token, sumando 48 pases de capa en cada paso de generacion. Topologia "looped MoE" combinada con expertos enrutados; no se dispone de mas detalle del diseno y entrenamiento en la informacion disponible.

La cuantizacion aplicada por NetProjects conserva los expertos enrutados de las 20 primeras capas en su formato NVFP4 original, byte por byte, de modo que no anaden error; las cuatro ultimas capas se recuantizan a 5-6 bits afines. Incluye ademas el borrador DSpark (`mtp.safetensors`) para decodificacion especulativa y el codificador de vision del modelo base. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Entrada multimodal texto e imagen (pipeline `image-text-to-text`), con codificador de vision incluido.
- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento de varios pasos en modelo de tipo looped MoE.
- Soporte de tool calling / function calling en MLX-VLM 0.8.1+.
- Decodificacion especulativa con el borrador DSpark incluido.
- Compatible con LM Studio y MLX-VLM 0.8.1+ estandar desde PyPI; opcionalmente se puede usar `inkling2-mlx` v0.2.9 para decodificacion mas rapida.
- Multilingue: no disponible (los idiomas soportados no estan declarados en la informacion).

## Casos de uso

- Asistente local en Mac con vision: procesar capturas de pantalla, imagenes o PDFs escaneados en local con contexto de hasta 1M tokens, sin enviar datos a la nube, aprovechando el codificador de vision incluido.
- Atencion al cliente automatizada con historial extenso: conversaciones multi-turno con prompts largos gracias a la ventana de 1M tokens, ejecutandose integramente en Apple Silicon.
- Generacion de codigo asistida en local con tool calling: integrar el modelo en editores o agentes mediante MLX-VLM 0.8.1+ para ejecutar llamadas a funciones sobre un Mac de 32 o 48 GB.
- Agentes de varios pasos: combinacion de soporte de tool calling y razonamiento extenso en tareas de automatizacion donde la privacidad del dato es critica.
- Analisis de documentos largos: resumen y extraccion de informacion de documentos extensos utilizando la ventana de 1M tokens sin fragmentar.
- Prototipado con decodificacion especulativa: medir el beneficio del borrador DSpark y comparar contra los otros builds (2, 2.5, 3 y 4/8 bits) del mismo autor segun la memoria disponible del Mac.
- Evaluacion como sustituto de cuantizacion plana: caso de desarrollo para equipos que quieran comparar la cercania al modelo original (KL 0,0023 frente a 0,0291 de un 4-bit plano) manteniendo el mismo conjunto de archivos de 16,5 GB.

## Benchmarks y rendimiento

Resultados comparando builds del mismo autor frente a la implementacion de referencia de Thinking Machines (Transformers, pesos originales) y GSM8K con 50 preguntas. No hay benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

| Build | Tamano | Mismo siguiente token que el codigo de Thinking Machines | KL vs su codigo | GSM8K (50 preguntas) | Memoria pico, prompt de 8K tokens |
|---|---|---|---|---|---|
| 4/8-bit (64 GB+) | 19,5 GB + 0,64 GB borrador | 98,4% | 0,0018 | 47/50 | 27,8 GB |
| LayerFit 3-bit | 14,1 GB + 0,64 GB borrador | 95,9% | 0,0157 | 48/50 | 21,4 GB |
| LayerFit 2.5-bit | 10,8 GB + 0,64 GB borrador | 91,0% | 0,0656 | 46/50 | 18,25 GB |
| LayerFit 2-bit (Mac de 16 GB) | 9,5 GB + 0,64 GB borrador | 90,2% | 0,1066 | 47/50 | 17,05 GB |
| **LayerFit 4-bit (este build, 32 y 48 GB)** | **16,5 GB + 0,64 GB borrador** | **98,6%** | **0,0023** | **48/50** | **23,6 GB** |

Otra comparacion del mismo tamano, 16,5 GB:

| Build | Mismo siguiente token | KL vs su codigo |
|---|---|---|
| 4-bit plano, 16,5 GB | 95,9% | 0,0291 |
| LayerFit 4-bit, 16,5 GB | 98,6% | 0,0023 (92% menor) |

## Requisitos de hardware

- VRAM/unificada: el modelo pesa 16,5 GB mas 0,64 GB de borrador; memoria pico medida con prompt de 8K tokens: 23,6 GB.
- Distinguido por el autor como el build recomendado para Macs de 32 GB y 48 GB (el mas rapido de la familia).
- Alternativas segun memoria: 16 GB (build 2-bit, 9,5 GB, con `sysctl iogpu.wired_limit_mb=12800`, cerrando apps y prompts de pocos miles de tokens), 24 GB (2.5-bit, 10,8 GB), 32 GB (3-bit, 14,1 GB), 64 GB o mas (4/8-bit, 19,5 GB, menor error).
- La regla del autor implica que la descarga ocupa como maximo el 60% de la memoria del equipo, dejando margen para macOS y prompts largos.
- Opciones de despliegue: MLX-VLM 0.8.1+ stock desde PyPI, LM Studio, y opcionalmente `inkling2-mlx` v0.2.9 para decodificacion mas rapida; no es compatible con vLLM, llama.cpp ni Ollama, que son ecosistemas CUDA/GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada (solo la memoria pico por build).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4bit (este) | 26,4B MoE, ~3,4B activos | 1M | 98,6% acuerdo con el original; KL 0,0023; GSM8K 48/50 | Apache 2.0 | MLX / Apple Silicon, 16,5 GB |
| Inkling-2-Mini (original, Thinking Machines) | 26,4B MoE, ~3,4B activos | 1M | Referencia | No disponible en la informacion | Transformers, pesos completos |
| Inkling-2-Mini-MLX-4-8bit (mismo autor) | 26,4B MoE, ~3,4B activos | 1M | 98,4% acuerdo; KL 0,0018; GSM8K 47/50 | Apache 2.0 | MLX, 19,5 GB, requiere 64 GB |
| Qwen3.8-27B LayerFit MLX 4-bit (mismo autor) | no disponible | no disponible | no disponible | no disponible | MLX, 4-bit LayerFit |

## Limitaciones y advertencias

- Las predicciones no son identicas al modelo original: el 1,4% de los siguientes tokens difieren en este build (KL 0,0023), lo que puede acumularse en generaciones muy largas.
- El recuento de parametros de la etiqueta no esta verificado y no debe usarse para inferir VRAM; la referencia fiable es el tamano del repositorio (17,2 GB) y la memoria pico reportada (23,6 GB con prompt de 8K).
- Exclusivo de Apple Silicon con MLX; no hay soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI, lo que limita su despliegue en servidores x86/NVIDIA.
- Los archivos del repositorio fueron reemplazados el 29 de noviembre de 2026 por una nueva build LayerFit v0.7 del mismo tamano; el texto de la model card queda truncado en la seccion "What changed" y presenta posibles incompatibilidades si se usan revisiones antiguas.
- En Macs de 16 GB este build no es adecuado: es necesario bajar al 2-bit y ajustar `iogpu.wired_limit_mb`.
- No hay datos declarados de idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones multilingues.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el modelo base es de Thinking Machines y la informacion disponible no detalla condiciones adicionales mas alla de la indicada.
- La calidad del borrador DSpark para decodificacion especulativa no esta cuantificada en la informacion (solo se reporta el coste en disco de 0,64 GB).

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime opcional inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Build 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Perfil del autor con otros modelos: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
