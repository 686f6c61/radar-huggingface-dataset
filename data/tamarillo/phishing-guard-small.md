# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador de texto binario de 140,6 millones de parametros desarrollado por Tamarillo, disenado para detectar phishing en correos electronicos, URL y salidas de herramientas de agentes de IA. Esta construido sobre el modelo base jhu-clsp/mmBERT-small, una arquitectura encoder ModernBERT multilingue, y se distribuye bajo licencia Apache 2.0 con soporte para diez idiomas (ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino).

El modelo resuelve un problema concreto de seguridad: la clasificacion fiable de contenido malicioso en entornos donde los modelos de lenguaje y los agentes autonomos procesan texto no confiable. Su relevancia actual radica en que cubre tanto correos y URL clasicos como salidas de herramientas de agentes, un vector de ataque emergente, y lo hace con una tasa de falsos positivos muy baja (0,71 % en correos transaccionales legitimos) y un contexto entrenado de 1.536 tokens con ventana RoPE de hasta 8K.

La ficha se completa con los datos disponibles en la model card y los metadatos del Hub; los campos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (mmBERT-small), atencion eager |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados, 8K de contexto RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder transformer ModernBERT (variante mmBERT-small de jhu-clsp), con atencion en modo eager y sin necesidad de trust_remote_code. La cabeza de clasificacion produce dos etiquetas: 0 = benign y 1 = phishing. Se entreno con una longitud de 1.536 tokens, aunque el contexto RoPE permite extender la ventana hasta 8K tokens, lo que le permite analizar hilos de correo largos donde el contenido malicioso aparece en la cola de la conversacion.

Los datos de entrenamiento provienen de cuatro conjuntos: Tamarillo/agent-phishing-scam-2026 (dataset propio, Apache 2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Se destaca que la evaluacion OOD se realizo con conjuntos disjuntos del entrenamiento, incluyendo datos generados por LLM y un conjunto multilingue de diez idiomas con seis estratos.

## Capacidades

- Clasificacion binaria de texto en dos clases: benign y phishing.
- Deteccion de phishing en correos electronicos, incluyendo BEC (Business Email Compromise).
- Deteccion de URL maliciosas y dominios lookalike.
- Deteccion de salidas de herramientas de agentes de IA que intentan robar credenciales.
- Soporte multilingue en diez idiomas: en, de, es, fr, pt, ru, ar, hi, ja y zh.
- Manejo de contexto largo: entrenado a 1.536 tokens con extension RoPE hasta 8K, adecuado para hilos de correo con contenido malicioso en la cola.
- Compatible con transformers.js y ONNX Runtime para inferencia sin PyTorch.
- Exportaciones ONNX con paridad 100 % en FP32, FP16 y Gather-INT8.
- No dispone de tool calling, generacion de texto ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo electronico empresarial: el modelo clasifica cada mensaje entrante como benign o phishing antes de que llegue a la bandeja del usuario, con una tasa de falsos positivos del 0,7 % en correos transaccionales legitimos (alertas de Stripe, AWS, GitHub, MFA), lo que reduce la fatiga de alertas en produccion.
- Proteccion de agentes de IA: integrado como guardrail en pipelines de agentes autonomos, el modelo inspecciona las salidas de herramientas (respuestas de APIs, contenido web) para detectar intentos de exfiltracion de credenciales antes de que el agente actue sobre ellas.
- Analisis de URL en navegadores y pasarelas: clasifica dominios lookalike y rutas de autorizacion OAuth sospechosas, por ejemplo URL con dominios que imitan a Microsoft o SSO corporativo, con inferencia en CPU via ONNX a 25,4 ms por muestra.
- Moderacion de hilos de correo largos: gracias a su contexto de 1.536 tokens entrenados y extension a 8K, puede analizar la cola de hilos de conversacion donde el atacante inserta el enlace malicioso tras mensajes legitimos, un escenario donde los clasificadores de 512 tokens fallan.
- Deteccion multilingue en entornos internacionales: el soporte de diez idiomas permite desplegar un unico modelo en organizaciones con comunicaciones en espanol, aleman, frances, arabe, hindi, japones y chino, sin necesidad de modelos separados por idioma.
- Clasificacion en el navegador con transformers.js: las exportaciones ONNX permiten ejecutar el modelo del lado del cliente en extensiones de navegador o aplicaciones web, sin enviar el contenido del correo a un servidor externo, lo que ayuda a cumplir requisitos de privacidad.
- Filtrado en pipelines de CI/CD y gateways de API: el modelo puede actuar como paso de validacion en gateways que reciben texto de fuentes no confiables, clasificando en milisegundos y con bajo consumo de memoria (255,9 MB en INT8).

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) sobre el benchmark Strict 4-Suite Zero-Touch OOD (n = 3.931) son:

| Metrica | Valor |
|---|---|
| ROC-AUC medio 4-Suite OOD | 0,9574 |
| F1@0.50 medio 4-Suite OOD (logits por defecto) | 0,8771 |
| FPR@0.50 en correos transaccionales benignos | 0,0071 |

La model card menciona ademas comparativas con Horizon-Labs/phishing-scam-detector-base (0,951 AUC / 0,680 F1) y cybersectony/phishing-email-distilbert (0,681 AUC / 0,580 F1), asi como un resultado de 0,963 AUC / 0,848 F1 en el conjunto Long-Context Thread Tail (2.048 tokens, n = 400). Estos datos provienen de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 537 MB en FP32, 269 MB en FP16 y 256 MB en Gather-INT8 (tamanos de las exportaciones ONNX).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; el modelo cabe en RTX 3060, RTX 4090, A100 o H100 sin problemas, aunque su rendimiento en CPU ya es adecuado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU), transformers.js (navegador), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput: 25,4 ms por muestra en CPU con la exportacion Gather-INT8, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 4-OOD AUC | 4-OOD F1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tamarillo/phishing-guard-small | 140,6M | 1.536 (8K RoPE) | 0,957 | 0,877 | Apache 2.0 | Hugging Face, ONNX |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 | 0,680 | no disponible | Hugging Face |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 | 0,580 | no disponible | Hugging Face |
| Tamarillo/phishing-guard-base | 307,5M | no disponible | 0,973 | no disponible | Apache 2.0 | Hugging Face |
| Tamarillo/phishing-guard-tiny-en | 32,0M | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los datos de los modelos comparados provienen de la model card de Tamarillo y no se han verificado de forma independiente. El modelo small ofrece un equilibrio entre el base (mas preciso, 307,5M) y el tiny-en (solo ingles, 32M).

## Limitaciones y advertencias

- Los benchmarks declarados en el model-index tienen el campo verified = false; no han sido validados por un tercero independiente.
- El modelo es exclusivamente un clasificador binario; no genera texto, no razona y no puede explicar por que un mensaje es phishing.
- La longitud de contexto entrenada es de 1.536 tokens; aunque el contexto RoPE llega a 8K, el rendimiento mas alla de 1.536 tokens no esta documentado de forma exhaustiva en la informacion disponible.
- El riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos; la model card reporta un FPR del 0,7 % en correos transaccionales, pero no detalla la tasa de falsos negativos.
- La model card no documenta sesgos conocidos por idioma, genero, origen o dominio; no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado si se redistribuye.
- El modelo se entreno con datasets especificos de phishing; su generalizacion a ataques nuevos o a dominios no representados en el entrenamiento puede degradarse, aunque la evaluacion OOD sugiere cierta robustez.
- No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar posibles sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets de entrenamiento: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls, https://huggingface.co/datasets/pirocheto/phishing-url, https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Modelos comparados: https://huggingface.co/Horizon-Labs/phishing-scam-detector-base, https://huggingface.co/cybersectony/phishing-email-distilbert
- Familia de modelos Tamarillo: https://huggingface.co/Tamarillo/phishing-guard-base, https://huggingface.co/Tamarillo/phishing-guard-tiny-en
