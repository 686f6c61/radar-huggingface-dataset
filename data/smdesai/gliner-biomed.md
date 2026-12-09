# smdesai/gliner-biomed

## Resumen

GLiNER-BioMed (`bi-small-v1.0`) es un modelo de reconocimiento de entidades nombradas (NER) biomedical de tipo zero-shot, desarrollado originalmente por el grupo ds4dh (Universidad de Amberes) y publicado como `Ihor/gliner-biomed-bi-small-v1.0`. Esta ficha concreta, `smdesai/gliner-biomed`, no es el modelo original en PyTorch, sino una conversion al formato Apple Core AI (`.aimodel`) realizada por el usuario smdesai, pensada para ejecucion totalmente local en iPhone, iPad y Mac con iOS 27+ / macOS 27+.

El modelo resuelve el problema de extraer entidades clinicas y biomedicas (farmacos, enfermedades, genes, proteinas, sintomas, dosis, etc.) sin necesidad de reentrenamiento: el usuario define las etiquetas en tiempo de inferencia y el modelo las localiza en el texto. Es relevante porque combina la flexibilidad zero-shot de la familia GLiNER con una huella reducida (modelo base `bi-small`, hidden size 768) y un empaquetado optimizado para silicio de Apple, lo que permite NER sensible sobre datos clinicos sin salir del dispositivo.

La arquitectura subyacente es un bi-encoder basado en DeBERTa-v2/v3 con cabezas de span (SpanMarkerV0) y un encoder de etiquetas MiniLM; el contexto efectivo esta limitado por ventanas de 512 subtokens / 384 palabras con solapamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder GLiNER: encoder de texto DeBERTa-v2/v3 (hidden 768) + encoder de etiquetas all-MiniLM-L6-v2 + cabeza SpanMarkerV0 (max_width=12) |
| Parametros totales | no disponible (modelo base `bi-small-v1.0`; se eliminan ~3,5 M parametros de BiLSTM no usados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 subtokens / 384 palabras por ventana; textos mayores requieren ventanas deslizantes con solapamiento >= 24 palabras |
| Tipos de cuantizacion | FP16 (recomendado) y FP16 + embeddings INT8 (EMB-W8) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Core AI `.aimodel` (multi-funcion, pesos compartidos) + `config.json` + tokenizadores SentencePiece Unigram (128k) y WordPiece (30k) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder de la familia GLiNER: un encoder de texto procesa el documento y un encoder independiente proyecta las etiquetas de entidad a un espacio comun de 768 dimensiones; la puntuacion se obtiene por producto escalar entre embeddings de span y de etiqueta, seguido de sigmoide y decodificacion greedy de spans (Flat, Nested o Multi-Label). La cabeza `SpanMarkerV0` opera con `max_width=12`, es decir, considera spans de hasta 12 subtokens. El checkpoint upstream incluye pesos de una BiLSTM (`rnn`) que el `BiEncoderSpanModel` nunca invoca; esta conversion los omite (~3,5 M parametros / 14 MB).

La conversion a Core AI introduce varias optimizaciones tecnicas: plegado de la proyeccion de etiquetas (`prompt_rep_layer`) en el entrypoint `encode_labels`, de modo que los embeddings de etiqueta `[C, 768]` se puntuan directamente contra spans sin coste MLP por documento; sustitucion de las operaciones dinamicas de posicion relativa de DeBERTa-v2 por tablas precalculadas (`c2p_pos_table`, `p2c_pos_table`) y mascaras aditivas para estabilidad numerica en GPU/ANE; factorizacion algebraica exacta de `SpanMarkerV0` (proyeccion a nivel de palabra `768 -> 3072` en lugar de `1536 -> 3072` sobre W x 12 spans, con 12x menos MACs en la capa 0); y especializacion en 6 entrypoints estaticos con pesos compartidos (`encode_labels_b16`, `encode_labels_b64`, `encode_text_spans_s64/s128/s256/s512`) para evitar recompilaciones por formas dinamicas en movil. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: el usuario define las etiquetas en inferencia, sin reentrenamiento.
- NER biomedical y clinico: farmacos, enfermedades, genes, proteinas, sintomas, procedimientos, dosis y similares.
- Decodificacion de spans en tres modos: Flat, Nested (entidades anidadas) y Multi-Label (varias etiquetas por span).
- Soporte de un numero arbitrario de tipos de entidad mediante embeddings de etiqueta cacheables.
- Procesamiento de textos largos mediante ventanas deslizantes con solapamiento y fusion de spans por puntuacion.
- Ejecucion totalmente on-device en iPhone, iPad y Mac (iOS 27+ / macOS 27+), sin llamadas a red.
- Idiomas: unicamente ingles.
- No se mencionan tool calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de entidades en historiales clinicos: procesar notas medicas en el dispositivo para poblar campos estructurados (farmaco, dosis, via, diagnostico) sin enviar datos de pacientes a servidores externos, gracias al empaquetado Core AI y a la ejecucion local.
- Anotacion asistida de literatura biomedica: usar etiquetas como "gen", "proteina", "enfermedad" y "farmaco" para preetiquetar articulos y acelerar la revision manual en pipelines de curation.
- De-identificacion y enriquecimiento en apps de salud para iOS/macOS: combinar la deteccion de entidades clinicas con reglas locales para clasificar y enmascarar informacion sensible antes de almacenarla.
- Busqueda semantica sobre corpus clinicos: extraer entidades de documentos y construir indices invertidos entidad-documento que alimenten motores de busqueda internos en hospitales o laboratorios.
- Farmacovigilancia: detectar menciones de farmacos y reacciones adversas en informes y notas para generar alertas tempranas, con la ventaja de que el modelo es zero-shot y admite nuevas categorias sin reentrenar.
- Prototipado rapido de NER en Mac: validar esquemas de etiquetas y calidad de extraccion en local con el bundle FP16 (~358 MB) antes de escalar a un despliegue mayor.
- Extraccion de relaciones preliminar: usar los spans detectados como entrada a un segundo modulo (reglas o un LLM) para construir tripletas entidad-relacion-entidad en informes biomedicos.

## Benchmarks y rendimiento

La model card no publica metricas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), pero si ofrece una comparacion de paridad de entidades frente a la referencia PyTorch FP32:

| Bundle | Precision | Tamano `.aimodel` | Paridad de entidades vs FP32 | Max diff de probabilidad |
|---|---|---|---|---|
| `fp16/` | FP16 (recomendado) | ~358 MB | 100,00 % (94/94 TP, 0 FP, 0 FN) | 0,00126 |
| `emb_w8/` | FP16 + INT8 embeddings | ~253 MB | 99,47 % (94 TP, 1 FP, 0 FN) | 0,02091 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no aplica en el sentido tradicional; el bundle FP16 ocupa ~358 MB y el EMB-W8 ~253 MB en disco, y debe caber en memoria unificada del dispositivo.
- Plataformas soportadas: iPhone, iPad y Mac con iOS 27+ / macOS 27+, usando el runtime Apple Core AI (`.aimodel`).
- GPU/ANE: la conversion esta optimizada para GPU y Neural Engine de Apple; no se documenta soporte para CUDA, ROCm ni CPU x86.
- Cabe en hardware de consumo: si, en dispositivos Apple compatibles; no se indica compatibilidad con GPUs NVIDIA/AMD.
- Opciones de despliegue: runtime Core AI de Apple; el modelo upstream `Ihor/gliner-biomed-bi-small-v1.0` puede desplegarse con la libreria `gliner` en PyTorch, pero esta conversion concreta no.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smdesai/gliner-biomed` (esta ficha) | no disponible (base bi-small) | 512 subtokens / 384 palabras por ventana | NER zero-shot biomedical, Core AI on-device | Apache 2.0 | Hugging Face, formato `.aimodel` |
| `Ihor/gliner-biomed-bi-small-v1.0` | no disponible (bi-small) | mismo esquema de ventanas GLiNER | NER zero-shot biomedical, PyTorch | Apache 2.0 | Hugging Face, libreria `gliner` |
| `ds4dh/GLiNER-biomed` (suite) | varios tamanos | segun variante | Suite de modelos NER biomedical zero-shot | Apache 2.0 | GitHub / Hugging Face |
| Modelos NER biomedical supervisados (p. ej. BioBERT/PubMedBERT fine-tuned) | ~110 M tipico | 512 tokens | NER supervisado, etiquetas fijas | variable | Hugging Face |

La ventaja diferencial de esta conversion frente al modelo upstream es el empaquetado Core AI y la paridad numerica documentada; la desventaja es que queda restringida al ecosistema Apple. Frente a NER supervisado clasico, GLiNER ofrece flexibilidad zero-shot pero con menor control sobre el esquema de etiquetas.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Ventana efectiva de 512 subtokens / 384 palabras; textos largos requieren ventanas deslizantes con solapamiento >= 24 palabras y fusion de spans, lo que puede introducir duplicados o cortes en fronteras.
- El modelo es zero-shot: la calidad depende fuertemente de como se formulan las etiquetas; etiquetas ambiguas o muy genericas degradan la precision.
- Riesgo de alucinacion de spans: puede generar entidades espurias en texto ruidoso o no clinico.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser un modelo biomedical entrenado sobre literatura, puede infrarepresentar terminologia de especialidades minoritarias o variantes dialectales.
- Restriccion de plataforma: el bundle `.aimodel` solo se ejecuta en iOS 27+ / macOS 27+ con el runtime Core AI; no es portable a otros stacks sin reconvertir.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda mantener la atribucion al modelo upstream y citar el paper de GLiNER-BioMed.
- Para uso clinico real es imprescindible validacion local: la paridad documentada es frente al modelo FP32, no frente a anotacion humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de validacion externa.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/smdesai/gliner-biomed
- Modelo base upstream: https://huggingface.co/Ihor/gliner-biomed-bi-small-v1.0
- Repositorio GLiNER-biomed (ds4dh): https://github.com/ds4dh/GLiNER-biomed
- Paper GLiNER-BioMed (Bioinformatics, 2026): doi 10.1093/bioinformatics/btag322
- Descarga del bundle FP16: `hf download smdesai/gliner-biomed --include "gliner-biomed-bi-small-v1.0-fp16/*" --local-dir ./models`
- Descarga del bundle EMB-W8: `hf download smdesai/gliner-biomed --include "gliner-biomed-bi-small-v1.0-emb_w8/*" --local-dir ./models`
