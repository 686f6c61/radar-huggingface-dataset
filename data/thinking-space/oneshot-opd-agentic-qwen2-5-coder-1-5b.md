# Thinking-Space/OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B

## Resumen

OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B es un modelo derivado de Qwen2.5-Coder-1.5B-Instruct desarrollado por Thinking-Space mediante destilacion on-policy (One-Shot On-Policy Distillation). El modelo toma como estudiante la base Qwen2.5-Coder-1.5B-Instruct y como profesor a Hammer2.1-1.5b, un modelo orientado a agentes y function calling, transfiriendo capacidades agénticas con un unico prompt muestreado aleatoriamente del dataset Salesforce/xlam-function-calling-60k.

La propuesta es metodologica: demostrar que una destilacion on-policy puede transferir comportamiento agéntico relevante con un solo ejemplo de entrenamiento, en lugar de requerir grandes volumenes de datos. El resultado es un modelo de 1.777 millones de parametros (1,5B nominales), con ventana de contexto de 4.096 tokens para prompt y 2.048 para respuesta durante el entrenamiento, que mejora la puntuacion BFCL v3 de 70,78 (base) a 76,02, acercandose al profesor (78,95).

Es relevante porque ofrece una receta reproducible y barata (300 pasos, batch de 64 rollouts, LR 1e-6 con AdamW) para dotar de capacidades de function calling a modelos pequenos que pueden ejecutarse en hardware de consumo, y porque publica el metodo junto con el paper arXiv:2609.04172.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt / 2.048 de respuesta (maximo usado en entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 3,6 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Modelo profesor | MadeAgents/Hammer2.1-1.5b |
| Metodo | On-Policy Distillation (sampled-token), 300 pasos, 64 rollouts/paso, LR 1e-6 (AdamW) |
| Dataset de entrenamiento | 1 prompt aleatorio de Salesforce/xlam-function-calling-60k |
| Pipeline | text-generation |
| Descargas / likes | 4 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parametros, especializado en codigo y con soporte de chat template. Sobre esa base se aplica destilacion on-policy (OPD) en la variante "sampled-token": el estudiante genera rollouts y se alinea con las distribuciones del profesor Hammer2.1-1.5b, un modelo de 1,5B orientado a agentes y function calling.

El entrenamiento es deliberadamente minimo: un unico prompt muestreado aleatoriamente de Salesforce/xlam-function-calling-60k, 300 pasos, 64 rollouts por paso y tasa de aprendizaje 1e-6 con AdamW. Los limites de secuencia durante el entrenamiento son 4.096 tokens de prompt y 2.048 de respuesta. El checkpoint publicado corresponde al paso 300. La innovacion tecnica destacable es precisamente la eficiencia del metodo: el paper asociado (arXiv:2609.04172) plantea repensar la destilacion on-policy mostrando que un solo ejemplo de entrenamiento puede bastar para transferir capacidades agénticas medibles, lo que reduce drasticamente el coste computacional frente a pipelines de destilacion con datasets masivos. No se menciona uso de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con chat template compatible con transformers.
- Function calling / tool calling: capacidad principal transferida desde el profesor, evaluada con BFCL v3.
- Comportamiento agéntico: resolucion de tareas que requieren invocar herramientas y encadenar pasos, segun la naturaleza del dataset xLAM y del profesor Hammer2.1.
- Razonamiento sobre codigo heredado de la base Qwen2.5-Coder-1.5B-Instruct.
- Generacion de llamadas a funciones a partir de descripciones de herramientas en lenguaje natural.
- Soporte multilingue limitado: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento explicito (etiquetas think) ni decodificacion especulativa.

## Casos de uso

- Agentes de automatizacion de tareas internas: el modelo puede recibir una descripcion de herramientas (APIs internas, consultas a bases de datos) y emitir llamadas estructuradas en JSON, aprovechando la mejora de BFCL v3 (76,02 frente a 70,78 de la base) para integrarse en orquestadores tipo LangChain o similar.
- Asistentes de soporte tecnico con acceso a herramientas: en escenarios donde el asistente debe consultar estado de pedidos, tickets o inventario mediante function calling, el modelo cabe en una GPU de consumo y responde con latencia baja.
- Enrutamiento de consultas en pipelines RAG: usar el modelo como capa de decision que selecciona que herramienta o fuente consultar antes de invocar un modelo mayor, reduciendo coste por consulta.
- Prototipado rapido de agentes en entornos de desarrollo: al ser un modelo de 1,5B con licencia Apache 2.0, se puede desplegar en local para iterar sobre definiciones de herramientas y prompts sin coste de API.
- Educacion e investigacion sobre destilacion: el checkpoint sirve como referencia reproducible del metodo One-Shot OPD descrito en arXiv:2609.04172, permitiendo comparar el efecto de un solo ejemplo de entrenamiento frente a la base y al profesor.
- Evaluacion de robustez de function calling: util como modelo ligero para pruebas de regresion en pipelines de CI que validan esquemas de llamadas a funciones antes de desplegar modelos mayores.
- Generacion asistida de codigo con invocacion de herramientas: en editores o CLIs que exponen funciones (lectura de ficheros, ejecucion de tests), el modelo puede decidir que funcion llamar y con que argumentos, aunque con las limitaciones de contexto de 4.096 tokens.

## Benchmarks y rendimiento

| Benchmark | Student Base (Qwen2.5-Coder-1.5B-Instruct) | OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B | Teacher (Hammer2.1-1.5b) |
|---|---:|---:|---:|
| BFCL v3 | 70,78 | 76,02 | 78,95 |

Solo se ha publicado el resultado de BFCL v3 en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,6 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto.
- En cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre safetensors).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 son sobradas. Cabe en GPUs de consumo como RTX 3050 8 GB o RTX 4060 8 GB en fp16 con contexto moderado.
- Despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag presente), endpoints compatibles; tambien es viable convertirlo a GGUF para llama.cpp u Ollama, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano (1,5B), en una RTX 4090 se espera un throughput alto, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B | 1,777B | 4.096 prompt / 2.048 respuesta (entrenamiento) | 76,02 | Apache 2.0 | Hugging Face (4 descargas) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B nominales | Contexto nativo de Qwen2.5 (no disponible en la informacion) | 70,78 | Apache 2.0 | Hugging Face |
| Hammer2.1-1.5b (profesor) | 1,5B nominales | No disponible | 78,95 | No disponible en la informacion | Hugging Face (MadeAgents) |

La comparativa se limita a los tres modelos presentes en la informacion proporcionada. No se dispone de datos de otros modelos de 1,5B orientados a function calling para comparar en esta ficha.

## Limitaciones y advertencias

- Entrenado con un unico prompt: la transferencia de capacidades agénticas puede ser fragil y estar sesgada hacia el dominio del ejemplo muestreado de xLAM; el rendimiento en dominios muy distintos no esta evaluado.
- Solo ingles declarado: no hay garantia de comportamiento correcto en castellano u otros idiomas, pese a que la base Qwen2.5-Coder tiene soporte multilingue.
- Ventana de contexto efectiva limitada a 4.096 tokens de prompt y 2.048 de respuesta durante el entrenamiento; secuencias mas largas pueden degradar el comportamiento.
- Riesgo de alucinacion en llamadas a funciones: como todo modelo de 1,5B, puede inventar nombres de herramientas o argumentos invalidos; se recomienda validacion de esquemas en produccion.
- Evaluacion limitada a un unico benchmark (BFCL v3); no hay datos de MMLU, HumanEval ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-Coder-1.5B-Instruct conviene revisar tambien los terminos de la base.
- Modelo con muy pocas descargas (4) y sin likes: no hay evidencia de uso en produccion ni comunidad que reporte incidencias.
- No se publican cuantizaciones oficiales ni pesos GGUF; el despliegue en llama.cpp u Ollama requiere conversion propia.
- El checkpoint corresponde al paso 300 de un entrenamiento de 300 pasos; no hay informacion sobre estabilidad o sobre si se exploraron otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Agentic-Qwen2.5-Coder-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en HF: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion HF: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo profesor: https://huggingface.co/MadeAgents/Hammer2.1-1.5b
- Dataset: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
