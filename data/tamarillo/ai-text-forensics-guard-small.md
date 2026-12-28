# Tamarillo/ai-text-forensics-guard-small

## Resumen

Tamarillo/ai-text-forensics-guard-small es un clasificador de texto (pipeline `text-classification`) desarrollado por Tamarillo que detecta texto generado por IA y texto «humanizado» adversarialmente en diez idiomas. Se construye sobre `jhu-clsp/mmBERT-small`, un encoder de arquitectura ModernBERT con 140.642.306 parámetros, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors y ONNX, sin requerir `trust_remote_code`.

Su relevancia radica en el enfoque en falsos positivos sobre texto humano: la versión v2.1 elimina por completo el uso de `wikimedia/wikipedia` como fuente independiente (por sus licencias CC-BY-SA-3.0/GFDL) y lo sustituye 1:1 por prosa web pre-LLM de 2019 procedente de `allenai/c4` en los diez idiomas, además de añadir negativos de calibración para entradas degeneradas. El resultado declarado es un ROC-AUC de 0,9760 y un F1 de 0,9292 en SemEval-2024 multilingüe con una tasa de falsos positivos sobre humanos del 2,1 %, y un ROC-AUC de 0,9995 frente a texto humanizado de 2026.

El modelo está pensado para despliegue en CPU y en navegador: la exportación ONNX FP32 ocupa 563,1 MB y la FP16 281,7 MB, con latencias declaradas de 26,5 ms (FP32) y 32,0 ms (FP16) en CPU x86 con 64 hilos y 4 hilos de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), modelo base `jhu-clsp/mmBERT-small` |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el ejemplo de tokenización de la model card) |
| Tipos de cuantizacion | FP32 y FP16 (exportaciones ONNX); no se documentan cuantizaciones INT8/INT4 |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx` FP32, `onnx/model_fp16.onnx` FP16) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de secuencias basado en `jhu-clsp/mmBERT-small`, un encoder multilingüe de la familia ModernBERT con 140,6 millones de parámetros. La salida se mapea a dos etiquetas (`id2label: {0: "human", 1: "ai_generated"}`) y la model card indica una temperatura de calibración `T=1.1560` aplicada a los logits antes del softmax. No se emplea `trust_remote_code` en ninguno de los flujos de inferencia documentados.

El entrenamiento de la versión v2.1 parte del checkpoint canónico `jhu-clsp/mmBERT-small` y utiliza el dataset propio `Tamarillo/ai-text-forensics-2026` junto con `allenai/c4`, `liamdugan/raid`, `yaful/MAGE`, `ChristophSchuhmann/essays-with-instructions`, `OpenAssistant/oasst2`, `FiscalNote/billsum`, `abisee/cnn_dailymail` y `qiaojin/PubMedQA`. La innovación declarada respecto a la v1 es la eliminación total de `wikimedia/wikipedia` como fuente independiente, sustituida por prosa web pre-LLM de 2019 de `allenai/c4` en los diez idiomas, más negativos de calibración para entradas degeneradas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (en un clasificador no sería el mecanismo habitual).

## Capacidades

- Clasificación binaria humano / IA de fragmentos de texto en diez idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Detección de texto generado por LLM y de texto «humanizado» adversarialmente (evaluado en el conjunto Humanizer 2026).
- Detección robusta a modelos no vistos en entrenamiento (evaluado en RAID Unseen Models con ROC-AUC 0,9931).
- Detección en dominios no vistos (RAID Unseen Domains, ROC-AUC 0,9275).
- Calibración orientada a reducir falsos positivos sobre humanos, incluidos hablantes no nativos (IELTS ESL, FPR 7,92 % a umbral 0,50).
- Inferencia sin PyTorch mediante ONNX Runtime y soporte declarado para `transformers.js` (WASM en navegador).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderación de plataformas de contenido generado por usuarios: el clasificador puede puntuar envíos de texto en diez idiomas con 26,5 ms por inferencia en CPU, lo que permite filtrar en tiempo real sin GPU y derivar solo los casos dudosos a revisión humana.
- Verificación académica y editorial: con ROC-AUC 0,9760 y FPR del 2,1 % en SemEval-2024 multilingüe, es adecuado como señal auxiliar para marcar trabajos sospechosos, siempre con revisión humana dado el riesgo de acusaciones falsas.
- Detección de fraude en formularios y reseñas: la capacidad de detectar modelos no vistos (ROC-AUC 0,9931 en RAID Unseen Models) permite identificar reseñas o solicitudes generadas con LLM nuevos sin reentrenar.
- Antifraude en procesos de selección y evaluación de idiomas: el rendimiento declarado en IELTS ESL (FPR 7,92 %) lo hace utilizable como filtro previo en pruebas de escritura, con umbral ajustado para minimizar falsos positivos sobre candidatos no nativos.
- Clasificación en el navegador con `transformers.js`: la exportación ONNX FP16 de 281,7 MB permite ejecutar la detección en cliente vía WASM, útil en extensiones o herramientas donde el texto no debe salir del dispositivo.
- Integración en pipelines de publicación de contenidos: mediante la librería `tamarillo-guardrails` y el backend ONNX, se puede añadir una comprobación automática de autoría en CMS y sistemas de gestión documental antes de publicar.
- Análisis forense de corpus: con contexto de 2048 tokens y soporte multilingüe, se puede auditar lotes de documentos (artículos, informes, resúmenes) para estimar la proporción de texto generado por IA.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Resultado |
|---|---|
| SemEval-2024 ML ROC-AUC (n=2.400, FPR@0,50=2,1 %) | 0,9760 |
| SemEval-2024 ML F1 (@0,50) | 0,9292 |
| Portuguese OOD ROC-AUC (F1@0,50=0,6946) | 0,7703 |
| EN RAID Unseen Models ROC-AUC | 0,9931 |
| EN RAID Unseen Domains ROC-AUC | 0,9275 |
| EN Humanizer 2026 ROC-AUC | 0,9995 |
| OOD IELTS ESL Human FPR (@0,50) | 0,0792 |

Comparativa interna declarada en la model card:

| Modelo | Parametros | SemEval-2024 ML AUC / F1 | SemEval FPR | Portuguese AUC / F1 | Phi-4 10L AUC | CPU @ 64t |
|---|---:|---|---|---|---|---|
| `ai-text-forensics-guard-small` v2.1 (este) | 140,6M | 0,9760 / 0,9292 | 2,1 % | 0,7703 / 0,6946 | 0,9964 | 26,5 ms FP32 |
| `ai-text-forensics-guard-small` v1 | 140,6M | 0,9796 / 0,9378 | 3,9 % | 0,8559 / 0,6393 | 1,0000 | 26,5 ms FP32 |
| `ai-text-forensics-guard-tiny-en` (solo inglés) | 32,0M | 0,7369 / 0,4380 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Inferencia en CPU: latencia declarada de 26,5 ms (FP32) y 32,0 ms (FP16) en CPU x86 con 64 hilos y 4 hilos de ejecución; no requiere GPU.
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, aproximadamente 0,6 GB en FP32 y 0,3 GB en FP16, más el overhead del runtime.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y para WASM en navegador, por lo que cualquier GPU consumer (por ejemplo, RTX 4090) sería sobredimensionada.
- Cabe en cualquier GPU consumer y en entornos sin GPU, incluidos portátiles y navegadores con WebAssembly.
- Opciones de despliegue: ONNX Runtime vía `tamarillo-guardrails[onnx]`, `transformers` (PyTorch con `AutoModelForSequenceClassification`), `transformers.js` (WASM) y Text Embeddings Inference (etiqueta `text-embeddings-inference` en los metadatos).
- Throughput: no se publica una cifra de throughput (muestras por segundo); solo latencias puntuales de 26,5 ms y 32,0 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tamarillo/ai-text-forensics-guard-small` v2.1 | 140,6M | 2048 tokens | SemEval-2024 ML AUC 0,9760 / F1 0,9292; FPR 2,1 % | Apache-2.0 | Hugging Face, ONNX, WASM, PyPI |
| `Tamarillo/ai-text-forensics-guard-tiny-en` | 32,0M | no disponible | SemEval-2024 ML AUC 0,7369 / F1 0,4380 | no disponible | Hugging Face |
| Otros detectores de texto IA (no especificados en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la variante `tiny-en` del mismo autor; no se han proporcionado datos de detectores de terceros para una comparativa fiable.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse como orientativos hasta su reproducción independiente.
- El rendimiento cae de forma notable fuera del inglés: en portugués OOD el ROC-AUC es 0,7703 y el F1 a 0,50 es 0,6946, muy por debajo de los resultados en inglés.
- La tasa de falsos positivos sobre hablantes no nativos de inglés (IELTS ESL) es del 7,92 % a umbral 0,50, lo que desaconseja su uso como prueba única de autoría en contextos académicos o laborales.
- La model card indica que se recomiendan al menos 30-50 palabras de prosa natural; las entradas degeneradas o muy cortas devuelven «human» de forma segura, lo que puede generar falsos negativos.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea y de sobreconfianza en probabilidades mal calibradas fuera de dominio.
- La ventana de contexto es de 2048 tokens: textos más largos se truncan, lo que puede degradar la detección en documentos extensos.
- Sesgos conocidos no documentados explícitamente en la información disponible; no obstante, el uso de `allenai/c4` como fuente de prosa humana introduce el sesgo de dominio web de 2019.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (por ejemplo, `allenai/c4` y `liamdugan/raid`) si se redistribuyen derivados.
- Para producción se recomienda fijar umbrales de decisión según el coste relativo de falsos positivos frente a falsos negativos y validar sobre datos propios del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal WASM: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- Paquete PyPI `tamarillo-guardrails`: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Resultados de evaluación (`eval_results.json`): https://huggingface.co/Tamarillo/ai-text-forensics-guard-small/blob/main/eval_results.json
- Variante tiny solo inglés: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
