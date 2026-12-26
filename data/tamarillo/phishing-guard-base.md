# Tamarillo/phishing-guard-base

## Resumen

Tamarillo/phishing-guard-base es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por Tamarillo, orientado específicamente a la detección de phishing en correos electrónicos, URL y salidas de herramientas de agentes de IA. Está construido sobre jhu-clsp/mmBERT-base, un encoder multilingüe derivado de la familia ModernBERT, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y ONNX.

El modelo aborda una tarea de seguridad concreta: identificar intentos de fraude en múltiples superficies de entrada (email, URL y tool outputs de agentes) dentro de un único clasificador binario benigno/phishing. Su relevancia radica en que cubre diez idiomas (en, de, es, fr, pt, ru, ar, hi, ja, zh), no requiere `trust_remote_code` y ofrece versiones cuantizadas (FP16 de 587 MB e INT8 de 611,4 MB) con una latencia de 51,83 ms en CPU para 64 tokens, lo que lo hace desplegable en entornos sin GPU.

El autor declara resultados en un benchmark OOD propio de cuatro suites (n=3.931) con un ROC-AUC medio de 0,973 y un F1 de 0,8803, así como una tasa de falsos positivos del 2,86% en correos transaccionales legítimos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-base), clasificación de secuencias |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1536 tokens en los ejemplos de inferencia de la model card (contexto nativo de mmBERT-base: no disponible) |
| Tipos de cuantizacion | FP16 (587,0 MB), INT8 ONNX (611,4 MB), q8 para Transformers.js |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de tipo ModernBERT (concretamente inicializado desde jhu-clsp/mmBERT-base), adaptado como clasificador binario de secuencias mediante `AutoModelForSequenceClassification`. Emplea atención bidireccional estándar; la model card recomienda `attn_implementation="eager"` en PyTorch y entradas sin `token_type_ids`. El tamaño del repositorio es de 3,8 GB, coherente con la presencia simultánea de pesos safetensors y variantes ONNX.

Los datasets de entrenamiento o ajuste citados por el autor son cuatro: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla el número total de tokens, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO (en un clasificador encoder este tipo de ajuste por preferencias no es habitual). Tampoco se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal; la aportación principal declarada es la unificación de tres modalidades de phishing (email, URL y salidas de herramientas de agentes) en un único modelo multilingüe.

## Capacidades

- Clasificación binaria benigno/phishing sobre correos electrónicos, URL y salidas de herramientas de agentes de IA (`modality="email"` u otras en el SDK).
- Detección de phishing de URL y dominios sospechosos (por ejemplo, dominios con cadenas tipo `accounts-...-verify.login-session`).
- Detección de estafas y scams en texto.
- Soporte multilingüe en diez idiomas, incluidos español, alemán, francés, portugués, ruso, árabe, hindi, japonés y chino.
- Uso como guardrail de seguridad en pipelines de agentes (agent security / tool-output filtering).
- Inferencia sin PyTorch mediante ONNX Runtime, y en JavaScript vía Transformers.js.
- Integración con Text Embedding Inference y endpoints compatibles según los tags del Hub.
- No dispone de generación de texto, razonamiento libre, tool calling ni capacidades de visión; su función es puramente discriminativa.

## Casos de uso

- Filtrado de correo corporativo: clasificar cada mensaje entrante como benigno o phishing antes de la entrega en la bandeja, usando ventanas de hasta 1536 tokens que capturan cabeceras, remitente y cuerpo completo del correo.
- Protección de pasarelas web y proxies: analizar URL en tiempo real con la versión ONNX INT8 en CPU (51,83 ms para 64 tokens), sin necesidad de GPU, para bloquear dominios de credenciales falsas.
- Guardrail para agentes de IA: inspeccionar las salidas de herramientas (tool outputs) que un agente procesa, evitando que instrucciones fraudulentas o enlaces maliciosos inyectados en resultados externos lleguen al modelo generativo.
- Moderación de soporte al cliente: detectar intentos de estafa en conversaciones o formularios de contacto multilingües, aprovechando el soporte de diez idiomas para mercados internacionales.
- Análisis forense y triaje de incidentes: puntuar lotes de correos y URL almacenados para priorizar investigaciones de seguridad, usando el ROC-AUC de 0,973 como referencia de separación.
- Despliegue en el navegador o en el borde: integrar la variante q8 en una extensión o aplicación cliente (Transformers.js) para avisar al usuario de páginas de phishing sin enviar datos a un servidor.
- Clasificación de URL en pipelines de CI/CD de seguridad: ejecutar el modelo ONNX en contenedores ligeros para validar enlaces en documentación o configuración antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el benchmark propio "Strict 4-Suite Zero-Touch OOD Phishing Benchmark" (n=3.931):

| Metrica | Valor |
|---|---|
| ROC-AUC medio (4 suites OOD) | 0,9730 |
| F1 medio @0,50 (logits por defecto) | 0,8803 |
| FPR en correo transaccional benigno @0,50 | 0,0286 (2,86%) |
| ROC-AUC cola de hilo 2K | 0,972 (según texto de la model card) |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador de phishing. Tampoco se ofrecen comparativas numéricas frente a otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo en FP32 ocupa aproximadamente 1,2 GB de pesos (307,5M parámetros); la versión FP16 declarada ocupa 587,0 MB y la INT8 ONNX 611,4 MB. Con activaciones y overhead de runtime, la inferencia en GPU cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM (RTX 3060, RTX 4090, A100, H100). El modelo no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers>=4.48.0` (`attn_implementation="eager"`), ONNX Runtime (`onnx/model_quantized.onnx`), Transformers.js en Node.js o navegador (dtype `q8`), SDK `tamarillo-guardrails[onnx]`, y endpoints compatibles con Text Embedding Inference según los tags del Hub.
- Latencia: 51,83 ms en CPU con la versión INT8 para 64 tokens (dato declarado por el autor). Throughput en GPU no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros detectores de phishing. Como referencia estructural, el modelo se apoya en jhu-clsp/mmBERT-base, un encoder multilingüe de ~307M parámetros con licencia Apache 2.0; no se han encontrado en la búsqueda web alternativas específicas de detección de phishing multilingüe con las que comparar parámetros, contexto y rendimiento.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/phishing-guard-base | 307,5M | hasta 1536 tokens (inferencia) | Apache 2.0 | 10 idiomas, email/URL/agentes, ONNX |
| Alternativas de detección de phishing | no disponible | no disponible | no disponible | no disponible en la información recogida |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse con cautela hasta disponer de validación independiente.
- Benchmark propio y de dominio específico (phishing OOD); el rendimiento en distribuciones distintas de las cuatro suites evaluadas no está caracterizado.
- Riesgo de falsos positivos del 2,86% en correos transaccionales legítimos con el umbral por defecto de 0,50; en producción conviene calibrar el umbral según el coste de cada error.
- Riesgo de falsos negativos en campañas de phishing noveles o adversariales no representadas en los datasets de entrenamiento; no se documentan tasas de evasión.
- Clasificador binario: no ofrece explicaciones ni atribución de características, lo que dificulta la auditoría de decisiones.
- Cobertura lingüística limitada a diez idiomas; otros idiomas no están soportados explícitamente.
- La longitud de contexto efectiva en producción depende de la truncación aplicada (los ejemplos usan `max_length=1536`); textos más largos se truncan.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías; conviene validar su comportamiento en el dominio concreto antes de desplegarlo en producción.
- Los resultados de la búsqueda web sobre "Tamarillo" corresponden a la fruta y no son relevantes para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-base
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets citados: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026, https://huggingface.co/datasets/flwrlabs/fed-phishing-urls, https://huggingface.co/datasets/pirocheto/phishing-url, https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
