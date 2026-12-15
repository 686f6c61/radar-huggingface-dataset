# Tamarillo/phishing-guard-base

## Resumen

Tamarillo/phishing-guard-base es un clasificador binario de texto especializado en deteccion de phishing, desarrollado por Tamarillo sobre el modelo base jhu-clsp/mmBERT-base. Con 307,5 millones de parametros y licencia Apache-2.0, cubre de forma unificada tres superficies de ataque: correos electronicos de phishing y BEC, URL maliciosas de tipo lookalike y salidas de herramientas de agentes de IA que intentan cosechar credenciales. El modelo esta entrenado para 1.536 tokens con contexto RoPE de hasta 8K, lo que permite analizar hilos de correo largos donde la senal maliciosa aparece al final.

Su relevancia actual radica en que aborda un problema creciente: los agentes de IA que consumen correo, navegan por URL o ejecutan herramientas externas necesitan guardrails especificos contra phishing, y los clasificadores genericos suelen fallar en ese escenario. El modelo se distribuye con exports ONNX de paridad 100% en FP32, FP16 e INT8, y no requiere codigo de inferencia personalizado ni trust_remote_code. Forma parte de una familia junto a phishing-guard-small (140,6M) y phishing-guard-tiny-en (32,0M), y se acompana de un dataset abierto en Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados; 8K de contexto RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exports ONNX) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre jhu-clsp/mmBERT-base, un encoder transformer multilingue de la familia ModernBERT con 307,5M de parametros. Se usa atencion con implementacion eager y no se requiere trust_remote_code. La cabeza de clasificacion produce dos etiquetas exactas: id 0 para benign y id 1 para phishing, lo que permite un reemplazo directo sin codigo de inferencia personalizado.

El entrenamiento combina cuatro conjuntos de datos: Tamarillo/agent-phishing-scam-2026 (propio, Apache-2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La evaluacion se realiza sobre un benchmark OOD estricto de cuatro suites (n=3.931) que incluye phishing generado por LLM, correos de Zefang, un conjunto multilingue de 10 idiomas generado con Phi-4-mini y una cola de hilos largos con phishing oculto entre 1K y 2K tokens. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un clasificador encoder, no aplica el ajuste por preferencias en el sentido habitual.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: benign y phishing.
- Deteccion unificada de correo electronico de phishing y BEC, URL maliciosas y salidas de herramientas de agentes de IA con intento de cosecha de credenciales.
- Analisis de hilos de correo largos: entrenado a 1.536 tokens con contexto RoPE de hasta 8K, evaluado en colas de hilo de 2.048 tokens.
- Soporte multilingue en 10 idiomas: ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino.
- Uso como guardrail en pipelines de agentes y sistemas de seguridad (etiqueta agent-security y guardrails).
- Exports ONNX con paridad 100% en FP32, FP16 e INT8, y ejecucion sin PyTorch mediante onnxruntime.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de generacion de texto, razonamiento generativo, tool calling, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante en pasarelas de correo: el modelo clasifica cada mensaje como benign o phishing antes de la entrega, con una tasa de falsos positivos del 2,9% sobre correos transaccionales legitimos (alertas de Stripe, AWS, GitHub y MFA), lo que reduce el riesgo de bloquear notificaciones operativas.
- Proteccion de agentes de IA que leen correo o ejecutan herramientas: se usa como guardrail para inspeccionar salidas de herramientas y contenido recuperado, detectando intentos de cosecha de credenciales antes de que el agente actue sobre ellos.
- Analisis de URL sospechosas: clasifica dominios lookalike y rutas de autorizacion OAuth fraudulentas, adecuado para integraciones en navegadores o proxies que evaluan enlaces en tiempo real.
- Deteccion de BEC en hilos largos: gracias a su ventana de 1.536 tokens entrenados y contexto RoPE de 8K, puede detectar phishing oculto al final de hilos de 2.048 tokens, donde los clasificadores de 512 tokens fallan.
- Moderacion multilingue en organizaciones globales: cubre 10 idiomas, por lo que un unico modelo sirve para filtrar correo y URL en equipos con usuarios en espanol, frances, aleman, arabe, hindi, japones o chino.
- Despliegue en CPU de bajo coste: el export INT8 de 611,4 MB ejecuta en CPU a 51,8 ms por inferencia, lo que permite integrarlo en servicios sin GPU o en entornos edge.
- Clasificacion por lotes en pipelines de ciberseguridad: el formato ONNX y la ausencia de trust_remote_code facilitan su inclusion en sistemas de analisis masivo de correo y URL.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index y la model card, no verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Strict 4-Suite OOD Mean ROC-AUC (n=3.931) | 0,973 |
| Strict 4-Suite OOD Mean F1@0,50 (logits por defecto) | 0,8803 |
| FPR en correo transaccional benigno @0,50 (n=140) | 0,0286 (2,86%) |
| Long-Context Thread Tail (2.048 tokens, n=400) ROC-AUC | 0,972 |
| Long-Context Thread Tail F1@0,50 | 0,845 |

Comparativas declaradas por el autor en la model card:

| Modelo | 4-OOD Mean AUC / F1 | FPR benigno transaccional |
|---|---|---|
| Tamarillo/phishing-guard-base | 0,973 / 0,880 | 2,9% |
| Horizon-Labs/phishing-scam-detector-base | 0,951 / 0,680 | 42,9% |
| cybersectony/phishing-email-distilbert | 0,681 / 0,580 | 91,4% |

En la cola de hilos largos de 2.048 tokens, el autor reporta 0,972 AUC frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens. Los resultados de la familia propia (tiny-en con 0,911 / 0,757 en 4-OOD Mean) aparecen parcialmente en la model card; los datos de phishing-guard-small estan truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB de pesos (export ONNX de 1.173,7 MB), mas overhead de activaciones; cabe en cualquier GPU consumer.
- FP16: export ONNX de 587,0 MB; ejecutable en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 con margen amplio.
- INT8 (Gather-INT8): export ONNX de 611,4 MB con latencia de 51,8 ms en CPU, sin necesidad de GPU.
- GPU recomendadas: no requiere GPU dedicada; para alto throughput se puede usar A100, H100 o RTX 4090, pero el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM en FP16 o INT8.
- Opciones de despliegue: transformers (>=4.48.0), onnxruntime (CPU o GPU), text-embeddings-inference y endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un encoder de clasificacion.
- Latencia y throughput: 51,8 ms por inferencia en CPU con el export INT8; no se proporcionan datos de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD Mean AUC / F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/phishing-guard-base | 307,5M | 1.536 entrenados / 8K RoPE | 0,973 / 0,880 | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/phishing-guard-small | 140,6M | 1.536 / 8K | no disponible (datos truncados) | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 / 8K | 0,911 / 0,757 | Apache-2.0 | Hugging Face, ONNX |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 | no disponible | Hugging Face |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 | no disponible | Hugging Face |

La ventaja diferencial de phishing-guard-base frente a los modelos comparados es la combinacion de contexto largo (hasta 2.048 tokens evaluados), cobertura multilingue de 10 idiomas, baja tasa de falsos positivos en correo transaccional y exports ONNX con paridad 100%.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- Es un clasificador binario: no explica el motivo de la clasificacion ni genera justificaciones, lo que dificulta la auditoria de falsos positivos en produccion.
- La ventana de entrenamiento es de 1.536 tokens; aunque el contexto RoPE llega a 8K, el rendimiento mas alla de 2.048 tokens no esta documentado.
- El umbral por defecto de 0,50 produce un FPR del 2,9% en correo transaccional legitimo; en entornos con alto volumen de alertas puede requerir calibracion del umbral.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques adversariales (ofuscacion, homoglifos, codificacion).
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en dominios no representados en los datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo se creo en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Los resultados de busqueda web disponibles no contienen informacion relevante sobre el modelo (solo referencias a la fruta tamarillo); no hay papers, blogs ni repositorios externos localizados.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-base
- Dataset companero: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets de entrenamiento: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls, https://huggingface.co/datasets/pirocheto/phishing-url, https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Resultados de evaluacion: https://huggingface.co/Tamarillo/phishing-guard-base/blob/main/eval_results.json
