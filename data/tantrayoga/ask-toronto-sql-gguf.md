# tantrayoga/ask-toronto-sql-gguf

## Resumen

Ask Toronto SQL (GGUF) es un ajuste fino mediante LoRA de Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario tantrayoga, orientado a la traduccion de preguntas en lenguaje natural sobre datos abiertos de la ciudad de Toronto (2025) a una unica consulta SQLite. El modelo tambien puede responder `ABSTAIN` cuando la base de datos no puede responder a la pregunta planteada. Se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (940 MiB), generado con llama.cpp.

El modelo es un caso de uso muy especializado: solo funciona correctamente con el prompt exacto y la base de datos con los que fue entrenado, ya que el mensaje de sistema contiene el esquema de Ask Toronto y la ventana temporal de datos. No es un modelo generalista de text-to-SQL, sino un artefacto reproducible de un proyecto concreto (repositorio ask-toronto en GitHub) que incluye el prompt, la construccion de la base de datos y la evaluacion.

Su relevancia es limitada fuera de ese contexto: se trata de un experimento de ajuste fino pequeno (1.5B parametros) con resultados modestos en exactitud de ejecucion (0.550 en Q4_K_M sobre 527 preguntas de test) y problemas documentados de calibracion de confianza y abstencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `ask-toronto-s1-q4_k_m.gguf`, 940 MiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros especializado en codigo, y se ajusta mediante LoRA para la tarea concreta de generar una unica consulta SQLite a partir de preguntas sobre datos abiertos de Toronto 2025. El adaptador LoRA se fusiona con el modelo base y el resultado se cuantiza a Q4_K_M con llama.cpp (commit `0c1e570`). Se trata de la semilla 1 de dos ejecuciones de entrenamiento.

Las preguntas de entrenamiento se generaron a partir de City of Toronto Open Data bajo la Open Government Licence – Toronto. El modelo requiere el prompt exacto y la base de datos originales (el mensaje de sistema incluye el esquema y la ventana de datos) para funcionar segun lo disenado. No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural sobre el esquema Ask Toronto (datos abiertos de Toronto 2025).
- Capacidad de responder `ABSTAIN` cuando la pregunta no puede responderse con la base de datos.
- Salida limitada a una unica consulta SQL por peticion.
- Soporte conversacional segun los tags del repo (`conversational`), aunque el caso de uso real es de un solo turno con prompt fijo.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Consultas exploratorias sobre datos abiertos de Toronto: el modelo traduce preguntas en lenguaje natural a SQLite sobre el esquema Ask Toronto, permitiendo a analistas no tecnicos interrogar la base de datos sin escribir SQL.
- Evaluacion de tecnicas de abstencion en text-to-SQL: el modelo incorpora la salida `ABSTAIN` y metricas de AUROC de abstencion (0.902 en Q4_K_M), lo que lo hace util como banco de pruebas para estudiar cuando un modelo debe rechazar una pregunta.
- Reproduccion de experimentos de ajuste fino LoRA: el repo incluye prompt, construccion de base de datos y evaluacion, sirviendo como referencia reproducible para comparar variantes F16 frente a Q4_K_M.
- Integracion en pipelines ligeros de consulta local: al ser un GGUF de 940 MiB ejecutable con llama.cpp, puede desplegarse en entornos con recursos muy limitados para consultas sobre el dataset de Toronto.
- Estudio de calibracion de confianza: los resultados documentados (ECE de 0.435 en Q4_K_M, confianza media de 0.986 frente a 59% de exactitud en F16) lo convierten en un caso de analisis de calibracion y recalibracion.
- Docencia y formacion en text-to-SQL: por su tamano reducido y su dominio acotado, es adecuado para demostrar el flujo completo de generacion de datos, ajuste LoRA, cuantizacion y evaluacion de ejecucion.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (527 preguntas, 144 sin respuesta posible):

| Variante | Exactitud de ejecucion | AUROC de abstencion | ECE (10 bins) |
|---|---|---|---|
| F16 | 0.594 [0.550, 0.636] | 0.912 | 0.393 |
| Q4_K_M (este fichero) | 0.550 [0.509, 0.590] | 0.902 | 0.435 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para el fichero Q4_K_M de 940 MiB, mas el overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en equipos integrados.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ask Toronto SQL (este) | 1.5B | No disponible | Text-to-SQL especializado en Toronto 2025 | Apache-2.0 | GGUF Q4_K_M |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | No disponible en la informacion | Modelo base generalista de codigo | Apache-2.0 | Multiples formatos |
| Otros modelos text-to-SQL de ~1.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el prompt exacto y la base de datos con los que fue entrenado; fuera de ese contexto su utilidad es nula.
- Exactitud de ejecucion moderada: 0.550 en Q4_K_M (0.594 en F16) sobre el test reservado.
- Confianza mal calibrada antes de recalibrar: confianza media de 0.986 frente a 59% de exactitud en F16; ECE de 0.435 en Q4_K_M.
- El modelo nunca se abstuvo ante distritos inexistentes durante el test, y a veces rechaza preguntas sencillas sobre estaciones que si podria responder.
- La cuantizacion Q4_K_M degrada la exactitud respecto a F16 (de 0.594 a 0.550) y empeora el ECE (de 0.393 a 0.435).
- Idioma limitado a ingles.
- Las preguntas de entrenamiento se generaron a partir de City of Toronto Open Data bajo la Open Government Licence – Toronto; conviene revisar los terminos de esa licencia para usos derivados.
- El modelo base es Apache-2.0, por lo que la licencia del ajuste es Apache-2.0, pero el uso comercial del modelo entrenado con datos de Toronto puede estar sujeto a la licencia de los datos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tantrayoga/ask-toronto-sql-gguf
- Repositorio del proyecto (prompt, base de datos y evaluacion): https://github.com/Tantrayoga/ask-toronto
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
