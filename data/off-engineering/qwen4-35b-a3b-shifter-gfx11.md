# off-engineering/Qwen4-35B-A3B-shifter-gfx11

## Resumen

Qwen4-35B-A3B-shifter-gfx11 es una compilación cuantizada en EXL3 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario off-engineering. Se trata de una arquitectura MoE (Mixture of Experts) de la familia Qwen4 con etiquetas que indican un enfoque "agentic" (agentes de código y tool-calling) y una orientación explícita a hardware AMD con gráficos integrados RDNA3/RDNA3.5 (gfx11), en particular Ryzen AI 9 HX 370 (Radeon 890M, gfx1150) y Ryzen AI Max+ 395 (Radeon 8060S, gfx1151).

El checkpoint empaquetado en `q2pro-2bpw/` aplica cuantización Q2-PRO de 2,0 bpw con tasas por capa sensibles (12 capas a 3,0 bpw, 16 a 2,5 bpw, 12 a 2,0 bpw; media de expertos 2,50 bpw) e incluye overlays propios (tablas LUT3-G64, routers destilados top-6 y un proyector de visión en GGUF BF16). Su tamaño residente es de 12,88 GiB en safetensors y ~12,72 GiB en memoria del motor, lo que permite ejecutar un modelo MoE de la clase 35B-A3B en APUs con 24-32 GB de memoria unificada.

Es relevante porque demuestra que es viable servir un MoE grande con contexto largo (ventanas de hasta 260K por slot en 32 GB) en GPUs integradas de consumo, con decodificación especulativa mediante una capa MTP re-destilada y ~65 tok/s de decodificación en solitario (HX 370 a 35 W). No obstante, la propia model card advierte de que la evidencia de calidad es limitada (MMLU-300, GSM8K-100 y una prueba agéntica de 22 casos) y de que el runtime estándar `llama.cpp` no puede cargar este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE; 40 capas, hidden 2048, 16 cabezas de atención / 2 KV, head dim 256, 256 expertos con top-8, experto compartido de 512, vocab 248.320, 1 capa MTP) |
| Parametros totales | No disponible (el identificador indica 35B-A3B; el recuento de parámetros está sin verificar) |
| Parametros activos | No disponible (etiqueta A3B sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | Hasta 260K por slot en perfiles de 32 GB; múltiples slots (4×192K en 32 GB, 4×128K en presupuesto de 24 GB) |
| Tipos de cuantizacion | EXL3 Q2-PRO (2,0/2,5/3,0 bpw por capa; expertos 2,50 bpw de media; densos/compartidos 7 bpw; cabeza 4 bpw; MTP 3 bpw; visión 6 bpw; embedding 6 bpw); KV/QSA paged en Q4 |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12,88 GiB, incluido 0,34 GiB de MTP) y GGUF (proyector de visión `mmproj-Qwen4-35B-A3B-BF16.gguf` de 861 MiB); etiquetas adicionales exl3 y quantized |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 40 capas, dimensión oculta 2048, 16 cabezas de atención con solo 2 cabezas KV (atención con compartición de KV, head dim 256), 256 expertos con enrutamiento top-8 y un experto compartido de tamaño 512. El vocabulario es de 248.320 tokens y se incluye una capa MTP (multi-token prediction) para decodificación especulativa. Aunque el nombre del repositorio sugiere "35B-A3B" (presumiblemente 35 mil millones de parámetros totales y ~3B activos), la información proporcionada no detalla el número exacto de parámetros, ni el volumen de tokens de entrenamiento, ni la composición del dataset, ni si hubo ajuste por RLHF/DPO en el modelo base.

La contribución propia de off-engineering es una cuantización EXL3 denominada Q2-PRO con tasas sensibles por capa: 12 capas a 3,0 bpw, 16 a 2,5 bpw y 12 a 2,0 bpw, con expertos densos y compartidos a 7 bpw para preservar precisión. Se incluyen overlays que forman parte del motor de ejecución: `lut3g64-v2.bin` (557 MiB, copias densas para decodificación), `e5_routers_top6_z8.bin` (40 MiB, routers destilados a top-6 preservando la masa original top-8) y un proyector de visión BF16 en GGUF. El drafter especulativo es `mtp3-q2pro-ft`, re-destilado frente a los estados ocultos de Q2-PRO, con verificación especulativa exacta. El runtime soporta KV/QSA en Q4 paginado (7.040 B/token; 256K ≈ 1,72 GiB), ventana top-K opcional con selección bit-exacta (`QWEN4_QSA_WINDOW=1`), caché y reutilización de prefijos por bloques, y batch continuo multislot con hasta 4 slots activos.

## Capacidades

- Generación de texto en inglés y español, con especial énfasis declarado en decodificación de código y prosa (se miden velocidades separadas para código, prosa y copia).
- Tool calling / function calling, validado en la prueba agéntica de 22 casos con 22/22 de éxito.
- Razonamiento multi-paso y flujos agénticos, con pruebas específicas de formato y llamadas a herramientas en contexto largo.
- Capacidades multimodales vía un proyector de visión BF16 (`mmproj`) con cuantización INT8 bajo demanda; los tags del repositorio incluyen una capa de visión pero no se detallan tareas concretas de visión.
- Contexto largo con recuperación tipo needle-in-a-haystack (7/7 needles y multi-hop) verificado a 32K, 64K, 98K, 130K y 260K.
- Decodificación especulativa con una capa MTP re-destilada (`mtp3-q2pro-ft`), con tasas declaradas superiores a 100 tok/s en verificación especulativa de múltiples slots bajo condiciones de aceptación del 100 %.
- Comparación de estimación de consumo nooce el razonamiento extendido o "thinking mode": no disponible.

## Casos de uso

- Agentes de código locales en portátiles con APU: el modelo se ha ajustado para tool-calling y edición de código en equipos con 24-32 GB de memoria unificada (Ryzen AI 9 HX 370, Ryzen AI Max+ 395), donde un modelo 35B-A3B convencional no cabría en VRAM/plataforma.
- Atención al cliente y asistentes conversacionales en contexto largo: la ventana efectiva de hasta 260K por slot en 32 GB permite mantener sesiones extensas o bases de conocimiento inyectadas en el prompt sin truncar historiales.
- Procesado de documentos largos y preguntas sobre múltiples documentos: la verificación de needles a 130K y 260K (7/7) indica que recupera información a lo largo de contextos muy extensos, útil para análisis de contratos, informes o registros.
- Despliegue multiusuario en un solo equipo: el batching continuo con 4 slots (perfiles 4×128K/4×192K) permite atender a varios usuarios/agentes concurrentes en un único APU con budget de 32 GB.
- Prototipado y evaluación de agentes sin GPU dedicada: el checkpoint y los overlays son autocontenidos, de modo que un investigador puede probar rutas de tool-calling en un equipo AMD sin adquirir una GPU de centro de datos.
- Copia y reformateo de grandes cantidades de texto: la velocidad de decodificación en modo copia (104,5 tok/s en HX 370 y 187,7 tok/s en Strix Halo) lo hace viable para tareas de transformación y transcripción estructural de documentos largos.
- Servir contexto extremo en 1×256K sobre 24 GB simulados (17,5 GiB de presupuesto): útil cuando el requisito es mantener una única sesión de más de 250K tokens con memoria ajustada.

## Benchmarks y rendimiento

Benchmarks declarados en la model card (evaluaciones reducidas: MMLU-300, GSM8K-100 y prueba agéntica de 22 casos). El autor advierte de que "la evidencia de calidad es pequeña" y que se trata de paridad dentro del ruido, no de una afirmación amplia de rendimiento.

| Metrica | Resultado |
|---|---:|
| MMLU (300 preguntas) | 77,33 % (232/300) |
| GSM8K (100 preguntas) | 97,0 % (97/100) |
| Conjunto combinado | 82,25 % (329/400) |
| Agéntica (smoke, 22 casos) | 22/22 |
| Long context (needles + multi-hop) | 7/7 a 32K, 64K, 98K, 130K y 260K |
| Formatos / malformaciones a 16K | 45/45 (9 casos × 5 profundidades) |
| Sesiones profundas / caché / concurrencia | 5/5 puntos de control, 2/2 aislamiento de caché, 2/2 aislamiento concurrente |

Rendimiento de decodificación y prefill declarados en hardware AMD:

| Metrica | HX 370 / Radeon 890M (32 GB, 35 W) | Strix Halo (gfx1151, 26 GiB budget, 80 W) |
|---|---:|---:|
| Decode single-slot (código / prosa / copia) | 64,6 / 55,3 / 104,5 tok/s | 117,6 / 99,5 / 187,7 tok/s |
| Prefill en frío 4K / 16K / 32K | 975 / 1.062 / 1.061 tok/s | 2.241 / 2.412 / 2.413 tok/s |
| Decode agregado multislot B=2 / 3 / 4 | 63,7 / 79,6 / 90,2 tok/s | no disponible |
| Verificación especulativa multislot (@100 % aceptación) | 101,9 / 108,3 / 110,9 tok/s (B2K2, B2K3, B4K1) | no disponible |
| Memoria residente del motor / arenas / KV+QSA a 256K | 12,72 GiB / 11,07 GiB / 1,72 GiB | no disponible |

No hay resultados comparativos con otros modelos publicados en la información disponible. No se han proporcionado tampoco medidas de HumanEval u otros benchmarks de código.

## Requisitos de hardware

- VRAM/memoria: checkpoint de 12,88 GiB en safetensors; ~12,72 GiB residentes del motor; arenas 11,07 GiB; KV+QSA a 256K añade ~1,72 GiB. Presupuesto práctico de 24 GB de memoria unificada como mínimo; 16 GB es experimental (simulación de límite de 12 GiB, `chunk=512`, 1 slot de 8K).
- GPU/APU verificadas: Ryzen AI 9 HX 370 / Radeon 890M (gfx1150), 32 GB, 35 W; Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), presupuesto cgroup de 26 GiB (equivalente a 32 GB), 80 W. Pendientes de verificar: Radeon 780M (gfx1103) y hardware real de 24 GB y 16 GB.
- En GPU de consumo: el objetivo son APUs AMD RDNA3/RDNA3.5 con 24-32 GB de memoria unificada; no se reportan pruebas en NVIDIA (RTX 4090, A100, H100) ni en tarjetas AMD discretas.
- Opciones de despliegue: motor/fork `shifter-gfx11` (fork puro-Vulkan de `busterwood/shifter-780m`); el runtime estándar `llama.cpp` no puede cargar este checkpoint; ExLlamaV3 no utiliza las rutas LUT3/router/KV-Q4 del fork.
- Latencia y throughput: ver tabla de benchmarks (decodificación hasta 64,6 tok/s en HX 370 y 117,6 tok/s en Strix Halo con un slot; prefill de ~1.061 tok/s y ~2.413 tok/s respectivamente a 32K; multi-slot agregado hasta 90,2 tok/s en HX 370).
- Perfiles de memoria declarados: 32 GB → 4×192K (768K tokens), 1×256K, 2×128K, 4×64K/70K, 4×128K; 24 GB (límite simulado 17,5 GiB) → 4×128K (512K tokens), 1×256K, 2×128K, 1×128K, 2×64K; 16 GB experimental → 1×8K.

## Comparativa con modelos similares

No se han proporcionado resultados de comparación ni referencias a modelos alternativos con los que contrastar este checkpoint.

| Modelo | Parametros | Contexto | Rendimiento (MMLU / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-shifter-gfx11 (este) | No disponible (etiqueta 35B-A3B) | hasta 260K por slot; 4×192K en 32 GB | 77,33 % / 97,0 % (evaluaciones reducidas) | Apache 2.0 | Hugging Face (1558 descargas), 30,8 GB de repositorio |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible en la información proporcionada | No indicada en la información disponible | Hugging Face (referenciado como `base_model`) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evidencia de calidad limitada: MMLU-300, GSM8K-100 y una prueba agéntica de 22 casos; los propios autores indican que la paridad es "dentro del ruido" y no debe interpretarse como un rendimiento general.
- Cuantización agresiva: 2,50 bpw de media en expertos (algunas capas a 2,0 bpw) introducen degradación no cuantificada en tareas fuera de las evaluaciones realizadas; el router destilado a top-6 (en lugar de top-8) puede alterar el comportamiento en dominios no probados.
- Dependencia dura del runtime: `llama.cpp` estándar no puede cargar el checkpoint y ExLlamaV3 no aprovecha las rutas LUT3/router/KV-Q4; el despliegue exige el fork `shifter-gfx11`.
- Hardware real no verificado: los resultados en Radeon 780M (`gfx1103`), 24 GB y 16 GB proceden de simulaciones de límite de memoria; el caso de 16 GB es experimental con un único slot de 8K.
- Contexto y longitud de sesión variables: el máximo de 260K por slot solo es viable en perfiles de 32 GB; con 24 GB y 4 slots el máximo baja a 128K por slot, y la concurrencia degrada el contexto disponible.
- Idiomas: solo inglés y español están declarados; el soporte multilingüe más allá de esos dos no está documentado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información proporcionada; el carácter agéntico (tool-calling) hace recomendable validar salidas estructuradas antes de ejecutar acciones en producción.
- Formato de herramientas: la model card declara un caso de deriva en una etiqueta XML de herramientas en slots completos de 260K, documentado en `evals/README.md`.
- Licencia: Apache 2.0, sin restricciones adicionales documentadas en la información disponible, aunque debe confirmarse la licencia del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor: https://github.com/noguerol/shifter-gfx11
- Fork original: https://github.com/busterwood/shifter-780m
- Benchmarks metodología: https://github.com/noguerol/shifter-gfx11/blob/main/docs/BENCHMARKS.md
- Evaluaciones: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11/blob/main/evals/README.md
- Banner: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11/resolve/main/off-shifter-gfx11-banner-1200.png
