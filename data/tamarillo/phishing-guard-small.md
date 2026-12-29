# Tamarillo/phishing-guard-small

## Resumen

Tamarillo/phishing-guard-small es un modelo de clasificacion de texto en dos clases (benigno frente a phishing) desarrollado por Tamarillo, orientado a la deteccion de correos de phishing, URL maliciosas y salidas de herramientas de agentes de IA que intentan cosechar credenciales. Se construye sobre el encoder jhu-clsp/mmBERT-small, un modelo base de arquitectura ModernBERT con 140,6 millones de parametros, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y ONNX (incluida una version cuantizada INT8 de 255,9 MB).

El problema que resuelve es el de las guardas de seguridad (guardrails) de baja latencia para pipelines de correo, navegacion y agentes autonomos: en lugar de desplegar un LLM grande para evaluar cada mensaje, el modelo ofrece clasificacion binaria en CPU con 25,45 ms de latencia para 64 tokens, soporte para diez idiomas (ingles, aleman, espanol, frances, portugues, ruso, arabe, hindi, japones y chino) y sin necesidad de ejecutar codigo remoto. Es relevante en 2026 porque la superficie de ataque de los agentes de IA (prompts inyectados en resultados de herramientas, URL de phishing embebidas) exige filtros deterministas y baratos que puedan ejecutarse en el propio servicio o incluso en el navegador via Transformers.js.

La ventaja practica es el equilibrio tamano-rendimiento-precio: con un unico encoder de 140,6M y una ventana de hasta 1536 tokens reportada en los ejemplos de uso, obtiene un ROC-AUC medio de 0,9574 y un F1 de 0,8771 en un benchmark OOD estricto de 3.931 muestras, manteniendo una tasa de falsos positivos del 0,71% sobre correos transaccionales benignos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base jhu-clsp/mmBERT-small), texto clasificacion |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (segun los ejemplos de la model card) |
| Tipos de cuantizacion | INT8 (ONNX quantized, 255,9 MB), q8 / FP16 en Transformers.js |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (incluida version cuantizada INT8) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre jhu-clsp/mmBERT-small, un backbone encoder multilingue tipo ModernBERT con 140,6M de parametros. Se suministra como cabeza de clasificacion de dos clases (benigno, phishing) utilizable con `AutoModelForSequenceClassification` y con `attn_implementation="eager"`, sin necesidad de `trust_remote_code`. Los ejemplos de inferencia confirman entradas de hasta 1536 tokens con `input_ids` y `attention_mask` sin `token_type_ids`.

El autor declara entrenamiento con multiples corpus publicos de phishing y seguridad: Tamarillo/agent-phishing-scam-2026, flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla de forma explicita el numero de tokens de preentrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO (en un clasificador esto es infrecuente); tampoco se indica el esquema de ajuste fino (learning rate, epocas). El evaluo oficial se realiza sobre un benchmark OOD "Strict 4-Suite Zero-Touch" de 3.931 muestras que agrupa tareas de correo, URL y salida de agentes.

La innovacion tecnica principal es de despliegue: se ofrece una ruta ONNX Runtime sin PyTorch (Gather-INT8, 255,9 MB) con paridad del 100% respecto a la version flotante, y compatibilidad con Transformers.js (q8 en Node/escritorio, FP16 en variantes pequenas para navegador). Esto habilita ejecucion en CPU en 25,45 ms a 64 tokens y en el propio navegador para demos y filtrado cliente.

## Capacidades

- Clasificacion binaria benigno vs. phishing para correos, dominios y URL.
- Evaluacion de salidas de herramientas de agentes de IA (agent-security) en busca de prompts que cosechen credenciales.
- Deteccion de phishing en URL y de scams en texto con multiples idiomas (10 idiomas listados: en, de, es, fr, pt, ru, ar, hi, ja, zh).
- Clasificacion de correos transaccionales legitimos con baja tasa de falsos positivos reportada (0,71% a umbral 0,50).
- Integrable como guardrail: la model card propone su uso como filtro previo antes de ejecutar acciones de agentes o responder a correos.
- Ejecucion en transformadores y ONNX Runtime (Python), y en JS via Transformers.js (navegador y Node).
- No es un modelo generativo: no escribe texto ni mantiene conversacion, solo emite etiqueta y probabilidad.
- No soporta tool calling ni vision; su rol es clasificar contenido existente, no actuar sobre el.

## Casos de uso

- Filtrado previo de correo entrante: clasificar cada mensaje como benigno o phishing antes de la bandeja de entrada; los 1536 tokens de contexto permiten analizar asunto, cabeceras textuales y cuerpo en una sola pasada con 25,45 ms en CPU por cada 64 tokens.
- Proteccion de enlaces en clientes de correo o mensajeria: analizar la URL extraida del mensaje antes de que el usuario haga clic y mostrar una advertencia; la variante ONNX INT8 cabe en el propio cliente sin recurso a GPU.
- Guardarrail de agentes de IA: antes de que un agente ejecute una herramienta o acceda a un dominio resultado de una busqueda, se clasifica la salida con `modality="email"` o el modo URL; evita que un prompt inyectado provoque el envio de credenciales.
- Seguridad en formularios y paginas de inicio de sesion: clasificar URLs sospechosas en el frontend con Transformers.js para bloquear intentos de SSO falso en el navegador sin latencia de red.
- Monitorizacion de soporte a clientes: los operadores pueden clasificar ticket o correos recibidos de forma masiva en un pipeline batch de CPU para priorizar posibles fraudes.
- Analisis forense de incidentes: el equipo de seguridad clasifica lotes de mensajes y URL obtenidos de un buzon comprometido para aislar los mensajes que requieren contencion, aprovechando el caracter determinista y sin `trust_remote_code`.
- Uso en aplicaciones multiplataforma: integracion via SDK `tamarillo-guardrails` (extra ONNX) para aplicaciones Python que quieren un filtro ligero sin levantar un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark "Strict 4-Suite Zero-Touch OOD Phishing Benchmark" (n=3.931):

| Metrica | Valor | Verificado por terceros |
|---|---|---|
| Mean ROC-AUC OOD (4 suites) | 0,9574 | no (no verificado) |
| Mean F1@0.50 (logits por defecto) | 0,8771 | no (no verificado) |
| FPR en correos transaccionales benignos @0.50 | 0,0071 (0,71%) | no (no verificado) |

No se han publicado otros resultados de benchmarks en la informacion disponible (no hay comparaciones directas publicadas frente a modelos competidores en la informacion proporcionada).

## Requisitos de hardware

- VRAM para inferencia en PyTorch (fp32): aproximadamente 0,6 GB para los 140,6M de parametros y overhead; la ruta ONNX INT8 ocupa 255,9 MB de pesos.
- GPU recomendadas: no requiere GPU. El modelo esta disenado para CPU; en caso de usar GPU, sirve cualquier GPU de consumo (por ejemplo RTX 4090) para acelerar clasificacion en lote.
- Cabe en GPU de consumo: si, con holgura; tambien en CPU y en el navegador via Transformers.js (q8 en escritorio, FP16 en variantes pequenas).
- Opciones de despliegue: `transformers` (PyTorch, `attn_implementation="eager"`), ONNX Runtime (recomendado; backend sin PyTorch), SDK `tamarillo-guardrails[onnx]`, y Transformers.js (`@huggingface/transformers`) para navegador y Node. La model card menciona compatibilidad con Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: 25,45 ms en CPU para una entrada de 64 tokens con la variante ONNX INT8, segun el autor. No se proporciona throughput por lote ni datos con GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado (OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/phishing-guard-small | 140,6M | 1536 tokens | ROC-AUC 0,9574 / F1 0,8771 | Apache-2.0 | Hugging Face (safetensors + ONNX + Transformers.js) |
| Tamarillo/phishing-guard-tiny-en (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | mencionado (variante compacta en inglés, 61,3 MB FP16) |
| jhu-clsp/mmBERT-small (modelo base) | 140,6M | no disponible (base encoder) | no disponible (no es clasificador especifico de phishing) | no disponible en la informacion | Hugging Face |
| Alternativas de clasificacion de phishing de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparativas cuantitativas frente a otros clasificadores de phishing; las unicas referencias son el propio modelo base y la variante compacta citada en la model card.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y marcados como no verificados; deben validarse en el corpus de despliegue.
- Es un clasificador binario; no explica la decision ni senala que indicios motivan la etiqueta, lo que complica la auditoria de detecciones.
- Riesgo de alucinacion: al ser un modelo discriminativo no genera texto, pero si puede producir falsos positivos o falsos negativos en bordes similares a phishing (por ejemplo, campañas de marketing con enlaces de seguimiento). El autor reporta un FPR del 0,71% sobre correos transaccionales benignos, que sigue siendo un porcentaje a considerar en volumenes altos.
- Entrenado sobre los cuatro corpus citados; el rendimiento puede degradarse en idiomas o variedades dialectales poco representadas o en formatos (HTML complejo, imagenes embebidas) fuera del texto analizado.
- No detiene phishing basado en imagenes (pixeles) ni en contenido visual: analiza solo texto; los bloqueos visuales o de dominio deben complementarse con otras tecnicas.
- Licencia Apache-2.0: permite uso comercial, redistribution y modificacion, siempre que se preserve el aviso de licencia; no incluye clausulas de uso prohibido especificas.
- El modelo se distribuye como codigo de clasificacion y no incluye salvaguardas contra ingenieria inversa; en entornos criticos conviene combinarlo con listas de bloqueo de dominios y autenticacion SPF/DKIM/DMARC para reducir falsos positivos.
- La model card recomienda `attn_implementation="eager"` en PyTorch y `return_token_type_ids=False`; ignorar estas opciones puede provocar errores de ejecucion en versiones de `transformers` anteriores a 4.48.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-small
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
  - https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
  - https://huggingface.co/datasets/pirocheto/phishing-url
  - https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Nota: los resultados de la busqueda web sobre "tamarillo" corresponden al fruto Solanum betaceum y no guardan relacion con este modelo.
