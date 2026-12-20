# Tamarillo/ai-text-forensics-guard-small-en

## Resumen
Tamarillo/ai-text-forensics-guard-small-en es un clasificador binario de texto en inglés desarrollado por Tamarillo, orientado a la detección forense de texto generado por IA y de texto manipulado con "humanizadores" adversarios. Se construye sobre `answerdotai/ModernBERT-base` (149,6 millones de parámetros) mediante `ModernBertForSequenceClassification` estándar, con dos etiquetas (`0=human`, `1=ai_generated`) y sin necesidad de `trust_remote_code`.

La versión v2 se centra en dos problemas prácticos de los detectores de IA: los falsos positivos sobre textos humanos escritos por hablantes no nativos de inglés (ESL) y la evasión mediante reescritura con LLM ("humanización" en segunda pasada). El modelo declara una ventana de entrenamiento de 2.048 tokens con RoPE nativo hasta 8.192, licencia Apache-2.0 y exportaciones ONNX y Transformers.js, lo que permite ejecutarlo tanto en servidor como en navegador.

Es relevante ahora porque los detectores clásicos degradan rápidamente frente a texto reescrito por modelos recientes y tienden a penalizar a autores no nativos; esta ficha documenta métricas out-of-distribution específicas para ambos escenarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de secuencias (`ModernBertForSequenceClassification`) |
| Parámetros totales | 149.606.402 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos vía RoPE |
| Tipos de cuantización | ONNX FP16 y ONNX estándar (según los ficheros citados en la model card); no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (compatible con Transformers.js / WASM) |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT-base adaptado a clasificación binaria de dos clases. La model card indica que se entrena con contexto de 2.048 tokens y que la arquitectura soporta hasta 8.192 tokens mediante RoPE nativo. La inferencia puede ejecutarse con `attn_implementation="eager"` para paridad numérica exacta con las exportaciones ONNX, o con SDPA/FlashAttention en GPU para mayor rendimiento.

El entrenamiento utiliza varios conjuntos de datos declarados: el corpus propio `Tamarillo/ai-text-forensics-2026`, `liamdugan/raid`, `yaful/MAGE` y `ChristophSchuhmann/essays-with-instructions` (ensayos académicos humanos anteriores a 2022, Apache-2.0). La model card menciona dos innovaciones concretas: una pérdida asimétrica de bajo FPR (`fp_weight=1.65`) para reducir falsos positivos sobre humanos, y una consistencia KL simétrica entre pares limpio/humanizado para detectar reescritura adversaria en segunda pasada. También se publica una temperatura de calibración (`T=1.0093`) en `calibration.json`.

## Capacidades
- Clasificación binaria de texto en inglés: humano frente a generado por IA.
- Detección de texto reescrito por "humanizadores" de LLM (evaluación de segunda pasada adversaria).
- Robustez declarada frente a falsos positivos en ensayos humanos de hablantes no nativos (ESL).
- Procesamiento de documentos largos: hasta 2.048 tokens entrenados y 8.192 nativos.
- Ejecución en CPU, edge y navegador mediante ONNX Runtime y Transformers.js.
- Integración con `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- No dispone de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso
- Moderación de contenido en plataformas: puntuar automáticamente envíos de usuarios para marcar posible texto generado por IA antes de revisión humana, aprovechando la salida probabilística calibrada.
- Guardrails en pipelines de datos de entrenamiento: filtrar corpus sintéticos no declarados antes de incorporarlos a un dataset, con umbral ajustable según el FPR tolerado.
- Detección de fraude académico en inglés: analizar ensayos y trabajos, con la cautela de que el modelo se entrenó específicamente para no penalizar en exceso a autores no nativos.
- Observabilidad de aplicaciones LLM: registrar la proporción de salidas marcadas como generadas por IA en logs de producción para auditar uso indebido o contenido no etiquetado.
- Verificación de contenido editorial: comprobar si artículos o reseñas recibidas han sido reescritos con humanizadores antes de su publicación.
- Ejecución en cliente (navegador): usar la exportación ONNX/Transformers.js para clasificar texto localmente sin enviar datos a un servidor, útil en extensiones o formularios web.
- Filtrado previo en pipelines de anotación: priorizar manualmente las muestras con probabilidad intermedia para revisión humana.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` (no verificados de forma independiente):

| Evaluación | Conjunto | Métrica | Valor |
|---|---|---|---|
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) | Tamarillo/ai-text-forensics-2026 (Phi-4-mini Humanized) vs. IELTS ESL Human Essays | ROC-AUC | 0,9931 |
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) | mismo | TPR@5%FPR | 0,9933 |
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) | mismo | Macro-F1 | 0,9369 |
| Non-Native English (ESL) Human False-Positive Audit (OOD) | chillies/ielts-writing-task2-essays | FPR@0,50 | 0,0525 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) | DeepSeek-R1-Distill-Llama-8B Clean & Adversarial | ROC-AUC | 0,9979 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) | mismo | TPR@5%FPR | 0,994 |

La model card añade comparaciones textuales con otros detectores (F1 en el cruce humanizado-IA frente a ESL): `desklib` 0,587, `fakespot` 0,759 y `RADAR-Vicuna-7B` 0,682, frente a 0,937 de este modelo. También declara FPR@0,50 de 5,2 % en v2 frente a 18,6 % en v1 y 49,5 % de `desklib/ai-text-detector-v1.01`. Estas cifras proceden del autor y no están verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,6 GB en FP16 para los 149,6 M de parámetros, más el overhead de activaciones según la longitud de secuencia; en FP32, aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4 o RTX 4090 no son necesarias y quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna e incluso en iGPU; también en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU/edge), Transformers.js (WASM en navegador), `text-embeddings-inference` y endpoints compatibles con el Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | 2.048 entrenados / 8.192 nativos | Macro-F1 0,937 en humanizado-IA vs. ESL; FPR@0,50 5,2 % en ESL | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| desklib/ai-text-detector-v1.01 | 434,0 M (según la model card) | no disponible | Macro-F1 0,587 en el mismo cruce; FPR@0,50 49,5 % en ESL | no disponible | Hugging Face |
| fakespot (detector citado en la model card) | no disponible | no disponible | Macro-F1 0,759 en el mismo cruce | no disponible | no disponible |
| RADAR-Vicuna-7B | 7 B (aprox.) | no disponible | Macro-F1 0,682 en el mismo cruce | no disponible | Hugging Face |

Los datos de los competidores proceden de la comparación incluida en la model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias
- Solo inglés: no hay soporte declarado para otros idiomas.
- Riesgo de falsos positivos y negativos inherente a la detección de IA; el propio autor reporta un FPR@0,50 del 5,25 % en ensayos ESL humanos, lo que implica que aproximadamente uno de cada veinte textos humanos no nativos se marcaría como IA con ese umbral.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente.
- La detección de texto humanizado se ha evaluado con conjuntos concretos (Phi-4-mini, DeepSeek-R1-Distill-Llama-8B); el rendimiento frente a otros humanizadores o modelos más recientes no está documentado.
- No debe usarse como prueba concluyente en contextos académicos o disciplinarios: es una señal probabilística, no una evidencia.
- La calibración por temperatura (`T=1.0093`) solo es válida si se aplica explícitamente; las probabilidades sin calibrar pueden diferir ligeramente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Al ser un clasificador, no genera explicaciones ni justifica sus decisiones; la interpretabilidad debe añadirse por separado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal de forense (Space): https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX y guardrails (GitHub): https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Datasets citados: https://huggingface.co/datasets/liamdugan/raid, https://huggingface.co/datasets/yaful/MAGE, https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset de auditoría ESL: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
