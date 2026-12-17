# Tamarillo/ai-text-forensics-guard-small-en

## Resumen

Tamarillo/ai-text-forensics-guard-small-en es un clasificador binario de texto disenado para la deteccion forense de contenido generado por IA, desarrollado por el usuario Tamarillo. Se construye sobre answerdotai/ModernBERT-base (149,6 millones de parametros) y se distribuye bajo licencia Apache-2.0. Su tarea es distinguir entre texto humano y texto generado por modelos de lenguaje, con un enfasis explicito en la robustez frente a "humanizadores" adversariales (reescritura de texto IA para evadir detectores) y en la reduccion de falsos positivos sobre textos escritos por hablantes no nativos de ingles (ESL).

El modelo resuelve un problema practico de observabilidad y guardrails: los detectores convencionales de texto IA sufren dos fallos criticos en produccion, a saber, alta tasa de falsos positivos sobre escritura no nativa y perdida de eficacia cuando el texto IA ha sido reescrito por un segundo modelo. La version v2 aborda ambos mediante entrenamiento con ensayos academicos humanos anteriores a 2022, perdida asimetrica de bajo FPR y consistencia KL simetrica entre pares limpio-humanizado.

Es relevante ahora porque la disponibilidad de modelos open-weight de 2025-2026 y de herramientas de humanizacion hace que los detectores entrenados solo con texto IA "limpio" queden obsoletos rapidamente. El modelo se ofrece con exportaciones ONNX y soporte para transformers.js, lo que permite ejecucion en navegador via WebAssembly y en CPU, sin requerir trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias, `ModernBertForSequenceClassification` |
| Parametros totales | 149.606.402 (aprox. 149,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos con RoPE |
| Tipos de cuantizacion | ONNX fp32 (`onnx/model.onnx`) y fp16 (`onnx/model_fp16.onnx`); pesos safetensors en transformers |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |
| Modelo base | answerdotai/ModernBERT-base |
| Tarea (pipeline) | text-classification (binaria: 0 = human, 1 = ai_generated) |
| Tamano del repositorio | 3,0 GB |
| Descargas / likes | 143 descargas, 0 likes (a fecha de la ficha) |
| Fecha de creacion / actualizacion | 2026-11-25 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer con atencion alterna local/global, RoPE y soporte nativo de contextos largos, adaptado a clasificacion binaria mediante la cabeza estandar de `ModernBertForSequenceClassification`. No requiere codigo remoto (`trust_remote_code`), lo que simplifica su integracion en pipelines de transformers estandar. La inferencia puede ejecutarse con atencion eager para paridad numerica exacta con las exportaciones ONNX, o con SDPA/FlashAttention en GPU para mayor throughput.

El entrenamiento combina varios corpus: Tamarillo/ai-text-forensics-2026 (corpus propio Apache-2.0 con pares limpio-humanizado), liamdugan/raid, yaful/MAGE, ChristophSchuhmann/essays-with-instructions (ensayos humanos academicos previos a 2022) y chillies/ielts-writing-task2-essays para la auditoria de falsos positivos ESL. Las innovaciones tecnicas declaradas incluyen: (1) perdida asimetrica de bajo FPR con `fp_weight=1.65` para penalizar falsos positivos sobre humanos; (2) consistencia KL simetrica entre pares limpio-humanizado para aprender invariancia frente a reescritura adversarial; y (3) calibracion de temperatura (`T=1.0093` en `calibration.json`). No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplico RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion binaria de texto en ingles: humano (0) frente a generado por IA (1), con probabilidades calibradas.
- Deteccion robusta frente a humanizacion adversarial de segundo paso (texto IA reescrito por otro LLM).
- Reduccion de falsos positivos sobre escritura de hablantes no nativos de ingles (ESL).
- Deteccion de texto generado por modelos open-weight recientes (evaluado sobre DeepSeek-R1-Distill-Llama-8B y Phi-4-mini-instruct).
- Soporte de contexto largo (2.048 tokens entrenados, 8.192 nativos con RoPE) para documentos completos.
- Exportaciones ONNX (fp32 y fp16) para ejecucion en CPU y edge.
- Compatibilidad con transformers.js para inferencia en navegador via WebAssembly.
- Integracion con `tamarillo-guardrails` (SDK Python ONNX) y con NeMo/MCP.
- Sin soporte de tool calling ni de agentes: es un clasificador, no un generador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de contenido en plataformas academicas: el modelo puede puntuar ensayos y trabajos enviados para detectar posible generacion por IA, con una tasa de falsos positivos del 5,25 % sobre ensayos ESL, lo que reduce el riesgo de penalizar a estudiantes no nativos.
- Guardrails en pipelines de generacion de contenido: integrado como filtro posterior a un LLM generador, permite marcar salidas sospechosas antes de publicarlas, usando la probabilidad calibrada como senal de confianza.
- Auditoria de integridad en medios y editoriales: con contexto de 2.048 tokens entrenados (8.192 nativos), puede analizar articulos completos y detectar secciones reescritas por humanizadores, gracias a la consistencia KL aprendida frente a pares limpio-humanizado.
- Deteccion en navegador sin servidor: mediante la exportacion ONNX y transformers.js, se puede desplegar en una extension o web app que clasifique texto localmente sin enviar datos a un backend, util para privacidad en entornos corporativos.
- Observabilidad de plataformas de agentes: el SDK `tamarillo-guardrails` permite registrar y clasificar trazas de texto generado por agentes para auditar si las respuestas provenienen de un modelo o de entrada humana.
- Filtrado en pipelines de datos de entrenamiento: antes de incluir texto en un corpus, el clasificador puede etiquetar y descartar contenido generado por IA, reduciendo contaminacion en datasets de entrenamiento propios.
- Analisis forense de documentos en investigaciones: como primer filtro de triaje sobre grandes volumenes de texto en ingles, priorizando los documentos con mayor probabilidad de generacion IA para revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) — Phi-4-mini Humanized vs. IELTS ESL | ROC-AUC | 0,9931 |
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) | TPR@5%FPR | 0,9933 |
| 2nd-Pass Adversarial Humanized AI vs. Non-Native ESL Human Essays (OOD) | Macro-F1 | 0,9369 |
| Non-Native English (ESL) Human False-Positive Audit (OOD) — chillies/ielts-writing-task2-essays | False Positive Rate @ 0.50 | 0,0525 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) — DeepSeek-R1-Distill-Llama-8B | ROC-AUC | 0,9979 |
| Strictly Unseen 2025-2026 Open-Weight LLM Forensics (OOD) — DeepSeek-R1-Distill-Llama-8B | TPR@5%FPR | 0,9940 |

La model card reporta ademas comparaciones declaradas por el autor: FPR@0.50 sobre IELTS ESL de 5,2 % frente a 49,5 % de desklib/ai-text-detector-v1.01 (9,43x menor); y en la tarea cruzada humanized-AI vs. IELTS ESL, Macro-F1 de 0,937 frente a 0,587 de desklib, 0,759 de fakespot y 0,682 de RADAR-Vicuna-7B. Estos valores provienen de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para pesos (149,6 M parametros) mas activaciones; en fp16, aproximadamente 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero permiten mayor throughput con SDPA/FlashAttention.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/edge), transformers.js (navegador WASM), text-embeddings-inference y endpoints compatibles; el SDK `tamarillo-guardrails` ofrece integraciones con NeMo y MCP.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo declara compatibilidad con `attn_implementation="eager"` para paridad numerica con ONNX y con SDPA/FlashAttention en GPU para mayor rendimiento, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado (Macro-F1 en humanized-AI vs. IELTS ESL) | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | 2.048 entrenados / 8.192 nativos | Apache-2.0 | 0,937 | Hugging Face (safetensors, ONNX) |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | no disponible | 0,587 | Hugging Face |
| fakespot (detector) | no disponible | no disponible | no disponible | 0,759 | Hugging Face |
| RADAR-Vicuna-7B | 7 B | no disponible | no disponible | 0,682 | Hugging Face |

Los valores de Macro-F1 para los modelos comparados provienen de la model card del autor y no han sido verificados de forma independiente. El modelo Tamarillo es 2,9x menor que desklib (149,6 M frente a 434,0 M) segun la misma fuente.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y no debe asumirse.
- Es un clasificador binario: no explica el motivo de la clasificacion ni localiza que fragmento es generado por IA.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos), especialmente en generos no representados en el entrenamiento.
- Los benchmarks declarados no han sido verificados de forma independiente; deben tratarse como cifras del autor.
- La ventana de entrenamiento es de 2.048 tokens; aunque el modelo soporta 8.192 nativos con RoPE, el rendimiento mas alla de 2.048 tokens no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se ofrece sin garantias y el autor no asume responsabilidad por decisiones tomadas a partir de sus salidas.
- En entornos de produccion, conviene usar la probabilidad calibrada (`T=1.0093`) y no solo la etiqueta dura, y combinar con revision humana en casos de alta criticidad (por ejemplo, sanciones academicas).
- El modelo puede degradarse frente a humanizadores no vistos en el corpus de entrenamiento o frente a modelos generadores posteriores a 2026.
- No dispone de mecanismos de explicabilidad ni de atribucion; su uso como prueba unica en contextos legales o disciplinarios es desaconsejable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX y integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset IELTS ESL: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
