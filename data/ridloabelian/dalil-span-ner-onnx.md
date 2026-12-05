# ridloabelian/dalil-span-ner-onnx

## Resumen

`dalil-span-ner-onnx` (nombre interno `dalil-span-ner-v1`) es un modelo de reconocimiento de entidades nombradas (NER) especializado en la extracción de referencias y citas islámicas (Corán, hadiz y fiqh) en textos multilingües. Lo desarrolla el autor independiente ridloabelian y se construye sobre el encoder `intfloat/multilingual-e5-small` mediante una cabeza de clasificación de tokens con esquema BIO de 11 etiquetas. El modelo está pensado como complemento neuronal "zero-PyTorch" a las herramientas `dalil-guard` y `DarsNote` del mismo autor, que procesan transcripciones de audio generadas por Whisper.

El problema que resuelve es concreto: en transcripciones ASR de conferencias islámicas en indonesio, árabe e inglés, las citas y los textos coránicos aparecen sin delimitadores (sin comillas ni corchetes), por lo que las expresiones regulares deterministas fallan al localizar los fragmentos citados. El modelo recupera tanto las referencias (`QURAN_REF`, `HADITH_REF`, `FIQH_REF`) como los textos citados (`QURAN_QUOTE`, `HADITH_QUOTE`) incluso sin puntuación.

Con 117,5 millones de parámetros totales, se distribuye en dos formatos: un ONNX QInt8 por canal de 112,81 MB y unos pesos Safetensors FP16 de 224,16 MB. Su licencia MIT y su tamaño reducido lo hacen desplegable en hardware modesto; el autor indica que el entrenamiento se realizó en una GTX 1060 de 6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa small, base `intfloat/multilingual-e5-small`) con cabeza de clasificación de tokens BIO-11 |
| Parametros totales | 117.510.155 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (Safetensors), QInt8 por canal (ONNX) |
| Idiomas soportados | Indonesio (id), arabe (ar), ingles (en), multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (QInt8 y FP32), Safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer de tipo XLM-RoBERTa small, y le añade una cabeza de clasificación de tokens con esquema BIO de 11 etiquetas (5 tipos de entidad más prefijos B/I y la etiqueta O). Según la model card, los `word_embeddings` permanecen congelados y solo se entrenan la torre transformer (21,50 M de parámetros entrenables) y la cabeza BIO. El entrenamiento se realizó en FP32 puro sobre una NVIDIA GeForce GTX 1060 de 6 GB.

La innovación principal no está en la arquitectura sino en el objetivo: extraer spans de *dalil* (evidencia textual islámica) en transcripciones ASR sin delimitadores. Las etiquetas cubren `QURAN_REF`, `QURAN_QUOTE`, `HADITH_REF`, `HADITH_QUOTE` y `FIQH_REF`, con soporte para formatos canónicos de URI (`quran:2:275`, `hadith:bukhari:1`, `fatwa:dsn_mui:04`), citas en indonesio, inglés y árabe, y referencias a fatwas contemporáneas (DSN-MUI, AAOIFI, IIFA, PSAK, Shamela). La model card documenta auditorías de paridad: diferencia máxima absoluta PyTorch FP32 frente a ONNX FP32 de 5,72e-06, invariancia ante padding por lotes de 0,00e+00, paridad de tokenización SentencePiece frente a `AutoTokenizer` con 0 discrepancias en 500 casos y similitud coseno FP32 frente a QInt8 de 0,999680. También se declaran comprobaciones de fuga de datos con solapamiento cero en suras, libros de hadiz, URIs del benchmark, fatwas y texto.

## Capacidades

- Extracción de entidades nombradas con esquema BIO-11 sobre cinco tipos de entidad islámicas.
- Detección de referencias coránicas en múltiples formatos: `QS. Al-Baqarah: 275`, `Al Baqarah 275`, `سورة الإخلاص آية ١`, `quran:2:275`.
- Detección de citas coránicas, tanto entrecomilladas como sin comillas ni puntuación (estilo transcripción Whisper).
- Detección de referencias a colecciones de hadiz: `HR. Bukhari no. 1`, `Sahih Muslim 93`, `صحيح مسلم رقم ١`, `hadith:bukhari:1`.
- Detección de *matan* (texto) de hadiz, entrecomillado o no.
- Detección de referencias a fiqh contemporáneo: fatwas DSN-MUI, AAOIFI, IIFA, PSAK y Shamela.
- Capacidad multilingüe en indonesio, árabe e inglés dentro del mismo modelo.
- Inferencia sin PyTorch mediante ONNX Runtime y SentencePiece.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo discriminativo de clasificación de tokens.

## Casos de uso

- Procesamiento de transcripciones de conferencias islámicas: el modelo identifica referencias y citas en bruto generadas por Whisper, donde la ausencia de puntuación impide el uso de expresiones regulares; el autor reporta F1 exacto de 0,9890 en el split retenido de "Unquoted Kajian".
- Indexación y búsqueda de evidencia textual: extraer spans de `QURAN_QUOTE` y `HADITH_QUOTE` permite construir un índice de citas verificables a partir de grabaciones o documentos, útil para motores de búsqueda temáticos.
- Verificación de citas en publicaciones: detectar `QURAN_REF`, `HADITH_REF` y `FIQH_REF` en artículos o fatwas para comprobar que las referencias siguen formatos canónicos y son localizables.
- Enriquecimiento de bases de datos documentales: poblar campos estructurados (sura:aya, libro:numero, fatwa:id) a partir de texto libre multilingüe, alimentando sistemas de consulta.
- Moderación y control de calidad en plataformas de contenido religioso: marcar automáticamente fragmentos citados para revisión editorial o para evitar atribuciones erróneas.
- Análisis de corpus de fiqh contemporáneo: extraer referencias normativas (AAOIFI, DSN-MUI, PSAK) en documentación financiera islámica para auditoría o clasificación.
- Despliegue en entornos con recursos limitados: al ser un ONNX QInt8 de 112,81 MB sin dependencia de PyTorch, puede ejecutarse en CPU en servicios ligeros o en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Todos los conjuntos son estrictamente zero-shot respecto al entrenamiento, con solapamiento cero de URIs, suras, libros de hadiz y texto.

| Benchmark | Items | Metrica | Regex baseline | PyTorch FP32 | INT8 ONNX |
|---|---|---|---|---|---|
| Held-out formatted (`test`) | 640 | Exact Micro F1 | 0,9187 | 0,9934 | 0,9934 |
| Held-out unquoted kajian (`test`) | 600 | Exact Micro F1 | 0,6546 | 0,9882 | 0,9890 |
| Hard negatives (`Pasal`, `HR Dept`, técnicos) | 400 | False Positive Rate | 0,1350 | 0,0000 | 0,0000 |
| Zero-shot `dalil-citation-bench` (formatted) | 270 | Exact / Relaxed F1 | 1,0000 / 1,0000 | 0,9785 / 0,9826 | 0,9796 / 0,9816 |
| Zero-shot `dalil-citation-bench` (unquoted) | 270 | Exact / Relaxed F1 | 0,7171 / 0,7198 | 0,9482 / 0,9938 | 0,9502 / 0,9959 |
| Zero-shot `fiqh-muashir` (59 fatwas) | 59 | Exact / Relaxed F1 | 0,8000 / 0,8000 | 0,9542 / 0,9542 | 0,9620 / 0,9620 |

Desglose por entidad en `dalil-citation-bench` (unquoted, INT8):

| Entidad | Casos gold | Regex Exact F1 | INT8 Exact F1 | INT8 Relaxed F1 |
|---|---|---|---|---|
| `QURAN_REF` | 164 | 1,0000 | 1,0000 | 1,0000 |
| `QURAN_QUOTE` | 138 | 0,0000 | 0,8623 | 1,0000 |
| `HADITH_REF` | 98 | 1,0000 | 1,0000 | 1,0000 |
| `HADITH_QUOTE` | 72 | 0,0000 | 0,9324 | 0,9730 |
| `FIQH_REF` | 8 | 1,0000 | 1,0000 | 1,0000 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en QInt8 ONNX (pesos de 112,81 MB más activaciones de un encoder small); alrededor de 0,5 GB en FP16 Safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el autor entrenó en una GTX 1060 de 6 GB. Para inferencia, una GTX 1650, RTX 3050 o superior es más que suficiente; A100/H100 no son necesarias.
- Cabe en GPU de consumo y también en CPU: el modelo está publicado como ONNX precisamente para ejecución sin PyTorch.
- Opciones de despliegue: ONNX Runtime (vía `pip install onnxruntime sentencepiece numpy`), con el script `inference_example.py` incluido en el repositorio. No se documenta soporte para vLLM, TGI o llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dalil-span-ner-onnx` | 117,5 M | No disponible | NER de citas islámicas (BIO-11) | MIT | Hugging Face (ONNX + Safetensors) |
| `intfloat/multilingual-e5-small` (base) | ~118 M | No disponible | Embeddings multilingües | MIT | Hugging Face |
| Regex determinista (`extract.go`, baseline del autor) | No aplica | No aplica | Extracción de citas por patrones | No disponible | Repositorio del autor |

No se dispone de información sobre otros modelos NER especializados en dominio islámico comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni razona; solo etiqueta tokens. No debe evaluarse como un LLM.
- Sesgos conocidos: no documentados en la model card; el dominio de entrenamiento se limita a textos islámicos en indonesio, árabe e inglés, por lo que el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la delimitación de spans, especialmente en `QURAN_QUOTE` (F1 exacto de 0,8623 en el conjunto zero-shot).
- Limitaciones de idioma: aunque la base es multilingüe, el entrenamiento se centra en indonesio, árabe e inglés; otros idiomas no están evaluados.
- Longitud de contexto: no disponible; al derivar de un encoder small, la ventana efectiva es limitada y no se especifica en la información.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene revisar las condiciones de la licencia de la base `intfloat/multilingual-e5-small` (también MIT).
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; los valores de F1 muy altos deben tomarse con cautela.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/dalil-span-ner-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench
- Dataset de fiqh: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Repositorio `dalil-guard`: https://github.com/ridloabelian/dalil-guard
- Repositorio `DarsNote`: https://github.com/ridloabelian
- Modelo de transcripción relacionado: https://huggingface.co/ridloabelian/kajian-id-ar-whisper-lora
