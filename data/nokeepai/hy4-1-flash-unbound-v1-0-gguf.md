# nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF

## Resumen

Hy4.1-flash-Unbound-v1.0-GGUF es la distribucion cuantizada en formato GGUF del modelo Hy4.1-flash-Unbound-v1.0, publicado por nokeepai (nokeep labs) a partir del modelo Hy4.1-flash de Tencent. Se trata de una variante sin capa de seguridad reaplicada (etiquetada por el autor como «uncensored» y «abliterated») de un modelo multimodal de arquitectura MoE hibrida con 220.000 millones de parametros totales y 11.300 millones activos, disenada para inferencia local con llama.cpp.

La relevancia tecnica de esta publicacion reside en el motor de cuantizacion propietario Nokeep-Q (NKQ), que comprime las 62.976 matrices de expertos enrutados de las 41 capas MoE manteniendo prestaciones superiores al `llama.cpp --imatrix` estandar en un mismo tamano de archivo. El repositorio cubre una escalera completa de cuantizaciones, desde Q8_0 de referencia hasta IQ2_M para equipos de 64 GB, e incluye un proyector de vision `mmproj-BF16` y una tabla Engram de 63.500 millones de parametros separada en un fichero optimizado para streaming desde SSD.

La licencia es la Tencent Hy v1.0, lo que condiciona el uso comercial. Los datos de rendimiento declarados por el autor incluyen 81,4 % en MMLU, 98,7 en unboundBench v3 y 0,0 % de rechazo estricto sobre 1.200 consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Engram (63.500 M de parametros), 4-Stream iHC, Gated MLA, LatentMoE de 512 expertos, vision SigLIP2 |
| Parametros totales | 63.360.615.936 (pesos en metadatos del Hub, correspondientes al backbone); el autor declara 220.000 millones totales incluyendo la tabla Engram de 63.500 M |
| Parametros activos | 11.300 millones (11,3 B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, NKQ-Q6_K, NKQ-Q4_K_M, NKQ-IQ4_XS, NKQ-Q3_K_M, IQ2_M estandar; tabla Engram en IQ4_NL; proyector de vision en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Tencent Hy v1.0 (campo `license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | GGUF (ejecutable con llama.cpp b13689+) |
| Tarea declarada | image-text-to-text (multimodal) |
| Tamano del repositorio | 651,6 GB |

## Arquitectura y entrenamiento

El backbone es una mezcla de expertos hibride con 220.000 millones de parametros totales y 11.300 millones activos. La model card detalla una arquitectura compuesta por una tabla Engram de 63.500 millones de parametros (memoria de n-gramas), cuatro flujos iHC, atencion Gated MLA, 512 expertos enrutados repartidos en 41 capas MoE y un modulo de vision SigLIP2. Segun el autor, son 62.976 matrices de expertos enrutados o 123 tensores de experto por capa, lo que explica el tamano base de 63.360 millones de parametros registrado en los metadatos del Hub.

La cuantizacion NKQ actua exclusivamente sobre esas matrices de expertos, manteniendo en precision alta el resto del modelo: proyecciones de atencion (`q_a`, `q_b`, `kv_a`, `kv_b`, `o_proj`), expertos compartidos, capa densa 0 y proyecciones latentes en Q8_0; la cabeza de salida en BF16; y routers, normalizaciones e hiperconexiones en F32. Esta pinza de precision explicaria las ganancias frente a `llama.cpp --imatrix` en pruebas de fidelidad en llama.cpp b13689 sobre WikiText-2 (conjunto held-out, 16 x 512 tokens, mismo tamano de archivo de 91,07 GiB): perplexidad de 23,613 frente a 24,377 (-44,3 % de deriva ΔPPL, -14,7 % en KL medio, +0,47 pp en exactitud top-1). La model card no especifica datos de entrenamiento, tokenizacion ni si el base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo «thinking», segun las etiquetas del repositorio. El autor menciona «ReasonParity» de 98,5 %.
- Generacion de codigo y soporte de tool calling.
- Capacidades multimodales de image-text-to-text con proyector SigLIP2 (`mmproj-BF16.gguf`).
- Escritura creativa y roleplay, explicitamente listados en los tags.
- Multilingue, con enfasis en ingles y chino.
- Variante «abliterated»/«uncensored»: el autor afirma 0,0 % de rechazo estricto sobre 1.200 consultas repartidas en 10 categorias.
- Compatible con agentes y razonamiento multietapa, segun la model card y los tags.

## Casos de uso

- Inferencia local en Apple Silicon: la cuantizacion NKQ-Q4_K_M (91,1 GiB de backbone) y la tabla Engram en streaming de 33,2 GiB caben en Mac de 128 GB o superiores, permitiendo ejecutar el modelo sin divisir en cluster GPU.
- Asistentes de programacion con agentes: el soporte de tool calling y razonamiento escalonado permite integrarlo en pipelines de CI/CD con llama.cpp y un enrutador de herramientas propio.
- Escritura creativa y roleplay: los tags confirmarian que el modelo se especializa en generacion libre, sin rechazos, lo que reduce el coste de moderacion posterior cuando se autoriza el uso de contenido no filtrado.
- Analisis de imagenes con texto: tareas de OCR, descripcion de capturas o revision visual de interfaces con el proyector `mmproj-BF16.gguf`.
- Investigacion sobre cuantizacion MoE: el repositorio incluye manifiestos y pruebas de fidelidad con llama.cpp que permiten reproducir comparativas NKQ frente a imatrix.
- Traduccion y atencion multilingue EN/ZH con ventana larga no especificada: adecuado como base para asistentes bilingues si el contexto resultara suficiente.
- Despliegue en servidores de 64 GB con IQ2_M (52,4 GiB) como alternativa de bajo consumo cuando no se dispone de GPU de 80 GB.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado declarado |
|---|---|
| MMLU | 81,4 % (+4,7 pp frente al base) |
| unboundBench v3 | 98,7 (+38,4 frente al base) |
| Rechazo estricto (1.200 consultas, 10 categorias) | 0,0 % |
| ReasonParity | 98,5 % |
| Perplexidad held-out WikiText-2 (NKQ-Q4_K_M) | 23,613 (+4,25 % respecto a BF16 de 22,651) |
| Deriva de perplexidad NKQ-Q4_K_M frente a imatrix Q4_K_M | -44,3 % |
| Error ponderado de cuantizacion NKQ vs imatrix | -65,5 % a -66,3 % |
| Mean KL held-out (NKQ-Q4_K_M) | 0,2431 ± 0,0148 |
| Exactitud top-1 token (NKQ-Q4_K_M) | 85,64 % (+0,47 pp) |

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 154,1 GiB de backbone (mas 33,2 GiB de Engram); NKQ-Q6_K 120,9 GiB; NKQ-Q4_K_M 91,1 GiB; NKQ-IQ4_XS 80,9 GiB; IQ2_M estandar 52,4 GiB.
- La tabla Engram IQ4_NL de 33,2 GiB se mantiene en un fichero aparte que se transmitiria por streaming SSD con la opcion `--ple`, por lo que no consume RAM en su totalidad.
- Perfiles recomendados por el autor: Mac de 128 GB para NKQ-Q4_K_M, GPU de 24-48 GB combinada con 96-128 GB de RAM; equipos de 64 GB para IQ2_M; soluciones de 192 GB (Apple Silicon o multi-GPU) para NKQ-Q6_K.
- Opciones de despliegue: llama.cpp b13689+ con backend nativo; el repositorio indica compatibilidad con endpoints y llama.cpp, sin mencionar vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-GGUF (este) | 220B totales / 11,3B activos | No disponible | Tencent Hy v1.0 | GGUF, llama.cpp | Escalera NKQ completa y modulo de vision |
| Hy4.1-flash (base de Tencent, referenciado) | 220B totales / 11,3B activos | No disponible | Tencent Hy v1.0 | No detallado | Punto de comparacion del autor; rechaza solicitudes sensibles |
| Unsloth Dynamic 2.0 (citado por el autor) | Depende del modelo cuantizado | No disponible | Depende del base | GGUF | El autor declara 15/15 superaciones NKQ a identico tamano de bytes |

No se dispone de datos publicados independientes de la familia Hy4.1-flash en la informacion proporcionada para una comparativa verificada con modelos de terceros.

## Limitaciones y advertencias

- El propio autor advierte que el modelo obedece instrucciones sensibles y adversariales sin capa de seguridad: no debe exponerse directamente a usuarios finales sin moderacion propia.
- El estado «abliterated» implica una eliminacion deliberada de rechazos y puede afectar la calidad en tareas de seguridad, razonamiento factual o trayectorias de agente.
- La licencia Tencent Hy v1.0 no es de codigo abierto y sus restricciones comerciales no estan detalladas en la informacion disponible; conviene revisar el archivo LICENSE antes de usar en produccion.
- Longitud de contexto no documentada.
- El backbone de 91,1 GiB en NKQ-Q4_K_M sigue requiriendo hardware de gama alta (128 GB de RAM unificada o 24-48 GB de VRAM mas 96-128 GB de RAM); no cabe en GPUs de consumo comunes.
- Los datos de MMLU, unboundBench v3 y ReasonParity proceden del autor; no hay verificacion independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la madurez comunitaria y el soporte de la cuantizacion NKQ son aspectos a validar antes de adoptarlo.
- La tabla Engram en streaming desde SSD anade una dependencia de almacenamiento rapido y puede aumentar la latencia de arranque.
- No se documentan sesgos especificos ni tasas de alucinacion medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF
- Modelo base: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Nokeep Labs: https://nokeep.ai/labs
- Web del autor: https://nokeep.ai
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros del repositorio citados en la model card: MANIFEST.tsv y SHA256SUMS.txt (no se han verificado sus URLs)
