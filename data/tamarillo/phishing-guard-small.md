# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador de texto especializado en la deteccion de phishing, URLs maliciosas y ataques de tipo AgentPhishing (manipulacion de agentes de IA mediante salidas de herramientas envenenadas). Lo desarrolla Tamarillo, un autor independiente, y se distribuye bajo licencia Apache 2.0. Deriva del modelo base jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue, y cuenta con 140.642.306 parametros totales.

El modelo resuelve un problema concreto: filtrar contenido fraudulento en correos electronicos, enlaces y salidas de herramientas de agentes, en diez idiomas y con soporte nativo de contexto largo de 8.192 tokens mediante RoPE. Es relevante porque combina una huella reducida (apta para CPU y despliegue en edge) con un rendimiento competitivo en pruebas out-of-distribution, y porque incluye un export ONNX FP32 con paridad exacta respecto a los pesos originales.

La arquitectura es un transformer encoder (ModernBERT) afinado para clasificacion binaria con etiquetas exactas (0 = benign, 1 = phishing). Se destila a partir de un profesor interno mmBERT-base mediante Knowledge Distillation de caracteristicas penultimas (768 dimensiones) y de logits. El modelo se publica con calibracion por modalidad y con un benchmark estricto de cuatro suites OOD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | no disponible (se publica ONNX FP32 y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, 563,09 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue de 140,6M de parametros, derivado de jhu-clsp/mmBERT-small. La cabeza de clasificacion es binaria con etiquetas fijas (id2label = {0: "benign", 1: "phishing"}). Incorpora RoPE nativo con contexto de 8.192 tokens, lo que permite procesar hilos de correo largos sin truncar la carga maliciosa, algo que los clasificadores limitados a 512 tokens no pueden hacer.

El entrenamiento combina cuatro corpus publicos: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La destilacion se realiza desde un profesor interno mmBERT-base mediante KD de caracteristicas penultimas (768 dimensiones) y KD de logits. Se aplico descontaminacion por SHA-256 de texto normalizado para eliminar duplicados exactos entre splits de entrenamiento y evaluacion. El modelo se publica con un archivo calibration.json de escalado de temperatura por modalidad y con un export ONNX FP32 verificado con paridad exacta (max |delta p| = 0,00000) a 512 y 2.048 tokens.

## Capacidades

- Clasificacion binaria de phishing frente a contenido benigno en correos, URLs y salidas de herramientas de agentes.
- Deteccion de URLs maliciosas como tarea integrada en el mismo cabezal.
- Deteccion de AgentPhishing: identificacion de payloads maliciosos inyectados en tool outputs consumidos por agentes de IA.
- Soporte multilingue en diez idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Contexto largo de 8.192 tokens para hilos de correo corporativos y conversaciones extendidas.
- Capacidad de actuar como guardrail en pipelines de agentes (filtrado previo y posterior a la llamada de herramienta).
- No soporta tool calling ni generacion de texto: es exclusivamente un clasificador.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Puerta de entrada de correo corporativo: el modelo clasifica cada mensaje entrante como benigno o phishing antes de la entrega, con contexto de hasta 8.192 tokens para hilos completos y cobertura en diez idiomas, lo que permite una unica pasarela multilingue.
- Firewall de salidas de herramientas en agentes de IA: cada tool output se pasa por el clasificador antes de que el agente lo consuma, mitigando ataques de AgentPhishing en los que un resultado de busqueda o una API devuelve instrucciones maliciosas.
- Filtrado de URLs en navegadores o pasarelas web: el modelo evalua la URL junto con su contexto textual (asunto, remitente, cuerpo) para decidir si se bloquea el acceso, aprovechando que la tarea de URL esta integrada en el mismo cabezal.
- Moderacion de contenidos en plataformas de mensajeria: clasificacion en tiempo real de mensajes sospechosos con latencia de decenas de milisegundos en CPU, adecuada para despliegues en edge sin GPU.
- Analisis forense y triaje de incidentes: procesamiento por lotes de buzones comprometidos para etiquetar correos historicos y priorizar la investigacion, con un throughput alto gracias al export ONNX y al tamano reducido del modelo.
- Guardrail en pipelines RAG: verificacion de documentos recuperados antes de incorporarlos al contexto del modelo generativo, evitando que contenido envenenado llegue al LLM.
- Screening en dispositivos de usuario final: al caber en CPU de cuatro hilos (27,89 ms a 64 tokens, 89,49 ms a 256 tokens), puede ejecutarse localmente en clientes de correo sin depender de la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). La metrica 4-Suite es una media macro no ponderada sobre cuatro suites OOD con n = 3.931.

| Metrica | Valor |
|---|---|
| 4-Suite Zero-Touch OOD ROC-AUC | 0,95743 |
| 4-Suite Zero-Touch OOD F1 (@0,50, logits crudos) | 0,87709 |
| 4-Suite Zero-Touch OOD Oracle F1* | 0,90453 |

Desglose por suite declarado en la model card (AUC): llmgen 0,9447; zefang 0,9409; phi4_multi 0,9813; long_tail no disponible en el extracto. Tasa de falsos positivos en correos transaccionales benignos: 0,7% (1/140) en el conjunto de diez idiomas y 0,0% (0/14) en el subconjunto reducido en ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (pesos de 563 MB en ONNX); en FP16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con 4 hilos (Intel Xeon) a 27,89 ms por inferencia de 64 tokens y 89,49 ms a 256 tokens en FP32 ONNX. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) acelera el throughput, pero no es necesaria.
- Cabe en GPU consumer: si, en todas, incluida la gama de entrada.
- Opciones de despliegue: transformers (>= 4.48.0), ONNX Runtime, text-embeddings-inference (tag declarado), endpoints compatibles. No se documentan integraciones con vLLM ni llama.cpp por tratarse de un encoder de clasificacion.
- Latencia y throughput: latencias medidas en CPU de 4 hilos indicadas arriba; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/phishing-guard-small | 140,6M | 8.192 | 0,9574 | Apache 2.0 | Hugging Face |
| Tamarillo/phishing-guard-tiny-en | no disponible | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| jhu-clsp/mmBERT-small (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona como referencia externa un cabezal de tres clases (legitimate/spam/fraud) de Horizon-Labs, sin datos numericos completos en la informacion disponible. No se dispone de comparativas cuantitativas con otros clasificadores de phishing publicos en los datos proporcionados.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La descontaminacion por SHA-256 elimina duplicados exactos, pero no garantiza la ausencia de plantillas casi duplicadas entre corpus publicos de correo y URL, lo que puede inflar ligeramente las metricas.
- El benchmark 4-OOD otorga un 50% de peso macro a dos suites sinteticas generadas por Phi-4-mini, lo que puede no reflejar la distribucion real de trafico.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos y falsos positivos en dominios no representados en el entrenamiento.
- La tasa de falsos positivos en correos transaccionales benignos es del 0,7% en el conjunto multilingue, lo que en volumenes altos puede suponer bloqueos erroneos.
- Cobertura limitada a diez idiomas; otros idiomas no estan soportados y pueden degradar el rendimiento de forma no documentada.
- Es un clasificador binario: no distingue entre subtipos de phishing ni entre spam y fraude, lo que limita su uso en triaje fino.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de produccion.
- No se documentan sesgos especificos por idioma, remitente o dominio; se recomienda auditar la tasa de falsos positivos por segmento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Tamarillo/agent-phishing-scam-2026: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Dataset Dizzzy0x00/LLMGen-Phishing-Email-Dataset: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Dataset zefang-liu/phishing-email-dataset: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Modelo generador usado para las suites sinteticas: https://huggingface.co/microsoft/Phi-4-mini-instruct
