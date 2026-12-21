# Tamarillo/phishing-guard-tiny-en

## Resumen

Tamarillo/phishing-guard-tiny-en es un clasificador binario de texto especializado en deteccion de phishing, desarrollado por Tamarillo y construido sobre el encoder jhu-clsp/ettin-encoder-32m (32 millones de parametros). Clasifica entradas en dos etiquetas: `benign` (indice 0) y `phishing` (indice 1), cubriendo correos electronicos, URL y salidas de herramientas de agentes de IA.

El modelo aborda un problema creciente en seguridad: la deteccion de phishing generado por LLM y de ataques dirigidos a agentes autonomos (agent phishing), donde las salidas de herramientas pueden contener instrucciones maliciosas o URLs de robo de credenciales. Su relevancia actual radica en que es un guardrail ligero (32M parametros, licencia Apache-2.0) desplegable en CPU con ONNX a 9 ms por inferencia, lo que permite integrarlo en pipelines de seguridad sin infraestructura GPU.

Forma parte de una familia junto a phishing-guard-small (140,6M, 10 idiomas) y phishing-guard-base (307,5M, 10 idiomas). Esta variante tiny esta orientada exclusivamente al ingles y mantiene un contexto de entrenamiento de 1.536 tokens con ventana RoPE de hasta 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados; 8K con RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/ettin-encoder-32m, con 32 millones de parametros. Se utiliza con `attn_implementation="eager"` y sin `trust_remote_code`, lo que facilita su integracion en entornos estandar de transformers. La tarea es clasificacion de secuencias con dos clases (`id2label = {0: "benign", 1: "phishing"}`), pensada como drop-in binario sin codigo de inferencia personalizado.

Los datos de entrenamiento provienen de cuatro datasets declarados en la model card: Tamarillo/agent-phishing-scam-2026 (dataset companion del autor, Apache-2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador encoder no es lo habitual). Se exportaron tres variantes ONNX con paridad verificada 3/3: FP32 (122,4 MB), FP16 (61,3 MB) y Gather-INT8 (67,2 MB con 9,0 ms en CPU).

## Capacidades

- Clasificacion binaria de texto en `benign` o `phishing` con umbral por defecto 0,50.
- Deteccion de correos de phishing y BEC (Business Email Compromise).
- Deteccion de URL maliciosas y dominios lookalike.
- Deteccion de salidas de herramientas de agentes de IA con contenido de robo de credenciales (agent phishing).
- Soporte de contexto largo para hilos de correo: entrenado a 1.536 tokens y con ventana RoPE de hasta 8K; evaluado en colas de hilo de 2.048 tokens.
- Compatible con transformers.js y text-embeddings-inference segun los tags del Hub.
- No dispone de tool calling, generacion de texto, vision ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante en pasarelas de seguridad: el modelo clasifica asunto y cuerpo de correos en menos de 10 ms en CPU (variante INT8), lo que permite evaluar cada mensaje antes de entregarlo al buzon sin anadir latencia perceptible.
- Proteccion de agentes autonomos frente a prompt injection via herramientas: antes de que un agente ejecute una URL o interprete la salida de una herramienta, el guardrail puntua el contenido como benigno o phishing, bloqueando respuestas que intenten exfiltrar credenciales.
- Analisis de URL en navegadores o proxies: integrado via ONNX Runtime o transformers.js, el modelo evalua dominios sospechosos (por ejemplo, dominios que imitan a Microsoft o SSO corporativo) en el cliente sin enviar datos a un servidor.
- Moderacion de correo transaccional legitimo: con una tasa de falsos positivos del 38,6% sobre correos benignos de Stripe, AWS, GitHub y alertas MFA, el modelo puede usarse como segunda opinion combinada con reglas de lista blanca para reducir bloqueos erroneos.
- Deteccion de BEC en hilos largos: su capacidad de procesar hasta 1.536 tokens entrenados (y 2.048 en evaluacion) le permite analizar conversaciones multi-turno donde el atacante introduce la peticion fraudulenta tras mensajes aparentemente legitimos.
- Guardrail en pipelines de CI/CD para revision de contenido: cualquier texto que un agente vaya a publicar o enviar (por ejemplo, en un bot de soporte) puede pasar por el clasificador para evitar la propagacion de enlaces de phishing.
- Clasificacion por lotes en cuadernos de analisis forense: al ser un modelo de 32M parametros y 0,5 GB de repo, puede ejecutarse en portatiles para triaje masivo de correos y URLs sospechosas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| External Public OOD Pair (LLM-Gen Phishing + Zefang Phishing Emails, n=2.691) | ROC-AUC medio | 0,9221 |
| External Public OOD Pair (n=2.691) | F1@0.50 medio | 0,8004 |
| 4-Suite Zero-Touch OOD (2 externos + 2 diagnostics generator-disjoint, n=3.931) | ROC-AUC medio | 0,9109 |
| 4-Suite Zero-Touch OOD (n=3.931) | F1@0.50 medio (logits por defecto) | 0,7566 |
| 4-Suite Zero-Touch OOD (n=3.931) | FPR@0.50 en correos transaccionales benignos (n=140, menor es mejor) | 0,3857 |

Comparativas declaradas en la model card:

| Modelo | ROC-AUC (4-Suite OOD) | F1@0.50 (4-Suite OOD) |
|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 0,911 | 0,757 |
| Horizon-Labs/phishing-scam-detector-base | 0,951 | 0,680 |
| cybersectony/phishing-email-distilbert | 0,681 | 0,580 |

En cola de hilo largo (2.048 tokens, n=400, diagnostico creado por el autor): 0,863 AUC / 0,596 F1@0.50, frente a 0,104 de Horizon-Labs y 0,000 de baselines de 512 tokens. En FPR sobre correos transaccionales benignos: 38,6% frente a 42,9% de Horizon-Labs y 91,4% de cybersectony.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX), aproximadamente 61,3 MB en FP16 y 67,2 MB en INT8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso integrada; tambien funciona en CPU sin GPU.
- Cabe en cualquier GPU consumer y en CPU: el export ONNX INT8 reporta 9,0 ms por inferencia en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), transformers.js (navegador), text-embeddings-inference. No se menciona soporte explicito de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos, no a clasificadores encoder).
- Latencia y throughput: 9,0 ms en CPU con ONNX Gather-INT8 (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC (4-Suite OOD) | F1@0.50 | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 tok entrenados / 8K RoPE | 0,911 | 0,757 | Apache-2.0 | en |
| Horizon-Labs/phishing-scam-detector-base | no disponible | no disponible | 0,951 | 0,680 | no disponible | no disponible |
| cybersectony/phishing-email-distilbert | no disponible | no disponible | 0,681 | 0,580 | no disponible | no disponible |
| Tamarillo/phishing-guard-small (misma familia) | 140,6M | no disponible | no disponible | no disponible | Apache-2.0 | 10 idiomas |
| Tamarillo/phishing-guard-base (misma familia) | 307,5M | no disponible | no disponible | no disponible | Apache-2.0 | 10 idiomas |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Tasa de falsos positivos del 38,6% sobre correos transaccionales benignos (Stripe, AWS, GitHub, alertas MFA), lo que exige umbrales ajustados o listas blancas en produccion para no bloquear correo legitimo.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); algunos datasets de evaluacion son creados por el propio autor, lo que puede introducir sesgo de seleccion.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en dominios no vistos (OOD), especialmente en phishing generado por LLM con tecnicas novedosas.
- El contexto de entrenamiento es de 1.536 tokens; aunque RoPE permite hasta 8K, el rendimiento mas alla de 1.536 tokens no esta garantizado y la evaluacion de 2.048 tokens muestra F1@0.50 de 0,596, notablemente inferior al resto.
- Licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base jhu-clsp/ettin-encoder-32m debe cumplir su propia licencia (no verificada en la informacion disponible).
- El modelo no sustituye a un sistema completo de seguridad: debe combinarse con autenticacion, DMARC/SPF/DKIM y reglas de negocio.
- No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar posibles sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset companion: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Variante small: https://huggingface.co/Tamarillo/phishing-guard-small
- Variante base: https://huggingface.co/Tamarillo/phishing-guard-base
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
