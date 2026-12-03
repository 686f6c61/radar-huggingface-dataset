# remasquma/baceer-codebert

## Resumen

Baceer CodeBERT V3 es un modelo de clasificación de secuencias especializado en la detección de código malicioso y patrones de inyección (SQLi, CMDi, XSS, ejecución dinámica y deserialización). Lo desarrolla el usuario remasquma y se construye mediante fine-tuning de `microsoft/codebert-base`, un transformer RoBERTa de 12 capas y 768 dimensiones ocultas preentrenado sobre código fuente. El modelo resuelve una tarea binaria de clasificación: etiquetar un fragmento de código como BENIGN o MALICIOUS.

El modelo se ha ajustado sobre un dataset híbrido auditado con muestras benignas "hard-negative" dirigidas a eliminar falsos positivos sobre código fuente seguro, un problema habitual en detectores de inyección entrenados con datasets desequilibrados. Con 124,6 millones de parámetros y un repositorio de 0,5 GB, es un modelo compacto pensado para integrarse en pipelines de análisis estático o pre-commit hooks sin requerir infraestructura de GPU pesada.

Es relevante ahora por su enfoque en la reducción de falsos positivos (el autor reporta 0,0 % de FPR sobre hard-negatives) y por su licencia MIT, que permite uso comercial sin restricciones. No obstante, la información pública disponible es escasa: no hay pipeline declarado en Hugging Face, cero likes y solo 49 descargas, lo que limita la validación independiente de sus resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (RobertaForSequenceClassification), 12 capas, 768 ocultas, 12 cabezas |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CodeBERT base usa 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 presumiblemente; no confirmado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases de salida | 0: BENIGN, 1: MALICIOUS |
| Modelo base | microsoft/codebert-base |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/codebert-base` para clasificación de secuencias. CodeBERT es un transformer basado en RoBERTa con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado de forma multimodal sobre pares código-lenguaje natural (docstrings y código de GitHub). Sobre esa base, el autor ha añadido una cabeza de clasificación binaria (`RobertaForSequenceClassification`) que produce una etiqueta BENIGN o MALICIOUS por secuencia de entrada.

Según la model card, el ajuste se realizó sobre un "dataset híbrido auditado" con muestras benignas hard-negative dirigidas a reducir falsos positivos sobre código seguro. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o aumento de datos. Tampoco se detalla la estrategia de tokenización ni el truncado aplicado a fragmentos de código largos. La innovación destacable es precisamente el énfasis en hard-negatives para controlar el FPR, aunque no se aportan detalles metodológicos que permitan reproducir el proceso.

## Capacidades

- Clasificación binaria de fragmentos de código en BENIGN o MALICIOUS.
- Detección de patrones de inyección SQL (SQLi).
- Detección de inyección de comandos (CMDi).
- Detección de cross-site scripting (XSS).
- Detección de ejecución dinámica de código (dynamic execution).
- Detección de patrones de deserialización insegura.
- Salida de etiqueta única por secuencia (no genera texto libre).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (código y comentarios en inglés).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis estático en pre-commit hooks: el modelo puede clasificar fragmentos de código antes de confirmar cambios en el repositorio, bloqueando patrones de inyección conocidos con un coste de inferencia bajo gracias a sus 124 M de parámetros.
- Filtrado de snippets en plataformas de revisión de código: integrado en un pipeline de CI/CD, puede marcar pull requests que introduzcan concatenaciones de SQL, llamadas a `eval` o deserialización insegura para revisión humana.
- Enriquecimiento de SAST: como capa adicional sobre herramientas como Semgrep o CodeQL, el modelo aporta una señal probabilística que ayuda a priorizar hallazgos y reducir el ruido de alertas.
- Detección de XSS en plantillas y front-end: clasificación de fragmentos HTML/JS que contengan construcciones sospechosas de inyección de scripts.
- Moderación de código generado por LLM: verificación de que el código producido por asistentes de programación no contiene patrones maliciosos antes de mostrarlo al usuario.
- Educación y formación en seguridad: uso como clasificador de referencia en ejercicios de detección de vulnerabilidades, con la ventaja de su licencia MIT y su reducido tamaño.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas internas sobre el conjunto de evaluación del autor:

| Metrica | Valor |
|---|---|
| Accuracy | 98,6 % |
| Precision | 97,4 % |
| FPR sobre hard-negatives | 0,0 % |

No se han publicado resultados sobre benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni se detalla el conjunto de test empleado, su tamaño o su distribución de clases. No se dispone de datos de recall, F1 ni matriz de confusión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32, alrededor de 0,25 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en CPU: sí, con latencias de decenas de milisegundos por fragmento en procesadores modernos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Text Embeddings Inference no aplica (es clasificación), FastAPI con transformers, TorchServe. No se ha confirmado soporte en vLLM, llama.cpp u Ollama (formatos GGUF no publicados).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baceer CodeBERT V3 | 124,6 M | no disponible | Clasificación binaria de código malicioso | MIT | Hugging Face |
| microsoft/codebert-base | 125 M | 512 tokens | Representaciones de código (fine-tuning) | MIT | Hugging Face |
| microsoft/graphcodebert-base | 125 M | 512 tokens | Representaciones de código con estructura de grafo | MIT | Hugging Face |
| Alternativas de detección de vulnerabilidades | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de detección de inyección con métricas públicas verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El entrenamiento en inglés limita su aplicabilidad a código con comentarios o cadenas en otros idiomas.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en fragmentos ambiguos o fuera de distribución.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada; CodeBERT base admite 512 tokens, lo que puede truncar funciones o ficheros largos.
- Validación independiente inexistente: solo 49 descargas y 0 likes; las métricas reportadas (98,6 % accuracy, 0,0 % FPR) no han sido replicadas por terceros y no se detalla el conjunto de evaluación.
- Cobertura limitada: el modelo se centra en cinco familias de patrones (SQLi, CMDi, XSS, ejecución dinámica, deserialización); no cubre otras clases de vulnerabilidades (buffer overflow, path traversal, SSRF, etc.).
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Caveat para producción: al ser un clasificador binario sin salida de probabilidad calibrada documentada, conviene umbralizar la probabilidad y combinarlo con reglas deterministas antes de tomar decisiones automáticas de bloqueo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/remasquma/baceer-codebert
- Modelo base: https://huggingface.co/microsoft/codebert-base
- Paper de CodeBERT: https://arxiv.org/abs/2002.08155
- Repositorio de CodeBERT (Microsoft): https://github.com/microsoft/CodeBERT
