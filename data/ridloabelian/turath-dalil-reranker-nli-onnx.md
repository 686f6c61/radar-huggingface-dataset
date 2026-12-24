# ridloabelian/turath-dalil-reranker-nli-onnx

## Resumen

turath-dalil-reranker-nli-onnx (nombre interno turath-dalil-reranker-v1) es un cross-encoder multilingue de dos cabezas desarrollado por ridloabelian y pensado para la fase de reordenacion (stage-2) de pipelines RAG y la verificacion de citas religiosas (dalil) en dominio islamico. Se ha obtenido por fine-tuning de cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (Apache-2.0), congelando los word embeddings y entrenando 21,64 millones de parametros sobre Apple Silicon (MPS). El repositorio pesa 0,4 GB y los metadatos del Hub declaran 117.645.701 parametros de pesos.

El modelo resuelve dos tareas en una sola pasada: por un lado devuelve relevance_logits [B, 1] para reordenar los candidatos recuperados por un bi-encoder de primera fase; por otro, nli_logits [B, 4] que clasifican la relacion entre una cita y la fuente en cuatro clases (supported, partial_truncated, contradicted_or_altered y unrelated). Se distribuye en ONNX QInt8 por canal (112,95 MB) acompanado de safetensors FP16 (224,41 MB), lo que facilita el despliegue en CPU y en entornos con poca memoria.

Su relevancia actual radica en que cubre un hueco poco atendido: la verificacion de groundings epistemicos en arabe, indonesio e ingles para textos de Coran, hadiz y fiqh, con auditorias de fuga cero (surah_overlap=0, hadith_chapter_overlap=0, dalil_bench_uri_overlap=0) y una paridad numerica documentada entre FP32 y INT8 (coseno minimo por cabeza de 0,999720). Junto a turath-fiqh-embed-onnx y dalil-span-ner-onnx forma un pipeline completo de recuperacion y verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer (MiniLMv2-L12-H384) con dos cabezas de clasificacion: relevance_logits [B, 1] y nli_logits [B, 4] |
| Parametros totales | 117.645.701 (metadatos del Hub); 21,64 M entrenables con word_embeddings congelados |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | QInt8 por canal en ONNX (int8_qint8_per_channel_gather); safetensors en FP16 |
| Idiomas soportados | indonesio (id), arabe (ar), ingles (en) y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (112,95 MB QInt8) y safetensors (224,41 MB FP16) |

| Metadato adicional | Valor |
|---|---|
| Modelo base | cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 |
| Libreria | ONNX |
| Pipeline | text-classification |
| Tamano del repositorio | 0,4 GB |
| Descargas | 126 |
| Fecha de creacion | 2026-12-05 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder estandar de 12 capas MiniLMv2 (dimension oculta 384) sobre el que se anaden dos cabezas lineales independientes: una de regresion para la relevancia query-documento y otra de clasificacion de cuatro clases para el NLI de grounding. Hereda el tokenizador multilingue (pair parity de 0/500 discrepancias frente a AutoTokenizer de Hugging Face) del modelo base mmarco-mMiniLMv2. El entrenamiento se realizo en Apple Silicon sobre backend MPS congelando los word_embeddings (21,64 M parametros entrenables) y aplicando WiSE-FT con alpha=1.00.

Los datos provienen de los datasets ridloabelian/dalil-citation-bench (210 casos citados), ridloabelian/fiqh-muashir y ridloabelian/indonesian-ziswaf-standards, con una auditoria documentada de fuga cero entre particiones y evaluacion (surah_overlap=0, hadith_chapter_overlap=0, dalil_bench_uri_overlap=0, pair_text_overlap=0, fiqh_muashir_overlap=0, forbidden_hits=0). La cuantizacion QInt8 por canal se valida con una similitud coseno minima por cabeza de 0,999720 frente a FP32. La model card tambien documenta paridad numerica: diferencia maxima absoluta PyTorch FP32 frente a ONNX FP32 de 1,14e-05, invarianza a padding por lotes de 2,50e-06.

## Capacidades

- Reordenacion de fragmentos (stage-2 reranking): puntua pares (query, candidato) mediante relevance_logits [B, 1], pensada para reordenar el Top-20 devuelto por un bi-encoder de primera fase.
- Verificacion de citas (NLI de grounding): nli_logits [B, 4] distingue supported, partial_truncated, contradicted_or_altered y unrelated, permitiendo rechazar citas invalidas o manipuladas.
- Razonamiento hibrido: el autor recomienda combinar z-scores de stage-1 y stage-2 (0,5 * z(S1) + 0,5 * z(S2)), con mejoras documentadas en 7 de 8 suites respecto a la primera fase.
- Multilingue de cobertura limitada al triangulo id / ar / en, con tareas cruzadas como consulta en indonesio contra fuente en arabe (id -> ar) y en ingles contra fuente en arabe (en -> ar).
- Tramitacion clasica de clasificacion de texto via pipeline text-classification.
- Integracion en pipeline ONNX Runtime con cuantizacion QInt8 lista para produccion en CPU.
- No dispone de tool calling, generacion de texto, capacidades de vision, audio, modo razonamiento explicito ni agentes multi-paso: por su arquitectura es un modelo de clasificacion y puntuacion.

## Casos de uso

- Reordenador de stage-2 en un pipeline RAG de dominio islamico: tras recuperar los 20 mejores fragmentos con turath-fiqh-embed-onnx, el modelo pontua pares (consulta, dalil) y reordena por relevance_logits; el autor documenta mejoras de MRR@10 en 7 de 8 suites con la combinacion hibrida 50/50.
- Verificacion automatica de citas en respuestas generadas: el NLI de cuatro clases permite descartar citas contradictorias o alteradas antes de publicarlas; con 0,9919 de recall de rechazo y 0,9801 de F1 sobre citas invalidas en zero-shot.
- Moderacion de contenido religioso: filtrar respuestas de un chatbot donde la cita aportada no respalda la afirmacion, usando la clase unrelated o contradicted_or_altered para activar un aviso.
- Busqueda de hadiz tranliterado en indonesio o ingles contra corpus en arabe: el modelo obtiene 0,9105 MRR@10 en la suite Test Hadith ID->AR y 0,9321 en EN->AR, util para un buscador filologico que cruza idiomas.
- Recuperacion en tafsir y comentarios coranicos: mejora la reordenacion de fragmentos de tafsir (MRR@10 pasa de 0,1910 en stage-1 a 0,2900 en hibrido S1+S2 en la suite Test Quran Tafsir).
- Analisis de conformidad normativa financiera islamica: aplicado al dataset ziswaf PSAK (0,3471 MRR@10 en hibrido), sirve para localizar referencias en documentos contables o regulatorios.
- Evaluacion offline de sistemas RAG: como discriminador de citas, sirve de juez en conjuntos de validacion para medir si las fuentes recuperadas respaldan las respuestas generadas.
- Despliegue en entornos con poca CPU o notebooks: el modelo ONNX QInt8 de 112,95 MB corre en CPU sin GPU dedicada, adecuado para portales web con trafico moderado.

## Benchmarks y rendimiento

Tabla de reordenacion (top-20 reranking). Datos declarados por el autor, verificados=false; cifras en formato MRR@10 / R@1.

| Suite | Consultas | Stage-1 INT8 | Stage-2 FP32 | Stage-2 INT8 | Hibrido S1+S2 | Pool@20 |
|---|---:|---:|---:|---:|---:|---:|
| Test Quran (id -> ar) | 300 | 0,9106 / 0,8667 | 0,8998 / 0,8600 | 0,9005 / 0,8633 | 0,9342 / 0,9000 | 0,9867 |
| Test Quran Tafsir (id -> ar) | 300 | 0,1910 / 0,1233 | 0,2244 / 0,1400 | 0,2228 / 0,1333 | 0,2900 / 0,2233 | 0,4533 |
| Test Hadith (id -> ar) | 300 | 0,8403 / 0,7867 | 0,9118 / 0,9000 | 0,9105 / 0,8967 | 0,9028 / 0,8800 | 0,9400 |
| Test Hadith (en -> ar) | 300 | 0,8853 / 0,8133 | 0,9395 / 0,9033 | 0,9321 / 0,8900 | 0,9435 / 0,9067 | 0,9900 |
| Zero-Shot fiqh-muashir (ar -> id) | 59 | 0,7909 / 0,6949 | 0,7288 / 0,5763 | 0,7341 / 0,5932 | 0,8297 / 0,7119 | 1,0000 |
| Zero-Shot fiqh-muashir (en -> id) | 59 | 0,7896 / 0,6780 | 0,8566 / 0,7797 | 0,8473 / 0,7627 | 0,8482 / 0,7458 | 1,0000 |
| Zero-Shot fiqh -> primary dalil | 59 | 0,2048 / 0,0452 | 0,0505 / 0,0000 | 0,0475 / 0,0000 | 0,1319 / 0,0254 | 0,6949 |
| Zero-Shot ziswaf PSAK | 153 | 0,3079 / 0,2362 | 0,3425 / 0,2222 | 0,3406 / 0,2213 | 0,3471 / 0,2400 | 0,6275 |

Tabla de grounding y verificacion NLI.

| Suite | N | Metrica | Stage-2 FP32 | Stage-2 INT8 |
|---|---:|---|---:|---:|
| Held-Out test_dalil_nli (suras y capitulos disjuntos) | 1200 | 4-Class Acc / Macro F1 | 0,9750 / 0,9751 | 0,9758 / 0,9759 |
| Zero-Shot dalil-citation-bench (210 citas) | 210 | Strict 3-Class Macro F1 | 0,9732 | 0,9732 |
| Zero-Shot dalil-citation-bench (210 citas) | 210 | Invalid F1 / Rej Recall / FRR | 0,9801 / 0,9919 / 0,0465 | 0,9801 / 0,9919 / 0,0465 |

Paridad declarada: PyTorch FP32 vs ONNX FP32 max abs diff 1,14e-05; invarianza a padding 2,50e-06; paridad de tokenizador 0/500 discrepancias; coseno minimo por cabeza FP32 vs QInt8 0,999720.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible. El ONNX QInt8 pesa 112,95 MB y el safetensors FP16 224,41 MB; con batch pequeno cabe comodamente en 1-2 GB de RAM/VRAM.
- GPU recomendadas: no disponibles en la documentacion. Al ser un cross-encoder MiniLM de 12 capas es ejecutable en una RTX 4090, A100 o H100 sin problemas de capacidad, pero no se declaran cifras de throughput en esas tarjetas.
- GPU de consumo: cabe en cualquier GPU consumer (por ejemplo GTX 1660, RTX 3060 o superiores) por el reducido tamano del modelo, y en CPU pura con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio), y por herencia del modelo base el safetensors puede cargarse en frameworks PyTorch/Transformers. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; cross-encoder en formato ONNX tampoco es el objetivo habitual de vLLM o TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: documentado en Apple Silicon con backend MPS, sin cifras de tiempo ni de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| turath-dalil-reranker-nli-onnx | 117,6 M (21,64 M entrenables) | no disponible | Apache-2.0 | Reranking + NLI dalil (id/ar/en) |
| Base: cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 | ~117,6 M | no disponible | Apache-2.0 | Reranking multilingue general |
| turath-fiqh-embed-onnx | no disponible | no disponible | no disponible | Stage-1 bi-encoder del mismo pipeline |

El modelo es una especializacion del cross-encoder general (mmarco-mMiniLMv2) con dos cabezas (relevancia + NLI) frente a la unica cabeza de relevancia del base; no se dispone de comparativa cuantitativa frente a otros rerankers de dominio islamico.

## Limitaciones y advertencias

- Idiomas acotados a indonesio, arabe e ingles; cobertura fuera de esos idiomas no documentada.
- Razonamiento de fiqh abstracto a dalil primario: Stage-1 (0,2048) supera a stage-2 (0,0475) y al hibrido (0,1319) en zs_fiqh_to_dalil; en ese caso se recomienda usar turath-fiqh-embed-onnx para descubrimiento y reservar el reranker para el Top-20 y NLI.
- En Test Quran Tafsir, el MRR@10 hibrido alcanza solo 0,2900 con Pool@20 de 0,4533, de modo que la recuperacion previa limita el rendimiento; conviene no usar el modelo sin stage-1.
- Resultados declarados por el autor con verified=false en el model-index; no cuentan con verificacion independiente.
- No dispone de generacion de texto: no puede usarse como modelo generativo ni como agente.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones de modificacion; no se detectan clausulas adicionales en el repositorio.
- Sesgos y tasa de alucinacion no documentados; la verificacion NLI puede dar falsos positivos (FRR=0,0465 en citas invalidas) y requiere umbral configurable.
- Audit de fuga realizado sobre conjuntos propios del autor, no sobre benchmarks externos; no se documentan evaluaciones en BEIR u otros benchmarks generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/turath-dalil-reranker-nli-onnx
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Componente de stage-1 del pipeline: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- Componente NER del pipeline: https://huggingface.co/ridloabelian/dalil-span-ner-onnx
- Dataset dalil-citation-bench: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench
- Dataset fiqh-muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset indonesian-ziswaf-standards: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Articulo referenciado: arXiv:2612.34617 (https://arxiv.org/abs/2612.34617)
