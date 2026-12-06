# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un modelo de clasificación de tokens (token-classification) especializado en detectar alucinaciones y medir la fundamentación (groundedness) de respuestas generadas por LLM respecto a un contexto dado. Lo desarrolla Tamarillo y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-base, con 307,5 millones de parámetros. Su función principal es localizar a nivel de token y span exactos qué fragmentos de una respuesta no están respaldados por el contexto, además de emitir una puntuación calibrada de consistencia documento/reclamación.

La relevancia actual del modelo radica en su orientación a pipelines RAG y sistemas de agentes: actúa como guardrail y herramienta de observabilidad, permitiendo verificar si una respuesta está soportada por las fuentes recuperadas. La versión v2 (la publicada) entrena hasta 3.584 tokens y evalúa hasta 4.096 sobre un backbone de 8K, mantiene compatibilidad directa con la salida de KRLabsOrg/lettucedect-v2-mmbert-base y cubre 14 idiomas. No requiere trust_remote_code y se distribuye con licencia Apache-2.0, lo que facilita su integración en producción.

El modelo forma parte de una familia v2 que incluye una variante tiny solo en inglés (32,0M) y una small multilingüe (140,6M), siendo esta base la de mayor precisión de la familia. Se distribuye en formato safetensors y ONNX, con paridad verificada entre ambos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/mmBERT-base) para token-classification |
| Parámetros totales | 307.531.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens; backbone de 8K |
| Tipos de cuantización | ONNX FP32 disponible (paridad verificada); no se detallan otros formatos cuantizados |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, sv, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (jhu-clsp/mmBERT-base) con una cabeza de clasificación de tokens de dos etiquetas: 0 = supported y 1 = hallucinated. La entrada es un par (contexto, respuesta) tokenizado conjuntamente; la salida por token se agrega mediante una puntuación Top-6 Log-Mean-Exp (beta=2.0) para obtener una probabilidad calibrada de consistencia a nivel de documento, robusta frente al ruido de tokens aislados. Los spans de alucinación se reconstruyen fusionando tokens contiguos por encima de un umbral y mapeándolos a offsets de caracteres.

El entrenamiento combina varios conjuntos de datos: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si hubo RLHF o DPO (no aplica en un modelo discriminativo de este tipo). Como innovaciones destacables: salida dual (localización de spans y score calibrado), cero dependencia de trust_remote_code, paridad ONNX verificada y retención de profundidad de contexto (de 250 a 3.200 tokens) con una variación de +0,008 AUC.

## Capacidades

- Detección de alucinaciones a nivel de token y span exactos (etiquetas supported/hallucinated).
- Puntuación calibrada de groundedness a nivel de documento o reclamación (1 - sigmoid del Top-6 LME o 1 - max P(hallucinated)).
- Localización de spans de caracteres en la respuesta para resaltado e inspección.
- Evaluación multilingüe en 14 idiomas.
- Compatibilidad de salida con KRLabsOrg/lettucedect-v2-mmbert-base (reemplazo directo en una línea).
- Ejecución en navegador vía ONNX y transformers.js (demo interactiva incluida).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-step; su función es verificar y puntuar respuestas de otros modelos.

## Casos de uso

- Guardrail en pipelines RAG: verificar cada respuesta generada contra los documentos recuperados y bloquear o marcar las que contengan spans no soportados antes de mostrarlas al usuario.
- Observabilidad de agentes: registrar la puntuación de groundedness por turno y por reclamación para auditar el comportamiento de agentes multi-paso y detectar deriva.
- Forense de alucinaciones: localizar exactamente qué fragmento de una respuesta carece de respaldo en el contexto, facilitando la depuración de prompts y de la recuperación.
- Moderación de resúmenes automáticos: comprobar que los resúmenes (por ejemplo, de SummEval o dominios financieros) no introduzcan datos no presentes en la fuente.
- Verificación en atención al cliente automatizada: validar respuestas multi-turno contra la base de conocimiento y resaltar afirmaciones no fundamentadas antes del envío.
- Control de calidad en generación de documentación técnica: puntuar la fidelidad de explicaciones generadas respecto a manuales o especificaciones de referencia.
- Evaluación offline de modelos: usar el score calibrado como métrica de faithfulness en suites de evaluación multilingües.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| RAGTruth_test (ID) | AUC | 0,893 |
| RAGTruth_test (ID) | Hal F1 | 0,754 |
| SummEval (0-shot OOD) | AUC | 0,808 |
| FRANK (0-shot OOD) | AUC | 0,930 |
| WikiBio-GPT3 (0-shot OOD) | AUC | 0,782 |
| Media 3-suite OOD estricta | AUC | 0,840 |
| Media 4-core | AUC | 0,853 |
| PsiloQA (ID) inglés | AUC | 0,943 |
| PsiloQA (ID) 13 idiomas no ingleses | AUC | 0,848 |
| Char-Span F1 inglés | F1 | 0,605 |
| Char-Span F1 14 idiomas | F1 | 0,416 |
| Retención de profundidad 250→3.200 tokens | Δ AUC | +0,008 |

Mejoras v1 → v2: RAGTruth_test 0,782 → 0,893; SummEval 0,797 → 0,808; FRANK 0,916 → 0,930; WikiBio-GPT3 0,755 → 0,782; media 3-OOD 0,823 → 0,840; Char-Span F1 inglés 0,537 → 0,605.

Latencia CPU ONNX FP32: 56,2 ms a 64 tokens; 406,9 ms a 512 tokens; 3.439,7 ms a 2.048 tokens (tamaño 1.173,7 MB).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB de pesos (307,5M parámetros), más memoria de activaciones según longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para lotes pequeños; A100/H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y superiores; también ejecutable en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador; compatible con endpoints de Hugging Face.
- Latencia y throughput: en CPU ONNX FP32, 56,2 ms a 64 tokens y 406,9 ms a 512 tokens; el throughput escala con el tamaño de lote y la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5M | 3.584 entrenamiento / 4.096 evaluación | 14 | Apache-2.0 | Flagship de la familia v2; salida dual |
| Tamarillo/groundedness-guard-small | 140,6M | No disponible | 14 | Apache-2.0 | Variante menor de la misma familia |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | No disponible | en | Apache-2.0 | Variante solo inglesa |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | No disponible | No disponible | Compatibilidad de salida declarada por el autor |

## Limitaciones y advertencias

- Es un modelo discriminativo de verificación, no un generador: no produce texto ni razona de forma autónoma.
- El rendimiento de localización de spans cae en idiomas no ingleses (Char-Span F1 0,416 en 14 idiomas frente a 0,605 en inglés).
- La longitud de contexto está limitada a 3.584 tokens en entrenamiento y 4.096 en evaluación; contextos más largos requieren truncado.
- Riesgo de falsos positivos y negativos en dominios muy alejados de los datos de entrenamiento; la puntuación calibrada debe validarse en el dominio objetivo.
- La model card no documenta sesgos específicos ni análisis de robustez frente a adversariales.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las licencias de los datasets de entrenamiento para usos derivados.
- No se han publicado datos sobre cuantizaciones distintas de ONNX FP32 ni sobre throughput en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Variante small: https://huggingface.co/Tamarillo/groundedness-guard-small
- Variante tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo interactiva: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo compatible: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
