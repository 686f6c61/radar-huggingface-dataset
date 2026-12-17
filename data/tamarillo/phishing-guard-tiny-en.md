# Tamarillo/phishing-guard-tiny-en

## Resumen

Tamarillo/phishing-guard-tiny-en es un clasificador binario de texto en inglés disenado para detectar phishing, URL maliciosas y "AgentPhishing" (ataques dirigidos a agentes LLM a traves de salidas de herramientas o correos). Lo desarrolla Tamarillo y se distribuye bajo licencia Apache 2.0. Deriva de jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32,0 millones de parametros, y se ha destilado mediante knowledge distillation (768-d Penultimate Feature-KD + Logit-KD) desde un profesor interno mmBERT-base.

Su relevancia actual radica en que combina un tamano muy reducido (repo de 0,3 GB, ONNX FP32 de 128,38 MB) con una ventana nativa de 8.192 tokens mediante RoPE, lo que permite analizar correos largos o hilos corporativos completos sin truncar. Segun el autor, alcanza 9,62 ms por inferencia en URL de 64 tokens y 30,86 ms en correos de 256 tokens sobre CPU Intel Xeon de 4 hilos, lo que lo hace apto para filtrado en tiempo real en edge, navegador o pasarelas de correo.

La salida es binaria con etiquetas exactas id2label = {0: "benign", 1: "phishing"} e incluye un archivo calibration.json con calibracion por modalidad. El modelo se publica con exportacion ONNX de paridad total respecto a FP32 (max |Δp| = 0,00000 verificado a 512 y 2.048 tokens) y soporte para transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base jhu-clsp/ettin-encoder-32m) con RoPE nativo |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (nativa con RoPE) |
| Tipos de cuantizacion | FP32 (ONNX de 128,38 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model.onnx) |
| Tarea | Text classification (binaria: benign / phishing) |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers (>= 4.48.0), transformers.js, text-embeddings-inference compatible |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/ettin-encoder-32m (32,0 M de parametros). Emplea atencion con RoPE nativo que le permite sostener 8.192 tokens de contexto sin las limitaciones de posiciones absolutas de BERT clasico. La cabeza de clasificacion produce dos logits (benign y phishing) con mapeo id2label explicito.

El entrenamiento se realizo por destilacion desde un profesor interno mmBERT-base combinando dos senales: knowledge distillation sobre caracteristicas de la penultima capa (768 dimensiones) y distillation sobre los logits. Los datos provienen de cuatro corpus declarados: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. El autor aplica descontaminacion por SHA-256 sobre texto normalizado para eliminar duplicados exactos entre splits de entrenamiento y evaluacion, y advierte que el hashing exacto no garantiza la ausencia de plantillas casi duplicadas en corpus publicos de correo y URL. No se documentan detalles de RLHF, DPO ni composicion exacta del dataset de entrenamiento.

## Capacidades

- Clasificacion binaria de texto en ingles en dos clases: benign y phishing.
- Deteccion unificada de tres modalidades: correos de phishing, URL maliciosas y salidas de herramientas dirigidas a agentes ("AgentPhishing").
- Ventana de 8.192 tokens que permite evaluar correos largos e hilos corporativos completos sin truncar, incluyendo casos donde la carga maliciosa aparece despues de los primeros 512 tokens.
- Calibracion por modalidad mediante calibration.json, pensada para ajustar umbrales de decision en produccion.
- Exportacion ONNX con paridad numerica total respecto a FP32, apta para despliegue en navegador con transformers.js y en entornos sin GPU.
- Integracion como guardrail en pipelines de agentes LLM: el modelo puede usarse para filtrar entradas y salidas de herramientas antes de que el agente las consuma.
- No soporta generacion de texto, razonamiento generativo, tool calling ni capacidades multimodales; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo en pasarela SMTP: el modelo evalua cada mensaje entrante y devuelve una probabilidad de phishing; con 8.192 tokens de contexto puede inspeccionar hilos completos y correos con cabeceras y cuerpo extensos sin truncar.
- Proteccion de agentes LLM frente a prompt injection via salidas de herramientas: se inserta como guardrail antes de que el agente procese el resultado de una herramienta (por ejemplo, un correo recuperado o una respuesta HTTP) y bloquea contenidos clasificados como phishing o AgentPhishing.
- Analisis de URL en navegador o extension: el export ONNX y transformers.js permiten ejecutar la inferencia en cliente con latencias de ~9,6 ms por URL de 64 tokens, sin enviar la URL a un servidor.
- Clasificacion en edge o dispositivos sin GPU: con 32 M de parametros y ONNX FP32 de 128,38 MB, cabe en entornos con poca memoria y se ejecuta en CPU de 4 hilos a decenas de milisegundos por correo de 256 tokens.
- Enriquecimiento de alertas SOC: el modelo actua como primera capa de triaje sobre correos reportados por usuarios, reduciendo el volumen que llega a analistas humanos antes de la revision manual.
- Moderacion de formularios y contenido generado por usuarios: detecta intentos de phishing en mensajes, biografias o comentarios antes de publicarlos.
- Evaluacion de corpus historicos: permite etiquetar grandes volumenes de correos archivados (Enron, Nazario, SpamAssassin) en modo batch para auditorias de seguridad.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card (no verificados de forma independiente). Corresponden al 4-Suite Strict Zero-Touch OOD Phishing Benchmark, con n = 3.931 y promedio macro no ponderado de las cuatro suites.

| Metrica | Valor |
|---|---|
| 4-Suite Zero-Touch OOD ROC-AUC | 0,91085 |
| 4-Suite Zero-Touch OOD F1 (@0,50, logits crudos) | 0,75656 |
| 4-Suite Zero-Touch OOD Oracle F1* | 0,84478 |

Datos adicionales declarados por el autor (no incluidos en el model-index):

| Escenario | Metrica | Valor |
|---|---|---|
| Slice sintetico en ingles de ood_phi4_multilingual_2026 (n = 82) | ROC-AUC | 0,9958 |
| Slice sintetico en ingles de ood_phi4_multilingual_2026 (n = 82) | F1 @0,50 | 0,9610 |
| Slice sintetico en ingles de ood_phi4_multilingual_2026 (n = 82) | FPR en benign transactional (1/14) | 7,1 % |
| Long-context tail phishing en ingles (n = 43) | ROC-AUC | 1,0000 |
| Suite 10 idiomas con 90 % no ingles (benign transactional, 54/140) | FPR | 38,6 % |
| Latencia CPU 4 hilos Intel Xeon, ONNX FP32 (64 tokens) | Latencia | 9,62 ms |
| Latencia CPU 4 hilos Intel Xeon, ONNX FP32 (256 tokens) | Latencia | 30,86 ms |

El autor compara su FPR de 7,1 % en benign transactional en ingles con el 71,4 % (10/14) reportado para cybersectony, y senala una latencia 2,0 veces menor que cybersectony 67M. La comparativa con Tamarillo/phishing-guard-small en la suite de 10 idiomas muestra 0,7 % (1/140) de FPR para small frente al 38,6 % (54/140) de tiny-en, lo que confirma que tiny-en esta optimizado para trafico en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (32 M de parametros, ONNX FP32 de 128,38 MB) la huella en memoria es inferior a 0,5 GB en FP32, y menor aun en cuantizaciones de 8 o 4 bits si se generan externamente.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y despliegue en navegador. Cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) puede ejecutarlo, pero el cuello de botella no sera la GPU.
- Compatibilidad con GPU consumer: si, cabe ampliamente en cualquier GPU consumer; incluso se ejecuta en CPU.
- Opciones de despliegue: transformers (>= 4.48.0), transformers.js, ONNX Runtime, text-embeddings-inference (endpoints_compatible), y el SDK Python ONNX tamarillo-guardrails con integraciones NeMo y MCP.
- Latencia y throughput: 9,62 ms por URL de 64 tokens y 30,86 ms por correo de 256 tokens en CPU Intel Xeon de 4 hilos con ONNX FP32. No se publica throughput en GPU ni en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque | Rendimiento declarado |
|---|---|---|---|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 32,0 M | 8.192 | Ingles | Apache 2.0 | Phishing + URL + AgentPhishing | ROC-AUC 0,91085 (4-Suite OOD) |
| Tamarillo/phishing-guard-small | no disponible | no disponible | Multilingue (10 idiomas) | no disponible | Phishing + URL + AgentPhishing | FPR 0,7 % en benign transactional 10 idiomas |
| cybersectony (modelo de phishing de 67 M) | 67 M | no disponible | Ingles | no disponible | Clasificacion de phishing | FPR 71,4 % en benign transactional en ingles; 2,0x mas lento que tiny-en |
| jhu-clsp/ettin-encoder-32m | 32,0 M | 8.192 (ModernBERT) | Ingles | no disponible | Encoder base | No es clasificador de phishing; es el modelo base |

La comparativa con cybersectony proviene de datos declarados por el autor de tiny-en y no se ha verificado de forma independiente. Para trafico multilingue o con necesidad de FPR muy bajo en correos transaccionales en 10 idiomas, el autor recomienda phishing-guard-small.

## Limitaciones y advertencias

- Solo soporta ingles: en la suite de 10 idiomas con 90 % de contenido no ingles, el FPR en benign transactional sube al 38,6 % (54/140), frente al 0,7 % de phishing-guard-small. No usar en trafico multilingue sin validacion previa.
- Riesgo de falsos positivos en correos transaccionales legitimos en ingles: el FPR declarado es del 7,1 % (1/14) en el slice sintetico de benign transactional.
- F1 @0,50 de 0,75656 en el benchmark OOD principal: el umbral por defecto de 0,50 no es optimo; el autor recomienda aplicar calibracion (calibration.json) y ajustar umbrales por modalidad.
- El benchmark 4-Suite OOD asigna un 50 % de peso macro a dos suites sinteticas generadas por Phi-4-mini (31,5 % de las filas), lo que puede sobrestimar el rendimiento en dominios fuera de esas plantillas.
- La descontaminacion es por hash SHA-256 exacto de texto normalizado; no garantiza la ausencia de plantillas casi duplicadas entre corpus publicos de correo y URL, por lo que el rendimiento en dominios reales puede diferir del reportado.
- Los resultados de benchmarks estan declarados por el autor con verified: false; no hay verificacion independiente.
- El modelo no genera texto ni razona: es un clasificador binario; no debe usarse para explicar por que un correo es phishing ni para tareas fuera de la clasificacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (pirocheto/phishing-url es CC-BY-4.0) si se redistribuye el modelo o se derivan obras.
- No se documentan sesgos especificos ni evaluacion de robustez frente a ataques adversariales de evasion (ofuscacion de URL, homoglifos, codificacion).
- El modelo se publico en 2026 y tiene 40 descargas y 0 likes; el ecosistema de terceros y el soporte a largo plazo son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Dataset de entrenamiento: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset de entrenamiento: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset de entrenamiento: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Suite OOD: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Suite OOD: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
