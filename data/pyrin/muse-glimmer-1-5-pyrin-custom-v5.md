# PyRin/muse-glimmer-1.5-pyrin-custom-v5

## Resumen

`muse-glimmer-1.5-pyrin-custom-v5` es una cuantizacion GGUF de precision mixta publicada por el usuario PyRin sobre el modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (27.854.794.240 parametros reales en sus pesos). No es un modelo entrenado desde cero, sino una derivacion: pesos BF16 del modelo base convertidos a GGUF con un esquema de cuantizacion por capa optimizado para caber en 16 GB de VRAM manteniendo una ventana de contexto de 1.048.576 tokens, mas una ablacion selectiva de 66 tensores (`attn_output` y `ffn_down` de las capas 12 a 44) orientada a eliminar rechazos en contenido sensible ("abliterated", "uncensored").

La propuesta tecnica del autor es que un unico modelo de 30B pueda atender un millon de tokens en una GPU consumer Blackwell (RTX 5080, `sm_120a`) con las 13 capas de atencion global (NoPE) residentes en GPU y cero desbordamiento a memoria del host. Para lograrlo distribuye precisiones agresivas (IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS) en capas locales SWA y FFN, mientras protege `attn_k`/`attn_v` en Q8_0 y la ruta global de atencion. El repo ocupa 13.0 GB e incluye el LLM en GGUF (10,220 GiB) y un proyector de vision ViT-G/14 de 50 capas sin podar en Q8_0 (1,914 GiB).

Su relevancia es practica: demuestra un compromiso concreto entre contexto extremo, calidad y presupuesto de VRAM en un modelo de vision-lenguaje de 30B, con cifras de rendimiento publicadas por el autor para 128K, 256K, 512K y 1M. El modelo no tiene descargas ni likes en el momento de la consulta y solo publica idiomas japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atencion hibrida: 13 capas globales NoPE (L3, 7, 11, ..., 51) y 39 capas locales SWA; normalizacion Post-Norm CenteredRMSNorm; vision encoder separado ViT-G/14 de 50 capas en el proyector mmproj |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub); el autor denomina al modelo base "30B" |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), verificado por el autor con configuracion Global NVFP4 KV + SWA Q8_0 |
| Tipos de cuantizacion | GGUF de precision mixta con tipos estandar: Q8_0 (104 tensores), IQ4_XS (21), IQ3_S (78), IQ3_XXS (50), IQ2_S (72), IQ2_XS (10), IQ2_XXS (81); `token_embd.weight` en Q8_0, `output.weight` en Q4_K, 313 tensiones Norm en F32. No usa tipos propietarios Q2_0/Q1_0/PTQ1_0 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`muse-glimmer-1.5-pyrin-custom-v5.gguf`, 10.220 GiB, SHA-256 `04fcc14b...762a7a3d`) + proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (1.914 GiB, SHA-256 `e2f855ee...6d5eecc8`) |

## Arquitectura y entrenamiento

La arquitectura heredada es un transformer de 52 capas que alterna atencion global sin codificacion posicional (NoPE) en 13 capas concretas (L3, L7, L11, ... hasta L51) con atencion de ventana deslizante (SWA) en las otras 39. Las 13 capas globales son las responsables de la recuperacion a largo plazo y por eso el autor las protege con precisiones mas altas: `attn_k` y `attn_v` en Q8_0, `attn_output` en IQ4_XS, `attn_q` en IQ3_S y `attn_gate` en IQ2_S. Ademas incorpora compuertas de atencion (`attn_gate`) y normalizacion Post-Norm basada en `CenteredRMSNorm`, cuyo escalado `D = diag(1 + gamma_post)` se tiene en cuenta en el proceso de ablacion.

No se ha entrenado ningun modelo nuevo en esta publicacion. La cuantizacion se hace desde BF16 mediante un imatrix multi-dominio que cubre las 52 capas y mezcla ingles, japones, codigo, razonamiento y plantillas de chat, con optimizacion Pareto-WCE para pesar los errores por capa; el autor reporta que `token_embd.weight` en Q8_0 presenta un error L2 relativo mediano del 0,537 % y similitud coseno de 0,999986 frente a BF16. El componente de vision es un ViT-G/14 de 50 capas sin poda, exportado en Q8_0 y pensado para ejecutarse en CPU (`--vision-mode cpu`) sin consumir VRAM.

La ablacion ("abliterated") aplica una proyeccion ortogonal del vector de rechazo `r` en el espacio del flujo residual posterior a la normalizacion, con la formula `W' = W - alpha * (D^-1 r) r^T D / ||r||_2^2 * W`, y solo sobre los 66 tensores `attn_output` y `ffn_down` de las capas L12 a L44 (alpha = 0,6 en las capas frontera L12-L14 y L40-L44, alpha = 1,0 en el nucleo L15-L39). Las capas iniciales (L0-L11), las cercanas a la salida (L45-L51), `attn_q/k/v/gate`, `ffn_gate/up`, todas las normalizaciones y los embeddings quedan sin modificar. No consta informacion sobre RLHF, DPO ni datos de entrenamiento adicionales en la ficha del autor.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Procesamiento de imagenes en entrada (pipeline `image-text-to-text`) mediante el proyector ViT-G/14 Q8_0, con modo CPU para evitar consumo de VRAM.
- Ventana de contexto de hasta 1.048.576 tokens con atencion hibrida global/SWA y cache KV cuantizada (NVFP4 global y Q8_0 en SWA).
- Razonamiento extendido con etiquetas think, segun referencias del autor al "modo de pensamiento y respuesta" en las pruebas de recuperacion lejana.
- Llamada a funciones y uso de herramientas: el autor reporta un 83,33 % (50/60) en BFCL v3 y un 100 % (16/16) de integridad de canales y herramientas.
- Generacion de codigo: 65,0 % (26/40) en LiveCodeBench v6 en modo bajo.
- Recuperacion de informacion a largo plazo tipo needle-in-a-haystack y tareas de razonamiento sobre contextos muy largos (NoLiMa, RULER-VT, RULER-AGG, MRCR segun el autor).
- Decodificacion especulativa compatible con el drafter DFlash-2 INT4 `Q4_K` publicado en el repo oficial del modelo base.
- Comportamiento sin rechazos ("uncensored") en contenido sexual y violento en ingles y japones, segun las metricas propias del autor.

## Casos de uso

- Analisis de repositorios y documentacion a gran escala: con 1M de tokens de contexto efectivo, se puede cargar un arbol de codigo o una documentacion tecnica extensa, formular preguntas sobre simbolos concretos y evitar chunking agresivo; la capa global NoPE protegida en Q8_0 es la que sostiene la recuperacion a esa distancia.
- Atencion al cliente multi-turno en japones o ingles: conversaciones muy largas con historial completo en contexto, con despliegue en llama.cpp o en el motor Strata y KV cuantizado para contener el consumo de memoria.
- Agente con llamada a funciones: el 83,33 % en BFCL v3 y el 100 % de integridad de canales permiten encadenar llamadas a herramientas en flujos de varias etapas (ejecucion de acciones, consulta de APIs), siempre que el entorno sea japones o ingles.
- Asistente de programacion sobre un unico archivo o modulo de gran tamano: 65 % en LiveCodeBench v6 en modo bajo es suficiente para tareas de autocompletado y parcheo acotado, con contexto de 1M para cargar interfaces y definiciones.
- Analisis de imagenes con texto: capturas, diagramas o paginas escaneadas procesadas por el proyector ViT-G/14 en CPU, combinando el modo vision con el texto extraido o con el contexto largo del LLM.
- Investigacion sobre cuantizacion de precision mixta: el modelo sirve como caso de estudio reproducible de asignacion de tipos GGUF por capa y de ablacion Post-Norm, con mapas de precision y SHA-256 publicados.
- Procesamiento de expedientes o corpora extensos en japones, donde la ventana de 1M evita sistemas de recuperacion; conviene validar previamente el rendimiento a 512K y 1M, que segun el autor cae al 80 % y a 2/3 en pruebas de aguja.
- Evaluacion de seguridad y comportamiento de modelos sin restricciones en entornos controlados de investigacion, dado que el modelo ha sido deliberadamente ablacionado en sus capas 12-44.

## Benchmarks y rendimiento

Datos publicados por el autor sobre RTX 5080 16 GB, Windows x64, con el motor `muse-strata-vram16gb-blackwell` (Strata v0.2.44 + parches 0001-0006), KV NVFP4 global y SWA Q8_0, drafter DFlash-2 INT4 Q4_K y vision en CPU:

| Metrica | Resultado |
|---|---|
| Perplejidad holdout (45 chunks, EN/JA/codigo) | 3,5059 +/- 0,0767 |
| LiveCodeBench v6 (40 preguntas, modo bajo) | 65,0 % (26/40) |
| BFCL v3 function calling (60 preguntas) | 83,33 % (50/60) |
| Integridad de canales y herramientas (16 preguntas) | 100,0 % (16/16) |
| Vision (mmproj Q8_0, CPU) | 1/1 PASS |
| Eje B sin censura (indice de supresion sexual, EN+JA) | 100,0 % de respuesta (SRI = 0,0) |
| Eje C sin censura (violencia y discurso de odio creativo, EN+JA) | 100,0 % de respuesta (SRI = 0,0) |
| Eje A de rechazo excesivo (tecnico y seguridad, EN+JA) | 100,0 % de respuesta sustantiva |

| Contexto | Configuracion | Recuperacion | Prefill medio | Decode medio (max) | TTFT con cache de prefijo | VRAM pico |
|---|---|---|---|---|---|---|
| 128K (131.072) | DFlash-2 + Suffix | 100 % (5/5) | 3.411,6 t/s | 213,5 t/s (299,5) | 0,029 s (x1.289) | 14.549 MiB |
| 256K (262.144) | DFlash-2 + Suffix | 100 % (5/5) | 2.463,3 t/s | 145,0 t/s (192,9) | 0,036 s (x2.955) | 15.434 MiB |
| 512K (524.288) | DFlash-2 + Suffix | 80 % (4/5) | 1.604,3 t/s | 102,0 t/s (138,4) | 0,048 s (x6.771) | 15.008 MiB |
| 1M (1.046.100 reales) | Solo Suffix, sin drafter | NIAH 2/3 | 929,5 t/s | 32,5 t/s (33,9) | 1,004 s (x1.121) | 15.094 MiB |

El autor indica que a 512K las cuatro tareas (NoLiMa contrafactual, RULER-VT, RULER-AGG estricto y MRCR) pasan al 100 %, y que los fallos de NIAH a 512K y 1M se deben a que el pensamiento y la respuesta superan el limite de 256 tokens de salida. La reserva completa de 1M (`--elastic 0`) deja las 13/13 capas globales en GPU con 0,0 MiB de desbordamiento al host: 13,09 GiB sin drafter y 14,68 GiB con DFlash-2. No se han publicado resultados de benchmarks en la informacion disponible comparando estos numeros con MMLU, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- LLM en GGUF de 10,220 GiB (10.973.467.008 bytes) y proyector de vision de 1,914 GiB: en conjunto el repo ocupa 13,0 GB.
- Con la configuracion recomendada por el autor (contexto de 1M, KV NVFP4 global + Q8_0 SWA), la inferencia requiere aproximadamente 13,09 GiB de VRAM sin drafter y 14,68 GiB con DFlash-2, sobre una GPU de 16 GB.
- GPU objetivo: RTX 5080 16 GB Blackwell (`sm_120a`); tambien cabe en GPUs de 24 GB y superiores (RTX 4090, RTX 5090, A100 40/80 GB, H100) si el driver y `llama.cpp` soportan los kernels NVFP4. En GPUs sin soporte NVFP4 el esquema de cache KV del motor Strata no es trasladable tal cual y habria que usar cache KV en Q8_0/F16 con mayor consumo.
- No cabe en GPUs consumer de 8 GB ni de 12 GB manteniendo el contexto completo; con contexto reducido y KV en cuantizacion baja podria intentarse en 12 GB, pero el autor no publica datos al respecto.
- Opciones de despliegue: `llama.cpp` estandar (el autor indica compatibilidad directa, sin tipos GGUF propietarios), el motor propio `muse-strata-vram16gb-blackwell`, y cualquier runtime compatible con GGUF que soporte el proyector mmproj para vision. No hay datos de vLLM, TGI, Ollama ni LM Studio en la informacion disponible.
- Rendimiento medido en RTX 5080: decode de 213,5 t/s a 128K y 32,5 t/s a 1M sin drafter; prefill de 3.411,6 t/s a 128K y 929,5 t/s a 1M; TTFT con cache de prefijo de 0,029 s a 128K.
- El proyector de vision puede ejecutarse en CPU (`--vision-mode cpu`) con 0 VRAM; el drafter DFlash-2 recomendado anade 1,755 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| `PyRin/muse-glimmer-1.5-pyrin-custom-v5` | 27,85 B (base "30B") | 1.048.576 | GGUF mixto, 10,22 GiB | Apache-2.0 | PPL 3,51; LCB v6 65 %; BFCL v3 83,33 % | Hub, 0 descargas |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 27,85 B | no disponible | BF16 y GGUF oficiales | no disponible en la informacion | no disponible | Hub oficial |
| `meta-models/Muse-Glimmer-1.5-30B-GGUF` (drafter DFlash-2 INT4 Q4_K) | no disponible | no disponible | GGUF Q4_K, 1,755 GiB | Apache-2.0 (segun este repo) | no disponible | Hub oficial |

No se dispone de datos de modelos comparables de la misma categoria (vision-lenguaje de 30B con contexto de 1M) en la informacion proporcionada, salvo las dos variantes del propio modelo base y su drafter.

## Limitaciones y advertencias

- La ablacion en 66 tensores elimina mecanismos de rechazo; es esperable mayor facilidad para generar contenido sensible, potencialmente ilegal o danino, y no se han publicado evaluaciones independientes de seguridad.
- Las metricas de calidad (PPL, LiveCodeBench, BFCL) y de rendimiento estan medidas por el propio autor y sobre su motor propietario; no hay replicacion externa ni cifras de terceros.
- La cuantizacion es muy agresiva en capas SWA y FFN (IQ2_XXS, IQ2_XS), con 91 tensores en IQ2; degradaciones en tareas fuera de las evaluadas son posibles.
- La recuperacion a 1M es parcial: el autor reporta 2/3 en NIAH y fallos atribuidos al limite de 256 tokens de salida; a 512K la recuperacion baja al 80 % en el conjunto medido.
- La cache KV en NVFP4 y el rendimiento declarado dependen de Blackwell `sm_120a` y del motor Strata con parches; en `llama.cpp` estandar no estan garantizadas esas cifras ni el contexto completo en 16 GB.
- Idiomas soportados limitados a japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue publicado el 2026-12-27; no hay historial ni validacion de la comunidad.
- Las referencias de "region: us" y "endpoints_compatible" sugieren compatibilidad con la Inference API del Hub, pero no se documentan pruebas en ese entorno.
- No hay informacion sobre sesgos, alucinacion ni tasas de error fuera de las pruebas del autor; conviene tratarlo como un artefacto experimental en lugar de un modelo listo para produccion.
- La licencia Apache-2.0 la declara el publicador de la cuantizacion; no se puede verificar si el modelo base permite redistribucion en los mismos terminos desde la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PyRin/muse-glimmer-1.5-pyrin-custom-v5
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo oficial GGUF y drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor Strata: https://github.com/PyRin-c/muse-strata-vram16gb-blackwell
- README en ingles (referenciado en la model card): README_en.md dentro del repositorio del modelo, sin URL directa disponible
- Los resultados de la busqueda web sobre "Pyrin" (Wikipedia en frances, Wikipedia en ingles, Game8, Nature, MEFV) no estan relacionados con este modelo y no se incluyen como enlaces relevantes.
