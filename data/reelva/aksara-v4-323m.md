# reelva/AKSARA-v4-323M

## Resumen

AKSARA-v4-323M es un modelo de lenguaje de 323 millones de parámetros (289,5 M sin contar los embeddings) desarrollado por el autor independiente reelva. Se trata de un transformer decoder-only entrenado desde cero —tokenizador incluido— con foco en indonesio, inglés, código y matemáticas, y se publica bajo licencia Apache 2.0. Su objetivo es servir como línea base reproducible y ligera, ejecutable incluso en CPU, con soporte opcional de herramientas offline (calculadora, Python aislado y búsqueda local en Wikipedia).

El modelo emplea una arquitectura densa de 24 capas, dimensión oculta de 1024, FFN SwiGLU de 3072 y atención con GQA (16 cabezas de consulta y 4 de clave/valor), con RMSNorm previo y QK-RMSNorm. El contexto máximo es de 4096 tokens mediante RoPE con theta 100.000, y el vocabulario es de 32.768 tokens ByteLevel BPE con división de dígitos individuales y embeddings atados.

Su relevancia actual radica en la combinación de escala pequeña, entrenamiento completo en 2,7 horas sobre 8× RTX PRO 6000 Blackwell (6,50 B de tokens únicos) y una licencia permisiva, lo que lo hace útil para experimentación, despliegue en entornos con recursos limitados y estudio de recetas de entrenamiento eficientes (WSD, Muon, empaquetado de SFT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, 24 capas, GQA, RMSNorm + QK-RMSNorm, RoPE, SwiGLU |
| Parametros totales | 323.014.656 (323,0 M); 289,5 M sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16 safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 646,1 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 24 capas, d_model de 1024, FFN SwiGLU de dimensión 3072 y atención GQA de 16 cabezas de consulta y 4 de clave/valor con head_dim 64. La normalización usa RMSNorm pre-norm más QK-RMSNorm (eps 1e-6), y las posiciones se codifican con RoPE (theta 100.000, max_seq_len 4096). El tokenizador es un ByteLevel BPE de 32.768 tokens entrenado desde cero con división de dígitos individuales, y los embeddings están atados.

El preentrenamiento siguió un currículo WSD (warmup-stable-decay) con 6,50 B de tokens únicos: 4,98 B en fase estable (FineWeb2-HQ indonesio, FineWeb-Edu, Cosmopedia-v2, Wikipedia ID/EN, CodeParrot, FineMath-4plus) y 1,52 B en annealing con decaimiento 1-√t sobre datos de alta densidad (Wikipedia, libros de texto, matemáticas, código y Dolmino). La validación descendió de forma estrictamente monótona en 27 de 27 pasos hasta una pérdida de 2,2151 (PPL 9,16), sin picos de pérdida. El entrenamiento se realizó en 8× RTX PRO 6000 Blackwell (PCIe, sin NVLink) a 838k tok/s (~58 % MFU en BF16), usando torch.compile, casting BF16 de residuales post-embedding, DDP con bf16_compress_hook y Muon con sharding por rango combinado con AdamW de pesos maestros en FP32.

La fase SFT consta de dos etapas con empaquetado al 100 % (best-fit-decreasing, seq_len 2048, position_ids reiniciados y máscara causal en bloque 4D para evitar fuga de atención entre conversaciones): la etapa 1 usó 252.153 conversaciones públicas y sintéticas verificadas (85,7 M × 2 tokens, pérdida 1,2908, PPL 3,64) y la etapa 2 empleó 76.193 conversaciones de endurecimiento conversacional (18,0 M × 2 tokens, pérdida 1,2238, PPL 3,40). En validación retenida a 6,50 B tokens: code 1,35, math 1,83, en 2,76, id 2,92.

## Capacidades

- Generación de texto en indonesio e inglés con contexto de hasta 4096 tokens.
- Razonamiento básico y respuesta a preguntas de opción múltiple (rendimiento modesto, ver benchmarks).
- Generación de código y matemáticas, con tokenizador optimizado para dígitos individuales y entrenamiento sobre CodeParrot, Magicoder, MBPP, FineMath y GSM8K.
- Soporte de tool calling offline: calculadora basada en AST (admite ceros a la izquierda como `100*09`), ejecución de Python en subproceso aislado y búsqueda local en Wikipedia vía SQLite FTS5 (`cari`).
- Decodificación segura con repetition_penalty aplicado solo al texto generado y no_repeat_ngram_size=6.
- Conversación multi-turno gracias a las etapas de SFT empaquetadas con máscara en bloque.
- No dispone de visión, audio, modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Asistente conversacional en indonesio para atención al cliente: el modelo mantiene diálogos multi-turno dentro de su ventana de 4096 tokens y puede integrarse en backends ligeros con requisitos mínimos de cómputo.
- Tutor de matemáticas elementales con calculadora: mediante tool calling AST, el modelo puede delegar operaciones aritméticas exactas y evitar errores de cálculo, útil en entornos educativos offline.
- Generación de código asistida en editores locales: con 323 M de parámetros y formato safetensors, puede ejecutarse en portátiles para autocompletado y explicación de fragmentos, sin depender de la nube.
- Búsqueda documental offline en indonesio: la herramienta `cari` sobre SQLite FTS5 permite construir un asistente de consulta sobre corpus locales de Wikipedia o manuales internos.
- Prototipado e investigación de recetas de entrenamiento: al ser 100 % from-scratch y reproducible en 2,7 horas, sirve como banco de pruebas para estudiar WSD, Muon, QK-Norm o empaquetado de SFT sin grandes presupuestos.
- Evaluación de pipelines de tool calling en entornos aislados: la ejecución de Python en subproceso y la calculadora permiten probar agentes de un solo paso en condiciones controladas y sin red.
- Despliegue en dispositivos con CPU: a 35,1 tok/s en CPU, es viable para demos interactivas, generación de resúmenes cortos y clasificación textual en entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Conjunto | Metrica | Valor |
|---|---|---|---|
| Multiple choice | IndoMMLU (subconjunto de 300, log-prob) | Accuracy (azar 20 %) | 22,67 |
| Math word problems | GSM8K (primeros 100 de test, closed-book) | Accuracy | 2,0 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB en bfloat16 para los pesos; con caché KV para 4096 tokens y GQA (4 cabezas KV) el consumo adicional es reducido, del orden de unos cientos de MB según lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en 8× RTX PRO 6000 Blackwell, pero la inferencia funciona en GPUs consumer modestas (GTX 1660, RTX 3050, RTX 4060) y en Apple Silicon.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 2 GB o más; también en CPU.
- Opciones de despliegue: el repositorio incluye `demo.py` (selección automática de GPU o CPU) y el paquete `akara.chat` del repositorio de entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: 35,1 tok/s en CPU según el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AKSARA-v4-323M | 323 M | 4096 | id, en | Apache 2.0 | From-scratch, tool calling offline, entrenado en 2,7 h |
| SmolLM2-360M | 360 M | 8192 | en (multilingüe parcial) | Apache 2.0 | Entrenado sobre SmolLM-corpus; sin foco específico en indonesio |
| Qwen2.5-0.5B | 494 M | 32 768 | multilingüe (incluye indonesio) | Apache 2.0 | Mayor escala y contexto; rendimiento superior esperado |
| Gemma 2 2B | 2,6 B | 8192 | multilingüe | Gemma Terms | Mucho mayor tamaño; requiere más VRAM |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de benchmarks de AKSARA solo cubren IndoMMLU y GSM8K.

## Limitaciones y advertencias

- Rendimiento muy limitado en tareas de razonamiento: 22,67 % en IndoMMLU (azar 20 %) y 2 % en GSM8K indican que no es adecuado para problemas matemáticos complejos ni conocimiento factual avanzado.
- Riesgo alto de alucinación en preguntas abiertas, dado el tamaño y el volumen de entrenamiento (6,50 B tokens).
- Contexto máximo de 4096 tokens, inferior al de modelos contemporáneos de tamaño similar.
- Cobertura lingüística restringida a indonesio e inglés; no se garantiza un comportamiento correcto en otras lenguas.
- Los benchmarks declarados no están verificados (`verified: false`) y proceden de subconjuntos reducidos (300 ejemplos en IndoMMLU, 100 en GSM8K).
- El soporte de tool calling es específico del script de demostración y del repositorio de entrenamiento; no se documenta compatibilidad con formatos estándar de function calling de proveedores externos.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no incluye garantías de calidad para producción sin evaluación previa en el dominio objetivo.
- No hay versiones cuantizadas publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue en llama.cpp u Ollama requeriría conversión propia.

## Enlaces

- Hugging Face: https://huggingface.co/reelva/AKSARA-v4-323M
- Informe técnico (PAPER.md): https://huggingface.co/reelva/AKSARA-v4-323M/blob/main/PAPER.md
- Repositorio de entrenamiento (referenciado en la model card): ruta local `/root/llm-from-scratch`, sin URL pública disponible
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
