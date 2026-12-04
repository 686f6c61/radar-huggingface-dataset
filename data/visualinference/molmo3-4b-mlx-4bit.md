# VisualInference/Molmo3-4B-MLX-4bit

## Resumen

Molmo3-4B-MLX-4bit es una cuantizacion a 4 bits del modelo vision-lenguaje Molmo3-4B de Ai2 (Allen Institute for AI), empaquetada en formato mlx-vlm para su ejecucion en Apple Silicon. El modelo base combina un decoder Qwen3-4B-Instruct-2507 con un encoder visual SigLIP 2 so400m, ambos bajo licencia Apache 2.0, y esta especializado en comprension espacial y 3D: grounding por puntos, mascaras de segmentacion, mapas de profundidad y cajas 3D. Esta build reduce los pesos de 18,2 GiB (checkpoint original en fp32) a 3,7 GiB, permitiendo su ejecucion en Macs con solo 8 GB de memoria unificada.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un VLM multimodal con capacidades de grounding espacial en hardware de consumo Apple, con una velocidad de decodificacion de 55,2 tok/s y un pico de memoria de 5,2 GiB medidos en un Mac mini M4 Pro. El modelo tiene 4.876.182.016 parametros totales y una ventana de contexto no especificada en la informacion disponible.

La cuantizacion es selectiva: solo las capas lineales del decoder y la cabeza de salida se cuantizan a 4 bits con group size 64, mientras que el embedding de tokens (0,7 GiB), el encoder de imagen, el conector y las cabezas de pointing y segmentacion permanecen en bf16. Esto da un promedio de 6,51 bits por peso sobre el modelo completo, un dato relevante para entender el equilibrio entre compresion y preservacion de capacidades espaciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: decoder Qwen3-4B-Instruct-2507 + encoder SigLIP 2 so400m |
| Parametros totales | 4.876.182.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en capas lineales del decoder y cabeza de salida; bf16 en embedding, encoder, conector y cabezas de grounding |
| Idiomas soportados | en (ingles declarado; smoke test muestra capacidad multilingue en es y zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Molmo3-4B es un VLM que empareja un decoder de lenguaje Qwen3-4B-Instruct-2507 con un encoder visual SigLIP 2 so400m. La innovacion principal es la presencia de cabezas especializadas de grounding que se decodifican de forma separada del flujo de generacion de texto: una cabeza de pointing que emite coordenadas normalizadas mediante tokens especiales de patch, subpatch y localizacion, y una cabeza de segmentacion que produce mascaras en formato COCO RLE. Ademas, el modelo maneja salidas 3D (profundidad, normales, cajas 3D) que se decodifican a traves del mismo procesador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del autor de la cuantizacion indica que Ai2 entreno el modelo con datasets de terceros, algunos solo para uso academico y no comercial. La build MLX no soporta chunked prefill, reutilizacion de prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache para este modelo.

## Capacidades

- Generacion de texto conversacional en ingles, con capacidad multilingue observada en espanol y chino en el smoke test.
- Razonamiento aritmetico basico: 10/10 en problemas cortos con formato de respuesta forzado, aunque fallos en formato libre.
- Generacion de codigo: produce funciones Python funcionales (ejemplo de merge de intervalos en el smoke test).
- Comprension de imagenes: descripcion de contenido visual, incluyendo texto, formas y colores.
- Grounding por puntos (pointing): localizacion de objetos con coordenadas normalizadas mediante cabezas especializadas.
- Segmentacion: generacion de mascaras COCO RLE para objetos indicados.
- Comprension espacial y 3D: profundidad, normales y cajas 3D (no verificadas en esta build).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets visuales: el modelo puede generar puntos de localizacion y mascaras de segmentacion para objetos en imagenes, acelerando el etiquetado de datasets de vision por computador en Macs de desarrollo.
- Robótica y navegacion asistida: las capacidades de grounding espacial y estimacion de profundidad permiten identificar objetos y su posicion relativa en el espacio, util para planificacion de movimiento en prototipos.
- Analisis de documentos e imagenes tecnicas: descripcion de contenido visual con soporte de texto en imagen, adecuado para extraer informacion de capturas, diagramas o fotos.
- Prototipado rapido de aplicaciones multimodales en Apple Silicon: con 3,7 GiB de pesos y 5,2 GiB de pico de memoria, permite iterar en un Mac mini o portatil sin GPU dedicada.
- Asistencia en tareas de razonamiento visual con contexto largo: combinacion de decoder Qwen3 con encoder SigLIP 2 para responder preguntas sobre imagenes y resolver problemas aritmeticos sencillos en el mismo flujo.
- Educacion e investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentos academicos de grounding y comprension espacial sin infraestructura de datacenter.
- Generacion de codigo asistida en local: el decoder Qwen3-4B produce funciones Python utiles para tareas de scripting, integrable en editores o pipelines locales.

## Benchmarks y rendimiento

| Metrica | Esta build (4-bit) | Original (fp32) | 8-bit |
|---|---|---|---|
| Pesos | 3,7 GiB | 18,2 GiB | 5,6 GiB |
| Bits por peso | 6,51 | 32 | 9,81 |
| Mac minimo | 8 GB | 32 GB (16 GB en bf16) | 8 GB (16 GB comodo) |
| Velocidad de decodificacion | 55,2 tok/s | no ejecutado | 38,0 tok/s |
| Pico de memoria (smoke test) | 5,2 GiB | no disponible | 7,1 GiB |
| Aritmetica (10 problemas, greedy, formato forzado) | 10/10 | 10/10 (bf16 sin cuantizar) | no disponible |

Mediciones realizadas en Mac mini M4 Pro con 48 GB, decodificacion greedy, mlx-vlm 0.8.3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La perdida held-out frente al original y las comprobaciones de tareas estan pendientes segun el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,2 GiB de pico en smoke test; minimo 8 GB de memoria en Mac.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en adelante); el smoke test usa M4 Pro con 48 GB.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada. No aplica a GPUs NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: mlx-vlm >= 0.8.3 (unica libreria soportada); no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 55,2 tok/s en decodificacion greedy sobre M4 Pro; sin datos de latencia de prefill. No soporta decodificacion especulativa ni cuantizacion de KV-cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Molmo3-4B-MLX-4bit (esta ficha) | 4,88 B | no disponible | MLX safetensors | Apache 2.0 | Apple Silicon, 8 GB |
| Molmo3-4B-MLX-8bit | 4,88 B | no disponible | MLX safetensors | Apache 2.0 | Apple Silicon, 8-16 GB |
| Molmo3-4B (original) | 4,88 B | no disponible | safetensors fp32 | Apache 2.0 | 32 GB (16 GB en bf16) |
| Qwen3-4B-Instruct-2507 (decoder base) | 4 B | no disponible | safetensors | Apache 2.0 | GPU con suficiente VRAM |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan contrastar con otros VLM de tamano similar. El decoder subyacente Qwen3-4B-Instruct-2507 es la referencia textual, pero no se ha evaluado en esta build de forma aislada.

## Limitaciones y advertencias

- Modelo de 4B parametros: las respuestas greedy individuales son falibles; el propio autor advierte que en formato libre el modelo fallo al contar lapices en un problema aritmetico, aunque acerto con formato forzado.
- Riesgo de alucinacion: inherente a modelos de este tamano, especialmente en razonamiento aritmetico y descripcion de imagenes complejas.
- Idiomas: solo ingles declarado oficialmente; el smoke test muestra espanol y chino, pero sin garantia de calidad.
- Licencia: Apache 2.0, pero Ai2 advierte que el modelo se entreno con datasets de terceros, algunos solo para uso academico y no comercial, y esta pensado para investigacion y educacion bajo sus Responsible Use Guidelines. Verificar la model card original antes de uso comercial.
- Limitaciones tecnicas de la build MLX: no soporta chunked prefill, reutilizacion de prefix-cache, decodificacion especulativa ni cuantizacion de KV-cache. Requiere cache nueva por cada prompt multimodal.
- Salidas 3D (profundidad, normales, cajas 3D) no verificadas en esta build segun el autor.
- Perdida held-out frente al original pendiente de publicacion; no hay garantia cuantificada de degradacion por la cuantizacion 4-bit.
- Exclusivo para Apple Silicon: no ejecutable en GPUs NVIDIA/AMD con este formato.
- Contexto maximo no documentado en la informacion disponible.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/VisualInference/Molmo3-4B-MLX-4bit
- Modelo base original: https://huggingface.co/allenai/Molmo3-4B
- Build 8-bit: https://huggingface.co/VisualInference/Molmo3-4B-MLX-8bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
