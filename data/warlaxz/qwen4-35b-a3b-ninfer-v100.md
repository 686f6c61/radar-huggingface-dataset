# WarlaxZ/Qwen4-35B-A3B-NInfer-V100

## Resumen

Qwen4-35B-A3B-NInfer-V100 es un artefacto de inferencia derivado de Qwen4-35B-A3B, el modelo de mezcla de expertos (MoE) multimodal de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario WarlaxZ y consiste en una reescritura del GGUF Q8_0 de Unsloth al contenedor propietario `.ninfer`, pensado exclusivamente para el motor NInfer-3090 (C++/CUDA) sobre una unica Tesla V100 de 32 GB con `sm_70`.

El artefacto incluye el drafter MTP (NextN) y la torre de vision, de modo que acepta texto, imagenes y video, y mantiene la ventana completa de 1.048.576 tokens en una sola tarjeta de 32 GB. Su relevancia practica es que demuestra inferencia de un MoE multimodal de 35B con contexto de 1M en hardware de datacenter antiguo (V100), con decodificacion especulativa que alcanza entre 95 y 253 tok/s segun el tipo de prompt.

No es un checkpoint de Transformers ni un GGUF distribuible: requiere los ejecutables de NInfer y no funciona con vLLM, llama.cpp ni Ollama. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: bloques Gated DeltaNet (atencion lineal) y bloques QSA (atencion dispersa que lee el equivalente a 2.048 tokens de bloques KV seleccionados), con cuatro flujos de hyper-connection |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones por token (top 8 de 256 expertos enrutados mas un experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (bloques ggml, conservados byte a byte desde el GGUF) y BF16 en tensores pequenos y en la torre de vision |
| Idiomas soportados | no disponible (la model card no lista idiomas; se mencionan pruebas en chino y frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario de NInfer), derivado de GGUF Q8_0; no es safetensors ni GGUF estandar |

Otros datos tecnicos: tamano oculto 2048, vocabulario de 248.320 tokens, 40 bloques, un layer de per-layer-embedding (engram) con tabla n-gram en un volumen separado de 21,8 GB, drafter MTP de una capa (NextN) y torre de vision de la familia Qwen3.5 (27 bloques de ancho 1152, merger 2x2 a 2048). Tamano del repositorio: 68,8 GB.

## Arquitectura y entrenamiento

La arquitectura combina atencion lineal Gated DeltaNet con atencion dispersa QSA en una proporcion de tres bloques GDN por cada bloque QSA, lo que reduce el coste de atencion en contextos largos. El MoE tiene 256 expertos enrutados con intermedia 512, top-8 mas un experto compartido, y cuatro flujos de hyper-connection. La capa engram (per-layer-embedding) anade una tabla n-gram de 21,8 GB que se carga como volumen independiente. El drafter MTP de una capa habilita decodificacion especulativa, y en esta build se combina con el drafter DFlash2 de RadixArk.

La model card no detalla el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Respecto a la conversion realizada por el autor: los pesos de texto provienen de `Qwen4-35B-A3B-Q8_0-0000{1,2}-of-00002.gguf`; los expertos enrutados, las proyecciones de atencion y GDN, los expertos compartidos, el embedding y la cabeza de salida mantienen sus bloques Q8_0 byte a byte; cada capa agrupa sus expertos en un banco de registros por experto (`ggml_rec_q8_0_q8_0`) para que cada experto ocupe un rango contiguo de bytes. Los tensores pequenos que el motor lee en BF16 (mixers de hyper-connection, proyecciones alpha y beta de GDN, routers, proyecciones key y value del engram e indexador QSA; 354 millones de valores, en torno al 1% del modelo) se redondearon una vez de Q8_0 a BF16. El drafter MTP conserva sus expertos en Q8_0 y sus matrices en BF16 (49 millones de valores redondeados). La torre de vision se mantiene integramente en BF16. El tokenizador se verifico contra el `tokenizer.json` de Qwen y resulto identico.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida.
- Razonamiento con modo de pensamiento (etiquetas think) y decodificacion especulativa compatible con el.
- Entrada multimodal: texto, imagenes y video mediante la torre de vision Qwen3.5.
- Contexto largo real de hasta 1.048.576 tokens, con recuperacion verificada (needle) a 251K y 840K tokens.
- Generacion de codigo, con rendimiento medido especificamente en prompts de codigo (163,2 tok/s).
- Matematicas en modo greedy (253,6 tok/s).
- Multilingue: se reportan velocidades en chino (95,8 tok/s) y frances (108,5 tok/s); la lista oficial de idiomas no esta disponible.
- Copia n-gram para respuestas que repiten texto del prompt (por ejemplo, devolver un fichero editado), hasta 345,6 tok/s en greedy.
- API compatible con OpenAI y Anthropic a traves de NInfer, lo que permite conectar Claude Code, Codex, Cursor, Cline y herramientas similares.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base y de la API del motor).

## Casos de uso

- Asistente de programacion local sobre V100: el artefacto alcanza 163,2 tok/s en codigo y expone API compatible con OpenAI y Anthropic, por lo que Cursor, Cline o Claude Code pueden apuntar a la GPU propia sin depender de servicios en la nube.
- Analisis de repositorios completos: con 1M de tokens de contexto y prefill de 1.269-1.342 tok/s a 285K tokens, es viable cargar un arbol de codigo extenso y hacer preguntas sobre el sin trocear.
- Procesamiento de documentos largos con imagenes: la torre de vision codifica imagenes en unos 0,3 s usando unos pocos cientos de MiB de VRAM temporales, lo que permite extraer informacion de PDF escaneados o capturas dentro de un mismo contexto largo.
- Analisis de video: al aceptar video como entrada y mantener el coste de texto intacto, sirve para resumir o buscar eventos en grabaciones, aunque la model card no detalla limites de duracion o resolucion.
- Razonamiento matematico por lotes en modo greedy: los 253,6 tok/s en matematicas greedy lo hacen adecuado para generar soluciones verificables en pipelines offline.
- Edicion de ficheros y refactorizacion con copia n-gram: cuando la respuesta reproduce texto del prompt, la decodificacion sube a 345,6 tok/s, lo que acelera tareas de devolver un fichero modificado.
- Despliegue en infraestructura legacy: organizaciones con Tesla V100 32 GB pueden servir un MoE multimodal de 35B con contexto de 1M sin adquirir GPUs nuevas, siempre que compilen NInfer desde fuente.
- Recuperacion de informacion en contextos masivos (needle in a haystack): util para auditoria documental o busqueda de clausulas concretas en corpus de cientos de miles de tokens.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de inferencia en una Tesla V100 32 GB a 200 W:

| Metrica | Valor |
|---|---|
| Decodificacion, codigo (DFlash2 + MTP) | 163,2 tok/s |
| Decodificacion, modo pensamiento a temperatura 0,6 | 163,1 tok/s |
| Decodificacion, matematicas greedy | 253,6 tok/s |
| Decodificacion, relato | 105,2 tok/s |
| Decodificacion, chino | 95,8 tok/s |
| Decodificacion, frances | 108,5 tok/s |
| Decodificacion con MTP solo, codigo | 139,7 tok/s |
| Decodificacion con MTP solo, relato | 110,0 tok/s |
| Copia n-gram, greedy | 345,6 tok/s |
| Media DFlash2 + MTP frente a la mejor cifra single-card reportada (llama.cpp, 103,8 tok/s) | 1,19x |
| Prefill a 285K tokens | 1.269-1.342 tok/s |
| Prefill a 840K tokens (build anterior) | 842 tok/s |
| Codificacion de imagen | aproximadamente 0,3 s por imagen |
| Needle in a haystack | encontrado a 251K y 840K tokens |

## Requisitos de hardware

- VRAM: una unica Tesla V100 de 32 GB (`sm_70`, Linux) es suficiente para el modelo completo, el drafter MTP, la torre de vision y el contexto de 1M tokens.
- RAM de host: aproximadamente 32 GiB libres; la torre de vision reside en RAM de host y solo toma unos pocos cientos de MiB de VRAM mientras codifica.
- GPU recomendadas: Tesla V100 32 GB (probada y objetivo de esta build). El motor NInfer-3090 esta construido y ajustado para RTX 3090 y V100 32 GB, pero la RTX 3090 no se ha ejecutado con este artefacto concreto.
- GPU de consumo: no hay datos de ejecucion en GPUs consumer para este artefacto; la V100 es el unico hardware validado.
- Almacenamiento: repositorio de 68,8 GB, mas el volumen n-gram de 21,8 GB para la capa engram.
- Despliegue: exclusivamente NInfer-3090, compilado desde fuente. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers. Ofrece APIs compatibles con OpenAI y Anthropic.
- Latencia y throughput: ver la tabla de benchmarks; el prefill a 285K tokens ronda 1.300 tok/s y la decodificacion entre 95 y 253 tok/s segun tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 1M (segun esta build) | Transformers / safetensors (no detallado) | no disponible en la informacion | Hugging Face |
| Qwen4-35B-A3B Q8_0 GGUF (Unsloth) | 35B totales, ~3B activos | 1M | GGUF, llama.cpp | no disponible en la informacion | Hugging Face |
| WarlaxZ/Qwen4-35B-A3B-NInfer-V100 | 35B totales, ~3B activos | 1.048.576 | `.ninfer`, NInfer-3090 | Apache 2.0 | Hugging Face |

Frente al GGUF de Unsloth ejecutado en llama.cpp, la model card reporta una mejora media de 1,19x en decodificacion (DFlash2 + MTP frente a 103,8 tok/s de llama.cpp en V100 32 GB). No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de NInfer-3090: el formato `.ninfer` no es estandar y no funciona con vLLM, llama.cpp, Ollama, TGI ni Transformers; hay que compilar el motor desde fuente.
- Hardware validado muy restringido: solo Tesla V100 32 GB con `sm_70` en Linux; la RTX 3090 no se ha probado con este artefacto.
- Requiere aproximadamente 32 GiB de RAM de host libres ademas de la VRAM.
- La cuantizacion Q8_0 con redondeo a BF16 de 354 millones de valores (en torno al 1% del modelo) introduce una perdida pequena pero no nula frente al modelo base en precision completa.
- No se publican benchmarks academicos (MMLU, HumanEval, GSM8K), por lo que la calidad frente a otros modelos no esta cuantificada en la informacion disponible.
- La lista oficial de idiomas soportados no esta disponible; solo hay mediciones de velocidad en chino y frances.
- Riesgo de alucinacion no evaluado en la model card; el modo de pensamiento (etiquetas think) y la decodificacion especulativa pueden afectar a la fidelidad en tareas de recuperacion.
- El soporte de tool calling no se documenta explicitamente; si se necesita, debe verificarse contra el modelo base y la API del motor.
- La licencia Apache 2.0 se aplica al artefacto publicado, pero la model card no aclara las condiciones del modelo base Qwen4-35B-A3B; conviene verificar la licencia del base antes de uso comercial.
- El repositorio ocupa 68,8 GB y la tabla n-gram anade 21,8 GB, lo que exige planificacion de almacenamiento.
- El artefacto se actualizo por ultima vez el 14 de diciembre de 2026; el mantenimiento activo esta en el repositorio GitHub del motor, no en el propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-NInfer-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer-3090 (GitHub): https://github.com/ashalliants/ninfer-3090
- Guia para Tesla V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Issues del motor: https://github.com/ashalliants/ninfer-3090/issues
- Releases del motor: https://github.com/ashalliants/ninfer-3090/releases/latest
- Licencia del motor: https://github.com/ashalliants/ninfer-3090/blob/master/LICENSE
