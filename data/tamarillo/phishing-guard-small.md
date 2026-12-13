# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un clasificador binario de texto especializado en deteccion de phishing, URLs maliciosas y lo que su autor denomina AgentPhishing (contenido malicioso inyectado en las salidas de herramientas que consumen agentes de IA). Lo desarrolla Tamarillo, un proyecto independiente que publica una suite de modelos de guardrails orientados a seguridad. El modelo resuelve un problema concreto: dotar a gateways de correo, cortafuegos de agentes y pipelines de moderacion de un detector ligero, multilingue y de contexto largo que pueda ejecutarse en CPU sin depender de APIs externas.

Tecnicamente es un fine-tuning de jhu-clsp/mmBERT-small, un transformer encoder de tipo ModernBERT con 140.642.306 parametros y una ventana nativa de 8.192 tokens gracias a RoPE. Se ha destilado desde un profesor interno mmBERT-base mediante una combinacion de knowledge distillation sobre caracteristicas de la penultima capa (768 dimensiones) y sobre logits. La salida es estrictamente binaria: la etiqueta 0 corresponde a benign y la 1 a phishing.

Su relevancia actual radica en tres factores: soporte declarado de diez idiomas, una exportacion ONNX FP32 con paridad exacta respecto a PyTorch (max |delta p| = 0,00000 a 512 y 2.048 tokens) y un rendimiento en CPU de 27,89 ms a 64 tokens y 89,49 ms a 256 tokens con cuatro hilos en un Intel Xeon. Eso lo hace viable como filtro previo de bajo coste en arquitecturas de agentes y pasarelas de correo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | FP32 (ONNX exportado); el autor no documenta otros formatos cuantizados |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, 563,09 MB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con atención bidireccional y RoPE, lo que permite extender el contexto hasta 8.192 tokens sin los límites posicionales absolutos de BERT clásico. Sobre esa base se aplicó un fine-tuning de clasificación binaria con una cabeza que emite directamente las etiquetas benign y phishing. La destilación se realizó desde un profesor interno mmBERT-base combinando feature-KD sobre la representación de la penúltima capa (768 dimensiones) y logit-KD, una estrategia habitual para comprimir modelos de detección sin perder recall en clases minoritarias.

Los datos de entrenamiento provienen de cuatro corpus publicados en Hugging Face: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. El autor declara un proceso de descontaminacion mediante SHA-256 sobre texto normalizado para eliminar duplicados exactos entre splits de entrenamiento y evaluacion, aunque advierte que el hashing exacto no garantiza la ausencia de plantillas casi duplicadas en corpus publicos de correo y URL. No se documenta el numero total de tokens de entrenamiento ni si hubo una fase de RLHF o DPO, algo esperable en un encoder de clasificacion. Sí se incluye un fichero calibration.json con escalado de temperatura por modalidad, pensado para ajustar las probabilidades antes de fijar umbrales en produccion.

## Capacidades

- Clasificacion binaria de texto en dos clases: benign (0) y phishing (1), con etiquetas id2label exactas para integracion directa.
- Deteccion de phishing en correo electronico, incluyendo hilos conversacionales largos gracias al contexto de 8.192 tokens.
- Deteccion de URLs maliciosas y dominios de phishing.
- Deteccion de AgentPhishing: contenido malicioso embebido en salidas de herramientas que consumen agentes de IA, con casos de validacion especificos en el benchmark del autor.
- Cobertura multilingue en diez idiomas: ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino.
- Capacidad de discriminacion de negativos dificiles: el autor reporta una tasa de falsos positivos del 0,7 % (1/140) en el subconjunto de correos transaccionales benignos multilingues y del 0,0 % (0/14) en el subconjunto pequeno en ingles.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No procesa vision ni audio.

## Casos de uso

- Filtro previo en pasarelas de correo corporativo: el modelo se situa delante del servidor SMTP o del buzon y clasifica cada mensaje entrante con contexto suficiente para hilos largos, reduciendo la carga sobre filtros mas costosos y aportando una senal adicional al motor antispam existente.
- Cortafuegos de salidas de herramientas en agentes de IA: antes de que un agente ejecute una accion basada en el resultado de una API, una busqueda web o un correo leido, el modelo inspecciona ese texto y bloquea payloads de tipo AgentPhishing. Su latencia de decenas de milisegundos en CPU lo hace compatible con bucles de agente interactivos.
- Moderacion de URLs en navegadores o clientes de correo: integrado via transformers.js u ONNX Runtime, puede clasificar enlaces en el propio dispositivo sin enviar la URL a un servicio externo, lo que preserva la privacidad y elimina la dependencia de red.
- Analisis de bandejas de soporte al cliente: clasificar tickets y correos reenviados por usuarios que reportan posibles estafas, con cobertura en diez idiomas para equipos de atencion internacional.
- Enriquecimiento de pipelines SOC: como paso de triaje que etiqueta correos y URLs sospechosas antes de la revision humana, priorizando los casos con mayor probabilidad y reduciendo el volumen que llega a los analistas.
- Guardrail en sistemas RAG y asistentes documentales: verificar que los fragmentos recuperados de fuentes externas no contienen instrucciones maliciosas antes de insertarlos en el prompt del modelo generativo.
- Deteccion en entornos con recursos limitados: al ejecutarse en CPU con FP32 ONNX y sin GPU, encaja en appliances de red, contenedores pequenos y despliegues edge donde no hay acelerador disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, correspondientes al 4-Suite Strict Zero-Touch OOD Phishing Benchmark (media macro no ponderada, n = 3.931). Ninguno de los valores esta verificado de forma independiente.

| Metrica | Valor |
|---|---|
| 4-Suite Zero-Touch OOD ROC-AUC | 0,95743 |
| 4-Suite Zero-Touch OOD F1 (@0,50, logits crudos) | 0,87709 |
| 4-Suite Zero-Touch OOD Oracle F1* (mejor umbral por suite en [0,02; 0,98]) | 0,90453 |

El benchmark se compone de cuatro suites out-of-distribution sin filas de entrenamiento: ood_llmgen_phishing (n = 1.200), ood_zefang_emails (n = 1.491), ood_phi4_multilingual_2026 (n = 840, incluye 140 correos transaccionales benignos como negativos dificiles) y ood_long_context_tail (n = 400, con payloads situados mas alla de 512 tokens, p50 = 4.730 caracteres). Ademas existe un test in-distribution separado sobre pirocheto/phishing-url (n = 1.500) que no entra en la media OOD. El autor advierte que la media macro otorga un 50 % de peso a las dos suites sinteticas de Phi-4-mini, que representan el 31,5 % de las filas totales.

Rendimiento en inferencia declarado: 27,89 ms a 64 tokens y 89,49 ms a 256 tokens con cuatro hilos en un Intel Xeon, en FP32 ONNX. La exportacion ONNX se verifico con paridad exacta respecto a PyTorch a 512 y 2.048 tokens.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 563 MB (pesos ONNX) y unos 562 MB en safetensors; en FP16 rondaria los 281 MB. Cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 4 GB.
- GPU recomendadas: no son necesarias. Funciona en CPU; para lotes grandes se puede usar cualquier GPU moderna (RTX 3060 en adelante, A10, L4, A100, H100) con aceleracion de ONNX Runtime o PyTorch.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de memoria libre, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers (>= 4.48.0 para soporte de ModernBERT), ONNX Runtime, transformers.js en navegador, Text Embeddings Inference (el repo esta marcado como endpoints_compatible) y el SDK Python tamarillo-guardrails con integraciones para NeMo y MCP.
- Latencia y throughput: 27,89 ms por inferencia a 64 tokens y 89,49 ms a 256 tokens en CPU Xeon de cuatro hilos. El throughput escala aproximadamente con el numero de hilos y el tamano de lote; el autor no publica cifras de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/phishing-guard-small | 140,6 M | 8.192 | Clasificador binario phishing/URL/AgentPhishing, 10 idiomas | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/phishing-guard-tiny-en | No disponible en la informacion | No disponible | Clasificador orientado a ingles y URL en edge (9,6 ms a 64 tokens) | No disponible en la informacion | Hugging Face |
| Modelos generativos tipo Phi-4-mini | ~3.800 M | No disponible | LLM generativo, requiere prompting para clasificar | Licencia MIT (upstream) | Hugging Face |

La comparacion mas directa es con el propio modelo tiny-en del mismo autor, pensado para cribado ultrarrápido en ingles y URL, mientras que small se posiciona para gateways multilingues y contextos largos. Frente a un LLM generativo usado como clasificador, phishing-guard-small ofrece latencias dos o tres ordenes de magnitud menores y un coste de despliegue muy inferior, a cambio de una unica tarea y sin capacidad de explicar la decision. No se dispone de comparativas publicadas frente a clasificadores especializados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo binario: no distingue entre tipos de phishing (credenciales, facturas, BEC) ni entre spam y fraude; solo emite benign o phishing.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La media macro OOD sobrepondera las suites sinteticas generadas con Phi-4-mini, lo que puede inflar la percepcion de robustez frente a correo real.
- La descontaminacion se limita a duplicados exactos por SHA-256; el propio autor advierte de posibles plantillas casi duplicadas entre corpus publicos, con riesgo de fuga residual.
- Riesgo de alucinacion no aplica en sentido generativo, pero sí de falsos negativos y falsos positivos; el umbral de 0,50 sobre logits crudos puede no ser optimo y conviene aplicar calibration.json.
- El soporte de diez idiomas no implica calidad homogenea; el autor solo reporta FPR especifico en subconjuntos en ingles y multilingue reducidos.
- Uso comercial permitido por Apache-2.0, sin restricciones adicionales declaradas, pero sin garantias ni indemnizacion por parte del autor.
- No sustituye a un antivirus, a un analisis de adjuntos ni a la reputacion de dominios en tiempo real; es una senal mas dentro de una cadena de defensa.
- El contexto maximo es de 8.192 tokens; correos o hilos mas largos requieren truncado o troceado, con perdida potencial de la senal.
- El repo tiene un volumen de descargas muy bajo (30) y ninguna validacion de la comunidad (0 likes), por lo que la madurez operativa es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset Tamarillo/agent-phishing-scam-2026: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Suite OOD Dizzzy0x00/LLMGen-Phishing-Email-Dataset: https://huggingface.co/datasets/Dizzzy0x00/LLMGen-Phishing-Email-Dataset
- Suite OOD zefang-liu/phishing-email-dataset: https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
