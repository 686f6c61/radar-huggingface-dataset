# Tamarillo/phishing-guard-base

## Resumen

Tamarillo/phishing-guard-base es un clasificador binario de texto especializado en deteccion de phishing, disenado para cubrir tres superficies de ataque: correo electronico, URL y salidas de herramientas de agentes de IA. Lo desarrolla Tamarillo y esta construido sobre jhu-clsp/mmBERT-base, un encoder multilingue de tipo ModernBERT con 307,5 millones de parametros y una ventana de entrenamiento de 1.536 tokens (contexto RoPE de hasta 8K).

Su relevancia practica radica en que unifica en un unico modelo tareas que habitualmente requieren varios clasificadores o heuristicas, con una salida binaria simple (0 = benign, 1 = phishing) y sin codigo de inferencia personalizado. Incluye exportaciones ONNX con paridad declarada del 100% en tres variantes (FP32, FP16 e INT8), lo que permite despliegue en CPU.

La familia se completa con Tamarillo/phishing-guard-small (140,6M, 10 idiomas) y Tamarillo/phishing-guard-tiny-en (32,0M, solo ingles). El modelo esta publicado bajo licencia Apache 2.0 y soporta diez idiomas: ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-base), clasificacion de secuencias |
| Parametros totales | 307.531.778 (307,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.536 tokens de entrenamiento; contexto RoPE de 8K |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX con paridad del 100%) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh (10 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, y anade una cabeza de clasificacion binaria con `id2label = {0: "benign", 1: "phishing"}`. La inferencia se ejecuta con `attn_implementation="eager"` y sin `trust_remote_code`, lo que simplifica la integracion en entornos de produccion. El entrenamiento cubre una longitud de 1.536 tokens, aunque el contexto RoPE permite procesar hasta 8K tokens, lo que resulta relevante para hilos de correo largos donde la senal de phishing aparece al final de la conversacion.

Los datos de entrenamiento provienen de cuatro conjuntos declarados: Tamarillo/agent-phishing-scam-2026 (dataset companero propio, Apache 2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, ni menciona tecnicas de RLHF o DPO, que no son habituales en un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: benign y phishing.
- Deteccion de correo de phishing y BEC (Business Email Compromise).
- Deteccion de URL maliciosas y dominios de tipo lookalike.
- Deteccion de salidas de herramientas de agentes de IA que intentan robar credenciales (agent security / guardrails).
- Soporte multilingue en 10 idiomas.
- Manejo de contexto largo: hilos de correo de hasta 2K tokens con la senal de phishing al final.
- Baja tasa de falsos positivos sobre correo transaccional legitimo (alertas de Stripe, AWS, GitHub, MFA).
- Inferencia sin PyTorch mediante ONNX Runtime en CPU.
- No es un modelo generativo: no soporta tool calling, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Filtrado de correo entrante en pasarelas de seguridad: el modelo clasifica cada mensaje como benigno o phishing antes de entregarlo al buzon, con una ventana de 1.536 tokens que cubre la mayoria de correos y una FPR declarada del 2,9% sobre correo transaccional legitimo, lo que reduce el bloqueo de alertas de Stripe, AWS o GitHub.
- Analisis de hilos de correo largos: gracias al contexto RoPE de 8K y al rendimiento declarado en la suite de 2K tokens (0,972 AUC), puede detectar phishing colocado al final de conversaciones multi-turno donde los clasificadores de 512 tokens fallan.
- Proteccion de agentes de IA (guardrails): se integra como filtro sobre las salidas de herramientas de un agente para bloquear respuestas que intenten dirigir al usuario a paginas de recogida de credenciales.
- Analisis de URL en navegadores o pasarelas: clasifica URLs sospechosas antes de permitir la navegacion, cubriendo dominios lookalike en diez idiomas.
- Moderacion de formularios y soporte al cliente: detecta mensajes de scam o ingenieria social en tickets y chats, aprovechando el soporte multilingue para equipos con clientes en varios paises.
- Despliegue en entornos sin GPU: las exportaciones ONNX INT8 (611,4 MB, 51,8 ms en CPU) permiten ejecutar el clasificador en servidores modestos o en el borde, sin dependencia de PyTorch.
- Pipeline de CI/CD para seguridad de aplicaciones: como paso de evaluacion de contenido en flujos automatizados que procesan texto externo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Strict 4-Suite OOD Mean ROC-AUC (n=3.931) | 0,973 |
| Strict 4-Suite OOD Mean F1@0.50 (logits por defecto) | 0,8803 |
| Benign Transactional Email FPR@0.50 (menor es mejor) | 0,0286 (2,86%) |

La model card compara con Horizon-Labs/phishing-scam-detector-base (0,951 AUC / 0,680 F1) y cybersectony/phishing-email-distilbert (0,681 AUC / 0,580 F1). En la suite de hilo largo a 2K tokens (n=400), declara 0,972 AUC / 0,845 F1@0.50 frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens. La FPR sobre correo transaccional legitimo (n=140) es del 2,9%, frente al 42,9% de Horizon-Labs y el 91,4% de cybersectony.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP32, 0,6 GB en FP16 y 0,6 GB en INT8 (tamanos de los ficheros ONNX declarados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es lo suficientemente pequeno para tarjetas consumer como RTX 3060, RTX 4060 o superiores, y tambien para A100/H100 en despliegues de alto throughput.
- Cabe en GPU consumer sin problemas; incluso puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), Text Embeddings Inference (tag text-embeddings-inference en el Hub), y endpoints compatibles.
- Latencia declarada: 51,8 ms en CPU con la variante ONNX INT8. No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD Mean AUC / F1 | FPR correo legitimo | Licencia |
|---|---:|---|---:|---:|---|
| Tamarillo/phishing-guard-base | 307,5M | 1.536 (8K RoPE) | 0,973 / 0,880 | 2,9% | Apache 2.0 |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 / 0,680 | 42,9% | no disponible |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 / 0,580 | 91,4% | no disponible |
| Tamarillo/phishing-guard-small | 140,6M | no disponible | no disponible | no disponible | Apache 2.0 |
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 (8K RoPE) | no disponible | no disponible | Apache 2.0 |

Los datos de los modelos comparables provienen de la propia model card de Tamarillo, por lo que conviene tratarlos con cautela hasta disponer de evaluaciones independientes.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); no se han publicado evaluaciones independientes.
- Es un clasificador binario: no explica el motivo de la clasificacion ni distingue subtipos de phishing.
- La ventana de entrenamiento es de 1.536 tokens; aunque el contexto RoPE llega a 8K, el rendimiento mas alla de 2K tokens no esta documentado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos; la FPR del 2,9% sobre correo transaccional implica que una parte del correo legitimo se marcara como phishing.
- La model card no detalla sesgos por idioma ni por dominio; el soporte de diez idiomas no garantiza rendimiento uniforme entre ellos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- El modelo no genera texto ni ejecuta acciones; debe integrarse en un pipeline que decida que hacer con la etiqueta.
- Los resultados de la comparativa con Horizon-Labs y cybersectony proceden de la misma model card, no de una evaluacion neutral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-base
- Dataset companero: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Resultados de evaluacion: eval_results.json (en el repositorio del modelo)
- No se han encontrado otros enlaces relevantes en la busqueda web; los resultados devueltos corresponden al fruto tamarillo y no guardan relacion con el modelo.
