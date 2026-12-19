# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador de texto binario de 140,6 millones de parametros desarrollado por Tamarillo, disenado para detectar phishing en correos electronicos, URL y salidas de herramientas de agentes de IA. Se construye sobre el modelo base jhu-clsp/mmBERT-small, un transformer de la familia ModernBERT orientado a clasificacion de secuencias, y se distribuye bajo licencia Apache-2.0 con pesos en safetensors y exportaciones ONNX (FP32, FP16 e INT8).

El modelo resuelve un problema concreto de seguridad: la deteccion de phishing en entornos donde conviven correos transaccionales legitimos (alertas de Stripe, AWS, GitHub, codigos MFA) con intentos de fraude, incluyendo phishing generado por LLM y ataques de ingenieria social dirigidos a agentes de IA. Su relevancia actual radica en su ventana de contexto entrenada de 1.536 tokens (hasta 8K con RoPE), que le permite analizar hilos de correo largos donde el phishing aparece camuflado al final, y en una tasa de falsos positivos muy baja (0,71 %) sobre correos transaccionales benignos.

Soporta diez idiomas (ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino) y ofrece una interfaz de clasificacion binaria estandar (0 = benign, 1 = phishing) que no requiere codigo de inferencia personalizado, lo que facilita su integracion en pipelines de guardrails y sistemas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados; 8K con RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en mmBERT-small, un transformer encoder de la familia ModernBERT con atencion RoPE y una ventana de entrenamiento de 1.536 tokens que puede extenderse hasta 8K. La implementacion recomendada usa `attn_implementation="eager"` y no requiere `trust_remote_code`. La cabeza de clasificacion produce dos logits con el mapeo exacto `id2label = {0: "benign", 1: "phishing"}`.

El entrenamiento se realizo sobre cuatro conjuntos de datos: Tamarillo/agent-phishing-scam-2026 (dataset propio bajo Apache-2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Destaca la evaluacion "zero-touch OOD" sobre un benchmark de cuatro suites (n=3.931) con datos que no aparecieron en entrenamiento ni validacion, incluyendo phishing generado por LLM, correos multilingues de 2026 y phishing oculto en posiciones de 1K-2K tokens. Se ofrecen tres exportaciones ONNX con paridad del 100 % respecto al modelo PyTorch.

## Capacidades

- Clasificacion binaria de texto (benign / phishing) en correos electronicos, URL y salidas de herramientas de agentes.
- Deteccion de phishing generado por LLM y de ataques BEC (Business Email Compromise).
- Analisis de hilos de correo largos: ventana entrenada de 1.536 tokens y hasta 8K con RoPE, pensada para phishing oculto en la cola del hilo.
- Deteccion de URL maliciosas y dominios lookalike (por ejemplo, `accounts-microsoft-verify.login-session.example`).
- Deteccion de salidas de herramientas de agentes que intentan robar credenciales, orientada a guardrails.
- Soporte multilingue en diez idiomas, incluidos arabe, hindi, japones y chino.
- Inferencia sin PyTorch mediante ONNX Runtime en CPU.
- Compatibilidad con transformers.js para despliegue en navegador.
- No dispone de generacion de texto, razonamiento generativo, tool calling ni capacidades de vision o audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo corporativo: el modelo clasifica cada mensaje entrante como benign o phishing antes de entregarlo al buzon; su ventana de hasta 8K tokens permite analizar hilos completos donde el ataque aparece al final, y su FPR del 0,71 % sobre correos transaccionales evita bloquear alertas legitimas de Stripe, AWS o GitHub.
- Guardrails para agentes de IA: se integra como filtro sobre las salidas de herramientas (resultados de busqueda, correos leidos, paginas descargadas) para detectar instrucciones que intentan exfiltrar credenciales o redirigir al agente a dominios maliciosos.
- Proteccion de formularios y enlaces en aplicaciones web: mediante transformers.js o ONNX Runtime en el navegador, el modelo evalua URL antes de que el usuario haga clic, con la exportacion INT8 de 255,9 MB y 25,4 ms de latencia en CPU.
- Analisis de correo multilingue en soporte al cliente: al cubrir diez idiomas, permite clasificar correos de phishing en entornos internacionales sin desplegar un modelo por idioma.
- Enriquecimiento de alertas SOC: el modelo puntua correos y URL reportados por empleados para priorizar incidentes, usando la probabilidad de phishing como senal adicional en el triaje.
- Deteccion de phishing en hilos largos de soporte: en conversaciones de 2.048 tokens con phishing oculto en la cola, el modelo obtiene 0,963 AUC y 0,848 F1@0,50, frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens.
- Clasificacion en pipelines de CI/CD de seguridad: las exportaciones ONNX con paridad del 100 % permiten ejecutar el modelo en entornos sin GPU como paso de validacion de contenido.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Strict 4-Suite OOD Mean ROC-AUC (n=3.931) | 0,9574 |
| Strict 4-Suite OOD Mean F1@0,50 (logits por defecto) | 0,8771 |
| FPR en correos transaccionales benignos @0,50 | 0,0071 |

Comparativas declaradas por el autor en la misma evaluacion congelada:

| Modelo | Parametros | Contexto | 4-OOD Mean AUC / F1 |
|---|---:|---|---:|
| Tamarillo/phishing-guard-small | 140,6M | 1.536 (8K) | 0,957 / 0,877 |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 |

Resultados adicionales declarados por el autor:

| Escenario | Metrica | Valor |
|---|---|---|
| Long-Context Thread Tail (2.048 tok, n=400 OOD) | AUC / F1@0,50 | 0,963 / 0,848 |
| Correos transaccionales benignos (n=140) | FPR@0,50 | 0,7 % |
| Exportacion ONNX INT8 | Latencia CPU | 25,4 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 560 MB de pesos (537,0 MB en ONNX FP32), mas activaciones; cabe en cualquier GPU consumer.
- VRAM estimada en FP16: aproximadamente 270 MB (268,7 MB en ONNX FP16).
- VRAM estimada en INT8: aproximadamente 256 MB (255,9 MB en ONNX Gather-INT8), con 25,4 ms de latencia en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. En GPU, cualquier modelo consumer (RTX 3060, RTX 4090) es sobrado.
- Cabe en GPU consumer y en entornos sin GPU (CPU, edge, navegador).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), transformers.js (navegador), text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: 25,4 ms por inferencia en CPU con la exportacion INT8; no se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD AUC / F1 | FPR benigno | Licencia |
|---|---:|---|---:|---:|---|
| Tamarillo/phishing-guard-small | 140,6M | 1.536 (8K RoPE) | 0,957 / 0,877 | 0,7 % | Apache-2.0 |
| Tamarillo/phishing-guard-base | 307,5M | no disponible | 0,973 (AUC) | no disponible | Apache-2.0 |
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 (8K RoPE) | no disponible en la informacion | no disponible | Apache-2.0 |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 | 42,9 % | no disponible |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 | 91,4 % | no disponible |

El modelo small ocupa un punto intermedio de la familia Tamarillo: por encima de tiny-en en tamano y por debajo de base, con mejor F1 y FPR que las alternativas comparadas segun los datos del autor.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Es un clasificador binario: no explica el motivo de la clasificacion ni genera justificaciones, lo que limita su uso en flujos que requieran trazabilidad.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si existe riesgo de falsos negativos y falsos positivos en dominios no representados en el entrenamiento.
- La ventana de entrenamiento es de 1.536 tokens; aunque RoPE permite hasta 8K, el rendimiento mas alla de 1.536 tokens no esta garantizado por los datos publicados.
- El soporte multilingue se evalua en el benchmark Phi-4-mini 10L, pero no se publican metricas desglosadas por idioma.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- El modelo no sustituye a un sistema antiphishing completo: debe combinarse con analisis de cabeceras, reputacion de dominios y otras senales.
- La fecha de creacion (2026-12-08) y el dataset agent-phishing-scam-2026 indican un modelo muy reciente; el ecosistema de evaluacion independiente es limitado (76 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Dataset companion: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
