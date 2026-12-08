# Tehma/text2sql-qwen2.5-coder-3b-onnx

## Resumen

Tehma/text2sql-qwen2.5-coder-3b-onnx es un ajuste fino (QLoRA) del modelo Qwen2.5-Coder-3B-Instruct especializado en la generacion de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural (text-to-SQL). Lo desarrolla el usuario independiente Tehma y se distribuye exclusivamente en formato ONNX cuantizado a 4 bits (q4f16), pensado para ejecutarse en el navegador mediante Transformers.js sobre WebGPU, sin necesidad de servidor ni backend de inferencia.

El modelo resuelve un problema muy concreto: convertir preguntas en castellano o ingles sobre un esquema relacional en sentencias SQLite ejecutables, con una ventana de contexto heredada de la familia Qwen2.5 (32.768 tokens en el modelo base, aunque la model card no lo explicita). Al estar empaquetado como ONNX q4f16 de 1,74 GB, permite desplegar un asistente de consultas SQL directamente en el cliente, algo relevante para herramientas de analitica, demos educativas o entornos con requisitos de privacidad donde los datos no deben salir del dispositivo.

La relevancia actual del modelo radica en su enfoque de despliegue: no compite en precision con los grandes modelos text-to-SQL, sino que demuestra que un modelo de 3.000 millones de parametros cuantizado puede alcanzar un 64% de exactitud de ejecucion en Spider dev (primeras 200 preguntas) ejecutandose integramente en un navegador con una GPU de consumo como la RTX 3060, a unos 45 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX con MultiHeadAttention + RotaryEmbedding (GroupQueryAttention desactivado) |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-Coder-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5 soporta 32.768 tokens |
| Tipos de cuantizacion | q4f16 (pesos MatMul en 4 bits con tamano de bloque 32, activaciones y KV cache en fp16); embeddings y LM head comparten un unico peso de 4 bits |
| Idiomas soportados | no disponible; entrenado con preguntas en ingles sobre esquemas academicos (Spider) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data, 1,74 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion multi-cabeza, RoPE y capas de normalizacion RMSNorm. Sobre esa base se aplico un ajuste fino QLoRA (cuantizacion 4 bits del base mas adaptadores LoRA de bajo rango) utilizando el dataset Spider, un corpus academico de pares pregunta-esquema-consulta SQL en ingles y dialecto SQLite. Tras el entrenamiento, los adaptadores se fusionaron en el modelo base en fp16 y posteriormente se exportaron a ONNX.

La innovacion tecnica principal esta en el proceso de exportacion: se uso el model builder de onnxruntime-genai desactivando GroupQueryAttention para que el grafo emplee MultiHeadAttention + RotaryEmbedding, una combinacion que el manejo de KV cache de Transformers.js soporta correctamente. El resultado es un unico fichero ONNX q4f16 donde embeddings y LM head comparten peso, lo que reduce el tamano total a 1,74 GB y hace viable la descarga e inferencia en el navegador. No se documenta el numero exacto de tokens de entrenamiento ni la composicion completa del dataset mas alla de Spider; tampoco se menciona el uso de RLHF o DPO adicional.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema DDL y una pregunta en lenguaje natural, devolviendo unicamente la sentencia SQL sin explicaciones ni bloques Markdown.
- Razonamiento sobre esquemas relacionales multi-tabla, incluyendo joins, agregaciones y subconsultas propias del benchmark Spider.
- Ejecucion en navegador mediante Transformers.js 4.x y WebGPU, con inferencia local sin backend.
- Formato de prompt conversacional con mensajes de sistema y usuario definidos de forma explicita (chat template embebido en tokenizer_config.json).
- Generacion determinista si se configura do_sample=false, util para reproducibilidad en evaluacion.
- Capacidades multilingues: no disponibles de forma documentada; el entrenamiento se limita a preguntas en ingles.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente SQL embebido en herramientas de BI: el modelo puede integrarse en un frontend web que reciba el esquema de la base de datos del usuario y traduzca preguntas en lenguaje natural a consultas SQLite ejecutables, sin enviar datos a un servidor externo gracias a la inferencia local en WebGPU.
- Demos educativas de bases de datos: en cursos de SQL o de sistemas gestores, el modelo actua como tutor que sugiere la consulta correcta a partir de un esquema academico, con la ventaja de ejecutarse en el propio navegador del estudiante.
- Prototipado rapido de interfaces text-to-SQL: equipos que quieran validar la viabilidad de una funcionalidad de consulta en lenguaje natural antes de invertir en infraestructura pueden usar este ONNX como prueba de concepto con coste cero de servidor.
- Entornos con requisitos de privacidad: al no requerir conexion a un backend, el modelo es adecuado para escenarios donde el esquema de la base de datos es sensible y no debe salir del dispositivo del usuario.
- Generacion de consultas en pipelines de analitica locales: integrado en una aplicacion de escritorio o PWA, puede convertir preguntas de analistas en SQL que luego se ejecuta contra una base SQLite local o embebida.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia para estudiar el impacto de q4f16 frente a fp16 y frente a adaptadores LoRA en tareas text-to-SQL, ya que la model card publica resultados de exactitud de ejecucion para cada variante.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Spider dev, zero-shot, exactitud de ejecucion:

| Modelo | Preguntas evaluadas | Exactitud de ejecucion |
|---|---|---|
| Base 4 bits + adaptador LoRA (PyTorch) | 1.034 (split completo) | 75,1% |
| Base 4 bits + adaptador LoRA (PyTorch) | primeras 200 | 67,0% |
| Fusionado fp16 (PyTorch) | primeras 200 | 66,0% |
| Este q4f16 ONNX (onnxruntime CUDA) | primeras 200 | 64,0% |

La model card senala que las primeras 200 preguntas del split de desarrollo incluyen varias bases de datos dificiles, por lo que la puntuacion es inferior a la del split completo. La diferencia entre q4f16 y el adaptador LoRA en esas 200 preguntas no es estadisticamente significativa (prueba exacta de McNemar, p=0,29).

Rendimiento en navegador (Edge 157, WebGPU, RTX 3060): aproximadamente 45 tokens por segundo, unos 0,5 s hasta el primer token para un prompt de unos 320 tokens y entre 0,5 y 1,0 s por consulta SQL generada. Son mediciones locales que no incluyen el tiempo de descarga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX q4f16 ocupa 1,74 GB; en WebGPU la memoria necesaria ronda los 2 GB, aunque depende del backend y del contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU. La model card reporta mediciones en una RTX 3060; GPUs de gama alta como RTX 4090, A100 o H100 no se documentan para este formato, pero podrian ejecutarlo via onnxruntime.
- Cabe en GPU de consumo: si, al menos en RTX 3060 y previsiblemente en cualquier GPU con WebGPU y 2-4 GB de VRAM disponible.
- Opciones de despliegue: Transformers.js 4.x con WebGPU (soporte oficial documentado); onnxruntime (CUDA u otros backends) para inferencia fuera del navegador; llama.cpp, Ollama o vLLM no son compatibles directamente con este formato ONNX.
- Latencia y throughput: ~45 tokens/s y 0,5-1,0 s por consulta SQL en RTX 3060 con WebGPU; el tiempo hasta el primer token es de unos 0,5 s para prompts de ~320 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Spider dev | Licencia | Despliegue |
|---|---|---|---|---|---|
| Tehma/text2sql-qwen2.5-coder-3b-onnx | 3B | no disponible (base: 32.768) | 64,0% (primeras 200) | Qwen Research (no comercial) | ONNX q4f16, navegador |
| Tehma/text2sql-qwen2.5-coder-1.5b-onnx | 1,5B | no disponible | -3,7 puntos respecto al 3B | Apache 2.0 | ONNX, navegador |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | 32.768 | no disponible (sin ajuste text-to-SQL) | Qwen Research | safetensors, GGUF, ONNX |

La alternativa mas directa es la version de 1,5B del mismo autor, con licencia Apache 2.0, menor tamano y una penalizacion de 3,7 puntos de exactitud. El modelo base sin ajuste no esta especializado en text-to-SQL, por lo que su rendimiento en Spider no es comparable directamente. No se dispone de datos de otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con Spider: preguntas en ingles, dialecto SQLite y esquemas academicos multi-tabla. No evaluado en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) ni en esquemas reales de negocio o CSV.
- El SQL generado debe revisarse antes de ejecutarse en produccion; el modelo puede producir consultas sintacticamente validas pero semanticamente incorrectas.
- Licencia Qwen Research: uso no comercial unicamente. Cualquier despliegue comercial requiere autorizacion expresa de los titulares de la licencia.
- Idiomas: no se documenta soporte multilingue; el entrenamiento se limita al ingles, por lo que preguntas en castellano u otros idiomas pueden degradar la calidad.
- Riesgo de alucinacion: puede inventar tablas o columnas no presentes en el esquema, especialmente con esquemas grandes o ambiguos.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5-Coder hereda los sesgos del corpus de entrenamiento original, no evaluados en esta ficha.
- Formato ONNX q4f16 especifico para Transformers.js y WebGPU: no es directamente compatible con llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue en servidor.
- El modelo base tiene 3.000 millones de parametros, por lo que su capacidad de razonamiento en consultas complejas es limitada frente a modelos de mayor tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tehma/text2sql-qwen2.5-coder-3b-onnx
- Version de 1,5B: https://huggingface.co/Tehma/text2sql-qwen2.5-coder-1.5b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Codigo de entrenamiento y reportes: https://github.com/Tehma123/text2sql-qlora
- Dataset Spider: https://yale-lily.github.io/spider
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
