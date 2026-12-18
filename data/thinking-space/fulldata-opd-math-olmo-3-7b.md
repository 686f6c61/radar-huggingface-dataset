# Thinking-Space/FullData-OPD-Math-OLMo-3-7B

## Resumen

FullData-OPD-Math-OLMo-3-7B es un modelo de lenguaje de 7.298 millones de parametros derivado de OLMo-3-7B-Instruct-DPO mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor OLMo-3-7B-Instruct. Lo publica el grupo Thinking-Space como parte de la investigacion recogida en el articulo "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172), orientada a mejorar el razonamiento matematico de modelos abiertos de tamano medio.

El entrenamiento utiliza el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos, con 64 rollouts por paso y una tasa de aprendizaje de 1e-6. El resultado es un ajuste fino que eleva de forma notable el rendimiento en matematicas respecto al modelo base: en MATH-500 pasa de 79,65 a 90,65, y en AIME 2025 de 17,50 a 30,83, acercandose al profesor (90,70 y 32,10 respectivamente).

Es relevante porque demuestra que la destilacion on-policy con datos de dominio especifico permite a un modelo de 7B con licencia Apache 2.0 igualar practicamente a su profesor en tareas de razonamiento matematico, sin necesidad de un modelo de mayor tamano en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,3B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa prompts de hasta 1.024 tokens y respuestas de hasta 7.168 tokens) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en transformers es compatible con cuantizacion estandar (bfloat16/float16 nativos, GPTQ/AWQ/GGUF mediante herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de OLMo-3-7B-Instruct-DPO, un transformer decoder-only denso de la familia OLMo 3 de AI2, y se ajusta mediante destilacion on-policy con muestreo de tokens (sampled-token). El profesor es OLMo-3-7B-Instruct, de la misma familia y tamano, lo que simplifica la alineacion de vocabulario y arquitectura entre profesor y estudiante. El conjunto de datos es DAPO-Math-17k completo, con unos 17.000 prompts de matematicas, y el checkpoint publicado corresponde al paso 300 de entrenamiento.

La configuracion de entrenamiento emplea 64 rollouts por paso, AdamW con tasa de aprendizaje 1e-6, longitud maxima de prompt de 1.024 tokens y de respuesta de 7.168 tokens. La innovacion principal es metodologica: el articulo asociado estudia la destilacion on-policy con un unico ejemplo de entrenamiento y su extension al conjunto completo, mostrando que el estudiante puede aproximarse al profesor en benchmarks de matematicas con un coste computacional reducido. No se documentan innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (apply_chat_template).
- Razonamiento matematico paso a paso, incluyendo la convencion de respuesta final en `\boxed{}`.
- Resolucion de problemas de competicion (nivel AIME) y de matematicas escolares y universitarias (MATH-500).
- Razonamiento de cadena larga: el entrenamiento admite respuestas de hasta 7.168 tokens, lo que favorece cadenas de pensamiento extensas.
- Generacion de codigo y capacidades generales heredadas del modelo base OLMo-3-7B-Instruct-DPO, aunque no se documentan evaluaciones especificas.
- Soporte multilingue limitado al ingles segun los metadatos.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas paso a paso en ingles y devolver la respuesta final en formato `\boxed{}`, adecuado para plataformas de aprendizaje con verificacion automatica de respuestas.
- Generacion de soluciones para bancos de problemas: util para producir soluciones razonadas de problemas de nivel MATH-500 o AIME que luego se revisan o se usan como datos de entrenamiento adicional.
- Evaluacion de pipelines de razonamiento: al estar destilado de un profesor conocido y con benchmarks publicados, sirve como referencia para medir tecnicas de destilacion o ajuste fino en modelos de 7B.
- Asistente de resolucion de ejercicios en entornos educativos: integrado via transformers con plantilla de chat, puede gestionar peticiones individuales de resolucion de ecuaciones, algebra y problemas de competicion.
- Investigacion en destilacion on-policy: el checkpoint en el paso 300 y el codigo asociado (One-Shot-OPD) permiten reproducir y comparar variantes del metodo con el modelo base y el profesor.
- Generacion de datos sinteticos de matematicas: puede producir trazas de razonamiento largas (hasta 7.168 tokens) para aumentar conjuntos de datos de entrenamiento de otros modelos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 7,3B con licencia Apache 2.0, es viable en una sola GPU consumer o de centro de datos pequena para inferencia por lotes.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (OLMo-3-7B-Instruct-DPO) | FullData-OPD-Math-OLMo-3-7B | Profesor (OLMo-3-7B-Instruct) |
|---|---:|---:|---:|
| MATH-500 | 79,65 | 90,65 | 90,70 |
| AIME 2025 | 17,50 | 30,83 | 32,10 |
| Media | 48,58 | 60,74 | 61,40 |

Los datos proceden de la model card del autor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,6 GB en bfloat16/float16 (el repositorio ocupa 14,6 GB); alrededor de 8 GB en cuantizacion de 8 bits y 4-5 GB en cuantizacion de 4 bits, aunque estas cifras son estimaciones basadas en el tamano de los pesos y no aparecen en la model card.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en precision completa con contexto largo; tambien funciona en una RTX 4090 (24 GB) en bfloat16.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (metodo documentado en la model card), vLLM y TGI para servidores, y llama.cpp/Ollama si se generan pesos GGUF a partir de safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FullData-OPD-Math-OLMo-3-7B | 7,3B | No disponible | 90,65 | 30,83 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct-DPO (base) | 7,3B | No disponible | 79,65 | 17,50 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct (profesor) | 7,3B | No disponible | 90,70 | 32,10 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | No disponible | No disponible | No disponible | No disponible | Hugging Face (mencionado en la busqueda web) |

La comparativa se limita a los modelos de la misma familia presentes en la informacion; no se dispone de datos de benchmarks de alternativas externas en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo en ingles y con datos de matematicas, el comportamiento fuera de dominio puede degradarse.
- Riesgo de alucinacion: como cualquier modelo de 7B, puede producir razonamientos plausibles pero incorrectos, especialmente en problemas de competicion fuera de la distribucion de DAPO-Math-17k.
- Limitaciones de contexto e idioma: la model card solo declara ingles; la longitud de contexto del modelo base no se especifica. El entrenamiento limita prompts a 1.024 tokens y respuestas a 7.168 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones de los datos DAPO-Math-17k y del modelo base.
- Caveat para produccion: es un checkpoint de investigacion en el paso 300 con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de soporte, mantenimiento ni evaluaciones fuera de matematicas.
- El modelo esta especializado en matematicas y puede mostrar un rendimiento inferior al del base en tareas generales de conversacion, codigo o conocimiento factual.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-OLMo-3-7B
- Articulo arXiv: https://arxiv.org/abs/2609.04172
- Version HTML del articulo: https://arxiv.org/html/2609.04172v1
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Modelo base OLMo-3-7B-Instruct-DPO: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Profesor OLMo-3-7B-Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
