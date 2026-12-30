# Tamarillo/ai-text-forensics-guard-small-en

## Resumen
Tamarillo/ai-text-forensics-guard-small-en es un clasificador binario de texto (humano frente a generado por IA) desarrollado por Tamarillo, afinado sobre answerdotai/ModernBERT-base con 149.606.402 parámetros. Resuelve la detección forense de texto generado por LLM en inglés, con especial énfasis en la generalización fuera de dominio (OOD) y en la reducción de falsos positivos sobre escritura humana no nativa (ESL).

Su relevancia actual radica en las métricas publicadas por el autor: ROC-AUC medio de 0,9736 en un conjunto estricto OOD-6 con generadores disjuntos, 0,9988 frente a texto "humanizado" adversarial y una tasa de falsos positivos del 2,9 % en ensayos IELTS de hablantes no nativos. Todo ello con inferencia en CPU x86 en torno a 52 ms (FP32, 4 hilos) mediante ONNX Runtime sin PyTorch.

La ficha corresponde a la versión v3 (creada el 25 de noviembre de 2026, actualizada el 28 de diciembre de 2026), con licencia Apache-2.0 y pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de contexto largo), base answerdotai/ModernBERT-base |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2048 tokens (truncación configurada a max_length=2048); entrenado con pares de cola de contexto largo de 2K tokens |
| Tipos de cuantizacion | FP32 (599,0 MB ONNX) y FP16 (299,7 MB ONNX); no se detallan cuantizaciones INT8/INT4 en la información disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js), PyTorch vía transformers |

## Arquitectura y entrenamiento
El modelo es un clasificador de secuencias de dos clases (`id2label: {0: "human", 1: "ai_generated"}`) construido sobre ModernBERT-base, un encoder de 149,6M de parámetros. Se reentrena limpiamente desde el checkpoint canónico `answerdotai/ModernBERT-base` en su versión v3, sin `trust_remote_code`, y aplica una temperatura de calibración T=1,0487 sobre los logits antes del softmax.

El entrenamiento combina destilación de conocimiento con una ensembla de dos profesores de arquitecturas distintas: `base-en v3` (396M, peso 0,50) y `small v2.1` (141M, peso 0,50), más destilación de características (Feature-KD) sobre la penúltima capa de dimensión 1024. Los datos incluyen prosa de `allenai/c4` anterior a 2019 (pre-LLM, disjunta), pares de contexto largo humano+IA de 2K tokens, y negativos de calibración no-prosa estrictamente disjuntos de las sondas de evaluación. Los conjuntos de datos declarados son `Tamarillo/ai-text-forensics-2026`, `allenai/c4`, `liamdugan/raid`, `yaful/MAGE` y `ChristophSchuhmann/essays-with-instructions`. No se indica en la información disponible si hubo RLHF o DPO (es un clasificador, no un modelo generativo).

## Capacidades
- Clasificación binaria de texto en inglés: humano frente a generado por IA, con probabilidad calibrada (`ai_prob`).
- Detección de texto adversarial "humanizado" (métrica Humanizer 2026 con ROC-AUC 0,9988).
- Generalización fuera de dominio con generadores disjuntos (OOD-6 ROC-AUC 0,9736) y dominios no vistos de RAID (ROC-AUC 0,9159).
- Manejo de textos largos: cola de contexto de 2K tokens con ROC-AUC 0,9249 (F1=0,5614).
- Baja tasa de falsos positivos en escritura de hablantes no nativos de inglés (IELTS ESL FPR 2,9 % a umbral 0,50).
- Ejecución en ONNX Runtime sin PyTorch y en el navegador vía transformers.js (WASM).
- Integración como guardrail mediante el paquete PyPI `tamarillo-guardrails` (`AITextForensicsGuard.from_tier("small-en", backend="onnx")`).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un clasificador de una sola pasada.

## Casos de uso
- Moderación de contenido en plataformas educativas: clasificar ensayos y trabajos para detectar texto generado por IA; el bajo FPR en IELTS ESL (2,9 %) reduce falsos positivos sobre estudiantes no nativos.
- Guardrail en pipelines de publicación editorial: filtrar en prepublicación artículos o reseñas sospechosas de generación automática antes de revisión humana, con latencia de ~52 ms en CPU.
- Detección de spam y reseñas falsas generadas por LLM en comercio electrónico: el modelo generaliza a dominios no vistos de RAID (AUC 0,9159), útil cuando los generadores cambian con frecuencia.
- Análisis forense de documentos largos: con ventana de 2048 tokens y entrenamiento en cola de 2K, adecuado para informes o artículos extensos donde el estilo solo se aprecia en tramos largos.
- Detección en el navegador del cliente: mediante transformers.js/ONNX WASM (299,7 MB FP16) se puede ejecutar localmente sin enviar texto a servidores, útil por privacidad.
- Filtrado de datasets de entrenamiento: detectar y excluir texto sintético de corpus propios antes de entrenar otros modelos.
- Blindaje frente a ataques de "humanización": el AUC de 0,9988 en Humanizer 2026 lo hace apto para detectar texto pasado por parafraseadores adversariales.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo (no verificados, `verified: false` en model-index):

| Metrica | Valor |
|---|---|
| Strict OOD-6 Mean ROC-AUC | 0,9736 |
| OOD RAID Unseen Domains ROC-AUC | 0,9159 |
| OOD 2K Long-Context Tail ROC-AUC | 0,9249 (F1=0,5614) |
| OOD Humanizer 2026 ROC-AUC | 0,9988 |
| OOD IELTS ESL Human FPR (@0,50) | 0,0292 |

Comparativa publicada en la model card:

| Modelo | Parametros | OOD-6 AUC | RAID Domains AUC | 2K LC-Tail AUC / F1 | Humanizer 26 AUC | IELTS ESL FPR | CPU @ 64t |
|---|---:|---:|---:|---|---:|---:|---|
| `Tamarillo/ai-text-forensics-guard-small-en` (v3) | 149,6M | 0,9736 | 0,9159 | 0,9249 / 0,5614 | 0,9988 | 2,9 % | 51,9 ms FP32 |
| `Tamarillo/ai-text-forensics-guard-small-en` (v2 previa) | 149,6M | 0,9659 | 0,8425 | 0,8859 / 0,2650 | 0,9981 | 5,2 % | 51,9 ms FP32 |
| `Tamarillo/ai-text-forensics-guard-tiny-en` (v4) | 32,0M | 0,9758 | 0,9214 | 0,9616 / 0,6421 | 0,9993 | 5,6 % | 9,1 ms FP32 |
| `Tamarillo/ai-text-forensics-guard-base-en` | 396,0M | 0,9751 | 0,8924 | 0,9241 / 0,4737 | 0,9970 | 5,0 % | 55 ms FP32 |
| `desklib/ai-text-detector-v1.01` | 434,0M | 0,9924 | 0,9801 | 0,5518 / 0,0926 | 0,9993 | 49,5 % | Sin ONNX |
| `TrustSafeAI/RADAR-Vicuna-7B` | 355,0M | 0,9329 | 0,8826 | 0,5000 / 0,0385 | 0,8961 | 24,0 % | Sin ONNX |

## Requisitos de hardware
- VRAM estimada para inferencia: no se especifica en la información disponible; con 149,6M de parámetros el modelo ocupa ~599 MB en FP32 y ~300 MB en FP16 en disco/ONNX, por lo que la memoria en ejecución es del orden de 0,6–1,2 GB según runtime y batch.
- GPU recomendadas: no se enumeran en la información disponible; por tamaño, cualquier GPU consumer con ≥2 GB de VRAM es suficiente en la práctica. Se reporta rendimiento en CPU x86 a 64 hilos con 4 hilos activos: 51,9 ms FP32 y 59,1 ms FP16 por inferencia.
- Cabe en GPU consumer: sí, por tamaño (no se detallan modelos concretos en la información disponible).
- Opciones de despliegue: ONNX Runtime sin PyTorch, PyTorch `transformers` (`AutoModelForSequenceClassification` con `attn_implementation="eager"`), transformers.js (WASM en navegador), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; también el paquete `tamarillo-guardrails` vía PyPI.
- Latencia y throughput estimados: 51,9 ms FP32 y 59,1 ms FP16 en CPU x86 con 4 hilos; no se reporta throughput por segundo ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 AUC | ESL FPR | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `Tamarillo/ai-text-forensics-guard-small-en` (v3) | 149,6M | 2048 tokens | 0,9736 | 2,9 % | Apache-2.0 | transformers, ONNX, transformers.js, PyPI |
| `desklib/ai-text-detector-v1.01` | 434,0M | no disponible | 0,9924 | 49,5 % | no disponible | Sin ONNX |
| `TrustSafeAI/RADAR-Vicuna-7B` | 355,0M | no disponible | 0,9329 | 24,0 % | no disponible | Sin ONNX |
| `Tamarillo/ai-text-forensics-guard-base-en` | 396,0M | no disponible | 0,9751 | 5,0 % | no disponible | no disponible |
| `Tamarillo/ai-text-forensics-guard-tiny-en` | 32,0M | no disponible | 0,9758 | 5,6 % | no disponible | no disponible |

La fortaleza del modelo no está en el AUC bruto (desklib alcanza 0,9924 en OOD-6), sino en el equilibrio: mantiene AUC alto en contexto largo (0,9249 frente a 0,5518 de desklib) y reduce el FPR en escritura no nativa a 2,9 % frente al 49,5 % de desklib y el 24,0 % de RADAR, además de ofrecer ONNX sin PyTorch bajo Apache-2.0.

## Limitaciones y advertencias
- Solo inglés: no detecta texto generado en otros idiomas; para detección multilingüe el autor remite a `Tamarillo/ai-text-forensics-guard-small`.
- Recomendación de longitud mínima: el autor sugiere al menos 30–50 palabras de prosa natural; en entradas degeneradas o muy cortas los resultados pueden ser poco fiables (la model card menciona sondas de entrada degenerada no vistas).
- F1 bajo en cola de contexto largo: el AUC es 0,9249 pero el F1 cae a 0,5614, lo que implica que la calibración del umbral en textos largos requiere ajuste por caso de uso.
- Riesgo de falsos positivos en escritura formal o muy uniforme, aunque reducido (2,9 % en IELTS ESL a umbral 0,50).
- Riesgo de falsos negativos frente a modelos generativos nuevos no representados en los datos de entrenamiento, o frente a reescritura humana deliberada.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero las probabilidades son estimaciones calibradas con T=1,0487 y no deben interpretarse como evidencia forense concluyente por sí solas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; no se imponen restricciones adicionales conocidas.
- Caveats de producción: los benchmarks publicados están declarados por el autor y no verificados (`verified: false`); requieren validación en el dominio concreto antes de decidir acciones (sanciones académicas, moderación, bloqueos) basadas únicamente en la salida del modelo.
- El repo ocupa 4,5 GB (incluye múltiples artefactos); para despliegue conviene usar el ONNX FP16 de 299,7 MB o el FP32 de 599,0 MB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal WASM: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo multilingüe hermano: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Modelo tiny-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo base-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset allenai/c4: https://huggingface.co/datasets/allenai/c4
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Resultados de evaluación: eval_results.json (referenciado en la model card del repositorio)
