# tablinum/Moon-Beam-8B-A1B-Preview

## Resumen

Moon-Beam 8B-A1B-Preview es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por tablinum y afinado a partir del modelo base inclusionAI/Ling-3.0-tiny. Cuenta con aproximadamente 8.000 millones de parametros totales y alrededor de 1.000 millones de parametros activos por token, con una ventana de contexto de 131.072 tokens. Su propuesta principal es responder a partir de pasajes suministrados por una biblioteca buscable externa ("engram"), lo que multiplica su precision en preguntas factuales.

El modelo esta orientado a generacion de texto en ingles, con soporte de modo de razonamiento (thinking) activado por defecto, capacidades de tool calling y un flujo de evaluacion especifico frente a su modelo base. Su relevancia actual radica en que demuestra como un modelo de 8B con inferencia eficiente (1B activo) puede superar a su base en pruebas de razonamiento y matematicas, y mejorar de forma muy marcada en tareas de conocimiento factual cuando se le asiste con un sistema de recuperacion.

La version publicada son los pesos completos en BF16 (tamano del repositorio: 16,4 GB), pensada para servirse con vLLM, SGLang o Transformers, o para fine-tuning. Para ejecucion local sencilla, el autor recomienda la build GGUF del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre familia bailing_hybrid; requiere custom_code |
| Parametros totales | ~8B |
| Parametros activos | ~1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor ofrece una build GGUF (no se especifican los tipos exactos de cuantizacion en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Libreria | transformers (>= 4.57, trust_remote_code) |
| Modo thinking | Activado por defecto; desactivable via enable_thinking=False |

## Arquitectura y entrenamiento

Moon-Beam 1 es un MoE que combina los 8B parametros totales con aproximadamente 1B activo por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La arquitectura se apoya en la familia bailing_hybrid de su modelo base Ling-3.0-tiny y requiere codigo personalizado incluido en el propio repositorio, por lo que es obligatorio usar trust_remote_code. El modelo incorpora un modo de pensamiento (etiquetas think) activado por defecto y desactivable mediante parametros de la plantilla de chat o de la API.

La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles. Lo que si se documenta es el enfoque de evaluacion con "biblioteca" externa: el modelo esta disenado para responder a partir de pasajes que un sistema de recuperacion (el proyecto terrabeam) le entrega, lo que actua como una forma de aumento de contexto por recuperacion y hace que su rendimiento factual dependa fuertemente de que esa biblioteca este abierta o cerrada. El autor publica tambien resultados frente a su base en 11 pruebas de razonamiento y matematicas, en los que el modelo afinado supera a Ling-3.0-tiny.

## Capacidades

- Generacion de texto en ingles con contexto largo de hasta 131.072 tokens.
- Razonamiento en modo thinking (etiquetas think) activado por defecto, desactivable.
- Matematicas: evaluado en GSM8K, MATH-500, AIME 2024/2025/2026, HMMT y IMO-AnswerBench.
- Razonamiento cientifico y de dominio: GPQA Diamond.
- Tool calling y function calling.
- Integracion con un sistema de recuperacion ("biblioteca" o engram) para responder con pasajes externos.
- Capacidad de seguir la plantilla de chat con moderacion de muestreo recomendada (temperature 1.0, top_p 0.95, top_k 20).
- Soporte de fine-tuning al publicarse los pesos completos en BF16.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto puede mantener conversaciones multi-turno extensas con historial y documentos largos, y el modo de razonamiento mejora la coherencia de respuestas compuestas.
- Preguntas factuales con recuperacion: integrado con la biblioteca de tablinum (o un sistema RAG propio) mejora drasticamente la precision en preguntas factuales; en SimpleQA paso de 30 a 601 respuestas correctas sobre 1.000 al abrir la biblioteca.
- Generacion de codigo asistida con tool calling: puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan funciones y verifican resultados paso a paso.
- Tutoria y resolucion de problemas matematicos: su rendimiento en GSM8K y MATH-500 (98,10% y 86,00%) lo hace adecuado para asistentes educativos que explican procedimientos.
- Busqueda documental y QA sobre corpus internos: se puede conectar a una base de conocimiento propia y usar el modelo para sintetizar respuestas con citas a los pasajes recuperados.
- Analisis de documentos largos: con ventana de 131K tokens es viable procesar informes extensos, contratos o transcripciones sin fragmentar en exceso.
- Despliegue eficiente en produccion: al activar solo ~1B parametros por token, resulta adecuado para entornos con restricciones de coste o latencia, servido con vLLM o SGLang.

## Benchmarks y rendimiento

En pruebas de razonamiento y matematicas sin biblioteca, frente a su modelo base Ling-3.0-tiny:

| Test | Preguntas | Ling-3.0-tiny | Moon-Beam 1 |
|---|---:|---:|---:|
| GSM8K-Platinum | 1.209 | 97,77% | 98,10% |
| GSM8K | 1.319 | 94,92% | 95,53% |
| MATH-500 | 500 | 84,40% | 86,00% |
| AIME 2024 | 30 x 8 intentos | 65,00% | 72,08% |
| AIME 2026 | 30 x 8 intentos | 51,67% | 60,83% |
| AIME 2025 | 30 x 8 intentos | 53,33% | 55,00% |
| GPQA Diamond | 198 x 4 intentos | 50,51% | 54,17% |
| HMMT Feb 2025 | 30 x 8 intentos | 42,92% | 52,92% |
| HMMT Feb 2026 | 33 x 8 intentos | 28,03% | 31,82% |
| IMO-AnswerBench | 400 | 15,25% | 18,75% |

En pruebas con la biblioteca de recuperacion abierta frente a cerrada, segun la model card:

| Prueba | Biblioteca cerrada | Biblioteca abierta |
|---|---:|---:|
| SimpleQA (1.000 preguntas) | 30 | 601 |
| EngramBench (503 preguntas) | 12,1% | 86,5% |
| AA-Omniscience (200 preguntas) | 10,5% | 28,0% |

La model card menciona una tabla adicional de resultados en la build GGUF con thinking desactivado y con detalle de lo que busco cada test, cuyos valores no estan recogidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos completos BF16 de 16,4 GB en disco; con el estado de KV para 131K tokens se incrementa notablemente el consumo, no cuantificado en la informacion disponible.
- GPU recomendadas: no se especifican por el autor. Por el tamano de pesos BF16, una GPU con 24 GB o mas (por ejemplo, RTX 4090, A100 40/80 GB, H100) permite cargar los pesos; las necesidades reales dependen del contexto y de cuantizacion.
- Caben consumer GPU: si, con cuantizacion GGUF en GPUs de gama alta consumer; los requisitos exactos de la build GGUF no se detallan en la informacion disponible.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 131072`), SGLang, Transformers (>= 4.57) y la build GGUF con el CLI terrabeam (`terrabeam run tablinum/Moon-Beam-8B-A1B-GGUF`). Existe un proxy `terrabeam proxy` para inyectar la biblioteca en las peticiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Moon-Beam 8B-A1B-Preview | ~8B | ~1B | 131.072 | MIT | Hugging Face (safetensors y GGUF) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su modelo base, Moon-Beam 1 mejora en las 11 pruebas de razonamiento y matematicas documentadas (por ejemplo, +7,08 puntos en AIME 2024 y +10 puntos en HMMT Feb 2025) y anade el flujo de evaluacion con biblioteca de recuperacion. No se han facilitado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento factual depende en gran medida de la biblioteca de recuperacion: en SimpleQA la precision cae de 601/1.000 con biblioteca abierta a 30/1.000 con biblioteca cerrada.
- Soporte multilingue limitado al ingles segun los metadatos y la model card.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente cuando la biblioteca esta cerrada o la pregunta no esta cubierta por los pasajes.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Requiere trust_remote_code y codigo personalizado (bailing_hybrid), lo que implica revisar el codigo antes de ejecutarlo en entornos sensibles.
- Licencia MIT, con uso comercial permitido; no obstante, la build GGUF y el proxy terrabeam tienen su propio flujo y dependencias externas (instalacion via curl o PowerShell) que conviene auditar.
- La descarga por defecto de la biblioteca asciende a 6,6 GB; la de Wikipedia es un paquete adicional de 33,6 GB que no se incluye por defecto.
- No se han publicado datos de latencia, throughput ni de requisitos de hardware especificos; se recomienda medir en el entorno de despliegue antes de ponerlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-Preview
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Dataset de la biblioteca: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados graduados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluacion (engram_eval.py): https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Proyecto terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release terrabeam: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
