# seanswlan-io/Qwen4-35B-A3B-Uncensored-UD-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-UD-GGUF es una cuantizacion GGUF en formato Unsloth Dynamic (UD) del modelo Qwen4-35B-A3B Uncensored, publicado por el usuario seanswlan-io. El modelo base es una version "abliterated" de Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales con 3B activos segun la nomenclatura) a la que OpenUncensored elimino los rechazos mediante ablacion direccional, y sobre la que se ha aplicado la receta de cuantizacion dinamica por tensor de Unsloth con su matriz de importancia.

La relevancia de esta build reside en dos aspectos tecnicos: reduce el drift respecto a la cuantizacion Q4_K_M estandar del mismo modelo (KLD medio de 0,063 frente a 0,110) manteniendo un tamano practicamente identico (36,2 GB), y es compatible tensor a tensor con el paquete HRX-Loom de AMD para Ryzen AI Max+ 395 ("Strix Halo"), lo que permite usar el drafter DFlash2 + MTP, prefill de ~4.200 tok/s y contexto de hasta 1M tokens con pesos sin censura.

El repositorio incluye pesos en dos niveles de cuantizacion (UD-Q4_K_XL y UD-Q6_K_XL), el proyector de vision mmproj en BF16, el drafter MTP en Q8_0, checksums y scripts de evaluacion. El pipeline declarado es image-text-to-text y el idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub; la nomenclatura del modelo indica 35B-A3B) |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens en Loom (se verifica un prompt de 1.000.047 tokens); 262K en la build Loom de referencia; configurable en llama.cpp (ejemplo con -c 65536) |
| Tipos de cuantizacion | UD-Q4_K_XL (36,2 GB) y UD-Q6_K_XL (52,3 GB); tabla n-gram en iq4_nl (Q4) o q8_0 (Q6); MTP en Q8_0; mmproj en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, al que se anaden una torre de vision (proyectada mediante mmproj) y una cabeza MTP (Multi-Token Prediction) para decodificacion especulativa. La variante Uncensored de OpenUncensored se obtiene mediante ablacion direccional ("abliterated") para eliminar los rechazos, sin reentrenamiento completo; el autor reporta 0 rechazos en 50 prompts daninos tanto con modo thinking activado como desactivado.

La build de seanswlan-io aplica la receta Unsloth Dynamic por tensor con matriz de importancia sobre los mismos pesos, en lugar de los tipos estandar de llama.cpp usados por el Q4_K_M original. El resultado reduce el KLD medio de 0,110 a 0,063 y eleva la coincidencia del token top-1 con la referencia de 86,5% a 90,2%. La tabla n-gram (`per_layer_token_embd`) no fue editada por OpenUncensored, y el shard 2 de esta build tiene el mismo SHA-256 que el shard 2 de Unsloth, lo que el autor presenta como prueba de que la receta es exacta. La edicion no toca ni la cabeza MTP ni la torre de vision, por lo que el drafter y el proyector de Unsloth se reutilizan sin cambios.

## Capacidades

- Generacion de texto conversacional en ingles con modo thinking (etiquetas think) activable o desactivable.
- Razonamiento multi-paso y resolucion de tareas complejas mediante el modo thinking.
- Generacion de codigo: el autor reporta 92,1% en HumanEval+ con esta build, frente a 90,2% del Q8_0 estandar de ggml-org.
- Vision: entrada de imagenes mediante el proyector mmproj-BF16 (pipeline image-text-to-text).
- Tool calling / function calling: soportado (el autor indica que "tool calls work").
- Decodificacion especulativa MTP + DFlash2: compatible con el drafter MTP en Q8_0 y con el paquete Loom.
- Contexto largo: hasta 1M tokens en Loom; 262K en la build Loom de referencia.
- Comportamiento sin rechazos ("refusal-free"): 0/50 rechazos en prompts daninos segun el autor.
- Multilingue: no disponible; solo ingles declarado.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene 92,1% en HumanEval+ y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests o revisar diffs con contexto de repositorio largo (hasta 1M tokens en Loom).
- Asistente de programacion con contexto de monorepo: gracias a la ventana de hasta 1M tokens en Loom, se pueden cargar ficheros completos y documentacion del proyecto sin truncar, manteniendo coherencia entre modulos.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso (262K-1M tokens) y tool calling para consultar sistemas internos; el modelo no rechaza consultas por contenido sensible, lo que exige filtros externos.
- Analisis de documentos e imagenes: con el proyector mmproj-BF16 se pueden procesar capturas, diagramas o PDFs escaneados junto con texto largo, util en extraccion de datos de formularios o revision de contratos.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de "abliteration" para medir el efecto de la ablacion direccional sobre rechazos, calidad y drift de cuantizacion (el repo incluye scripts y evidencia de KLD).
- Despliegue local en hardware AMD Strix Halo: con el paquete HRX-Loom y esta build se obtiene prefill de ~4.200 tok/s y decode de 98/96/88 tok/s (prompt corto / 32K / 273K) en un Ryzen AI Max+ 395 con 128 GB, adecuado para prototipado y uso personal sin GPU dedicada.
- Generacion aumentada por recuperacion (RAG) con contexto masivo: la ventana de 1M tokens permite insertar corpus completos sin chunking agresivo, reduciendo perdida de informacion en la recuperacion.
- Evaluacion comparativa de cuantizaciones: los scripts y la evidencia de KLD incluidos permiten reproducir la comparativa UD-Q4_K_XL frente a Q4_K_M y Q8_0 en un mismo entorno.

## Benchmarks y rendimiento

| Metrica | OpenUncensored Q4_K_M | Esta build UD-Q4_K_XL |
|---|---|---|
| Tamano | 36,0 GB | 36,2 GB |
| KLD medio vs referencia casi full precision | 0,110 | 0,063 |
| Mismo token top-1 que la referencia | 86,5% | 90,2% |
| Rechazos en 50 prompts daninos (thinking off / on) | 1/50 y 0/50 | 0/50 y 0/50 |
| Carga en loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom | No (otros tipos de tensor) | Si, los 912 tensores coinciden |
| Prefill de prompt de 250K tokens en Strix Halo | 652 tok/s (6,4 min) | 4.191 tok/s (~1 min) |
| Decode en Loom (prompt corto / 32K / 273K) | No medido | 98 / 96 / 88 tok/s |
| Contexto en Loom | 262K | 1M (prompt de 1.000.047 tokens) |
| HumanEval+ | no disponible | 92,1% (frente a 90,2% del Q8_0 estandar) |
| Tamano frente a Q8_0 estandar | no disponible | 13 GB menor y decode 14% mas rapido |

El autor advierte que todas las cifras se midieron en una sola maquina (GMKtec EVO-X2, Ryzen AI Max+ 395, 128 GB, 120 W sostenidos) y que son evidencia para ese entorno, no una reclamacion de leaderboard. El drift de UD-Q6_K_XL es de 0,045, con decode ~25% mas lento en maquinas limitadas por ancho de banda.

## Requisitos de hardware

- VRAM/RAM para inferencia: 36,2 GB para UD-Q4_K_XL y 52,3 GB para UD-Q6_K_XL, mas el espacio de contexto (KV cache) y ~2,9 GB adicionales si se cargan MTP (2,0 GB) y mmproj (0,9 GB).
- GPU recomendadas: el autor valida en Ryzen AI Max+ 395 con 128 GB (Strix Halo) mediante HRX-Loom. Para llama.cpp, cualquier GPU con suficiente memoria; no se publican mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en GPUs de 48 GB o superiores; en RTX 4090 (24 GB) no cabe UD-Q4_K_XL completo sin offloading a RAM del sistema. No se han publicado pruebas en consumer GPU de 24 GB.
- Opciones de despliegue: HRX-Loom (AMD Strix Halo, con paquete loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom y `--no-verify-parameters`), llama.cpp (llama-server con `--spec-type draft-mtp`, `-ngl 99`, `-fa on`, `--jinja`), y herramientas compatibles con el layout de Unsloth (el arbol de carpetas replica `unsloth/Qwen4-35B-A3B-GGUF`). vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: en Loom sobre Strix Halo, prefill de ~4.200 tok/s con prompt de 250K y decode de 98/96/88 tok/s para prompt corto / 32K / 273K. En llama.cpp, 3,4x mas rapido que Q8_0 estandar en 164 tareas de codigo.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B-Uncensored UD-Q4_K_XL) | 35B-A3B (56,4B en metadatos) | Hasta 1M en Loom | KLD 0,063; HumanEval+ 92,1%; 0/50 rechazos | Apache 2.0 | GGUF en HF, 5.036 descargas |
| OpenUncensored Qwen4-35B-A3B Uncensored Q4_K_M | 35B-A3B | no disponible | KLD 0,110; 86,5% top-1; 1/50 rechazos con thinking off | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B-A3B | no disponible | Referencia de layout; sin edicion uncensored | Apache 2.0 | GGUF en HF |
| ggml-org Q8_0 estandar | 35B-A3B | no disponible | HumanEval+ 90,2%; 13 GB mayor; decode 14% mas lento | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): no rechaza prompts daninos, por lo que requiere filtros de seguridad externos en cualquier despliegue en produccion.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el drift de cuantizacion (KLD 0,063) implica cierta perdida frente a precision casi completa.
- Las mediciones de rendimiento proceden de una unica maquina (Ryzen AI Max+ 395, 128 GB) y no constituyen un benchmark reproducible en otros entornos.
- La integracion con Loom requiere `--no-verify-parameters` porque el paquete fija los hashes de Unsloth; el autor no documenta el impacto de saltarse esa verificacion.
- La edicion no toca la torre de vision ni la cabeza MTP, pero no se han publicado evaluaciones de calidad de vision tras la ablacion.
- El repositorio ocupa 91,4 GB; descargar solo los ficheros necesarios (`UD-Q4_K_XL/*`, `MTP/*`, `mmproj-BF16.gguf`) para evitar consumo innecesario.
- No se documentan pruebas en GPU NVIDIA (A100, H100, RTX 4090); el soporte en esas plataformas via llama.cpp es inferido, no verificado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de proveedores o requisitos regulatorios del despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seanswlan-io/Qwen4-35B-A3B-Uncensored-UD-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Paquete Loom para Strix Halo: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Licencia del modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
