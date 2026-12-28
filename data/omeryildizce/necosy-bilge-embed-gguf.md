# omeryildizce/Necosy-Bilge-Embed-GGUF

## Resumen

Necosy-Bilge-Embed-GGUF es una conversión a formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado por el autor independiente Ömer Yıldız (Necosy) a partir del modelo base publicado por TÜBİTAK BİLGEM. Se trata de un modelo de extracción de características (feature-extraction) orientado a búsqueda semántica en textos en turco e inglés: convierte pasajes y consultas en vectores de 2048 dimensiones para recuperar el fragmento más relevante. No es un modelo generativo: no produce respuestas, resúmenes ni conversaciones.

El modelo base tiene 1.268.058.144 parámetros y este repositorio redistribuye cuatro niveles de cuantización GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) generados desde el modelo en FP16 mediante las herramientas de `llama.cpp`. La licencia es la Bilge Community 1.0, una licencia propietaria/comunitaria definida por TÜBİTAK BİLGEM. Su relevancia radica en ofrecer una opción ligera (831,92 MB en Q4_K_M) y ejecutable localmente, incluso en móviles, para búsqueda semántica en turco, un idioma relativamente poco cubierto por los modelos de embeddings abiertos habituales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer codificador con atención bidireccional (non-causal) y pooling por media (mean pooling) |
| Parámetros totales | 1.268.058.144 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | GGUF: Q4_K_M (831,92 MB), Q5_K_M (935,73 MB), Q6_K (1.046,03 MB) y Q8_0 (1.353,12 MB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community 1.0 (licencia "other", enlace: https://bilge.gov.tr/license) |
| Formato de pesos | GGUF (generado desde safetensors del modelo base) |

Dimensión del embedding: 2048. Salida L2-normalizada.

## Arquitectura y entrenamiento

El modelo es una conversión pura de formato de los pesos de BILGEM-AI/Bilge-embedding-1B (revisión `6bbb99d95649c27e6787f6fb1e54c2d059a3c41c`). No se ha realizado ningún entrenamiento ni ajuste fino adicional: el proceso consistió en convertir el `model.safetensors` original en un GGUF en F16 verificado y, a partir de ese mismo archivo F16, generar las cuatro cuantizaciones con `llama.cpp` (commit `5dbb191752a217f1269217fbaa3cb71b811da5d8`). No hay información sobre la composición del dataset de entrenamiento original, el número de tokens utilizados, ni si se aplicaron técnicas como RLHF o DPO; todos esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

Como modelo de embeddings, la arquitectura emplea atención bidireccional en lugar de causal, lo que permite que cada token represente el contexto completo antes de aplicar el pooling por media. El texto se procesa en modo "feature-extraction" con una ventana de trabajo de 512 tokens. El autor documenta manifiesto de procedencia (`provenance.json`), sumas de verificación (`SHA256SUMS.txt`) y hash SHA-256 del archivo original y de cada GGUF generado, lo que facilita la trazabilidad de la conversión.

## Capacidades

- Extracción de embeddings de texto: genera vectores de 2048 dimensiones, L2-normalizados, para similitud semántica y recuperación de información.
- Búsqueda semántica monlingüe en turco y bilingüe con consultas/pasajes en inglés.
- Prefijos específicos documentados: para la consulta, `Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: <consulta>`; para los pasajes, un espacio inicial (` <pasaje>`).
- Compatibilidad con `llama.cpp` vía `llama-embedding` y con servidores compatibles con el esquema de endpoints de embeddings.
- No soporta generación de texto, chat, tool calling, razonamiento, visión ni audio: el modelo no está entrenado para estas tareas.
- El processado de contexto se limita a pasajes de hasta 512 tokens con pooling por mean (debe configurarse explícitamente `--pooling mean`).

## Casos de uso

- Búsqueda semántica sobre documentación técnica en turco: indexación de manuales, guías o bases de conocimiento con vectores de 2048 dimensiones y recuperación del pasaje más cercano a una consulta natural. La ventana de 512 tokens obliga a fragmentar los documentos en pasajes de aproximadamente esa longitud.
- Asistente de preguntas y respuestas con contexto (RAG): integrar el modelo como componente de recuperación antes de pasar los resultados a un modelo generativo. Es útil como fase de retrieval barata (bajo 1,5 GB en Q8_0), aunque el entrenamiento del generador depende del caso.
- Búsqueda en corpus bilingües turco-inglés: al soportar ambos idiomas, sirve para alinear consultas escritas en inglés con documentos originales en turco en entornos multilingües.
- Indexación local en dispositivos: el autor reporta ejecución en un iPhone SE de 2.ª generación con 939 MB de RSS para Q4_K_M y una mediana de 25,3 s para el OCR y indexación de 5 páginas, lo que lo hace viable en aplicaciones móviles o de escritorio sin conexión.
- Deduplicación y clustering de documentos: utilizar la similitud coseno entre embeddings para agrupar artículos redundantes o detectar duplicados semánticos en bases documentales.
- Filtrado de candidatos en motores de búsqueda empresariales: como primera capa de reordenación semántica (re-ranking) sobre resultados de búsqueda léxica, aprovechando la ventaja de latencia (~1.100 ms p95 en móvil para Q4_K_M).
- Revisiones de cobertura de políticas o base jurídica turca: aunque el autor advierte que el modelo no produce asesoramiento legal ni médico, puede usarse para localizar pasajes de normativas o contratos antes de su revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, HumanEval, etc.) en la información disponible. El autor proporciona, en su lugar, mediciones internas sobre datos sintéticos y kurgivos:

Proximidad a los vectores FP32 originales (200 ejemplos ficticios):

| Fichero | Coincidencia de tokenizer | Cos. mínima | Cos. media | < 0,97 |
|---|---:|---:|---:|---:|
| Q4_K_M | 200/200 | 0,98293 | 0,99235 | 0 |
| Q5_K_M | 200/200 | 0,99456 | 0,99757 | 0 |
| Q6_K | 200/200 | 0,99669 | 0,99875 | 0 |
| Q8_0 | 200/200 | 0,99964 | 0,99984 | 0 |

Calidad de búsqueda (Top-1 / Top-5, MRR, falsos positivos negativos):

| Fichero | 46 consultas: Top-1 / Top-5 / MRR / FP neg. | M05 dev (300): Top-1 / Top-5 / MRR / FP neg. | M05 bloqueado (200) |
|---|---|---|---|
| Q4_K_M | 31/36 · 36/36 · 0,9190 · 2/10 | 168/240 (70,0 %) · 220/240 (91,7 %) · 0,7853 · 2/60 | 116/160 · 145/160 · 0,7906 · 6/40 |
| Q5_K_M | 30/36 · 36/36 · 0,9051 · 2/10 | 163/240 · 219/240 · 0,7687 · 1/60 | no medido |
| Q6_K | 30/36 · 36/36 · 0,9051 · 2/10 | 167/240 · 218/240 · 0,7811 · 1/60 | no medido |
| Q8_0 | 31/36 · 36/36 · 0,9190 · 2/10 | 164/240 · 218/240 · 0,7738 · 1/60 | no medido |

Notas del autor: los resultados se midieron con datos ficticios, preprocesado idéntico en los cuatro modos y una ventana de 512 caracteres / como máximo 2 frases por pasaje. En el conjunto bloqueado (solo evaluado para Q4), el MRR de 0,7906 no alcanza el objetivo de 0,80 y el FP negativo de 6/40 (15 %) supera el objetivo de <= 10 %. No hay mediciones en el conjunto bloqueado para Q5, Q6 ni Q8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo, sin sobrecarga relevante al ser un encoder pequeño. Entre ~0,83 GB (Q4_K_M) y ~1,35 GB (Q8_0) de memoria.
- GPU recomendadas: cualquier GPU con más de ~2 GB de VRAM sirve; no requiere GPUs de datacenter. El autor midió en Mac Apple Silicon con Metal Swift y en un iPhone SE 2.ª generación.
- ¿Cabe en GPU consumer? Sí, en prácticamente cualquier GPU moderna (RTX 3050, RTX 4060, GTX 1660, etc.), también en CPU y en móviles.
- Opciones de despliegue: `llama.cpp` con `llama-embedding` (y `--pooling mean`), integración como servidor compatible con endpoints de embeddings, y bibliotecas derivadas de llama.cpp para Python, Mac y móviles.
- Latencia y throughput: el autor reporta en iPhone SE 2.ª gen.: Q4_K_M 939 MB RSS, p95 de 1.148 ms por consulta, mediana de 25,3 s para OCR + indexación de 5 páginas; Q8_0 1.169 MB RSS, p95 de 1.963 ms y mediana de 28,0 s. Corrección numérica en Mac Metal Swift: en la variante de 46 consultas, Q4 MRR varió de 0,9190 a 0,9236 entre ejecuciones. No hay cifras de throughput en batalla ni en GPU de escritorio.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables evaluados directamente contra este. Como referencia del mismo nicho (embeddings multilingües pequeños), el usuario debería considerar alternativas habituales, pero los datos de comparación no están disponibles en la información proporcionada. El autor señala el origen en BILGEM-AI/Bilge-embedding-1B (mismo modelo en formato safetensors, sin cuantización), única alternativa directamente comparable con información disponible:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Necosy-Bilge-Embed-GGUF | 1.268.058.144 | 512 tokens | Bilge Community 1.0 | GGUF (4 cuantizaciones) | Hugging Face, ejecutable en llama.cpp |
| BILGEM-AI/Bilge-embedding-1B | 1.268.058.144 | no disponible (según documentación del base) | Bilge Community 1.0 | safetensors | Hugging Face |

## Limitaciones y advertencias

- Validación insuficiente: todos los resultados de calidad se obtuvieron con datos ficticios/sintéticos. No demuestran precisión sobre documentos reales, campos variados del turco ni OCR de cámara. La validación en producción queda pendiente.
- Objetivos no cumplidos: en el conjunto bloqueado de 200 consultas, solo medido para Q4, el MRR (0,7906 < 0,80) y el FP negativo (15 % > 10 %) incumplen los objetivos propuestos por el propio autor.
- Riesgo de falsos positivos: el autor advierte que pueden producirse coincidencias erróneas en documentos de usuario; con Q4_K_M el FP negativo alcanza 6/40 (15 %).
- Contexto corto: solo 512 tokens, lo que obliga a fragmentar documentos y aumenta el coste de indexación; ventanas mayores requieren troceado.
- Sin capacidades generativas: no es un chatbot ni un modelo de resumen; no puede responder preguntas, resumir ni redactar.
- No es un modelo oficial: el autor declara no tener relación, respaldo ni patrocinio de TÜBİTAK o BİLGEM; el modelo no está entrenado ni afinado, solo convertido.
- Restricciones de licencia: la licencia Bilge Community 1.0 puede imponer condiciones de uso, atribución o restricciones comerciales que deben revisarse en https://bilge.gov.tr/license antes de usarlo en producción.
- Idiomas limitados a turco e inglés; el comportamiento en otros idiomas no está documentado.
- Advertencia del autor: el modelo no produce asesoramiento legal ni médico; las respuestas y coincidencias deben ser verificadas por el usuario contra el documento fuente.
- Carencias de medición: no existe evaluación sobre conversaciones reales ni mediciones en un segundo dispositivo de gama alta (4 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omeryildizce/Necosy-Bilge-Embed-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Sitio del autor: https://necosy.com
- Contacto del autor: info@necosy.com
- Ficheros de procedencia (referenciados en la model card): [provenance.json](provenance.json), [SHA256SUMS.txt](SHA256SUMS.txt)
- Hash del `model.safetensors` original: `897be5643445420ac10cf152b6c812a54519e738225b186cfc45bba8881df27f`
- Commit de llama.cpp usado en la conversión: `5dbb191752a217f1269217fbaa3cb71b811da5d8`
- Revisión del modelo base: `6bbb99d95649c27e6787f6fb1e54c2d059a3c41c`
