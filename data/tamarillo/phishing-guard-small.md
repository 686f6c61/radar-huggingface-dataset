# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador de texto binario de 140,6 millones de parámetros desarrollado por Tamarillo, especializado en la detección unificada de phishing en correos electrónicos, URL y salidas de herramientas de agentes de IA. Está construido sobre el modelo base jhu-clsp/mmBERT-small (una variante multilingüe de ModernBERT) y se distribuye bajo licencia Apache-2.0 con soporte para diez idiomas: inglés, alemán, español, francés, portugués, ruso, árabe, hindi, japonés y chino.

El modelo resuelve un problema concreto de seguridad: clasificar como benigno (etiqueta 0) o phishing (etiqueta 1) contenido textual potencialmente malicioso, con especial énfasis en escenarios de "zero-touch OOD" (out-of-distribution), es decir, ataques no vistos durante el entrenamiento. Su relevancia actual radica en que cubre tres superficies de ataque que normalmente se abordan con modelos separados (correo, URL y tool output de agentes), y lo hace con un único modelo ligero, exportable a ONNX con paridad 100% y ejecutable en CPU a 25,4 ms por inferencia en cuantización INT8.

La ventana de contexto entrenada es de 1.536 tokens, con una longitud máxima RoPE de 8K, lo que permite analizar hilos de correo largos donde el phishing aparece al final de la conversación. El repo ocupa 2,3 GB e incluye pesos en safetensors y exportaciones ONNX en FP32, FP16 y Gather-INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (mmBERT-small), encoder transformer con RoPE |
| Parámetros totales | 140.642.306 (140,6M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados / 8K RoPE |
| Tipos de cuantización | FP32, FP16, Gather-INT8 (ONNX) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-small, un encoder transformer de la familia ModernBERT adaptado a diez idiomas. Emplea atención con RoPE (Rotary Position Embeddings) y se ejecuta con `attn_implementation="eager"`, sin necesidad de `trust_remote_code`. La cabeza de clasificación es binaria con `id2label = {0: "benign", 1: "phishing"}`, lo que permite un uso directo con `AutoModelForSequenceClassification` sin código de inferencia personalizado.

El entrenamiento se realizó sobre cuatro datasets declarados en la model card: Tamarillo/agent-phishing-scam-2026 (dataset compañero publicado bajo Apache-2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el benchmark de evaluación OOD es "generator-disjoint" respecto a los datos de entrenamiento, lo que sugiere que el autor controló la separación entre datos sintéticos de entrenamiento y de evaluación.

## Capacidades

- Clasificación binaria de texto (benigno vs. phishing) en una única pasada de inferencia.
- Detección de phishing en correos electrónicos, incluyendo BEC (Business Email Compromise) y correos transaccionales legítimos.
- Detección de URL maliciosas y de dominios lookalike (por ejemplo, `accounts-microsoft-verify.login-session.example`).
- Detección de salidas de herramientas de agentes de IA que intentan recolectar credenciales.
- Soporte multilingüe en diez idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Manejo de contexto largo (hasta 2.048 tokens en evaluación) para detectar phishing oculto al final de hilos de correo.
- Bajo índice de falsos positivos en correos transaccionales legítimos (Stripe, AWS, GitHub, alertas MFA).
- Exportación ONNX con paridad 100% para despliegue sin PyTorch.
- Compatible con transformers.js para ejecución en navegador.
- Compatible con text-embeddings-inference y endpoints compatibles.

## Casos de uso

- Filtrado de correo empresarial en pasarela SMTP: el modelo se integra como clasificador previo a la entrega en buzón, con umbral 0,50 por defecto. Su FPR del 0,7% en correos transaccionales legítimos reduce el riesgo de bloquear alertas de Stripe, AWS, GitHub o MFA, que son precisamente los correos que los filtros tradicionales suelen marcar como sospechosos.
- Protección de agentes de IA frente a prompt injection vía tool output: cuando un agente invoca una herramienta que devuelve texto (por ejemplo, el contenido de una web o un correo), el modelo clasifica esa salida antes de que el agente la procese, bloqueando intentos de harvesting de credenciales.
- Análisis de URL en tiempo real en navegador o proxy: la exportación ONNX INT8 (255,9 MB, 25,4 ms en CPU) permite clasificar URLs sospechosas en el cliente o en un proxy perimetral sin GPU.
- Detección de phishing en hilos de correo largos: con 1.536 tokens entrenados y 8K RoPE, el modelo mantiene 0,963 AUC en el "Long-Context Thread Tail" (n=400), donde el phishing aparece entre 1K y 2K tokens, algo que los baselines de 512 tokens no detectan (0,000 AUC).
- Moderación de contenido en plataformas de mensajería: clasificación de mensajes entrantes en diez idiomas para bloquear campañas de phishing multiidioma antes de que lleguen al usuario.
- Enriquecimiento de alertas SOC: el modelo actúa como señal adicional en un pipeline de triaje, aportando una probabilidad de phishing calibrada que se combina con reglas y reputación de dominio.
- Guardrail en pipelines RAG: antes de inyectar documentos recuperados en el contexto de un LLM, el modelo filtra contenido que pueda contener instrucciones maliciosas o intentos de exfiltración.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strict 4-Suite Zero-Touch OOD (n=3.931) | Mean ROC-AUC | 0,9574 |
| Strict 4-Suite Zero-Touch OOD (n=3.931) | Mean F1@0,50 | 0,8771 |
| Benign Transactional Email (n=140) | FPR@0,50 | 0,0071 (0,71%) |

La model card incluye además una comparativa con modelos de la competencia en el mismo conjunto de evaluación congelado:

| Modelo | Params | Contexto | 4-OOD Mean AUC / F1 |
|---|---:|---|---:|
| Tamarillo tiny-en | 32,0M | 1.536 (8K) | 0,911 / 0,757 |
| Tamarillo small | 140,6M | 1.536 (8K) | 0,957 / 0,877 |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 |

En el subconjunto "Long-Context Thread Tail" (2.048 tokens, n=400), el modelo obtiene 0,963 AUC y 0,848 F1@0,50, frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens. En correos transaccionales benignos (n=140), el FPR es del 0,7%, frente al 42,9% de Horizon-Labs y el 91,4% de cybersectony.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32, 0,3 GB en FP16 y 0,26 GB en ONNX INT8 (el modelo pesa 140,6M parámetros; el repo completo ocupa 2,3 GB por incluir todas las exportaciones).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100, etc. No requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), transformers.js (navegador), text-embeddings-inference, endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: 25,4 ms por inferencia en CPU con ONNX Gather-INT8 según la model card. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | 4-OOD AUC / F1 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Tamarillo/phishing-guard-small | 140,6M | 1.536 (8K RoPE) | 0,957 / 0,877 | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/phishing-guard-base | 307,5M | no disponible | 0,973 (AUC 4-OOD) | no disponible en la información | Hugging Face (familia Tamarillo) |
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 (8K RoPE) | 0,911 / 0,757 | no disponible en la información | Hugging Face (familia Tamarillo) |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 | no disponible en la información | Hugging Face |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como `verified: false` en el model-index; no han sido verificados de forma independiente.
- El modelo es un clasificador binario: no explica por qué un texto es phishing ni proporciona etiquetas de tipo de ataque.
- La longitud de contexto entrenada es de 1.536 tokens; aunque RoPE soporta 8K, el rendimiento más allá de 2.048 tokens no está documentado en la información disponible.
- El umbral por defecto es 0,50 sobre logits crudos; en producción puede requerirse calibración según el coste relativo de falsos positivos y falsos negativos.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de clasificación errónea en dominios muy alejados de la distribución de entrenamiento.
- No se documentan sesgos conocidos ni análisis de equidad por idioma o dialecto en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado.
- El repo incluye múltiples exportaciones ONNX (2,3 GB en total); en despliegue conviene descargar solo el artefacto necesario.
- La model card menciona que el benchmark OOD comparte taxonomía sintética con el generador de datos de entrenamiento, lo que puede inflar ligeramente el rendimiento en ataques sintéticos frente a ataques reales.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Dataset compañero: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Resultados de evaluación: https://huggingface.co/Tamarillo/phishing-guard-small/blob/main/eval_results.json
- Familia de modelos: Tamarillo/phishing-guard-base y Tamarillo/phishing-guard-tiny-en (referenciados en la model card)
