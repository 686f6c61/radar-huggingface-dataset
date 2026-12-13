# Tamarillo/phishing-guard-tiny-en

## Resumen

Tamarillo/phishing-guard-tiny-en es un clasificador de texto en ingles disenado especificamente para la deteccion de phishing, URL maliciosas y una categoria emergente que su autor denomina AgentPhishing (contenido malicioso inyectado en las salidas de herramientas que consumen agentes LLM). Lo desarrolla Tamarillo, un proyecto que publica una suite de guardrails de ciberseguridad, y se construye como un fine-tuning destilado a partir del encoder jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT de 32 millones de parametros).

Su relevancia actual radica en el binomio tamano/latencia: con solo 32,0 M de parametros y un contexto nativo de 8.192 tokens, ofrece inferencia en CPU en torno a 9,6 ms para URLs y 30,9 ms para correos de 256 tokens (ONNX FP32, 4 hilos), lo que lo hace viable para filtrado en el navegador, en el edge o como guardrail previo a un agente. La salida es binaria (benign/phishing) y el modelo se distribuye con exportacion ONNX de paridad exacta respecto a los pesos safetensors.

La ficha se basa exclusivamente en la model card y en los metadatos de Hugging Face; los resultados de benchmarks son los declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE) |
| Tipos de cuantizacion | no disponible de forma explicita; se distribuye FP32 y ONNX FP32 (128,38 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |
| Tarea | text-classification (binaria: 0 = benign, 1 = phishing) |
| Tamano del repo | 0,3 GB |
| Destilacion | Feature-KD (768-d penultima capa) + Logit-KD desde un teacher interno mmBERT-base |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 M de parametros, inicializado desde jhu-clsp/ettin-encoder-32m y afinado para clasificacion binaria de phishing. Emplea RoPE con una ventana nativa de 8.192 tokens, lo que le permite procesar hilos de correo largos sin truncar el payload malicioso (la model card destaca que las lineas base de 512 tokens truncan estructuralmente estos casos). La cabeza de clasificacion produce logits crudos con etiquetas exactas id2label = {0: "benign", 1: "phishing"}, y se incluye un fichero calibration.json con escalado de temperatura por modalidad.

El entrenamiento combina cuatro corpus publicos: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. Se aplico descontaminacion por SHA-256 de texto normalizado para eliminar duplicados exactos entre splits de entrenamiento y evaluacion (el autor advierte que el hashing exacto no garantiza la ausencia de plantillas casi duplicadas). La destilacion se realizo mediante Feature-KD sobre la penultima capa (768 dimensiones) y Logit-KD desde un teacher interno mmBERT-base. No se menciona RLHF ni DPO, lo cual es coherente con una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion binaria de correos de phishing frente a benignos, con soporte de contexto largo (hasta 8.192 tokens).
- Deteccion de URL maliciosas.
- Deteccion de AgentPhishing: contenido malicioso embebido en salidas de herramientas consumidas por agentes LLM.
- Calibracion por modalidad mediante calibration.json (escalado de temperatura).
- Exportacion ONNX con paridad FP32 verificada (max |Δp| = 0,00000 a 512 y 2.048 tokens).
- Compatibilidad con Transformers.js y con text-embeddings-inference segun los tags del repositorio.
- No soporta tool calling, generacion de texto ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Filtrado de correo entrante en pasarelas SMTP: el modelo clasifica el cuerpo completo del mensaje (hasta 8.192 tokens) y permite detectar payloads situados mas alla de los 512 tokens que truncarian clasificadores convencionales; su latencia de 30,9 ms en CPU lo hace apto para filtrado en linea.
- Proteccion de navegador o extension: con 128,38 MB en ONNX y 9,6 ms por URL en CPU de 4 hilos, puede ejecutarse del lado del cliente para advertir antes de la navegacion.
- Guardrail de agentes LLM: inspecciona las salidas de herramientas (resultados de busqueda, respuestas de API) antes de que el agente las consuma, mitigando el AgentPhishing descrito por el autor.
- Moderacion de formularios y contenido generado por usuarios: clasificacion rapida de textos sospechosos en pipelines de ingestion.
- Enrutado y triaje en SOC: preclasificacion de correos reportados por usuarios para priorizar el analisis humano.
- Despliegue en edge o dispositivos con recursos limitados: al caber en CPU y no requerir GPU, permite integrarse en entornos sin acelerador.
- Evaluacion comparativa interna: servir como linea base ligera frente a clasificadores mas grandes (por ejemplo, cybersectony 67M) en pruebas de regresion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el 4-Suite Strict Zero-Touch OOD Phishing Benchmark, media macro no ponderada, n = 3.931:

| Metrica | Valor |
|---|---|
| ROC-AUC (4-Suite Zero-Touch OOD) | 0,91085 |
| F1 @0,50 (logits crudos) | 0,75656 |
| Oracle F1* | 0,84478 |

Resultados adicionales citados en la model card (rebanadas especificas):

| Escenario | Metrica | Valor |
|---|---|---|
| Slice ingles sintetico de ood_phi4_multilingual_2026 (n = 82) | ROC-AUC | 0,9958 |
| Slice ingles sintetico de ood_phi4_multilingual_2026 (n = 82) | F1 @0,50 | 0,9610 |
| FPR en benignos transaccionales en ingles (n = 14) | FPR | 7,1 % (1/14) |
| Cola de phishing de contexto largo en ingles (n = 43) | ROC-AUC | 1,0000 |
| Latencia URL (CPU 4 hilos, ONNX FP32) | ms | 9,62 |
| Latencia correo 256 tokens (CPU 4 hilos, ONNX FP32) | ms | 30,86 |

Comparacion de FPR transaccional citada por el autor: 7,1 % (1/14) frente a 71,4 % (10/14) de cybersectony en la misma rebanada.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU el modelo FP32 ocupa aproximadamente 0,13 GB de pesos, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no es necesario acelerador; cualquier GPU con al menos 1 GB libre (RTX 3050, RTX 4090, A100, H100) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, Transformers.js, text-embeddings-inference; el SDK tamarillo-guardrails ofrece integraciones con NeMo y MCP.
- Latencia: 9,62 ms por URL y 30,86 ms por correo de 256 tokens en CPU Intel Xeon de 4 hilos con ONNX FP32; el autor indica una latencia 2,0x menor que cybersectony 67M.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/phishing-guard-tiny-en | 32,0 M | 8.192 | apache-2.0 | Solo ingles; FPR transaccional 7,1 % (1/14); 9,6 ms URL en CPU |
| Tamarillo/phishing-guard-small | no disponible | no disponible | no disponible | Multilingue (10 idiomas); FPR transaccional 0,7 % (1/140) segun el autor |
| cybersectony (clasificador de phishing) | 67 M | no disponible | no disponible | FPR transaccional 71,4 % (10/14); latencia 2,0x mayor que tiny-en segun el autor |

## Limitaciones y advertencias

- Solo admite ingles; el propio autor recomienda phishing-guard-small para trafico multilingue, donde tiny-en registra un FPR transaccional del 38,6 % (54/140) frente al 0,7 % del modelo small.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- La descontaminacion por SHA-256 solo elimina duplicados exactos; pueden persistir plantillas casi duplicadas entre corpus publicos, lo que podria inflar ligeramente las metricas.
- El F1 @0,50 en el conjunto OOD completo es moderado (0,75656), lo que indica margen de mejora en umbrales fijos; se recomienda usar la calibracion incluida.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si puede producir falsos positivos o negativos en textos ambiguos o de dominio no cubierto.
- Sesgos conocidos: no disponible; al entrenarse con corpus publicos de correo y URL, puede heredar sesgos de esos datasets.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (CC-BY-4.0 en pirocheto/phishing-url) por si imponen atribucion.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento; su unico uso es la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset LLMGen-Phishing-Email-Dataset: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Dataset zefang-liu/phishing-email-dataset: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
