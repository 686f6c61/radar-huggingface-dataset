# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en (v3) es un clasificador de texto en ingles disenado para detectar contenido generado por modelos de lenguaje. Lo desarrolla Tamarillo y se construye sobre el encoder ModernBERT `jhu-clsp/ettin-encoder-32m` (32,0 M de parametros), con una cabeza de clasificacion binaria (`0: human`, `1: ai_generated`) y pooling por media. Su objetivo es ofrecer deteccion forense de texto IA en entornos con recursos limitados: sidecars en CPU y ejecucion integra en navegador via ONNX/WASM.

El modelo se entrena con destilacion de un ensemble de dos profesores, feature-KD sobre la penultima capa (1.024 dimensiones), KL emparejado frente a ataques de "humanizacion" y una funcion de perdida BCE ponderada para reducir falsos positivos a tasas bajas. Esta disenado explicitamente para ser robusto ante parafraseo por LLM y para no penalizar en exceso a escritores no nativos (ESL), un problema recurrente en detectores de texto IA.

Su relevancia actual radica en la combinacion de tamano minimo (32,0 M de parametros, 61,3 MB en FP16 ONNX), contexto de entrenamiento de 2.048 tokens (8.192 nativos por RoPE) y resultados declarados de 0,9756 ROC-AUC medio en una suite OOD de seis conjuntos, con licencia Apache-2.0 y sin necesidad de `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer, pooling por media) |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32 (122,4 MB), FP16 (61,3 MB), INT8 (67,2 MB); exportaciones ONNX con paridad del 100,0 % |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8); compatible con transformers.js |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tarea | text-classification (binaria: humano / IA) |
| Libreria | transformers |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32,0 M de parametros con RoPE nativo hasta 8.192 tokens, entrenado hasta 2.048 tokens. La cabeza de clasificacion usa pooling por media y salida binaria con etiquetas `0: human` y `1: ai_generated`. No requiere codigo remoto (`trust_remote_code`), lo que simplifica el despliegue en entornos estandar de `transformers`.

El entrenamiento combina varias tecnicas: warm-start born-again con destilacion de un ensemble de dos profesores (50 % `base-en` v3 con SVD de esfuerzo y 50 % `tiny-en` v2.1), feature-KD sobre la penultima capa de 1.024 dimensiones con peso 0,30, KL emparejado frente a ataques de humanizacion con peso 0,30 y BCE con `fp_weight=1.40` para penalizar falsos positivos. Los datos proceden de `Tamarillo/ai-text-forensics-2026`, `liamdugan/raid`, `yaful/MAGE` y `ChristophSchuhmann/essays-with-instructions`. La evaluacion se realiza sobre conjuntos estrictamente fuera de distribucion con deduplicacion MD5 y prefijo de 12 palabras, usando softmax sin calibrar (`T = 1.0`).

## Capacidades

- Clasificacion binaria de texto: distingue prosa humana de texto generado por LLM.
- Deteccion en documentos largos: soporta hasta 2.048 tokens entrenados y hasta 8.192 nativos por RoPE.
- Robustez frente a ataques de humanizacion: evaluado contra parafraseo por LLM (`Humanizer-2026`, `Phi-4-mini` limpio y humanizado en segunda pasada).
- Evaluacion frente a modelos no vistos: `DeepSeek-R1-8B`, `gpt4`, `mistral-chat` en RAID.
- Evaluacion frente a dominios y ataques no vistos: recetas, poesia, ataques de numeros y de errores ortograficos por perplejidad.
- Equidad con escritores no nativos (ESL): evaluado con IELTS ESL humano (`n=1.200`).
- Ejecucion en navegador: exportacion ONNX FP16 de 61,3 MB compatible con transformers.js.
- Ejecucion en CPU: 8,65 ms por inferencia a 64 tokens en INT8.
- Sin soporte de tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador, no un generador.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar envios de usuarios para marcar posible texto generado por IA antes de revision humana, con umbral ajustable segun la tasa de falsos positivos tolerada.
- Deteccion de fraude academico: analizar ensayos y trabajos con contexto de hasta 2.048 tokens; el modelo se evaluo especificamente en ensayos externos (`dmitva`, `n=1.600`) y en escritura ESL para reducir falsos positivos sobre estudiantes no nativos.
- Guardrail en pipelines de generacion: sidecar en CPU que puntua respuestas de un LLM antes de publicarlas, con latencia de 8,65 ms a 64 tokens en INT8, adecuado para filtrado en linea.
- Deteccion en el navegador: integracion via transformers.js con el ONNX FP16 de 61,3 MB para clasificar texto en cliente sin enviar datos a servidor, util en extensiones y formularios web.
- Analisis forense de corpus: puntuar lotes de documentos para identificar proporciones de texto IA en datasets, auditorias de contenido o investigaciones de desinformacion.
- Control de calidad en contenidos editoriales: detectar articulos o resenas generados automaticamente antes de su publicacion, con umbrales calibrados para minimizar falsos positivos.
- Investigacion en seguridad de IA: banco de pruebas reproducible contra ataques de humanizacion y modelos no vistos, con el dataset abierto `Tamarillo/ai-text-forensics-2026`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la suite OOD-6 y evaluaciones de equidad y contexto largo:

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,9756 |
| OOD-6 Mean TPR@5% FPR | 0,89068 |
| OOD RAID Unseen Domains ROC-AUC | 0,8943 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,5467 |
| OOD Long-Context Tail Stress ROC-AUC | 0,8662 |
| OOD IELTS ESL Human FPR@0.50 (menor es mejor) | 0,0383 |

Comparaciones declaradas por el autor frente a versiones previas y modelos externos:

| Comparacion | Resultado |
|---|---|
| OOD-6 ROC-AUC vs. v2.1 | +0,80 pp (0,9756 frente a 0,9676) |
| OOD-6 TPR@5% FPR vs. v2.1 | +3,23 pp (0,891 frente a 0,858) |
| RAID Unseen Domains AUC vs. v2.1 | +2,62 pp (0,868 a 0,894) |
| RAID Unseen Domains TPR@5% vs. v2.1 | +13,3 pp (0,413 a 0,547) |
| dmitva Essays AUC vs. v2.1 | +1,75 pp (0,962 a 0,980) |
| dmitva Essays FPR@0.50 vs. v2.1 | 10,9 % a 5,1 % |
| Long-Context Tail AUC vs. v2.1 | 0,858 a 0,866 (+10,0 pp TPR@5%) |
| IELTS ESL FPR@0.50 vs. desklib | 3,8 % frente a 49,5 % |
| IELTS ESL FPR@0.50 vs. fakespot | 3,8 % frente a 24,8 % |
| Humanized AI vs. ESL Macro-F1 | 0,952 |
| Humanized AI vs. ESL TPR@5% | 0,990 |
| OOD-6 vs. base-en v3 (395,8 M) | 0,9756 / 0,891 frente a 0,9751 / 0,884 |
| Latencia CPU @ 64 tokens vs. base-en v3 | 8,65 ms frente a 159 ms (18x mas rapido) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX), aproximadamente 61,3 MB en FP16 y 67,2 MB en INT8; el modelo cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente.
- Cabe en GPU consumer: si, con amplio margen; tambien en dispositivos de borde y navegador.
- Opciones de despliegue: transformers (Python), ONNX Runtime, transformers.js (navegador, WASM), text-embeddings-inference (endpoints compatibles), vLLM no aplica (no es generativo), llama.cpp no aplica (no es GGUF), Ollama no aplica.
- Latencia y throughput: 8,65 ms por inferencia a 64 tokens en CPU con ONNX INT8; 8,95 ms en FP32; 159 ms para el modelo base-en v3 de 395,8 M a 64 tokens en CPU (referencia comparativa). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-tiny-en v3 | 32,0 M | 2.048 entrenados / 8.192 nativos | 0,9756 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | no disponible | no disponible | no disponible | Hugging Face (52 ms CPU) |
| Tamarillo/ai-text-forensics-guard-base-en v3 | 395,8 M | no disponible | 0,9751 | no disponible | Hugging Face (159 ms CPU) |
| desklib (detector externo) | no disponible | no disponible | no disponible | no disponible | comparado en IELTS ESL (FPR 49,5 %) |
| fakespot (detector externo) | no disponible | no disponible | no disponible | no disponible | comparado en IELTS ESL (FPR 24,8 %) |

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas; su uso en textos en castellano u otras lenguas no esta validado.
- Riesgo de falsos positivos en escritura no nativa: aunque el FPR@0.50 en IELTS ESL se reduce al 3,8 %, sigue existiendo penalizacion sobre escritores ESL; conviene calibrar umbrales por caso de uso.
- Riesgo de falsos negativos ante ataques de humanizacion avanzados: el TPR@5% en RAID Unseen Domains es de 0,547, lo que implica que casi la mitad de los textos IA en dominios no vistos no se detectan a esa tasa de falsos positivos.
- Dependencia de la distribucion de entrenamiento: los resultados OOD son buenos pero no garantizan generalizacion a modelos generadores, dominios o ataques no representados en la suite de evaluacion.
- Clasificador binario sin explicabilidad: no proporciona justificacion ni puntuacion por fragmento; la salida es una probabilidad de clase.
- Resultados no verificados: todas las metricas del model-index estan marcadas como `verified: false`; deben tratarse como declaraciones del autor.
- Uso comercial permitido por Apache-2.0, pero sin garantias; para decisiones de alto impacto (sanciones academicas, moderacion automatizada) se recomienda supervision humana y validacion local.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset abierto: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
