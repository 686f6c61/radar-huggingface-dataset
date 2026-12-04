# pranjalsaini/SQLGPT-15M

## Resumen

SQLGPT-15M es un modelo de lenguaje decoder-only de tipo GPT entrenado desde cero por el desarrollador pranjalsaini para la tarea de text-to-SQL, es decir, la conversion de preguntas en lenguaje natural a consultas SQL. Con aproximadamente 15 millones de parametros, esta disenado especificamente para trabajar con esquemas de estilo WikiSQL, el conjunto de datos sobre el que fue entrenado. Su tamano reducido lo hace adecuado para entornos con recursos limitados, como CPU o GPUs de consumo.

Arquitectura transformer decoder-only con 6 capas, dimension de embedding de 384, 8 cabezas de atencion y una longitud de contexto de 512 tokens. Utiliza el tokenizador BPE de GPT-2 (tiktoken) con un vocabulario de 50.257 tokens. El modelo sigue un formato de prompt tipo instruccion con las etiquetas `### Instruction:` y `### SQL:`.

Es importante senalar que la version publicada en Hugging Face contiene unicamente la arquitectura, la configuracion, el tokenizador y pesos iniciales sin entrenar. Los checkpoints entrenados del cuaderno de Colab no se incluyen en el repositorio, por lo que el modelo tal como se distribuye no es funcional para generar SQL hasta que se sustituyan los pesos por los entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM head, untied) |
| Parametros totales | ~15 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (PyTorch) |
| Dimension de embedding | 384 |
| Cabezas de atencion | 8 |
| Capas del transformer | 6 |
| Dropout | 0.1 |
| QKV bias | False |
| Vocabulario | 50.257 tokens (BPE GPT-2, tiktoken) |
| Token EOS/PAD | `<|endoftext|>` (id 50256) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autoregresivo con cabeza de modelado de lenguaje causal y pesos de embedding no compartidos con la cabeza de salida (untied). Cuenta con 6 capas, 384 dimensiones de embedding y 8 cabezas de atencion, con un dropout de 0.1 y sin sesgo en las proyecciones QKV. El tokenizador es el BPE de GPT-2 gestionado mediante tiktoken, con 50.257 tokens de vocabulario, y el token `<|endoftext|>` se emplea como EOS y PAD.

El entrenamiento se realizo sobre el split de entrenamiento del dataset WikiSQL (version `shahrukhkhan/wikisql`) con objetivo de modelado de lenguaje causal (prediccion del siguiente token). Se utilizo el optimizador AdamW con programacion de tasa de aprendizaje coseno con warmup, acumulacion de gradientes, precision mixta automatica (AMP), label smoothing, dropout, parada temprana y guardado del mejor checkpoint. No se menciona en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural, limitada a esquemas de estilo WikiSQL.
- Generacion de texto autoregresiva basica derivada de su entrenamiento como modelo de lenguaje causal.
- Soporte de dos formatos de prompt: uno tipo instruccion (`### Instruction:` / `### SQL:`) y otro base (`Question:` / `SQL:`).
- Procesamiento de esquemas de tabla en el prompt mediante la funcion `generate(question, schema)`.
- Extraccion de la consulta SQL generada a traves del atributo `result.extracted_sql`.
- Capacidad multilingue: unicamente ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Generacion de SQL en entornos con recursos muy limitados: el modelo puede ejecutarse en CPU (`device="cpu"`) gracias a sus ~15 millones de parametros, lo que lo hace viable en portatiles o dispositivos sin GPU para prototipos de text-to-SQL.
- Prototipado academico de pipelines text-to-SQL: sirve como base reproducible para experimentar con arquitecturas decoder-only pequenas sobre WikiSQL, dado que el codigo de entrenamiento esta disponible en un cuaderno de Colab.
- Educacion e investigacion sobre modelos de lenguaje: su tamano reducido permite estudiar el comportamiento de un transformer causal en tareas de traduccion estructurada sin necesidad de infraestructura costosa.
- Integracion en aplicaciones de consulta sobre tablas planas con esquemas simples: para preguntas como "Find all customers from India" sobre tablas con columnas genericas (c0, c1, c2), el modelo puede generar la clausula SQL correspondiente si se cargan los pesos entrenados.
- Filtrado y seleccion en bases de datos de tipo hoja de calculo: el formato WikiSQL cubre operaciones de seleccion, filtrado y agregacion sobre una unica tabla, adecuado para asistentes de consulta sobre datos tabulares simples.
- Generacion de consultas en asistentes de analitica para pequenas bases de datos: con contexto de 512 tokens, puede manejar preguntas y esquemas de tablas de tamano moderado en un unico paso.
- Base para fine-tuning especifico de dominio: al ser un modelo pequeno con licencia MIT, puede reentrenarse sobre esquemas SQL propios partiendo de la arquitectura publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada para SQLGPT-15M con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (el repositorio ocupa 0.4 GB); en FP16 o cuantizacion seria aun menor, aunque no se documentan tipos de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo esta pensado para ejecutarse incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el autor proporciona el paquete `sqlgpt` con `SQLGPT.from_pretrained(...)` y `model.generate(question, schema)`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de SQLGPT-15M que permitan una comparacion cuantitativa. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de text-to-SQL, sin datos de benchmark del modelo evaluado.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| SQLGPT-15M | ~15 M | 512 | MIT | Decoder-only entrenado desde cero en WikiSQL |
| T5-small (fine-tuned text-to-SQL) | ~60 M | 512 | Apache 2.0 | Encoder-decoder |
| StarCoder / CodeLlama (generacion SQL general) | 1-34 B | 4k-16k | Apache 2.0 / Llama | Modelos de codigo de gran escala |
| Picard / seq2seq WikiSQL (referencia academica) | variable | variable | variable | Seq2seq con restricciones |

La comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Los pesos publicados en Hugging Face son iniciales y no entrenados; el modelo no genera SQL utilizable hasta sustituir `pytorch_model.bin` por un checkpoint entrenado.
- Entrenado exclusivamente sobre WikiSQL, por lo que su dominio se limita a esquemas de una sola tabla con columnas genericas y operaciones simples; no cubre JOINs, subconsultas ni esquemas relacionales complejos.
- Longitud de contexto de solo 512 tokens, insuficiente para esquemas de tabla extensos o preguntas con mucho contexto.
- Soporte unicamente de ingles.
- Riesgo de alucinacion y de generar SQL sintacticamente invalido o semanticamente incorrecto, especialmente fuera del dominio WikiSQL.
- No se documentan sesgos especificos, pero al entrenarse sobre WikiSQL puede heredar los sesgos de composicion de dicho dataset.
- Licencia MIT, que permite uso comercial, pero al tratarse de pesos sin entrenar la utilidad practica en produccion es nula sin reentrenamiento.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranjalsaini/SQLGPT-15M
- Dataset WikiSQL utilizado: https://huggingface.co/datasets/shahrukhkhan/wikisql
- Repositorio de pesos: https://huggingface.co/pranjalsaini/SQLGPT-15M/tree/main
- Licencia: https://huggingface.co/pranjalsaini/SQLGPT-15M/blob/main/LICENSE
