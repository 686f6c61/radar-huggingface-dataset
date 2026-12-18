# WarlaxZ/Qwen4-35B-A3B-NInfer-V100

## Resumen

WarlaxZ/Qwen4-35B-A3B-NInfer-V100 es una conversión del modelo Qwen4-35B-A3B de Qwen (35.000 millones de parámetros totales, unos 3.000 millones activos por token, arquitectura MoE) a un contenedor propietario `.ninfer` pensado para el motor de inferencia NInfer-3090. El artefacto parte del GGUF Q8_0 publicado por Unsloth y reescribe los pesos para ejecutarse en una única Tesla V100 de 32 GB (`sm_70`, Linux, compilado desde código fuente) con unos 32 GiB de RAM de host libre. No es un checkpoint de Transformers, ni un Safetensors, ni un GGUF estándar: requiere los ejecutables de NInfer.

La relevancia de esta ficha es doble. Por un lado, demuestra que un MoE multimodal de 35B con ventana de 1.048.576 tokens puede caber y decodificar a velocidad útil en una GPU de datacenter de generación anterior (V100) gracias a la combinación de atención lineal Gated DeltaNet, atención dispersa QSA, decodificación especulativa con el drafter MTP del propio modelo y un drafter adicional DFlash2. Por otro, es un caso claro de artefacto de nicho: la licencia Apache 2.0 cubre los pesos, pero la portabilidad está atada a un motor concreto y a dos tarjetas soportadas (RTX 3090 y Tesla V100 32 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: bloques Gated DeltaNet (atención lineal) y QSA (atención dispersa sobre bloques KV seleccionados), con hyper-connections; torre de visión Qwen3.5 y drafter MTP (NextN) de una capa |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (bloques de expertos, proyecciones de atención y GDN, shared experts, embeddings y cabeza de salida); BF16 para tensores pequeños (~354M valores, ~1% del modelo), drafter MTP y torre de visión |
| Idiomas soportados | No disponible en la información proporcionada; la model card menciona pruebas en inglés, chino y francés |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (no es Transformers, ni Safetensors, ni GGUF estándar); tabla engram en un volumen separado de 21,8 GB |
| Tamano del repo | 68,8 GB |
| Hidden size | 2048 |
| Vocabulario | 248.320 tokens |
| Bloques | 40 (tres bloques Gated DeltaNet por cada bloque QSA), cuatro hyper-connection streams |
| Expertos | 256 expertos enrutados (intermedio 512), top-8, más un experto compartido |
| Torres adicionales | Torre de visión Qwen3.5 (27 bloques, ancho 1152, merger 2x2 a 2048); drafter MTP de una capa |

## Arquitectura y entrenamiento

La arquitectura combina atención lineal Gated DeltaNet con atención dispersa QSA en una proporción de tres bloques GDN por cada bloque QSA. QSA lee el equivalente a 2.048 tokens de bloques KV seleccionados, lo que permite sostener el contexto de 1M tokens sin que el coste de atención crezca de forma cuadrática. El MoE tiene 256 expertos enrutados con top-8 y un experto compartido, y el modelo incorpora además una capa de per-layer-embedding (engram) cuya tabla de n-gramas se distribuye como volumen separado de 21,8 GB. La torre de visión es de la familia Qwen3.5 (27 bloques de ancho 1152 con merger 2x2 a 2048) y el drafter MTP (NextN) de una capa sirve para decodificación especulativa.

La conversión parte de `Qwen4-35B-A3B-Q8_0-0000{1,2}-of-00002.gguf` de Unsloth: los expertos enrutados, las proyecciones de atención y GDN, los expertos compartidos, el embedding de tokens y la cabeza de salida conservan sus bloques Q8_0 byte a byte, y los expertos de cada capa se reorganizan en un banco de registros por experto (`ggml_rec_q8_0_q8_0`) para que cada experto sea un rango contiguo de bytes. Los tensores pequeños que el motor lee en BF16 (mixers de hyper-connection, proyecciones alpha y beta de GDN, routers, proyecciones key y value del engram e indexador QSA; 354M valores, ~1% del modelo) se redondean una sola vez de Q8_0 a BF16. El drafter MTP conserva sus expertos en Q8_0 y lee sus matrices en BF16 (49M valores redondeados). La torre de visión proviene de `mmproj-BF16.gguf` y mantiene todos sus valores en BF16. El tokenizador y la plantilla de chat vienen del GGUF; el tokenizador se verificó contra el `tokenizer.json` de Qwen y resultó idéntico.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO, porque la información proporcionada solo describe la conversión, no el entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Razonamiento con modo de pensamiento (la model card reporta 163,1 tok/s "while thinking" a temperatura 0,6).
- Generación de código: 163,2 tok/s en prompts de código y 253,6 tok/s en matemáticas greedy.
- Matemáticas: 253,6 tok/s en modo greedy.
- Entrada multimodal de imagen y vídeo (pipeline `image-text-to-text`); la torre de visión codifica una imagen en unos 0,3 s y reside en RAM de host, tomando unos cientos de MiB de VRAM solo durante la codificación.
- Multilingüe: la model card reporta velocidades en chino (95,8 tok/s) y francés (108,5 tok/s), además de inglés.
- Decodificación especulativa con el drafter MTP del propio modelo y con DFlash2 de RadixArk; también copias n-gram cuando la respuesta repite texto presente en la petición (hasta 345,6 tok/s en modo greedy).
- No se menciona soporte de tool calling ni function calling en la información proporcionada.
- No se menciona soporte explícito de agentes o razonamiento multi-paso más allá del modo de pensamiento y la decodificación especulativa.
- Recuperación en contexto largo: la model card reporta needle encontrado a 251K y 840K tokens.

## Casos de uso

- Atención al cliente automatizada con conversaciones largas: el modelo sostiene hasta 1M tokens de contexto, por lo que puede arrastrar historiales extensos, documentación de producto y transcripciones sin truncar. La decodificación a 95-110 tok/s en prompts conversacionales permite respuestas interactivas en una sola V100.
- Generación de código en producción: con 163,2 tok/s en prompts de código y soporte de decodificación especulativa DFlash2 + MTP, es adecuado para asistentes de código integrados en IDE (la model card menciona compatibilidad con APIs OpenAI y Anthropic drop-in para Claude Code, Codex, Cursor y Cline) apuntando a una GPU propia.
- Edición y refactorización de ficheros largos: cuando la respuesta repite texto presente en la petición (devolver un fichero editado), las copias n-gram llevan la decodificación a 345,6 tok/s en greedy, lo que reduce la latencia en tareas de diff y reescritura.
- Análisis de documentos extensos con recuperación: el contexto de 1M tokens con needle a 251K y 840K permite resumir, extraer y responder preguntas sobre contratos, informes o bases de conocimiento de cientos de miles de tokens en una sola pasada.
- Procesamiento de imagen y vídeo en pipelines de análisis: la torre de visión codifica imágenes en ~0,3 s sin penalizar la decodificación de texto, lo que sirve para etiquetado de imágenes, descripción de vídeo o extracción de información de capturas y documentos escaneados.
- Despliegue en infraestructura existente de V100: organizaciones con Tesla V100 32 GB en datacenter pueden reutilizar hardware de generación anterior para servir un modelo de 35B MoE con contexto de 1M, con prefill de 1.269-1.342 tok/s a 285K tokens y 842 tok/s a 840K.
- Investigación en decodificación especulativa: el artefacto incluye drafter MTP y admite DFlash2, lo que lo convierte en una plataforma para medir ganancias de speculative decoding sobre MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia en una Tesla V100 32 GB a 200 W:

| Escenario | Velocidad (tok/s) | Notas |
|---|---:|---|
| Código (DFlash2 + MTP) | 163,2 | Un stream, temperatura 0,6 |
| Razonamiento "thinking" (DFlash2 + MTP) | 163,1 | Temperatura 0,6 |
| Matemáticas greedy (DFlash2 + MTP) | 253,6 | Modo greedy |
| Historia (DFlash2 + MTP) | 105,2 | Un stream |
| Chino (DFlash2 + MTP) | 95,8 | Un stream |
| Francés (DFlash2 + MTP) | 108,5 | Un stream |
| Código (solo MTP) | 139,7 | Un stream |
| Historia (solo MTP) | 110,0 | Un stream |
| Copia n-gram (greedy) | 345,6 | Respuesta que repite texto de la petición |
| Media DFlash2 + MTP vs. mejor cifra single-card reportada (llama.cpp, 103,8 tok/s) | 1,19x | Sobre cinco prompts |
| Prefill a 285K tokens | 1.269-1.342 | Tokens/s |
| Prefill a 840K tokens | 842 | Medido en una build anterior |

## Requisitos de hardware

- VRAM: el artefacto está dimensionado para una única Tesla V100 de 32 GB (`sm_70`), con unos 32 GiB de RAM de host libre. El tamaño del repo es de 68,8 GB, de los cuales la tabla engram ocupa un volumen separado de 21,8 GB.
- GPU recomendadas: Tesla V100 32 GB (soportada y probada); RTX 3090 es la otra tarjeta soportada por el motor NInfer-3090, pero la model card indica explícitamente que no se ha ejecutado con este artefacto.
- Consumer GPU: la model card no reporta ejecución en GPUs de consumo distintas de la RTX 3090; no hay datos para RTX 4090 u otras.
- Despliegue: exclusivamente mediante NInfer-3090 (motor C++/CUDA desde cero), compilado desde código fuente en Linux. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque el formato `.ninfer` es propietario. NInfer expone APIs drop-in de OpenAI y Anthropic.
- Latencia y throughput: ver la tabla de benchmarks; la codificación de una imagen tarda unos 0,3 s y la torre de visión no degrada la decodificación de texto (medida igual con y sin ella).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarlaxZ/Qwen4-35B-A3B-NInfer-V100 | 35B totales, ~3B activos | 1.048.576 | `.ninfer` / NInfer-3090 | Apache 2.0 | Hugging Face (5.547 descargas, 2 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible en la información | Checkpoint de Transformers | Apache 2.0 (según el artefacto derivado) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (Q8_0) | 35B totales, ~3B activos | No disponible en la información | GGUF / llama.cpp y derivados | Apache 2.0 (según el artefacto derivado) | Hugging Face |

La comparativa de rendimiento disponible se limita a la cifra de llama.cpp en V100 32 GB (103,8 tok/s como mejor resultado single-card reportado) frente a la media de 1,19x de DFlash2 + MTP en este artefacto. No hay datos de benchmarks de calidad para comparar.

## Limitaciones y advertencias

- Portabilidad muy restringida: el formato `.ninfer` solo lo lee NInfer-3090; no se puede cargar en Transformers, llama.cpp, vLLM, Ollama ni TGI.
- Hardware restringido: solo Tesla V100 32 GB está probada con este artefacto; la RTX 3090, aunque soportada por el motor, no se ha ejecutado con él. Requiere Linux y compilación desde código fuente.
- Dependencia de un proyecto pequeño: el motor y el conversor se mantienen en `ashalliants/ninfer-3090`, con 2 likes y 5.547 descargas en el artefacto; el soporte y la evolución dependen de ese repositorio.
- La tabla engram se distribuye como volumen separado de 21,8 GB vinculado por un volume id; perder o desalinear ese volumen invalida el artefacto.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni tasas de alucinación en la información disponible; el modo de pensamiento y el contexto de 1M no garantizan fidelidad factual.
- Idiomas: la model card solo reporta pruebas en inglés, chino y francés; el resto de idiomas no está evaluado.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial de los pesos, pero el uso en producción queda condicionado por la madurez y el soporte del motor NInfer, no por la licencia.
- Los datos de velocidad se midieron a 200 W y en un único stream; el throughput con lotes grandes no se reporta.
- La cifra de prefill a 840K tokens (842 tok/s) procede de una build anterior, no de la versión actual del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-NInfer-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer-3090 (GitHub): https://github.com/ashalliants/ninfer-3090
- Guía de V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Issues del motor: https://github.com/ashalliants/ninfer-3090/issues
- Releases: https://github.com/ashalliants/ninfer-3090/releases/latest
- Licencia del motor: https://github.com/ashalliants/ninfer-3090/blob/master/LICENSE
