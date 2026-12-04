# WarlaxZ/Qwen4-35B-A3B-NInfer-V100

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta ficha concreta, publicada por el usuario WarlaxZ, no es el checkpoint original sino una conversion del modelo a un contenedor propietario `.ninfer` para el motor de inferencia NInfer-3090, un engine C++/CUDA escrito desde cero y optimizado especificamente para la Tesla V100 32 GB y la RTX 3090.

El artefacto parte del GGUF Q8_0 de Unsloth e incorpora tanto el drafter MTP (NextN) como la torre de vision del modelo, lo que permite inferencia multimodal (texto, imagen y video) en una unica GPU de 32 GB. La propuesta principal es ejecutar el modelo completo con su ventana de contexto de 1.048.576 tokens en una Tesla V100, algo que en la practica ningun otro stack de inferencia consigue con este tamano de modelo y esta generacion de hardware.

La relevancia actual radica en el rendimiento medido: 139,4 tok/s en generacion de codigo y 135,6 tok/s en modo razonamiento a 200 W, con prefill de 1.140 tok/s a 251K tokens de contexto. Es un artefacto de nicho, ligado a un motor concreto y a un hardware concreto, pero demuestra que la inferencia de modelos MoE de 35B con contexto de un millon de tokens es viable en GPUs de数据中心 de generacion anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet (atencion lineal) + QSA (atencion dispersa por bloques KV), con hyper-connections |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones por token (top 8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, proyecciones de atencion y GDN, expertos compartidos, embedding y head); BF16 para tensores pequenos (~1% del modelo, 354M valores) y torre de vision |
| Idiomas soportados | No disponible (la model card menciona pruebas en chino y frances, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor propietario del motor NInfer), derivado de GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer hibrida con 40 bloques: por cada bloque QSA (atencion dispersa que lee el equivalente a 2.048 tokens de bloques KV seleccionados) hay tres bloques Gated DeltaNet de atencion lineal, con cuatro flujos de hyper-connection. La capa MoE contiene 256 expertos enrutados con dimension intermedia 512, top-8 por token, mas un experto compartido. El tamano oculto es 2048 y el vocabulario de 248.320 tokens. Incluye ademas una capa de per-layer-embedding (engram) cuya tabla de n-gramas constituye un volumen separado de 21,8 GB.

La conversion realizada por WarlaxZ preserva los bloques Q8_0 byte a byte para los pesos principales y redondea una sola vez a BF16 los tensores pequenos que el motor lee en ese formato (mixers de hyper-connection, proyecciones alpha y beta de GDN, routers, proyecciones key/value del engram y el indexador QSA). El drafter MTP (NextN) de una capa se conserva con sus expertos en Q8_0 y matrices en BF16, y la torre de vision (familia Qwen3.5, 27 bloques de anchura 1152 con merger 2x2 a 2048) se mantiene integra en BF16. El tokenizer y la plantilla de chat provienen del GGUF y fueron verificados contra el `tokenizer.json` oficial de Qwen, resultando identicos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo thinking (la model card reporta 135,6 tok/s durante el razonamiento).
- Generacion de codigo (139,4 tok/s medidos en tareas de codigo).
- Comprension de imagenes: la torre de vision codifica una imagen en aproximadamente 0,3 s.
- Comprension de video (el pipeline declarado es image-text-to-text y la model card indica soporte de video).
- Capacidades multilingues: se reportan velocidades en chino (103,7 tok/s) y frances (111,8 tok/s), lo que confirma soporte de al menos estos idiomas ademas del ingles.
- Decodificacion especulativa mediante drafter MTP (NextN) de una capa, integrada en el motor.
- Recuperacion en contexto largo: needle encontrado a 251K y 840K tokens.
- APIs compatibles con OpenAI y Anthropic a traves del motor NInfer, lo que habilita integracion con Claude Code, Codex, Cursor y Cline.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas sobre el, sin necesidad de chunking ni RAG. La velocidad de prefill (1.140 tok/s a 251K) hace viable cargar el contexto en minutos.
- Asistente de codigo en local: integrado via API compatible con OpenAI, puede conectarse a Cursor o Cline apuntando a una unica Tesla V100, con 139,4 tok/s de generacion, suficiente para autocompletado y refactorizacion interactiva.
- Procesamiento de documentacion tecnica extensa: contratos, manuales o papers de cientos de miles de tokens, con recuperacion fiable de detalles (needle a 840K tokens verificado).
- Analisis de imagenes y video en pipelines de inspeccion: la torre de vision se carga en RAM del host y solo usa unos cientos de MiB de VRAM durante la codificacion, por lo que el coste en latencia de texto es nulo.
- Atencion al cliente multilingue: conversaciones multi-turno en chino, frances e ingles con contexto largo para historial completo de cliente.
- Investigacion sobre atencion lineal y modelos hibridos: el artefacto permite reproducir mediciones de throughput y latencia en hardware V100 para estudiar el comportamiento de Gated DeltaNet + QSA a escala.
- Despliegue en entornos con GPUs de generacion anterior: organizaciones con V100 en desuso pueden servir un modelo de 35B multimodal sin migrar a H100.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de inferencia del artefacto, no benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de calidad en la informacion disponible.

| Metrica | Valor |
|---|---|
| Generacion en codigo (1 stream, MTP, 200 W) | 139,4 tok/s |
| Generacion en relato | 109,8 tok/s |
| Generacion en chino | 103,7 tok/s |
| Generacion en frances | 111,8 tok/s |
| Generacion en modo thinking | 135,6 tok/s |
| Prefill a 251K tokens | 1.140 tok/s |
| Prefill a 840K tokens | 842 tok/s |
| Codificacion de imagen | ~0,3 s por imagen |
| Needle-in-a-haystack | Encontrado a 251K y 840K tokens |
| Contexto maximo en una V100 32 GB | 1.048.576 tokens |

## Requisitos de hardware

- VRAM: 32 GB es suficiente para el modelo completo con contexto de 1M tokens en una Tesla V100 32 GB.
- GPU validada: Tesla V100 32 GB (`sm_70`, Linux, compilada desde fuente). La RTX 3090 no ha sido probada con este artefacto segun la model card.
- RAM del host: aproximadamente 32 GiB libres (la torre de vision reside en RAM del host).
- Almacenamiento: los pesos ocupan unos 39,5 GB (32 GB + 7,48 GB en dos ficheros) y el volumen de n-gramas 21,8 GB; la model card recomienda mantener el volumen n-gram en NVMe porque se lee en cada prompt.
- Motor de despliegue: exclusivamente NInfer-3090 (C++/CUDA), con APIs compatibles OpenAI y Anthropic. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Consumo: mediciones a 200 W de la V100.
- Latencia y throughput: ver tabla de benchmarks (139,4 tok/s en codigo, 1.140 tok/s de prefill a 251K).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (NInfer, este artefacto) | 35B | ~3B | 1.048.576 | Apache 2.0 | `.ninfer` / NInfer |
| Qwen4-35B-A3B (GGUF Q8_0 de Unsloth) | 35B | ~3B | No disponible | Apache 2.0 | GGUF / llama.cpp y derivados |
| Qwen4-35B-A3B (checkpoint original) | 35B | ~3B | No disponible | Apache 2.0 | Safetensors / Transformers |

La comparativa se limita al mismo modelo en distintos formatos, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. No disponible para alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Artefacto de nicho: solo funciona con el motor NInfer-3090 y solo se ha validado en Tesla V100 32 GB; no es un checkpoint de Transformers, Safetensors ni GGUF.
- La RTX 3090 no ha sido probada con este artefacto, pese a que el motor se denomine "3090".
- El volumen de n-gramas (21,8 GB) se lee en cada prompt; sin NVMe la latencia de carga puede degradarse notablemente.
- La cuantizacion Q8_0 con redondeo a BF16 de ~1% de los tensores puede introducir diferencias respecto al modelo original, aunque la model card no cuantifica el impacto.
- No se declara lista de idiomas soportados; las pruebas se limitan a chino, frances e ingles.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor NInfer (con su propia licencia en el repositorio de GitHub) debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- El artefacto se creo el 2026-12-04, fecha que debe tratarse con cautela por posible desfase en los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/WarlaxZ/Qwen4-35B-A3B-NInfer-V100
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor NInfer-3090 (GitHub): https://github.com/ashalliants/ninfer-3090
- Guia de compilacion para V100: https://github.com/ashalliants/ninfer-3090/blob/master/docs/tesla-v100.md
- Issues del motor: https://github.com/ashalliants/ninfer-3090/issues
- Releases: https://github.com/ashalliants/ninfer-3090/releases/latest
