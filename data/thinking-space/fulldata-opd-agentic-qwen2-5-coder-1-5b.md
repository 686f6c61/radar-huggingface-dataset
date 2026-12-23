# Thinking-Space/FullData-OPD-Agentic-Qwen2.5-Coder-1.5B

## Resumen

FullData-OPD-Agentic-Qwen2.5-Coder-1.5B es un modelo de lenguaje de 1.500 millones de parametros especializado en function calling y flujos agenticos, desarrollado por Thinking-Space. Se obtiene mediante destilacion on-policy (On-Policy Distillation, OPD) a partir del profesor Hammer2.1-1.5b sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, utilizando el conjunto de entrenamiento completo xLAM-function-calling-60k de Salesforce durante 300 pasos.

El modelo resuelve el problema de dotar a un modelo pequeno de codigo (1.5B) de capacidades solidas de invocacion de herramientas y razonamiento multi-paso, un escenario tipico en agentes autonomos y pipelines de automatizacion. Su relevancia radica en que, con solo 1.5B de parametros, alcanza 81.94 en BFCL v3, superando tanto a su modelo base (70.78) como al profesor Hammer2.1-1.5b (78.95), lo que demuestra que la destilacion on-policy con datos completos puede mejorar al propio profesor en un modelo mas ligero.

La arquitectura subyacente es Qwen2 (transformer decoder-only), con licencia Apache 2.0 y pesos en formato safetensors. El modelo esta orientado a un unico idioma (ingles) y su caso de uso principal es la generacion de llamadas a funciones dentro de conversaciones y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (max prompt de entrenamiento: 4.096 tokens; max response: 2.048 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros. Sobre esa base se aplica destilacion on-policy (OPD, variante sampled-token) usando como profesor Hammer2.1-1.5b, un modelo especializado en agentes y function calling. El entrenamiento emplea el conjunto completo xLAM-function-calling-60k de Salesforce, exportado en el paso 300, con 300 pasos de optimizacion, 64 rollouts por paso, tasa de aprendizaje de 1e-6 con AdamW, y longitudes maximas de prompt de 4.096 tokens y de respuesta de 2.048 tokens.

La innovacion tecnica destacable es el propio metodo OPD aplicado sobre datos completos: en lugar de destilar solo con ejemplos seleccionados, se utiliza el dataset completo de function calling y se alinea la distribucion de tokens muestreados del estudiante con la del profesor. El resultado es que el estudiante supera al profesor en BFCL v3 (81.94 frente a 78.95), lo que sugiere que la destilacion on-policy con datos completos puede corregir sesgos del profesor y mejorar la capacidad de invocacion de herramientas en modelos pequenos. El articulo asociado es "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172).

## Capacidades

- Generacion de texto en ingles con plantilla de chat (apply_chat_template).
- Function calling y tool calling: el modelo esta especializado en emitir llamadas a funciones estructuradas a partir de descripciones de herramientas.
- Flujos agenticos y razonamiento multi-paso: entrenado sobre datos de agentes, soporta cadenas de invocacion de herramientas.
- Generacion de codigo: hereda las capacidades de Qwen2.5-Coder-1.5B-Instruct.
- Conversacion multi-turno: soporta mensajes con roles user/assistant/tool.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir que herramienta invocar a partir de una descripcion en lenguaje natural y encadenar llamadas en varios pasos, gracias a su entrenamiento especifico en function calling y su rendimiento de 81.94 en BFCL v3.
- Asistentes de API en produccion: integrado en un backend que expone funciones (consultas a bases de datos, envio de correos, operaciones CRUD), el modelo traduce peticiones del usuario en llamadas JSON estructuradas con un coste computacional muy bajo (1.5B).
- Chatbots de soporte con acceso a herramientas: puede gestionar conversaciones multi-turno donde el usuario solicita acciones (consultar pedidos, cambiar direcciones) y el modelo emite la llamada adecuada al sistema interno.
- Pipelines de CI/CD con agentes de codigo: al heredar capacidades de Qwen2.5-Coder, puede generar parches y invocar herramientas de build o test dentro de un flujo automatizado.
- Orquestacion de microservicios via lenguaje natural: un gateway que recibe peticiones en ingles y las enruta a microservicios mediante function calling, con latencia baja al ejecutarse en GPU consumer.
- Educacion y prototipado de agentes: por su tamano reducido y licencia Apache 2.0, es adecuado para experimentar con tecnicas de destilacion on-policy y comparar estudiante frente a profesor en entornos de investigacion.
- Extraccion estructurada de informacion: dado un esquema de funciones, el modelo puede convertir texto libre en argumentos JSON validos para su posterior procesamiento.

## Benchmarks y rendimiento

| Benchmark | Student Base (Qwen2.5-Coder-1.5B-Instruct) | FullData-OPD-Agentic-Qwen2.5-Coder-1.5B | Teacher (Hammer2.1-1.5b) |
|---|---:|---:|---:|
| BFCL v3 | 70.78 | 81.94 | 78.95 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.6 GB en fp16/bf16 (pesos de 1.777M parametros), unos 1.8-2 GB en cuantizacion de 8 bits y alrededor de 1-1.2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son validas. En consumer GPU cabe holgadamente en RTX 3060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (metodo oficial documentado), text-generation-inference (tag text-generation-inference), endpoints compatibles, y previsiblemente llama.cpp/Ollama/vLLM si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-OPD-Agentic-Qwen2.5-Coder-1.5B | 1.5B | No disponible | 81.94 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 32.768 tokens (estandar de la familia, no confirmado en la ficha) | 70.78 | Apache 2.0 | Hugging Face |
| Hammer2.1-1.5b (profesor) | 1.5B | No disponible | 78.95 | No disponible | Hugging Face |

El modelo destilado supera al profesor Hammer2.1-1.5b en 2.99 puntos de BFCL v3 y al base Qwen2.5-Coder-1.5B-Instruct en 11.16 puntos, manteniendo el mismo tamano de 1.5B y una licencia permisiva Apache 2.0. No se dispone de datos de comparativas con otros modelos de la misma categoria (por ejemplo, otros modelos de 1.5B especializados en function calling) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles y sobre un dataset de function calling, puede presentar sesgos derivados de xLAM-function-calling-60k.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar nombres de funciones o argumentos no existentes; se recomienda validar las llamadas generadas contra el esquema de herramientas.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto efectiva no esta documentada, aunque el entrenamiento uso prompts de hasta 4.096 tokens y respuestas de hasta 2.048.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo es un fine-tune experimental de investigacion (300 pasos, 138 descargas, 0 likes en el momento de la consulta), por lo que conviene evaluarlo en el dominio concreto antes de desplegarlo. No se han publicado cuantizaciones oficiales ni resultados de benchmarks fuera de BFCL v3. El identificador de arXiv (2609.04172) y la fecha de creacion (2026) corresponden a metadatos del repositorio y deben verificarse antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Agentic-Qwen2.5-Coder-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Profesor: https://huggingface.co/MadeAgents/Hammer2.1-1.5b
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper: https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Anuncio en X/Twitter: https://x.com/HBX_hbx/status/2095716853196747175
