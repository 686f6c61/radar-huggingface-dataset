# pranjalsaini/SQLGPT-10M

## Resumen

SQLGPT-10M es un modelo de lenguaje decoder-only de tipo GPT, entrenado desde cero por el desarrollador pranjalsaini para la tarea de text-to-SQL, es decir, convertir preguntas en lenguaje natural en consultas SQL. El modelo se ha entrenado especificamente sobre el conjunto de datos WikiSQL y esta disenado para funcionar con esquemas de tabla de estilo WikiSQL, lo que lo hace adecuado para prototipos de generacion de consultas sobre estructuras tabulares sencillas.

Arquitectonicamente es un transformer causal de pequeno tamano: 6 capas, dimension de embedding de 288, 6 cabezas de atencion y una longitud de contexto de 512 tokens. Utiliza el tokenizador BPE de GPT-2 (tiktoken) con un vocabulario de 50.257 tokens. Aunque el nombre comercial sugiere 10M de parametros, el modelo card no declara el numero exacto de parametros totales; por la configuracion indicada (6 capas, dim 288) el orden de magnitud es de decenas de millones de parametros, no disponible con precision.

Un dato critico para evaluar su utilidad practica: la publicacion en Hugging Face contiene la arquitectura, la configuracion, el tokenizador y los pesos iniciales sin entrenar. Los checkpoints entrenados del cuaderno de Colab no se incluyen en el repositorio. Por tanto, el modelo tal como se descarga no genera SQL utilizable sin un entrenamiento previo por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM head, untied) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | pytorch_model.bin (PyTorch); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only autoregresivo con cabeza de modelado de lenguaje causal no atada (untied) a los embeddings de entrada. La configuracion concreta es: 6 capas, dimension de embedding de 288, 6 cabezas de atencion, dropout de 0,1 y sin sesgo en las proyecciones QKV. El tokenizador es el BPE de GPT-2 via tiktoken, con el token `<|endoftext|>` (id 50256) reutilizado como EOS y PAD.

El entrenamiento declarado se realizo sobre el split de entrenamiento de WikiSQL (version `shahrukhkhan/wikisql`) con objetivo de modelado de lenguaje causal (prediccion del siguiente token). Se empleo el optimizador AdamW con programacion de learning rate coseno con warmup, acumulacion de gradientes, precision mixta (AMP), label smoothing, dropout, early stopping y guardado del mejor checkpoint. No se menciona RLHF, DPO ni ajuste por instrucciones propiamente dicho, aunque la model card propone un formato de prompt con etiquetas de instruccion y bloque `### SQL:`. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de WikiSQL.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural, limitada a esquemas de estilo WikiSQL (tablas con columnas genericas tipo `c0`, `c1`, `c2`).
- Formato de prompt con instruccion (`### Instruction:` / `### SQL:`) y formato base (`Question:` / `SQL:`).
- Generacion autoregresiva de texto con tokenizacion BPE de GPT-2.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- Soporte multilingue limitado al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- La API de uso (`sqlgpt.SQLGPT`) permite pasar la pregunta y el esquema y devuelve un campo `extracted_sql`.

## Casos de uso

- Prototipado academico de text-to-SQL: el modelo sirve como base para experimentar con generacion de consultas sobre esquemas WikiSQL en entornos de investigacion, siempre que se entrene previamente con los checkpoints no incluidos.
- Generacion de consultas en asistentes de analitica interna: para preguntas sencillas sobre tablas planas con columnas genericas, el modelo puede producir SQL basico tras el entrenamiento, integrado en una capa de validacion y ejecucion controlada.
- Ensenanza y demostraciones de arquitecturas GPT: por su tamano reducido y su codigo de carga sencillo, es util para ilustrar el flujo completo de un modelo causal de generacion de SQL en cursos y talleres.
- Filtrado y sugerencia de consultas en herramientas de BI: como generador de borradores de SQL que un analista revisa antes de ejecutar, reduciendo el tiempo de escritura en consultas repetitivas.
- Benchmarking de pipelines de entrenamiento: sirve como caso de prueba para validar cuadernos de entrenamiento (AdamW, AMP, early stopping) sobre un dataset tabular concreto.
- Base para fine-tuning posterior: al ser un modelo pequeno con licencia MIT, puede adaptarse a dominios especificos de esquemas tabulares con recursos de computo modestos.

## Benchmarks y rendimiento

El model-index declarado por el autor no incluye resultados:

| Modelo | Resultados |
|---|---|
| SQLGPT-10M | sin resultados declarados |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,3 GB) y la configuracion (6 capas, dim 288), la inferencia en CPU es viable y en GPU el consumo seria muy bajo (del orden de cientos de MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el modelo card solo documenta la libreria propia `sqlgpt` (`SQLGPT.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no distribuirse en GGUF no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SQLGPT-10M | no disponible (orden de decenas de millones) | 512 | Text-to-SQL WikiSQL, decoder-only | MIT | Solo pesos iniciales sin entrenar |
| T5-small (fine-tuned en WikiSQL) | ~60M | 512 | Seq2seq text-to-SQL | Apache 2.0 | Checkpoints entrenados publicos |
| BART-base (fine-tuned en WikiSQL) | ~140M | 1024 | Seq2seq text-to-SQL | MIT | Checkpoints entrenados publicos |
| Modelos GPT-2 pequenos fine-tuned en SQL | ~124M | 1024 | Decoder-only text-to-SQL | MIT | Segun repositorio |

La comparativa se limita a familias conocidas de tamano y tarea similares; no se dispone de datos de rendimiento de SQLGPT-10M para contrastar metricas.

## Limitaciones y advertencias

- Los pesos publicados en Hugging Face son iniciales y no entrenados; el modelo no genera SQL utilizable sin sustituir `pytorch_model.bin` por un checkpoint entrenado.
- Entrenado exclusivamente sobre WikiSQL, por lo que su dominio se restringe a esquemas tabulares simples con columnas genericas; no cubre SQL complejo (joins, subconsultas, agregaciones avanzadas) fuera de ese formato.
- Solo soporta ingles; no hay capacidades multilingues.
- Ventana de contexto de 512 tokens, insuficiente para esquemas de tabla grandes o dialogos multi-turno.
- Riesgo de alucinacion en la generacion de nombres de columna o valores fuera del esquema, sin mecanismo de validacion incorporado.
- No se han publicado evaluaciones de sesgo ni de robustez.
- Licencia MIT: permite uso comercial, pero el usuario asume la responsabilidad de entrenar y validar el modelo antes de usarlo en produccion.
- El nombre "10M" no se corresponde necesariamente con el numero real de parametros; el dato no esta declarado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/SQLGPT-10M
- Dataset WikiSQL usado: https://huggingface.co/datasets/shahrukhkhan/wikisql
- Repositorio de pesos: https://huggingface.co/pranjalsaini/SQLGPT-10M/tree/main
- Licencia: https://huggingface.co/pranjalsaini/SQLGPT-10M/blob/main/LICENSE
