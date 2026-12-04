# tencent/OmniEVIE-4B

## Resumen

OmniEVIE-4B es un modelo de recuperación (retrieval) multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. Con 4.544.510.464 parámetros (4,54B) y construido sobre Qwen3.5-4B, no es un modelo generativo al uso, sino un encoder de embeddings de propósito específico: transforma texto, imágenes, documentos visuales, vídeo y trazas de agente en representaciones vectoriales comparables mediante late interaction (estilo ColBERT). Su pipeline es `feature-extraction` y se distribuye a través de la librería sentence-transformers.

El modelo resuelve el problema de la búsqueda multimodal a gran escala con un único checkpoint que soporta dos modos: un modo Full que conserva todos los tokens en 2048 dimensiones sin compresión, y un modo Compressed que destila cada documento en como máximo 128 vectores de 64 dimensiones en int8 (≤ 9.472 bytes por registro, 8,82 GiB por millón de registros). Esta compresión permite barrer un millón de registros en 55,0 ms en un solo hilo de CPU, manteniendo la calidad de recuperación prácticamente intacta.

Su relevancia actual radica en que encabeza la MMEB-Leaderboard (excluyendo audio) en 190 tareas, con los primeros puestos en las pistas Visual Doc (84,70), Text (52,97) y Agent (54,14), superando a baselines de 9,4B parámetros. Además, cada hit de recuperación devuelve coordenadas espaciales o temporales (región de página o segundo de vídeo), lo que evita depender de modelos OCR o de captioning externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B con capas de atención bidireccional completa; late interaction multi-vector (estilo ColBERT) con proyección Prefix-MRL y clustering espacio-temporal Ward (ST-HAC) |
| Parametros totales | 4.544.510.464 (4,54B), en BF16, más `query_gate.safetensors` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en BF16; el índice comprimido usa vectores int8 (≤128 × 64D por registro) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `query_gate.safetensors`) |

## Arquitectura y entrenamiento

OmniEVIE-4B parte de Qwen3.5-4B y sustituye el comportamiento autoregresivo por atención bidireccional completa, adaptándolo a la extracción de representaciones. Sobre esa base incorpora tres innovaciones: una proyección Prefix-MRL con una única cabeza que permite dimensiones elásticas en tiempo de ejecución ({64, 128, 256, 512, 1024, 2048}), un clustering espacio-temporal Ward (ST-HAC) que agrupa los tokens de documentos visuales y vídeo en regiones coherentes, y una puerta de saliencia de consulta aprendida (`query_gate.safetensors`) con umbral τ = 0,6 y margen de ruido θ = 0,38 que pondera qué tokens de la query importan.

El entrenamiento se realizó sobre los datasets TIGER-Lab/MMEB-V2 y vidore/vidore_benchmark_v3, cubriendo tareas de recuperación de texto, imagen natural, documento visual, vídeo nativo y trazas de agente/herramienta/GUI/memoria. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO; estos datos no están disponibles. La compresión a 128 × 64D int8 se obtiene por destilación de la representación completa, preservando la calidad (60,06 frente a 60,68 del modo Full).

## Capacidades

- Recuperación multimodal unificada: texto, imagen natural, documento visual, vídeo nativo y trazas de agente/herramienta/GUI/memoria en un solo modelo.
- Late interaction multi-vector (estilo ColBERT) para matching fino a nivel de token.
- Dimensiones elásticas en tiempo de ejecución mediante Prefix-MRL: {64, 128, 256, 512, 1024, 2048}.
- Compresión de documentos a ≤128 vectores de 64D int8 por registro, con indexación de 8,82 GiB por millón de registros.
- Localización espacial en documentos: devuelve la región de página (fila de tabla, barra de gráfico, frase) del hit.
- Localización temporal en vídeo: devuelve el intervalo y el pico temporal del momento relevante sin modelos de captioning externos.
- Recuperación multi-idioma en documentos visuales (cross-lingual answer sentence según la model card).
- No es un modelo generativo: no produce texto libre ni soporta tool calling como generador; su función es la extracción de features para búsqueda.

## Casos de uso

- Búsqueda en corpus de documentos visuales: indexar millones de páginas de informes, facturas o papers y recuperar la región exacta (fila de tabla, cláusula) que responde a una consulta, usando el modo Compressed para mantener el índice en 8,82 GiB por millón de registros.
- Recuperación de momentos en vídeo: localizar el segundo exacto de un gesto o declaración en clips largos; en QVHighlights val alcanza 78,0% de peak-in-segment hit y 94,3% de intersección de span.
- Motor de búsqueda empresarial multimodal: unificar texto, imágenes y documentos en un mismo índice vectorial con un único checkpoint, simplificando la infraestructura frente a pipelines con varios modelos especializados.
- Recuperación de memoria en agentes: indexar trazas de herramienta, GUI y memoria de agente para que un sistema multi-paso recupere experiencias previas relevantes; la pista Agent obtiene 54,14 en MMEB.
- RAG sobre documentación técnica con imágenes: combinar recuperación de texto (pista Text, 52,97) y de figuras/diagramas para alimentar pipelines de generación aumentada.
- Búsqueda cross-lingual en documentos escaneados: recuperar frases respuesta en un idioma distinto al de la consulta sin OCR ni traducción intermedia.
- Deduplicación y clustering de catálogos de imágenes o vídeo a escala, aprovechando el barrido de un millón de registros en 55,0 ms por hilo de CPU.

## Benchmarks y rendimiento

| Benchmark / pista | Modo Full (2048D) | Modo Compressed (≤128 × 64D int8) |
|---|---|---|
| MMEB (puntuación global, no audio) | 60,68 | 60,06 |
| Visual Doc | 84,70 | no disponible |
| Text | 52,97 | no disponible |
| Agent | 54,14 | no disponible |
| QVHighlights val (1.083 queries): peak-in-segment hit | 78,0% | no disponible |
| QVHighlights val: intersección de span | 94,3% | no disponible |
| Barrido de 1M registros (1 hilo CPU) | no aplica | 55,0 ms |

Posición en MMEB-Leaderboard (snapshot 2026-11-24, excluyendo audio): #1 con el modo Full y #2 con el modo Compressed entre todos los modelos no-audio; #2 y #4 globales sobre 190 tareas.

## Requisitos de hardware

- Pesos en BF16: el repositorio ocupa 9,1 GB, por lo que la inferencia en precisión completa requiere aproximadamente 10-12 GB de VRAM incluyendo overhead.
- GPU recomendadas: A100, H100 o L40S para indexación a gran escala; una RTX 4090 (24 GB) es suficiente para inferencia en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y tarjetas con 12 GB o más en BF16; con cuantización adicional cabría en gamas inferiores (no se documentan cuantizaciones GGUF oficiales).
- Despliegue: la librería es sentence-transformers; el repositorio incluye código y CLI en github.com/Tencent/OmniEVIE. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI, dado que es un encoder de features y no un generador.
- Latencia: el barrido del índice comprimido de un millón de registros tarda 55,0 ms en un solo hilo de CPU; el throughput de codificación por GPU no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMEB (no audio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B (Full) | 4,54B | no disponible | 60,68 (#1 no audio) | apache-2.0 | Hugging Face |
| OmniEVIE-4B (Compressed) | 4,54B | no disponible | 60,06 (#2 no audio) | apache-2.0 | Hugging Face |
| Baselines de 9,4B citados en la model card | 9,4B | no disponible | inferiores según la model card | no disponible | no disponible |

La model card solo menciona que supera a baselines de 9,4B parámetros, sin nombrarlos ni dar sus cifras. No se dispone de datos detallados de modelos comparables concretos (por ejemplo, otros retrievers multimodales de la familia ColBERT o Qwen) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling como generador ni razonamiento multi-paso; solo extrae representaciones para recuperación.
- La model card no documenta sesgos conocidos, tasas de alucinación (no aplica en sentido generativo) ni evaluación por idioma; los idiomas soportados figuran como no disponibles.
- La longitud de contexto no está especificada, lo que dificulta planificar la indexación de documentos o vídeos muy largos.
- El modo Compressed introduce una pérdida mínima pero real de calidad (60,06 frente a 60,68); para tareas sensibles a la precisión conviene evaluar el modo Full.
- El rendimiento en vídeo se reporta sobre QVHighlights val; no hay datos de generalización a otros dominios de vídeo.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-4B y de los datasets de entrenamiento (MMEB-V2, ViDoRe V3) antes de desplegar en producción.
- El repositorio incluye un fichero adicional `query_gate.safetensors` imprescindible; desplegar solo `model.safetensors` alteraría el comportamiento de la puerta de saliencia.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/OmniEVIE-4B
- GitHub (código y CLI): https://github.com/Tencent/OmniEVIE
- Informe técnico (arXiv): https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Dataset MMEB-V2: https://huggingface.co/datasets/TIGER-Lab/MMEB-V2
- Dataset ViDoRe V3: https://huggingface.co/datasets/vidore/vidore_benchmark_v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
