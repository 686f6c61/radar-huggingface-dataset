# Tehma/text2sql-qwen2.5-coder-1.5b-onnx

## Resumen

Tehma/text2sql-qwen2.5-coder-1.5b-onnx es un ajuste fino (QLoRA) del modelo Qwen2.5-Coder-1.5B-Instruct especializado en la generación de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural. Lo desarrolla el usuario Tehma y se distribuye en formato ONNX cuantizado para su ejecución en el navegador mediante Transformers.js sobre WebGPU, lo que permite desplegar un sistema text-to-SQL sin servidor y con la inferencia ejecutándose en el cliente.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B y se ha entrenado sobre el conjunto de datos Spider, un benchmark académico de text-to-SQL con preguntas en inglés y esquemas SQLite multi-tabla. Tras el ajuste, los pesos se fusionan en la base fp16 y se exportan a ONNX en dos variantes de cuantización de 4 bits: una con activaciones fp16 para WebGPU y otra con activaciones fp32 para el backend WASM (CPU).

Su relevancia actual reside en la combinación de un tamaño reducido (1.5B parámetros), una licencia Apache 2.0 permisiva y un formato listo para el navegador, lo que lo hace adecuado para aplicaciones web interactivas de consulta a bases de datos donde la privacidad y la ausencia de infraestructura de servidor son prioritarias. El autor publica además una variante de 3B con mayor precisión pero licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con GroupQueryAttention deshabilitada en el grafo ONNX (MultiHeadAttention + RotaryEmbedding) |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (block size 32) en pesos MatMul; variante q4f16 con activaciones y KV cache fp16; variante q4 con activaciones y KV cache fp32 |
| Idiomas soportados | no disponible (entrenado sobre Spider, preguntas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data, 877 MB; model_q4.onnx + model_q4.onnx_data, 982 MB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA del Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención multi-cabeza y embeddings rotatorios. El entrenamiento se realizó sobre el conjunto Spider, que contiene preguntas en inglés, esquemas SQLite multi-tabla y consultas de referencia. Tras el ajuste, el adaptador LoRA se fusiona con la base en fp16 y se exporta a ONNX mediante el model builder de onnxruntime-genai.

Una decisión técnica destacable es la desactivación de GroupQueryAttention en el grafo exportado, sustituyéndola por MultiHeadAttention más RotaryEmbedding, para que el manejo de la KV cache de Transformers.js sea compatible. Los pesos MatMul se cuantizan a 4 bits con tamaño de bloque 32, y los embeddings y la LM head comparten un único peso de 4 bits. Se ofrecen dos variantes: q4f16 (activaciones y KV cache en fp16, para WebGPU con soporte de shader-f16) y q4 (activaciones y KV cache en fp32, para el backend WASM en CPU). El prompt de entrenamiento usa un mensaje de sistema que instruye a responder solo con la consulta SQL, sin explicaciones ni bloques de código Markdown, y un mensaje de usuario con el esquema, la pregunta y el marcador `### SQL:`.

## Capacidades

- Generación de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural.
- Especialización en esquemas multi-tabla de tipo académico (Spider), con joins y agregaciones.
- Salida restringida a la consulta SQL, sin explicaciones ni formato Markdown, según el prompt de entrenamiento.
- Razonamiento de código heredado del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Inferencia en navegador mediante Transformers.js sobre WebGPU o WASM.
- Soporte de plantilla de chat embebida en tokenizer_config.json.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Consulta interactiva a bases de datos en aplicaciones web: el modelo se ejecuta en el navegador del usuario vía WebGPU y traduce preguntas en lenguaje natural a SQLite, eliminando la necesidad de enviar el esquema a un servidor y preservando la privacidad de los datos.
- Herramientas de análisis para usuarios no técnicos: integrado en un panel web, permite a usuarios sin conocimientos de SQL formular preguntas sobre un conjunto de datos y obtener la consulta generada para su revisión y ejecución.
- Prototipado rápido de interfaces text-to-SQL: al ser un artefacto ONNX de menos de 1 GB, se puede desplegar en una demo estática o en un entorno de pruebas sin infraestructura de GPU en servidor.
- Educación y formación en SQL: el modelo genera consultas de referencia que el estudiante puede comparar con la suya, útil en entornos docentes con esquemas de ejemplo tipo Spider.
- Asistentes embebidos en documentación técnica: un chatbot que responde preguntas sobre el esquema de una base de datos de ejemplo y devuelve la consulta SQL correspondiente.
- Aplicaciones de escritorio o extensiones con inferencia local: la variante q4 para WASM permite ejecutar el modelo en CPU cuando no hay WebGPU disponible, aunque con mayor latencia.
- Filtrado y generación de consultas en pipelines de datos de bajo volumen: para tareas donde la latencia de 0,35-0,7 s por consulta en WebGPU es aceptable y no se requiere un servidor dedicado.

## Benchmarks y rendimiento

Evaluación sobre Spider dev, zero-shot, exactitud de ejecución (execution accuracy):

| Modelo | Preguntas | Execution accuracy |
|---|---|---|
| Base 4 bits + adaptador LoRA (PyTorch) | todas (1.034) | 71,4% |
| Base 4 bits + adaptador LoRA (PyTorch) | primeras 200 | 62,0% |
| fp16 fusionado (PyTorch) | primeras 200 | 60,5% |
| Este q4f16 ONNX (onnxruntime CUDA) | primeras 200 | 64,0% |
| Este q4 ONNX (onnxruntime CUDA) | primeras 200 | 64,0% |

El autor indica que las diferencias en las primeras 200 preguntas están dentro del ruido y que la cifra fiable es la del split completo (71,4%). La variante de 3B alcanza 75,1% en el split completo (McNemar exacto p=0,006). En navegador (Edge 157, WebGPU, RTX 3060) se reportan aproximadamente 62 tokens/s, unos 0,3 s hasta el primer token para un prompt de ~320 tokens y 0,35-0,7 s por consulta SQL.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto q4f16 ocupa 877 MB y el q4 982 MB; en WebGPU la memoria necesaria es del orden de 1-2 GB incluyendo KV cache y buffers.
- GPU recomendadas: cualquier GPU con soporte WebGPU y shader-f16 para la variante q4f16; el autor reporta pruebas en una RTX 3060. Para servidor, onnxruntime con CUDA (usado en la evaluación).
- Cabe en GPU de consumo: sí, en tarjetas con WebGPU y shader-f16 (por ejemplo, RTX 3060 y superiores). La variante q4 permite ejecución en CPU vía WASM cuando no hay WebGPU.
- Opciones de despliegue: Transformers.js 4.x en navegador (WebGPU o WASM), onnxruntime-genai / onnxruntime con CUDA para servidor.
- Latencia y throughput: en navegador con RTX 3060, ~62 tokens/s, ~0,3 s al primer token para un prompt de ~320 tokens y 0,35-0,7 s por consulta SQL. La variante q4 en WASM es notablemente más lenta según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Execution accuracy (Spider dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tehma/text2sql-qwen2.5-coder-1.5b-onnx | 1.5B | no disponible | 71,4% (split completo) | Apache 2.0 | Hugging Face, ONNX |
| Tehma/text2sql-qwen2.5-coder-3b-onnx | 3B | no disponible | 75,1% (split completo) | no comercial | Hugging Face, ONNX |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base, ya que la información proporcionada no incluye datos de otros modelos text-to-SQL comparables.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Spider: preguntas en inglés, dialecto SQLite y esquemas académicos multi-tabla; no evaluado en otros dialectos SQL ni en esquemas reales de negocio o CSV.
- El SQL generado debe revisarse antes de su uso en producción; no se garantiza su corrección ni su seguridad frente a inyección.
- Riesgo de alucinación en tablas o columnas inexistentes, especialmente con esquemas fuera de la distribución de entrenamiento.
- Idiomas soportados no documentados; el entrenamiento está en inglés, por lo que el rendimiento en castellano no está validado.
- La variante de 3B con mayor precisión tiene licencia no comercial, a diferencia de esta versión Apache 2.0.
- La variante q4 para WASM tiene la misma exactitud que q4f16 en las primeras 200 preguntas pero es mucho más lenta.
- Las cifras de las primeras 200 preguntas están dentro del ruido; la métrica fiable es la del split completo.
- El modelo base Qwen2.5-Coder puede heredar sesgos de sus datos de entrenamiento, no documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tehma/text2sql-qwen2.5-coder-1.5b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Variante de 3B: https://huggingface.co/Tehma/text2sql-qwen2.5-coder-3b-onnx
- Código de entrenamiento y reportes: https://github.com/Tehma123/text2sql-qlora
- Dataset Spider: https://yale-lily.github.io/spider
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
