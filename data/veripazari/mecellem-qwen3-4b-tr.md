# veripazari/Mecellem-Qwen3-4B-TR

## Resumen

Mecellem-Qwen3-4B-TR es un modelo de lenguaje de 4.411 millones de parámetros (4,4B) desarrollado originalmente por newmindai y archivado en Hugging Face por VeriPazarı. Se trata de un ajuste por preentrenamiento continuado (continual pre-training, CPT) del modelo base Qwen/Qwen3-4B, especializado en texto jurídico y administrativo en turco. El objetivo es dotar a un modelo de tamaño medio de conocimiento profundo del dominio legal turco (jurisprudencia del Yargıtay y del Danıştay, tesis académicas del repositorio YÖKTEZ) sin sacrificar las capacidades generales del modelo original.

El modelo emplea una arquitectura transformer decoder-only con atención de consultas agrupadas (GQA), 36 capas, dimensión oculta de 2.560 y una ventana de contexto máxima de 40.960 tokens. La innovación principal del trabajo es demostrar que un único proceso de CPT a gran escala —unos 270.791.712.595 tokens— puede adaptar eficazmente un modelo de 4B al dominio legal, en contraste con la estrategia de currículo en cuatro fases empleada en el modelo hermano de 1,7B.

Es relevante ahora porque ofrece una alternativa de código abierto (licencia Apache 2.0) para tareas de procesamiento de lenguaje natural jurídico en turco, un dominio con escasez de modelos especializados y donde los modelos multilingües genéricos rinden por debajo de lo deseable. Su tamaño contenido permite desplegarlo en infraestructura modesta comparado con modelos de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (Qwen3), SwiGLU, RoPE, RMSNorm |
| Parametros totales | 4.411.424.256 (4,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens (max position embeddings) |
| Tipos de cuantizacion | No especificados en la model card; al ser safetensors en BF16, compatibles con cuantizaciones estándar (GGUF, AWQ, GPTQ) vía herramientas externas |
| Idiomas soportados | Turco (tr), inglés (en); datos de entrenamiento incluyen además español, árabe, ruso y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-4B: transformer decoder-only de 36 capas, dimensión oculta 2.560, FFN de 9.728, 32 cabezas de atención y 8 cabezas KV (GQA), activación SwiGLU, normalización RMSNorm y codificaciones posicionales rotatorias (RoPE). Sobre esta base se aplicó un preentrenamiento continuado en una sola fase sobre aproximadamente 270.791.712.595 tokens, con secuencias de 4.096 tokens, optimizador Adam con schedule de coseno (lr máximo 5×10⁻⁵, mínimo 5×10⁻⁶), weight decay 0,01, 7.675 pasos de warmup y 153.508 pasos máximos, batch global de 400.

El corpus combina fuentes jurídicas turcas —Yargıtay (10,3M registros, ~3,43B tokens), Danıştay (151K registros, ~0,11B tokens) y tesis YÖKTEZ (21,1M registros, ~9,61B tokens tras procesado OCR)— con datos generales de turco (FineWeb2 y CulturaX, 212M registros, ~96,17B tokens) y categorías adicionales de inglés, matemáticas, código Python y contenido multilingüe. El entrenamiento se ejecutó con NVIDIA NeMo sobre Megatron-Core en BF16, usando 400 GPU NVIDIA H100 de 64 GB (SXM) en 100 nodos del sistema MareNostrum 5 ACC del BSC, con interconexión InfiniBand de 800 Gb/s y NVLink intra-nodo. Se reporta un MFU mediano del 18,7 % y un throughput de 2,57M tokens/s.

## Capacidades

- Generación de texto en turco e inglés con registro formal y jurídico.
- Comprensión y redacción de textos legales: jurisprudencia, resoluciones, demandas y contratos.
- Razonamiento sobre terminología jurídica turca y referencias normativas.
- Capacidades generales heredadas de Qwen3-4B: matemáticas básicas, código Python y conocimiento general.
- Soporte multilingüe limitado a los idiomas presentes en el corpus (turco, inglés y, en menor medida, español, árabe, ruso y chino).
- Conversación multi-turno (tag conversational).
- No se documenta soporte explícito de tool calling ni de function calling en la model card.
- No se documenta modo de razonamiento explícito ni etiquetas think en la información disponible.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Asistencia en redacción de documentos jurídicos: el modelo puede generar borradores de demandas, contratos o recursos aprovechando su exposición a millones de resoluciones del Yargıtay y del Danıştay, con la ventana de 40.960 tokens para incorporar el expediente completo como contexto.
- Búsqueda y resumen de jurisprudencia: dado un caso, el modelo puede resumir resoluciones relevantes y extraer los fundamentos jurídicos, gracias al preentrenamiento sobre 3,43B tokens de jurisprudencia del Yargıtay.
- Atención al cliente en despachos legales: gestión de consultas multi-turno en turco con contexto largo, derivando casos complejos a un profesional.
- Análisis de tesis académicas: el modelo ha visto 9,61B tokens del repositorio YÖKTEZ, lo que lo hace útil para resumir, clasificar o extraer conclusiones de tesis jurídicas.
- Extracción de información estructurada de textos legales: identificación de partes, fechas, artículos y órganos judiciales en documentos administrativos.
- Generación de documentación administrativa oficial en turco: redacción de comunicaciones formales con el registro y la terminología adecuados.
- Traducción asistida turco-inglés en contexto legal: aunque no es su función principal, el modelo maneja ambos idiomas y puede apoyar traducciones de borradores jurídicos.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre tareas jurídicas turcas mediante el modelo de recompensa Muhakim, comparando Mecellem-Qwen3-4B-TR con el Qwen3-4B base en distintas longitudes de contexto. Según la información proporcionada, el modelo supera de forma consistente al base en los cinco objetivos de calidad jurídica evaluados. No se publican valores numéricos concretos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Benchmark | Resultado |
|---|---|
| Muhakim (calidad jurídica turca) | Supera al Qwen3-4B base en los 5 objetivos de calidad en todas las longitudes de contexto evaluadas (sin cifras publicadas) |
| MMLU, HumanEval, GSM8K | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contextos moderados.
- En cuantización de 8 bits: ~4,5-5 GB de pesos; en 4 bits: ~2,5-3 GB, apto para GPU de consumo.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB para despliegues de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 para contextos cortos, y en 8 GB o más con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI (text-generation-inference), llama.cpp y Ollama (previa conversión a GGUF), así como transformers con aceleración estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el dato de 2,57M tokens/s corresponde al entrenamiento, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mecellem-Qwen3-4B-TR | 4,4B | 40.960 | Jurídico turco (CPT) | Apache 2.0 | Hugging Face (veripazari y newmindai) |
| Qwen/Qwen3-4B (base) | 4B | 40.960 | Generalista multilingüe | Apache 2.0 | Hugging Face |
| Mecellem 1,7B (modelo hermano) | 1,7B | No disponible | Jurídico turco (CPT en 4 fases) | Apache 2.0 | Hugging Face (newmindai) |

El modelo base Qwen3-4B sirve como referencia directa: misma arquitectura y contexto, pero sin especialización jurídica; según la model card, Mecellem lo supera en las cinco métricas de calidad legal evaluadas. El modelo hermano de 1,7B emplea un currículo de cuatro fases y menor capacidad, por lo que se espera un rendimiento inferior en tareas complejas, aunque la información disponible no incluye una comparación numérica directa entre ambos.

## Limitaciones y advertencias

- Riesgo de alucinación en citas normativas y jurisprudencia: el modelo puede generar referencias a artículos o sentencias inexistentes; toda salida debe verificarse contra fuentes oficiales.
- Es un modelo de preentrenamiento continuado, no un asistente ajustado con RLHF/DPO; puede requerir instrucciones muy explícitas y no está optimizado para seguir instrucciones complejas como un modelo conversacional afinado.
- Sesgos potenciales heredados del corpus: jurisprudencia histórica, sesgos de género o ideológicos presentes en resoluciones judiciales y en datos web (FineWeb2, CulturaX).
- Cobertura idiomática limitada: aunque el corpus incluye otros idiomas, el rendimiento fuera del turco y el inglés no está garantizado.
- Ventana de contexto de 40.960 tokens, suficiente para expedientes medios pero insuficiente para corpus documentales muy extensos sin fragmentación.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo en aplicaciones jurídicas (secreto profesional, protección de datos).
- No se documentan evaluaciones de seguridad, sesgo ni robustez adversarial en la información disponible.
- El repositorio es un archivo de terceros (VeriPazarı); conviene contrastar con el repositorio original de newmindai para actualizaciones.

## Enlaces

- Modelo en Hugging Face (archivo): https://huggingface.co/veripazari/Mecellem-Qwen3-4B-TR
- Modelo original: https://huggingface.co/newmindai/Mecellem-Qwen3-4B-TR
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Artículo arXiv: https://arxiv.org/abs/2601.16018
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Plataforma que archiva: https://veripazari.com.tr
