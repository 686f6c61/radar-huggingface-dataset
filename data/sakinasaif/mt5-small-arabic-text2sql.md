# SakinaSaif/mt5-small-arabic-text2sql

## Resumen

`SakinaSaif/mt5-small-arabic-text2sql` es un modelo de generacion de texto especializado en traduccion de preguntas en arabe a consultas SQL sobre un esquema SQLite concreto de base de datos universitaria. Lo desarrolla la usuaria SakinaSaif como proyecto practico de la asignatura de procesamiento de lenguaje natural, y parte del modelo base `google/mt5-small` (300 millones de parametros, arquitectura encoder-decoder tipo T5 multilingue) afinado sobre el dataset propio `SakinaSaif/arabic-text2sql-university`.

El modelo resuelve una tarea acotada: dada una pregunta en arabe sobre las tablas `students`, `courses` y `enrollments`, genera la sentencia SQL equivalente. Su relevancia es limitada pero ilustrativa: demuestra que un modelo seq2seq pequeno puede alcanzar un 91,05 % de exactitud de ejecucion en un dominio cerrado y con datos generados por plantillas, aunque cae al 40 % cuando se enfrenta a reformulaciones coloquiales no vistas durante el entrenamiento.

Se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 2,4 GB, y esta pensado para inferencia local en CPU o GPU modesta mediante la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, variante de T5) |
| Parametros totales | 300.176.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5-small de Google: un transformer encoder-decoder con mecanismo de atencion completo (no lineal ni SSM) y vocabulario SentencePiece compartido para multiples idiomas. El fine-tuning se realizo con la clase `AutoModelForSeq2SeqLM` de `transformers`, lo que confirma el uso de la cabeza seq2seq estandar de mT5 para generar la secuencia SQL token a token.

Los datos de entrenamiento provienen del dataset `SakinaSaif/arabic-text2sql-university`, con 1.485 ejemplos de entrenamiento, 184 de validacion y 190 de test, divididos por consulta SQL de modo que todas las parafrasis de una misma consulta caen en el mismo split. El entrenamiento se ejecuto durante 6 epocas en CPU, con learning rate de 5e-4, batch size de 16 y precision fp32. La perdida de validacion descendio de 0,1898 en la primera epoca a 0,0090 en la sexta, sin que la model card mencione tecnicas de RLHF, DPO ni decodificacion especulativa. Los datos son generados por plantillas y completamente sinteticos.

## Capacidades

- Generacion de consultas SQL (dialecto SQLite) a partir de preguntas en arabe.
- Traduccion de lenguaje natural a lenguaje de consulta sobre un esquema fijo de tres tablas: `students`, `courses` y `enrollments`.
- Generacion de texto seq2seq generica, heredada del modelo base mT5-small.
- Soporte de decodificacion con busqueda por haces (`num_beams=4` en el ejemplo de la model card).
- Capacidad multilingue residual del modelo base mT5, aunque el fine-tuning solo cubre arabe.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Asistente de consultas para una base de datos universitaria de demostracion: el modelo traduce preguntas en arabe como "cuantos estudiantes hay en la especialidad de ciencias de la computacion" a `SELECT COUNT(*) FROM students WHERE major = 'علوم الحاسب';`, util en prototipos docentes o portales internos con esquema fijo.
- Generacion de SQL en pipelines de analitica educativa: integrado en un backend que reciba preguntas de usuarios no tecnicos en arabe y devuelva resultados de consulta sobre las tablas de estudiantes, cursos y matriculas.
- Material didactico para asignaturas de NLP: sirve como ejemplo reproducible de fine-tuning seq2seq sobre mT5-small con un dataset propio y evaluacion por exactitud de ejecucion.
- Evaluacion de tecnicas de text-to-SQL en arabe: el modelo y su dataset permiten comparar estrategias de preprocesado, aumento de datos o decodificacion restringida en un entorno controlado.
- Base para fine-tuning adicional: al estar bajo Apache 2.0 y en safetensors, puede reentrenarse sobre otros esquemas SQLite con la misma receta (6 epocas, lr 5e-4, batch 16).
- Prototipo de interfaz conversacional en arabe para consulta de datos: combinado con un ejecutor SQLite y una capa de validacion de consultas, permite responder preguntas factuales sobre el dominio universitario sin exponer SQL al usuario final.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Numero de preguntas | Execution Accuracy | Exact Match |
|---|---|---|---|
| Test (consultas no vistas en entrenamiento) | 190 | 91,05 % | 91,05 % |
| Preguntas nuevas con formulaciones coloquiales o distintas de las plantillas | 15 | 40,00 % | 40,00 % |

Los resultados proceden del `model-index` de la model card y estan marcados como no verificados (`verified: false`). La metrica de Execution Accuracy compara los resultados de ejecutar la consulta generada y la consulta de referencia sobre la base de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los 300 millones de parametros, mas el overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; el propio autor entreno en CPU. Cualquier RTX 3060, RTX 4090, A100 o H100 ejecuta la inferencia sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo usado en la model card), exportacion a ONNX o TorchScript, y conversion a GGUF para `llama.cpp` u Ollama si se desea, aunque no se documenta soporte oficial para estas ultimas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakinaSaif/mt5-small-arabic-text2sql | 300 M | no disponible | Text-to-SQL en arabe (esquema SQLite fijo) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M | no disponible | Generacion de texto multilingue generica | Apache 2.0 | Hugging Face |
| google/mt5-base | 580 M | no disponible | Generacion de texto multilingue generica | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL genericos (p. ej. basados en codigo) | variable | variable | Text-to-SQL multiesquema | variable | no disponible en esta ficha |

La comparativa directa con otros modelos text-to-SQL en arabe no esta disponible en la informacion proporcionada. Frente a `google/mt5-small`, este modelo anade la especializacion en un esquema concreto a cambio de perder generalidad; frente a `google/mt5-base`, sacrifica capacidad para mantenerse en un tamano de 300 millones de parametros.

## Limitaciones y advertencias

- El modelo solo conoce un esquema de base de datos: las tablas `students`, `courses` y `enrollments` de SQLite. No funciona sobre otras bases de datos.
- Los datos de entrenamiento son generados por plantillas y completamente sinteticos, lo que explica la caida de exactitud al 40 % con formulaciones coloquiales no vistas.
- Riesgo alto de alucinacion fuera del dominio: al estar afinado sobre un esquema fijo, puede generar SQL sintacticamente valido pero incorrecto para preguntas ajenas al dominio.
- No hay datos publicados sobre sesgos, longitud de contexto efectiva ni comportamiento en idiomas distintos del arabe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido validado en produccion y las metricas declaradas no estan verificadas.
- La exactitud de ejecucion del 91,05 % se obtuvo sobre consultas derivadas de las mismas plantillas de entrenamiento; no debe extrapolarse a preguntas reales de usuarios.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos multi-paso complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql
- Dataset de entrenamiento: https://huggingface.co/datasets/SakinaSaif/arabic-text2sql-university
- Modelo base: https://huggingface.co/google/mt5-small
