# opencompose/compose3

## Resumen

Compose3 es un modelo de lenguaje de tipo small-LM desarrollado por opencompose, un proyecto que entrena modelos Llama desde cero y los refina mediante destilación. Se trata de la tercera iteración de la familia Compose: parte de los pesos de Compose2 (197M parámetros, arquitectura Llama entrenada desde cero) y aplica destilación a nivel de secuencia usando como profesor a Qwen/Qwen2.5-0.5B-Instruct. El objetivo es obtener un asistente conversacional compacto capaz de dar respuestas concisas en inglés sin necesidad de hardware dedicado.

El modelo mantiene la arquitectura original de Compose2 (14 capas, hidden size 1024, 16 cabezas de atención con 4 KV heads y GQA, contexto de 1024 tokens, vocabulario de 49152 y embeddings atados). La intervención se limita al ajuste fino supervisado sobre respuestas generadas por el profesor, por lo que no cambia la estructura ni el tokenizador (byte-level BPE de SmolLM2 con tokens especiales ChatML).

Su relevancia radica en dos factores: por un lado, demuestra un flujo de destilación reproducible sobre un modelo base diminuto y abierto; por otro, su tamaño (197M parámetros, repo de 1,1 GB) permite ejecutarlo en CPU, GPUs de gama baja o incluso en entornos embebidos mediante cuantización GGUF. Es un modelo pensado para experimentación, prototipado rápido y despliegues con restricciones severas de recursos, no para tareas de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (14 capas, hidden 1024, 16 heads, 4 KV heads con GQA, embeddings atados) |
| Parametros totales | 197.161.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | fp16 (safetensors), GGUF f16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | ingles (segun model card; el campo de idiomas del repo no esta poblado) |
| Licencia | other (el autor remite a las licencias de los datasets y del modelo profesor) |
| Formato de pesos | safetensors (fp16), GGUF (f16, Q8_0, Q4_K_M), Modelfile para Ollama |

## Arquitectura y entrenamiento

Compose3 es un transformer decoder-only con arquitectura Llama sin modificaciones respecto a Compose2: 14 capas, dimensión oculta de 1024, 16 cabezas de atención con 4 KV heads (GQA, ratio 4:1), contexto de 1024 tokens, vocabulario de 49152 y embeddings atados entre entrada y salida. El tokenizador es un byte-level BPE tomado de SmolLM2 (licencia Apache-2.0) con tokens especiales de ChatML. No incorpora innovaciones como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

El entrenamiento consistió en destilación a nivel de secuencia: el profesor Qwen/Qwen2.5-0.5B-Instruct generó respuestas (máximo 4 frases, inglés plano, sin markdown) a 18.001 prompts extraídos de SmolTalk, Alpaca-cleaned, Dolly-15k y Everyday-Conversations; tras el filtrado sobrevivieron 10.476 conversaciones con hasta 2 turnos. El estudiante se entrenó sobre esas respuestas durante 2 épocas con learning rate 4e-5 y batch size 32. No se menciona RLHF ni DPO. La pérdida sobre respuestas retenidas del profesor bajó de 2,877 (Compose2) a 2,510 (Compose3).

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves (hasta 4 frases por respuesta según el formato de destilación).
- Seguimiento de instrucciones simples y preguntas de conocimiento general, con calidad limitada por el tamaño del modelo.
- Conversaciones multi-turno acotadas: el formato ChatML permite concatenar turnos, aunque el contexto máximo es de 1024 tokens.
- Razonamiento básico y respuesta a preguntas factuales; no se reportan capacidades específicas de matemáticas o código.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe: únicamente inglés según la model card.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con 197M parámetros y cuantización Q4_K_M, el modelo cabe en CPU y permite iterar sobre prompts y plantillas ChatML sin coste de API, adecuado para validar flujos antes de migrar a un modelo mayor.
- Despliegue en dispositivos con recursos muy limitados: el GGUF Q4_K_M ocupa del orden de 100-150 MB, por lo que puede ejecutarse en Raspberry Pi, portátiles antiguos o contenedores con poca RAM usando llama.cpp u Ollama.
- Generación de respuestas breves para FAQs o chatbots de dominio cerrado: el entrenamiento con respuestas de máximo 4 frases encaja con interfaces que requieren contestaciones concisas, siempre que el dominio esté cubierto por el conocimiento del modelo base.
- Filtrado y etiquetado ligero de texto en pipelines de datos: puede clasificar o resumir en una frase textos cortos en inglés dentro de un contexto de 1024 tokens, como paso previo a un modelo mayor.
- Educación e investigación sobre destilación: sirve como caso de estudio reproducible de destilación a nivel de secuencia sobre un modelo base diminuto, con pesos, datasets y receta publicados.
- Pruebas de integración con TGI y endpoints compatibles: el tag `endpoints_compatible` y el soporte de text-generation-inference permiten montar un servicio HTTP mínimo para tests de latencia y throughput en infraestructura pequeña.
- Generación de texto creativo corto (descripciones, respuestas de formulario) en inglés donde la precisión factual no sea crítica.

## Benchmarks y rendimiento

| Benchmark | Compose2 | Compose3 |
|---|---|---|
| Loss en respuestas retenidas del profesor (menor es mejor) | 2,877 | 2,510 |
| HellaSwag acc_norm (0-shot, primeros 1000 ejemplos de validación) | 33,8% | 32,4% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. El propio autor advierte que HellaSwag mide conocimiento de preentrenamiento y que la destilación sobre respuestas de chat no debería moverlo sustancialmente; de hecho, retrocede 1,4 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp16; en torno a 0,2-0,25 GB con GGUF Q8_0; del orden de 0,1-0,15 GB con GGUF Q4_K_M (cifras estimadas a partir de los 197M parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad. El modelo está claramente infrautilizado en GPUs de datacenter.
- Cabe en GPU consumer y en CPU: es viable en iGPU, Raspberry Pi y portátiles sin GPU dedicada.
- Opciones de despliegue: transformers, llama.cpp, Ollama (Modelfile incluido), text-generation-inference (tag `endpoints_compatible`), vLLM no está confirmado en la información disponible.
- Latencia y throughput: no disponibles. Por el tamaño, se espera decodificación en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Compose3 | 197M | 1024 | other | Destilado de Qwen2.5-0.5B-Instruct; inglés; HellaSwag 32,4% |
| Qwen2.5-0.5B-Instruct | 494M | 32768 | Apache-2.0 | Profesor del modelo; mucho mayor contexto y mejor calidad general |
| SmolLM2-135M-Instruct | 135M | 8192 | Apache-2.0 | Alternativa small-LM de HuggingFace; tokenizador compartido con Compose3 |
| Compose2 | 197M | 1024 | other | Predecesor directo; peor loss de destilación (2,877) y HellaSwag ligeramente superior (33,8%) |

No se dispone de comparaciones directas de benchmarks entre Compose3 y las alternativas en la información proporcionada; la tabla recoge solo datos de parámetros, contexto y licencia.

## Limitaciones y advertencias

- Tamaño muy reducido (197M parámetros): el propio autor advierte que las respuestas pueden ser fluidas pero a veces inexactas; riesgo alto de alucinación en preguntas factuales.
- Contexto de solo 1024 tokens: insuficiente para documentos largos, conversaciones extensas o RAG con muchos fragmentos.
- Solo inglés: no hay soporte documentado de otros idiomas, y el campo de idiomas del repo no está poblado.
- HellaSwag retrocede respecto a Compose2 (33,8% a 32,4%), lo que sugiere que la destilación no mejora el conocimiento de preentrenamiento.
- Licencia "other": el autor remite explícitamente a las licencias de los datasets (SmolTalk, Alpaca-cleaned, Dolly-15k, Everyday-Conversations) y del modelo profesor (Qwen2.5-0.5B-Instruct) antes de un uso comercial; es necesario revisarlas caso por caso.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento, lo que limita su uso en pipelines complejos.
- El formato de respuesta está condicionado a frases cortas y sin markdown por el proceso de destilación; puede degradarse si se le piden formatos estructurados o respuestas largas.
- No hay información publicada sobre sesgos específicos; al entrenarse sobre datasets de instrucciones en inglés, es previsible que herede los sesgos de estos y del profesor.
- Fecha de creación del repo (2026-12-07) y métricas de adopción bajas (193 descargas, 1 like) indican un proyecto experimental sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencompose/compose3
- Modelo base Compose2: https://huggingface.co/opencompose/compose2
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset Everyday-Conversations: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Tokenizador SmolLM2: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
