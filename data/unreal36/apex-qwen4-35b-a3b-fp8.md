# unreal36/Apex-Qwen4-35B-A3B-FP8

## Resumen

Apex-Qwen4-35B-A3B-FP8 es la cuantizacion oficial en FP8 (bloque de 128, formato E4M3) del modelo unreal36/Apex-Qwen4-35B-A3B, un modelo MoE de vision-lenguaje con capacidad de razonamiento derivado de la familia Qwen4. Lo publica el usuario Karl (unreal36) bajo licencia Apache 2.0 y esta disenado para servir en produccion con vLLM y SGLang sobre GPUs Hopper, Ada y Blackwell, siendo compatible a nivel de bits con Qwen/Qwen4-35B-A3B-FP8.

El modelo combina un backbone MoE (segun el nombre, 35B de parametros totales y 3B activos, aunque los metadatos del Hub reportan 56.823.261.843 parametros en los pesos) con una torre de vision, lo que le permite procesar entradas de imagen y texto. La cuantizacion solo afecta a las capas lineales de expertos enrutados del MoE, manteniendo en BF16 la atencion, los expertos compartidos, las hyper-connections, la torre visual, los embeddings y las capas MTP.

Su relevancia radica en que el autor reporta mejoras sustanciales frente al modelo "stock" en tareas de razonamiento, vision GUI y matematicas, ademas de un 100% en NIAH con 128K de contexto y una reduccion del 67% en fugas de idiomas CJK.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision (pipeline image-text-to-text) |
| Parametros totales | 56.823.261.843 (metadatos Hub); nombre comercial 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | FP8 E4M3 blockwise [128, 128] para expertos enrutados; BF16 para atencion, expertos compartidos, vision, embeddings y MTP |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes GGUF, MLX y Blackwell .basalt en repos hermanos |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) con parametros totales elevados y un subconjunto reducido de parametros activos por token (3B segun la nomenclatura). Incluye expertos enrutados y expertos compartidos, ademas de hyper-connections y capas MTP (multi-token prediction). La torre de vision (`model.visual.*`) permite el procesamiento de imagenes junto con texto, y la pipeline declarada es image-text-to-text. El modelo base es unreal36/Apex-Qwen4-35B-A3B, del que esta version es una cuantizacion FP8.

La cuantizacion aplicada es blockwise FP8 E4M3 con bloques de [128, 128] y `weight_scale_inv`, lo que reduce el peso del modelo a 81,5 GB en el repositorio. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones de decodificacion especulativa mas alla de la mencion a las capas MTP.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetas think, con parser de razonamiento `qwen4` en vLLM/SGLang).
- Vision-lenguaje: procesamiento de imagenes y texto, con rendimiento destacado en ScreenSpot GUI Vision.
- Razonamiento matematico y cientifico (AIME 2025, MATH-500, GPQA Diamond).
- Generacion de codigo (MBPP+).
- Soporte de tool calling / function calling mediante parser `qwen4_xml` en vLLM y `qwen4` en SGLang.
- Soporte de agentes y razonamiento multi-paso con contexto largo de hasta 128K tokens.
- Capacidades multilingues limitadas al ingles (idioma declarado: en), con reduccion reportada de fugas CJK.
- Modo de razonamiento configurable via reasoning parser.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener historiales largos y documentacion de soporte en la misma ventana.
- Agentes GUI y automatizacion de escritorio: su rendimiento en ScreenSpot (73,75%) lo hace adecuado para agentes que interpretan capturas de pantalla y deciden acciones sobre interfaces.
- Generacion de codigo en produccion: con tool calling nativo y parser `qwen4_xml`, puede integrarse en pipelines de CI/CD para revision, generacion y correccion de codigo.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer informacion de facturas, formularios o capturas combinando vision y razonamiento.
- Asistente de investigacion matematica y cientifica: los resultados en AIME 2025 (56,67%) y GPQA Diamond (79,80%) lo hacen util para resolver problemas de razonamiento avanzado.
- Servicio de alto rendimiento en produccion: la cuantizacion FP8 blockwise y la compatibilidad con vLLM/SGLang permiten desplegar en GPUs Hopper, Ada y Blackwell con tensor parallelism.
- Razonamiento sobre contextos largos: el 100% en NIAH a 128K lo habilita para tareas de recuperacion de informacion en documentos extensos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (comparados con el modelo "stock"):

| Benchmark | Apex-Qwen4-35B-A3B-FP8 | Stock | Diferencia |
|---|---|---|---|
| GPQA Diamond | 79,80% | 74,24% | +5,56% |
| ScreenSpot GUI Vision | 73,75% | 55,00% | +18,75% |
| AIME 2025 | 56,67% | 50,00% | +6,67% |
| MBPP+ | 78,57% | no disponible | +1,85% |
| MATH-500 | 68,00% | no disponible | +1,60% |
| MMLU-Pro | 79,93% | no disponible | +0,68% |
| 128K Long-Context NIAH | 100,00% (15/15) | no disponible | no disponible |

Adicionalmente se reporta una reduccion del 67% en fugas de idiomas CJK. Los benchmarks completos estan en el repositorio flagship del autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 81,5 GB en FP8; con overhead de activaciones y KV cache se recomienda al menos 2 GPUs de 80 GB para servir con tensor parallelism.
- GPUs recomendadas: Hopper (H100/H200), Ada (L40S) y Blackwell, segun la model card; el ejemplo de despliegue usa `--tensor-parallel-size 2`.
- Cabe en consumer GPU: no de forma directa en FP8; existen variantes GGUF (Q4_K_M, Q6_K, Q8_0) y MLX (4-bit y 8-bit) para Apple Silicon y GPUs con menos VRAM.
- Opciones de despliegue: vLLM, SGLang, llama.cpp (via GGUF), MLX (Apple Silicon), TGI no mencionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | 128K | Apache 2.0 | Hugging Face (FP8, GGUF, MLX, BF16, Abliterated) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B activos (segun nomenclatura) | no disponible | no disponible | Hugging Face (compatible a nivel de bits) |
| Apex-Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | 128K | Apache 2.0 | Hugging Face |
| Apex-Qwen4-35B-A3B-Abliterated | 56,8B totales / 3B activos | 128K | Apache 2.0 | Hugging Face |

La comparativa detallada con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como todo modelo generativo, requiere validacion en produccion.
- Idiomas: solo ingles declarado; el soporte multilingue es limitado y el autor reporta fugas CJK (aunque reducidas un 67%).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- La cuantizacion FP8 solo afecta a expertos enrutados; el resto en BF16 implica un peso mayor del habitual para un modelo de 35B.
- El modelo es una cuantizacion de un modelo base de terceros (Qwen4); los datos de entrenamiento y las tecnicas de alineacion del modelo base no estan documentados en esta ficha.
- Requiere GPUs Hopper, Ada o Blackwell para el formato FP8; en hardware anterior hay que recurrir a las variantes GGUF o MLX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Modelo base (flagship BF16): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Variante MLX: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Variante Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Referencia de compatibilidad: Qwen/Qwen4-35B-A3B-FP8 (enlace no proporcionado en la informacion disponible)
