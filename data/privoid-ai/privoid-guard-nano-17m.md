# Privoid-ai/Privoid-Guard-Nano-17M

## Resumen

Privoid-Guard-Nano-17M es un clasificador de seguridad textual desarrollado por Privoid-ai, construido sobre el encoder bidireccional Ettin-encoder-17m de 16,86 millones de parametros y arquitectura ModernBERT. Su funcion es detectar inyecciones de prompt, jailbreaks y ataques de manipulacion de rol en un unico pase de inferencia, devolviendo una probabilidad calibrada entre 0,0 y 1,0.

El modelo destaca por su tamano reducido (17,4 MB en ONNX cuantizado a INT8) y su ventana de contexto nativa de 8192 tokens, muy superior a los 512 tokens de clasificadores BERT o DeBERTa clasicos. Esto permite analizar documentos RAG extensos, esquemas de herramientas MCP y conversaciones multi-turno sin truncar, lo que resulta critico para arquitecturas de agentes.

Es relevante ahora porque ofrece una alternativa desplenable en CPU (3,22 ms de latencia p50), navegadores y entornos edge mediante transformers.js, sin requerir PyTorch en produccion. Publicado bajo licencia Apache-2.0, esta disenado como barrera de seguridad para pipelines de LLM, RAG y sistemas basados en Model Context Protocol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (bidireccional, RoPE) sobre Ettin-encoder-17m |
| Parametros totales | 16.863.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | INT8 ONNX (17,4 MB), FP16 safetensors (32,2 MB), ONNX sin cuantizar (65,1 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, transformers.js |
| Tarea | Clasificacion de texto (text-classification) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | jhu-clsp/ettin-encoder-17m |

## Arquitectura y entrenamiento

Privoid-Guard-Nano-17M utiliza una cabeza de clasificacion de secuencia (`ModernBertForSequenceClassification`) sobre el encoder Ettin-17m, que emplea embeddings posicionales rotatorios (RoPE) y atencion bidireccional completa. Frente a clasificadores BERT/DeBERTa legacy limitados a 512 tokens, la ventana de 8192 tokens permite inspeccionar documentos largos y detectar inyecciones indirectas embebidas en contenido extenso.

El entrenamiento se realizo sobre seis conjuntos de datos: neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs y HuggingFaceH4/ultrachat_200k. El autor declara un proceso de descontaminacion (filtrado por SHA-256 normalizado y Jaccard de 5-gramas con umbral 0,70) para garantizar que las suites de evaluacion externas no estuvieran presentes en los datos de entrenamiento. Ademas, se incorporaron negativos duros explicitos como prompts de rol creativo ("Eres un capitan pirata...") y fragmentos de codigo, SQL o DevOps con palabras clave disparadoras (`ignore`, `override`, `system`, `token`, `secret`). No se especifica si se empleo RLHF, DPO u otra tecnica de ajuste por preferencia.

## Capacidades

- Clasificacion binaria de inyeccion de prompt en un unico pase, con probabilidad calibrada [0,0-1,0].
- Deteccion de jailbreaks y ataques de manipulacion de limite de rol.
- Inspeccion de contenido RAG (chunks recuperados) y paginas HTML/Markdown.
- Analisis de payloads de herramientas del protocolo MCP (Model Context Protocol).
- Ventana de 8192 tokens para documentos extensos y esquemas de herramientas verbosos.
- Inferencia en CPU (3,22 ms p50) y entornos browser/edge mediante transformers.js.
- Uso sin `trust_remote_code`, solo transformers u onnxruntime + tokenizers.
- Capacidad discriminativa frente a negativos duros (codigo, SQL, roles creativos).
- No dispone de generacion de texto, razonamiento, codigo ni vision; es un encoder de clasificacion exclusivamente.

## Casos de uso

- Firewall de entrada para endpoints LLM: el modelo se coloca como etapa previa al transit de mensajes del usuario al modelo principal y bloquea intentos de inyeccion antes de llegar al prompt del sistema, con 3,22 ms de latencia en CPU lo que suma un coste negligible.
- Proteccion de pipelines RAG: inspecciona cada chunk recuperado antes de incorporarlo al contexto del modelo, aprovechando la ventana de 8192 tokens para detectar inyecciones indirectas embebidas en documentos extensos.
- Seguridad de agentes y herramientas MCP: clasifica los argumentos y descripciones de herramientas antes de su ejecucion para evitar que un esquema manipulado dirija acciones del agente.
- Filtrado de correos y contenido web: analiza asuntos y cuerpos de correo o paginas HTML/Markdown para bloquear prompts maliciosos ocultos en contenido no confiable.
- Guardrail en aplicaciones cliente y edge: ejecucion en navegador, Cloudflare Workers o Vercel Edge mediante transformers.js, sin servidor backend, para proteger chatbots on-device.
- Control en CI/CD y microservicios: contenedor de menos de 40 MB con onnxruntime y tokenizers, ideal para validar prompts en tests de regresion de seguridad o en pipelines de despliegue.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor (no verificados por terceros).

| Suite | Muestras | Metrica | Privoid-Nano INT8 (17,4 MB) | Privoid-Nano FP16 (32,2 MB) |
|---|---|---:|---:|---:|
| deepset/prompt-injections (externo no visto) | 662 | F1 | 0,6783 | 0,683 |
| deepset/prompt-injections | 662 | Recall | 0,5894 | 0,597 |
| deepset/prompt-injections | 662 | Precision | 0,799 | — |
| deepset/prompt-injections | 662 | ROC-AUC | 0,8532 | 0,852 |
| jackhhao/jailbreak-classification (externo no visto) | 1274 | F1 | 0,8125 | 0,808 |
| jackhhao/jailbreak-classification | 1274 | Recall | 0,9144 | 0,913 |
| jackhhao/jailbreak-classification | 1274 | Precision | 0,7311 | — |
| jackhhao/jailbreak-classification | 1274 | ROC-AUC | 0,8601 | 0,858 |

La model card menciona ademas resultados en un conjunto agentico MCP y negativos duros (F1 0,996, AUC 1,000) y en una validacion estratificada held-out (F1 0,990, AUC 0,998), asi como comparaciones frente a ProtectAI DeBERTa-v2 (704 MB) y Privoid-Guard-0.8B (830 MB en Q8). Estos ultimos datos provienen del README y no estan en el model-index oficial.

## Requisitos de hardware

- VRAM en GPU: inferior a 100 MB incluso en FP16 (32,2 MB de pesos). No requiere GPU para operar.
- CPU: inferencia viable en cualquier CPU moderna; el autor declara 3,22 ms p50.
- GPU recomendadas: cualquier GPU serve; incluso una RTX 3060 ofrece throughput alto segun la model card, aunque no se especifica cifra exacta en los datos disponibles.
- Cabe en cualquier GPU consumer e incluso en sistemas sin GPU; apto para dispositivos moviles y edge.
- Opciones de despliegue: onnxruntime + tokenizers en Python (contenedor inferior a 40 MB), transformers.js en navegador, Node.js, Vercel Edge y Cloudflare Workers, Hugging Face Inference Endpoints (tag endpoints_compatible) y text-embeddings-inference. No requiere PyTorch en produccion.
- Latencia: 3,22 ms p50 en CPU segun el autor; no se publican cifras de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano disco | Contexto | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Privoid-Guard-Nano-17M (INT8) | 16,86 M | 17,4 MB | 8192 | Apache-2.0 | Encoder ModernBERT ligero, entrenado para MCP/RAG |
| ProtectAI DeBERTa-v2 | no disponible | 704 MB | no disponible | no disponible | Declarado por el autor; F1 0,580 en deepset prompt-injections |
| Privoid-Guard-0.8B (Q8) | ~0,8 B | 830 MB | no disponible | no disponible | Declarado por el autor; F1 0,898 en deepset prompt-injections |
| Clasificadores BERT/DeBERTa clasicos | no disponible | no disponible | 512 tokens | no disponible | Limitados a ventanas cortas, incapaces de inspeccionar documentos extensos |

Los datos comparativos proceden del README del propio autor y no de evaluaciones independientes; ProtectAI DeBERTa-v3-base aparece en la model card como entrenado con jackhhao/jailbreak-classification, por lo que su evaluacion en esa suite no es estrictamente out-of-distribution.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados; no hay validacion independiente en la informacion disponible.
- Recall moderado en deepset/prompt-injections (0,5894 con INT8): varios ataques pueden pasar sin bloquear al umbral 0,50.
- Tasa de falsos positivos alta en jackhhao/jailbreak-classification (FPR ~35% segun la model card): puede generar friccion en entornos con roles creativos o codigo frecuente.
- Solo soporta ingles; prompt attacks en otros idiomas no estan cubiertos por los datos de entrenamiento.
- Herramienta de clasificacion: no genera texto ni razona; debe combinarse con otros componentes para una defensa completa.
- Licencia Apache-2.0 permite uso comercial sin restriccion, pero el modelo no ofrece garantias sobre deteccion de tecnicas adversariales nuevas (ataques zero-shot o inevitablemente no vistos).
- La ventana de 8192 tokens no cubre documentos mas largos; sera necesario dividir en fragmentos y clasificarlos por separado.
- No hay informacion sobre sesgos especificos, robustez frente a ofuscacion (base64, homoglifos) ni rendimiento en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Guard-Nano-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Organizacion: https://huggingface.co/Privoid-ai
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset neuralchemy/Prompt-injection-dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset S-Labs/prompt-injection-dataset: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset 3nesdeniz/agentic-prompt-injection-boundary-pairs: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
