# TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp

## Resumen
Inkling-2-Mini-Uncensored-oQ8-mtp es una cuantizacion no oficial en formato oMLX (oQ8) del modelo Inkling 2 Mini Uncensored de OpenUncensored, que a su vez es una version "abliterated" del Inkling 2 Mini de Thinking Machines. El modelo original es un transformer multimodal de tipo mixture-of-experts con atencion en bucle (looped), 26.400 millones de parametros totales y unos 3.400 millones activos por token, con capacidad de entrada de texto e imagen y hasta 1.048.576 tokens de contexto segun configuracion.

Esta variante esta pensada exclusivamente para Apple Silicon mediante la libreria MLX y el runtime oMLX (version 0.8.1 o superior). Incluye el codificador de vision y un borrador DSpark (mtp.safetensors) que oMLX Lightning MTP utiliza para decodificacion especulativa, lo que acelera la generacion en hardware Apple.

El interes practico reside en que comprime el checkpoint original (que ya venia con expertos en NVFP4 y MXFP8) a unos 5,494 bits efectivos por peso, reduciendo el directorio del modelo a 17,49 GiB (18,78 GB) sin recodificar los expertos NVFP4 de las capas 0 a 19. Es una opcion relevante para ejecutar un MoE multimodal de 26B en equipos Apple con memoria unificada alta, a costa de perder los filtros de rechazo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration: transformer MoE con atencion en bucle (capas 6 a 17 se ejecutan 3 veces por token), 24 capas, hidden size 2304, 128 expertos enrutados con top-8 |
| Parametros totales | 26.388.646.400 (26,39B) |
| Parametros activos | 3,4B (dato del modelo base) |
| Longitud de contexto | 1.048.576 tokens en config; contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | oQ8: expertos de capas 20 a 23 en MXFP8 (sin cambios), expertos NVFP4 de capas 0 a 19 sin cambios, atencion, embedding y cabeza de vocabulario affine 8-bit grupo 64; vision y borrador en BF16; router y controladores de bucle en FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards mas mtp.safetensors; no GGUF ni PyTorch |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con atencion en bucle: de las 24 capas, las capas 6 a 17 se ejecutan tres veces por token, lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. Dispone de 128 expertos enrutados con activacion top-8, hidden size de 2304 y parametros activos de aproximadamente 3,4B sobre un total de 26,4B. Acepta texto e imagen como entrada.

El checkpoint de origen fue publicado por Thinking Machines con los expertos ya cuantizados (NVFP4 en capas 0 a 19, MXFP8 en capas 20 a 23). Sobre el, OpenUncensored aplico una ablation direccional ("abliterated") unicamente sobre las 20 proyecciones de salida de atencion en BF16 (`attn.wo_ud`, capas 4 a 23); los expertos, el codificador de vision y el borrador DSpark permanecen identicos byte a byte al original. Esta variante oQ8 no recodifica los expertos NVFP4 (sin error de cuantizacion adicional en ellos) y solo aplica cuantizacion affine 8-bit a atencion, embedding y cabeza de vocabulario. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido.
- Razonamiento multimodal y respuesta a instrucciones con modo de razonamiento configurable (`reasoning_effort`, segun la model card).
- Decodificacion especulativa mediante el borrador DSpark incluido (`mtp.safetensors`), con una tasa de aceptacion de borradores de aproximadamente el 71% en la prueba reportada.
- Comportamiento "uncensored": la ablation elimina los rechazos del modelo original (0 de 32 rechazos en prompts daninos segun la model card del modelo base).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso
- Inferencia local en Apple Silicon: el modelo esta disenado para ejecutarse con oMLX 0.8.1 o superior en equipos con memoria unificada suficiente (por ejemplo, un M5 Max de 128 GB segun la prueba del autor), lo que permite disponer de un MoE de 26B en local sin GPU dedicada.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para experimentar con descripcion de imagenes, preguntas sobre capturas o documentos escaneados en un entorno de desarrollo local.
- Generacion de codigo asistida: la prueba de velocidad del autor usa un prompt de codigo de 41 tokens, lo que indica uso viable para autocompletado y generacion en editores sobre Mac.
- Investigacion sobre alineacion y seguridad: la version abliterated permite estudiar el comportamiento del modelo sin los rechazos originales, comparando con el checkpoint no abliterado de mlx-community.
- Procesamiento de contexto muy largo: la configuracion admite hasta 1.048.576 tokens, util para analisis de documentos extensos o conversaciones de muchas vueltas, siempre que la memoria lo permita.
- Evaluacion de tecnicas de cuantizacion: al conservar los expertos NVFP4 originales y compararse con las variantes oQ4 y oQ6 del mismo autor, es un banco de pruebas para medir el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de esta cuantizacion en la informacion disponible. La model card del modelo base reporta, medida sobre el checkpoint de origen (no sobre esta cuantizacion), una mejora de MMLU de 78,95% a 79,47% tras la ablation y 0 de 32 rechazos en prompts daninos tanto en modo chat como en modo razonamiento.

| Metrica | Valor |
|---|---|
| MMLU (modelo base, segun model card) | 78,95% → 79,47% tras abliteration |
| Rechazos en prompts daninos (modelo base) | 0 de 32 |
| Velocidad de decodificacion (oQ8, prueba unica) | 61,7 tok/s |
| Velocidad de decodificacion (oQ6, prueba unica) | 62,8 tok/s |
| Velocidad de decodificacion (oQ4, prueba unica) | 65,8 tok/s |
| Aceptacion de borradores DSpark | ~71% |

La prueba de velocidad se realizo una sola vez en un Apple M5 Max (128 GB) con oMLX 0.8.2, Lightning MTP activado, un prompt de codigo de 41 tokens y entre 300 y 570 tokens generados con `reasoning_effort: low`; no constituye un benchmark reproducible.

## Requisitos de hardware
- Memoria: el directorio completo ocupa 17,49 GiB (18,78 GB); se necesita memoria unificada por encima de esa cifra mas el espacio para KV cache y contexto.
- Hardware objetivo: Apple Silicon con MLX; la prueba del autor se hizo en un M5 Max de 128 GB. No hay soporte documentado para GPU NVIDIA ni CUDA.
- GPU consumer: no aplica en el sentido habitual; requiere Mac con memoria unificada amplia.
- Despliegue: exclusivamente mediante oMLX 0.8.1 o superior (construido con 0.8.2). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato; para GGUF existe la version de Abiray.
- Rendimiento: aproximadamente 61,7 tok/s en decodificacion con decodificacion especulativa activada en la prueba citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-oQ8-mtp (este) | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors, 5,494 bits/peso | apache-2.0 | Con borrador DSpark; 61,7 tok/s en M5 Max |
| Inkling-2-Mini-Uncensored-oQ6-mtp | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors, 5,224 bits/peso | apache-2.0 | Expertos de capas 20-23 en affine 6-bit; 62,8 tok/s |
| Inkling-2-Mini-Uncensored-oQ4-mtp | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors, 4,915 bits/peso | apache-2.0 | Expertos de capas 20-23 en affine 4-bit; 65,8 tok/s |
| Inkling-2-Mini-oQ4e-mtp (mlx-community) | 26,39B totales / 3,4B activos | 1.048.576 | MLX safetensors | apache-2.0 | Version original no abliterated |
| Inkling-2-Mini-Uncensored-GGUF (Abiray) | 26,39B totales / 3,4B activos | 1.048.576 | GGUF | apache-2.0 | Misma abliteration en formato GGUF |

## Limitaciones y advertencias
- Modelo "uncensored": la ablation elimina los rechazos ante prompts daninos, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- Cuantizacion con perdida: no hay benchmarks publicados de calidad tras la cuantizacion, por lo que el impacto en precision es desconocido.
- El contexto usable real depende de la memoria disponible; los 1.048.576 tokens de la configuracion no son alcanzables en la mayoria de equipos.
- Requiere oMLX 0.8.1 o superior y hardware Apple Silicon; no es portable a CUDA ni a otros runtimes sin conversion.
- La velocidad reportada proviene de una unica prueba corta, no de un benchmark; varia con la longitud de contexto, el prompt y la aceptacion del borrador.
- El autor no esta afiliado a Thinking Machines ni a OpenUncensored; la responsabilidad de la abliteration recae en OpenUncensored.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ8-mtp
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante oQ4: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp
- Variante oQ6: https://huggingface.co/TokenAI-zer/Inkling-2-Mini-Uncensored-oQ6-mtp
- Version GGUF: https://huggingface.co/Abiray/Inkling-2-Mini-Uncensored-GGUF
- Version original en oMLX: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
