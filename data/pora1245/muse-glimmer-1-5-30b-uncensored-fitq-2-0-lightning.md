# pora1245/Muse-Glimmer-1.5-30B-Uncensored-FITQ-2.0-Lightning

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-2.0-Lightning es una cuantización de precisión mixta (FITQ 2.0) del modelo multimodal pora1245/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario pora1245. El modelo base es un transformer denso de 52 capas con dimensión oculta H=6656 y dimensión intermedia I=19968, con capacidad de visión y contexto largo, y una variante "uncensored" sin los filtros de rechazo habituales. El pipeline declarado es image-text-to-text.

La contribución principal de esta release no es el modelo base, sino el esquema de compresión y aceleración: cuantización FITQ 2.0 con tres niveles de peso activo (t4 a 3,64 bpw, t3 a 2,65 bpw y t2 a 1,60 bpw), cuantización dinámica de activaciones A8 por bloques de 128, un encoder de visión en streaming que no ocupa VRAM permanente y un conjunto de drafters DFlash-2 para decodificación especulativa. El objetivo es ejecutar un modelo de 30B con visión y contexto largo en GPUs de consumo de 8, 10, 12 o 16 GB.

Es relevante ahora porque demuestra que es posible reducir el peso activo en GPU de unos 55,9 GiB en BF16 a 11,31 GiB (t4) manteniendo el 98,7% de retención de perplejidad en inglés y el 99,9% en coreano, con todos los 52 niveles del transformer intactos y sin poda de MLP. La release es muy reciente (creada el 31 de diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), 52 capas, H=6656, I=19968 |
| Parametros totales | 30B (según el nombre del modelo; el recuento exacto no está detallado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Contexto largo; evaluado hasta 16K tokens en el pool de evaluación (límite máximo no especificado) |
| Tipos de cuantizacion | FITQ 2.0 con niveles t4 (3,64 bpw), t3 (2,65 bpw) y t2 (1,60 bpw); activaciones A8 dinámicas por bloques de 128; visión en fq4; drafters con fq2 + fc=fq3 (Hessian LDLQ) |
| Idiomas soportados | Inglés (en), coreano (ko) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería hdlab-lightning) |

Datos adicionales de la release: tamaño total del repositorio 35,6 GB (suite completa 35,74 GiB, 38,37 GB); pesos activos en GPU de 11,31 GiB (t4), 8,25 GiB (t3) y 5,17 GiB (t2); drafters DFlash-2 de 745,0 MiB (t4-5l y t3-5l) y 336,5 MiB (t3-3l y t2-3l); encoder de visión en disco de 971,9 MB con 0 MiB de VRAM permanente; tablas opcionales en RAM del host con codebooks Plain8 de 100,2 MiB; motor incluido de 2,8 MB.

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención estándar y componentes de visión, sin mezcla de expertos. La release conserva el 100% de las capas y no aplica poda de MLP ("+0 B" de sobrecoste en peso). Sobre el modelo base se aplica cuantización FITQ 2.0 con un proceso de "healing" de 240 pasos que ajusta escalas y codebooks; según la model card, este proceso reduce la KL en 4K+16K un 4,8% en t4, un 16,6% en t3 y un 32,8% en t2, y reduce los flips de alta confianza en KO16 entre un 12,0% y un 51,0%.

La aceleración se apoya en decodificación especulativa con drafters DFlash-2 dedicados a cada nivel de cuantización, destilados mediante 800 pasos de Real TV-KD directamente contra el objetivo curado, con una retención de cadena A8 del 95,1% al 97,0% frente al BF16 destilado. Los drafters están fijados por SHA-256 por objetivo. El encoder de visión (809 tensores, bit-idénticos a la release base) funciona en modo streaming: no ocupa VRAM permanente y toma prestadas 214 páginas KV (13.696 tokens) solo durante la codificación de la imagen. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, coreano y otros idiomas (etiqueta multilingual).
- Comprensión de imagen y texto (pipeline image-text-to-text) con encoder de visión en streaming.
- Contexto largo: evaluado con documentos de hasta 16K tokens en los pools de evaluación.
- Razonamiento y tareas de tipo agente, con un dominio "agentic" evaluado específicamente en el informe de calidad.
- Generación de código y contenido estructurado (dominios "code" y "structured" evaluados).
- Tareas STEM y matemáticas (dominio "stem" evaluado).
- Variante "uncensored": el modelo base está publicado sin los filtros de rechazo habituales.
- Decodificación especulativa integrada mediante drafters DFlash-2 para los niveles t4, t3 y t2.
- Modo de cuantización seleccionable por presupuesto de VRAM (t4, t3, t2) con presets de descarga selectiva.
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente multimodal en GPU de consumo: con el nivel t3 (8,25 GiB de pesos activos) o t2 (5,17 GiB) el modelo cabe en GPUs de 10-12 GB y 8 GB respectivamente, lo que permite desplegar un modelo de 30B con visión en un equipo de escritorio.
- Atención al cliente multi-turno: el contexto evaluado de hasta 16K tokens y el soporte de inglés y coreano lo hacen adecuado para conversaciones largas en mercados bilingües, con el nivel t4 para máxima fidelidad.
- Análisis de documentos e imágenes: el encoder de visión en streaming permite procesar imágenes sin reservar VRAM permanente, útil en entornos donde la memoria es escasa y las imágenes llegan de forma intermitente.
- Generación de código asistida: el dominio "code" mantiene un Top-1 del 98,32% en t4 y un 97,67% en "structured", por lo que t4 es el nivel recomendado para pipelines de generación de código en producción.
- Flujos agénticos y razonamiento multi-paso: el dominio "agentic" presenta un Top-1 del 96,07% en t4 y un incremento de perplejidad del 1,59%, aceptable para tareas de planificación y ejecución de pasos.
- Escritura creativa sin filtros: la variante uncensored y la recomendación de la model card de usar temperature=0.6 y top_p=0.95 en t2 la orientan a generación creativa sin restricciones de contenido.
- Investigación en cuantización y decodificación especulativa: la release incluye informes JSON de evaluación por dominio, drafters destilados y un motor de compilación, lo que la convierte en un banco de pruebas reproducible para estudiar FITQ 2.0 y DFlash-2.
- Despliegue en entornos con RAM de host limitada: las tablas de embeddings y los codebooks Plain8 (100,2 MiB) pueden residir en RAM del host, lo que reduce aún más la huella en GPU.

## Benchmarks y rendimiento

La model card publica evaluaciones de fidelidad de cuantización frente al BF16 exacto del modelo base (no benchmarks estándar como MMLU o HumanEval). Se miden perplejidad, KL, Top-1 y flips de alta confianza en los conjuntos STD24 (24 documentos de 2K, general), KO16 (16 documentos de 2K, coreano), default_eval (84 documentos, 4K+16K, 86.025 tokens puntuados) y ko16_4k (16 documentos, 26.858 tokens puntuados).

| Checkpoint | Pesos activos en GPU | STD24 PPL (retención) | STD24 KL | STD24 Top-1 | KO16 PPL (retención) | KO16 KL | KO16 Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 original | ~55,9 GiB | 2,656 (100,0%) | 0,0000 | 100,0% | 4,960 (100,0%) | 0,0000 | 100,0% |
| t4 (3,64 bpw) | 11,31 GiB | 2,691 (98,7%) | 0,0204 | 95,57% | 4,966 (99,9%) | 0,0480 | 93,85% |
| t3 (2,65 bpw) | 8,25 GiB | 2,777 (95,6%) | 0,0801 | 91,36% | 5,019 (98,8%) | 0,1190 | 88,62% |
| t2 (1,60 bpw) | 5,17 GiB | 3,918 (67,8%) | 0,4752 | 79,31% | 6,352 (78,1%) | 0,4842 | 75,56% |

Resumen de contexto largo (4K+16K):

| Nivel | default_eval KL | default_eval Top-1 | default_eval Top-5 | ko16_4k KL | ko16_4k Top-1 |
|---|---:|---:|---:|---:|---:|
| t4 | 0,02682 | 95,33% | 99,88% | 0,06134 | 93,42% |
| t3 | 0,10841 | 90,71% | 99,13% | 0,14627 | 88,55% |
| t2 | 0,56697 | 77,37% | 93,05% | 0,49416 | 76,39% |

Desglose por dominio en t4 (default_eval, 86.025 tokens): code Top-1 98,32% (ΔPPL +0,52%), structured 97,67% (+0,29%), stem 97,28% (+0,86%), long_context 95,99% (+1,07%), agentic 96,07% (+1,59%), multilingual 95,01% (+1,87%), chat 91,38% (+2,93%), raw_anchor 92,35% (+4,75%) y ko16_4k 93,42% (−0,97%). Los informes JSON completos por nivel están incluidos en los directorios t4/, t3/ y t2/.

## Requisitos de hardware

- VRAM estimada para pesos activos: 11,31 GiB en t4, 8,25 GiB en t3 y 5,17 GiB en t2, más overhead de KV cache y activaciones.
- Drafters DFlash-2: 745,0 MiB (t4-5l, t3-5l) o 336,5 MiB (t3-3l, t2-3l), con SHA-256 fijado por objetivo.
- Encoder de visión: 0 MiB de VRAM permanente en modo streaming; usa 214 páginas KV (13.696 tokens) de forma transitoria durante la codificación de imagen.
- GPU recomendadas por nivel: t4 para GPUs de 16 GB o más; t3 para GPUs de 10-12 GB; t2 para GPUs de 8 GB o más.
- Cabe en GPU de consumo: sí, en las tres variantes, siempre que se respete el presupuesto de VRAM indicado por la model card.
- Opciones de despliegue: la release usa la librería hdlab-lightning e incluye un motor propio (engine/tools/build.py, 2,8 MB) y presets.json para descarga selectiva. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificación especulativa con DFlash-2 retiene entre el 95,1% y el 97,0% de la cadena A8 frente al BF16 destilado, sin cifras de tokens por segundo.
- Almacenamiento: suite completa 35,74 GiB (38,37 GB); se recomienda descarga selectiva por nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-2.0-Lightning (este) | 30B denso | hasta 16K evaluado | Retención PPL 98,7% (t4) / 95,6% (t3) / 67,8% (t2) frente a BF16 | Apache 2.0 | Hugging Face, repo de 35,6 GB |
| pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning | 30B denso | no disponible | Variante censored de 8 GB; sin datos de retención en la información disponible | Apache 2.0 (según la release hermana) | Hugging Face |
| pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning | 30B denso | no disponible | Suite FITQ 1.0; sin datos de retención en la información disponible | Apache 2.0 (según la release hermana) | Hugging Face |
| pora1245/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B denso | no disponible | BF16 de referencia: PPL 2,656 (STD24) y 4,960 (KO16) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros autores en la información proporcionada, por lo que la comparativa se limita a las releases hermanas del mismo autor.

## Limitaciones y advertencias

- El nivel t2 (1,60 bpw) degrada la perplejidad hasta un 67,8% de retención en STD24 y un 78,1% en KO16, con un 6,106% de flips de alta confianza; no es adecuado para tareas que requieran fidelidad alta.
- El dominio raw_anchor en t4 presenta un aumento de perplejidad del 4,75% y 101 flips de alta confianza sobre 6.816 tokens, la mayor degradación relativa entre dominios.
- La variante "uncensored" elimina los filtros de rechazo del modelo base, lo que implica riesgo de generar contenido inapropiado o dañino; requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; los únicos datos son de fidelidad de cuantización frente al BF16.
- Idiomas: la evaluación se centra en inglés y coreano; el rendimiento en castellano no está medido y la etiqueta "multilingual" no viene respaldada por evaluaciones específicas.
- Contexto: el máximo evaluado es de 16K tokens; no se especifica la longitud máxima soportada por el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero la condición "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.
- Despliegue: la release depende de la librería hdlab-lightning y de un motor propio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la integración con infraestructura estándar.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creación muy reciente; no hay evidencia comunitaria de validación independiente.
- Los drafters DFlash-2 están fijados por SHA-256 a cada objetivo; usar un drafter con un nivel de cuantización distinto al previsto invalida la garantía de retención de la cadena A8.
- La model card recomienda temperature=0.6 y top_p=0.95 en t2 para escritura creativa en lugar de decodificación greedy; el comportamiento en modo greedy en t2 no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-Uncensored-FITQ-2.0-Lightning
- Modelo base: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-Uncensored
- Release hermana censored 8 GB FITQ 2.0: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning
- Release hermana FITQ 1.0: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- README en coreano: README_KO.md (dentro del repositorio)
- Presets de descarga selectiva: presets.json (dentro del repositorio)
- Motor de compilación: engine/tools/build.py (dentro del repositorio)
- Informes de evaluación: t4/, t3/ y t2/ (archivos eval_default_4k16k.json, eval_ko16_4k.json, eval_std24.json, eval_ko16.json dentro del repositorio)
