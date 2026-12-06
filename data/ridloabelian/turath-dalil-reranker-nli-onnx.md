# ridloabelian/turath-dalil-reranker-nli-onnx

## Resumen

Turath-dalil-reranker-nli-onnx es un cross-encoder multilingue (indonesio, arabe, ingles) de dos cabezas, desarrollado por ridloabelian y afinado a partir de cross-encoder/mmarco-mMiniLMv2-L12-H384-v1. Resuelve dos tareas dentro de un pipeline RAG de dominio islamico: la reordenacion de pasajes candidatos (reranking de etapa 2) y la verificacion de la fundamentacion de citas religiosas (dalil) mediante inferencia de entailment (NLI). Es relevante porque combina ambas funciones en un unico modelo compacto cuantizado en INT8 (112,95 MB en ONNX), lo que permite desplegarlo en entornos con recursos limitados.

El modelo forma parte de un pipeline soberano de RAG y verificacion junto a turath-fiqh-embed-onnx y dalil-span-ner-onnx. Su cabeza de relevancia produce una puntuacion de cross-atencion entre consulta y candidato, mientras que su cabeza NLI clasifica la relacion entre la cita y la fuente en cuatro categorias epistemicas. Con 117,6 millones de parametros totales y 21,64 millones entrenables (embeddings congelados), esta disenado para integrarse como etapa de reordenacion y verificacion sobre los 20 mejores candidatos de un recuperador bi-encoder.

La licencia Apache-2.0 y la disponibilidad de pesos en ONNX (INT8) y safetensors (FP16 y FP32) facilitan su adopcion tanto en investigacion como en produccion. El autor declara una auditoria de cero fugas entre los conjuntos de entrenamiento y evaluacion, lo que refuerza la validez de las metricas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer de dos cabezas (relevance_logits y nli_logits), basado en mmarco-mMiniLMv2-L12-H384-v1 |
| Parametros totales | 117.645.701 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 per-channel (QInt8), FP16 y FP32 |
| Idiomas soportados | id, ar, en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8: 112,95 MB; FP32) y safetensors (FP16: 224,41 MB) |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en un transformer MiniLM de 12 capas y dimension oculta 384 (mmarco-mMiniLMv2-L12-H384-v1), sobre el que se anaden dos cabezas de clasificacion: una de relevancia (salida [B, 1]) y otra de NLI de cuatro clases (salida [B, 4]). El entrenamiento se realizo en Apple Silicon (MPS) con los word_embeddings congelados, dejando 21,64 millones de parametros entrenables, y aplicando WiSE-FT con alpha=1.00.

El modelo se afino sobre los datasets ridloabelian/dalil-citation-bench, ridloabelian/fiqh-muashir y ridloabelian/indonesian-ziswaf-standards. El autor declara una auditoria de cero fugas (dataset_audit.json) con solapamiento nulo de suras, capitulos de hadiz, URIs del benchmark y textos de pares. La exportacion a ONNX mantiene paridad numerica con PyTorch: diferencia absoluta maxima de 1,14e-05 entre FP32 de ambos frameworks, invariancia a padding de 2,50e-06, y similitud coseno minima de 0,999720 entre FP32 y QInt8 per-channel. El tokenizador SentencePiece puro coincide con AutoTokenizer de Hugging Face en 500 de 500 pares.

## Capacidades

- Reranking de etapa 2: puntua la relevancia entre una consulta y un candidato dalil mediante cross-atencion.
- Verificacion NLI de citas: clasifica la relacion entre cita y fuente en supported, partial_truncated, contradicted_or_altered y unrelated.
- Fusión hibrida: admite combinacion 50/50 por z-score con la etapa 1 (0,5 * z(S1) + 0,5 * z(S2)).
- Multilingue: consultas en indonesio, arabe e ingles sobre pasajes en arabe.
- Dominio islamico: entrenado sobre corpus de Coran, tafsir, hadiz y fiqh (AAOIFI/DSN-MUI).
- Clasificacion de texto (pipeline text-classification).
- Inferencia cuantizada INT8 con paridad casi exacta respecto a FP32.
- No dispone de generacion de texto, tool calling ni capacidades de agente: es un modelo discriminativo.

## Casos de uso

- Verificacion de citas religiosas en asistentes: dado un fragmento citado por un LLM y la fuente original, el modelo emite un veredicto NLI (supported, partial_truncated, contradicted_or_altered, unrelated) para bloquear o marcar respuestas no fundamentadas antes de mostrarlas al usuario.
- Reordenacion en RAG juridico islamico: sobre los 20 mejores candidatos de un bi-encoder, el cross-encoder recalcula la relevancia y mejora el MRR@10; el autor reporta mejoras de +0,0990 en tafsir y +0,0702 en hadiz ID->AR con la fusion hibrida.
- Busqueda multilingue de hadices: consultas en indonesio o ingles recuperan pasajes en arabe con MRR@10 de 0,9321 (en->ar) y 0,9105 (id->ar) en etapa 2 pura.
- Moderacion de contenido religioso: deteccion de citas alteradas o truncadas (F1 de invalid-citation de 0,9801 en zero-shot) para revision editorial.
- Auditoria de bases documentales: clasificacion masiva de pares cita-fuente para identificar pasajes desconectados o mal atribuidos.
- Despliegue en dispositivos con recursos limitados: el modelo INT8 de 112,95 MB cabe en CPU y en GPUs de consumo, permitiendo verificacion en el borde sin depender de la nube.
- Filtrado previo en pipelines de atencion al cliente sobre normativa financiera islamica (ZISWAF/PSAK): reordenacion de fragmentos normativos con MRR@10 de 0,3406 en etapa 2 pura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Todas las metricas corresponden a INT8 salvo donde se indique.

| Metrica | Conjunto | Valor |
|---|---|---|
| Invalid-citation F1 (zero-shot) | dalil-citation-bench (210 casos) | 0,9801 |
| Strict 3-class macro F1 (zero-shot) | dalil-citation-bench (210 casos) | 0,9732 |
| 4-class macro F1 (held-out) | test_dalil_nli (1200) | 0,9759 |
| MRR@10 | Test Quran Tafsir hibrido S1+S2 | 0,2900 |
| MRR@10 | Test Hadith ID->AR etapa 2 pura | 0,9105 |

Rendimiento de recuperacion por suite (MRR@10 / R@1):

| Suite | Etapa 1 | Etapa 2 INT8 | Hibrido S1+S2 |
|---|---|---|---|
| Test Quran (id->ar) | 0,9106 / 0,8667 | 0,9005 / 0,8633 | 0,9342 / 0,9000 |
| Test Quran Tafsir (id->ar) | 0,1910 / 0,1233 | 0,2228 / 0,1333 | 0,2900 / 0,2233 |
| Test Hadith (id->ar) | 0,8403 / 0,7867 | 0,9105 / 0,8967 | 0,9028 / 0,8800 |
| Test Hadith (en->ar) | 0,8853 / 0,8133 | 0,9321 / 0,8900 | 0,9435 / 0,9067 |
| Zero-shot fiqh-muashir (ar->id) | 0,7909 / 0,6949 | 0,7341 / 0,5932 | 0,8297 / 0,7119 |
| Zero-shot fiqh-muashir (en->id) | 0,7896 / 0,6780 | 0,8473 / 0,7627 | 0,8482 / 0,7458 |
| Zero-shot fiqh->primary dalil | 0,2048 / 0,0452 | 0,0475 / 0,0000 | 0,1319 / 0,0254 |
| Zero-shot ZISWAF PSAK | 0,3079 / 0,2362 | 0,3406 / 0,2213 | 0,3471 / 0,2400 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en INT8 (112,95 MB de pesos mas activaciones), en torno a 0,5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores; tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), llama.cpp no aplica (no es modelo generativo), vLLM y TGI no estan orientados a cross-encoders de clasificacion; se recomienda ONNX Runtime o un servidor de inferencia compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| turath-dalil-reranker-nli-onnx | 117,6 M | no disponible | Reranking + NLI | Apache-2.0 | ONNX, safetensors |
| cross-encoder/mmarco-mMiniLMv2-L12-H384-v1 (base) | ~117 M | 512 tokens (tipico de MiniLM) | Reranking | Apache-2.0 | safetensors |
| turath-fiqh-embed-onnx (etapa 1 del mismo autor) | no disponible | no disponible | Bi-encoder de recuperacion | no disponible | ONNX |
| dalil-span-ner-onnx (mismo autor) | no disponible | no disponible | NER de spans dalil | no disponible | ONNX |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es discriminativo: no genera texto ni soporta tool calling; debe combinarse con un LLM generador.
- En descubrimiento abstracto fiqh->primary dalil, la etapa 2 pura rinde peor que la etapa 1 (0,0475 frente a 0,2048); el autor recomienda usar la etapa 1 para descubrimiento grueso y la etapa 2 solo para reordenar los 20 mejores candidatos.
- La fusion hibrida 50/50 por z-score mejora a la etapa 1 en 7 de 8 suites, pero no en todas; requiere calibracion de las puntuaciones de ambas etapas.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al operar sobre textos religiosos, los errores de clasificacion pueden tener consecuencias sensibles.
- Cobertura linguistica limitada a indonesio, arabe e ingles; el rendimiento fuera de estos idiomas no esta evaluado.
- Longitud de contexto no documentada; el modelo base MiniLM suele limitarse a 512 tokens.
- Metricas declaradas por el autor y no verificadas de forma independiente (verified: false en el model-index).
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de las citas religiosas recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/turath-dalil-reranker-nli-onnx
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Modelo complementario de recuperacion: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- Modelo complementario de NER: https://huggingface.co/ridloabelian/dalil-span-ner-onnx
- Dataset dalil-citation-bench: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench
- Dataset fiqh-muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset indonesian-ziswaf-standards: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
