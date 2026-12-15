# Walkowicz/kairos-archeion-1.0-moe-13b-mlx

## Resumen

Kairos Archeion 1.0 MoE 13B (MLX) es una edición nativa para Apple Silicon, distribuida en formato MLX, de un modelo especializado en bases de datos ("Small Database Model") bilingüe inglés / portugués de Brasil. Lo desarrolla el usuario Walkowicz y parte de `IFM/K2-Horizon-7B`, sobre el que se ha realizado un "upcycling" a una arquitectura MoE de 13,08B parámetros totales con 9,00B activos, manteniendo las primeras 18 capas densas (L0-L17) y convirtiendo las capas L18-L35 en bloques MoE con 1 experto compartido y 4 enrutados.

El modelo está orientado a tareas de SQL, PostgreSQL, NoSQL y pgvector, con un reparto equilibrado 50/50 entre inglés y portugués de Brasil. Se exporta en tres precisiones (bf16, 8 bits y 5 bits con grupo de cuantización 64), preservando sin cuantizar todas las normas 1D y las 36 puertas de enrutamiento MoE, lo que busca mantener la paridad numérica frente al modelo en bf16.

Su relevancia radica en ser un ejemplo de modelo compacto y especializado en dominio (bases de datos) con cuantización agresiva pero controlada, pensado para ejecutarse en equipos Apple Silicon mediante MLX. Existe también una edición GGUF/Ollama publicada en otro repositorio del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: L0-L17 densas, L18-L35 MoE (1 experto compartido + 4 enrutados) |
| Parametros totales | 13,08B |
| Parametros activos | 9,00B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits (g=64), 5 bits (g=64); normas 1D y puertas de enrutador sin cuantizar |
| Idiomas soportados | inglés, portugués de Brasil (reparto 50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos parcial: las 18 primeras capas (L0-L17) son densas y las 18 restantes (L18-L35) son capas MoE con un experto compartido y cuatro expertos enrutados por token. Esta configuración "Trailing-18L MoE" permite aumentar la capacidad total (13,08B) manteniendo un coste de cómputo cercano al de un modelo de 9,00B activos.

El modelo se construye mediante "upcycling" del modelo base `IFM/K2-Horizon-7B`, y la model card menciona el uso de Unsloth en el proceso de ajuste. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se ha diseñado para preservar la paridad numérica con la versión bf16: se reportan valores de paridad de 0,999598 para 8 bits (12,94 GiB, RMSE 0,000301) y 0,998379 para 5 bits (8,37 GiB, RMSE 0,001544), manteniendo 109 tensores sin cuantizar (todas las normas y las 36 puertas de enrutamiento MoE).

## Capacidades

- Generación de texto especializada en dominio de bases de datos: SQL, PostgreSQL, NoSQL y pgvector.
- Capacidad bilingüe inglés / portugués de Brasil con reparto equilibrado 50/50.
- Razonamiento y generación de consultas y esquemas de bases de datos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante MLX, con variantes en bf16, 8 bits y 5 bits.

## Casos de uso

- Asistencia en generación de SQL para PostgreSQL: el modelo está especializado en SQL y PostgreSQL, por lo que puede traducir preguntas en lenguaje natural a consultas SQL, explicar planes de consulta o sugerir índices en un asistente integrado en un IDE o en una herramienta de administración de bases de datos.
- Diseño y revisión de esquemas de bases de datos: puede proponer tablas, relaciones y restricciones para proyectos nuevos, o revisar esquemas existentes y señalar problemas de normalización, siempre en el contexto bilingüe inglés / portugués de Brasil.
- Búsqueda vectorial con pgvector: al estar etiquetado para pgvector, es adecuado para generar consultas de búsqueda por similitud, configurar índices vectoriales y ayudar a diseñar pipelines de recuperación semántica sobre PostgreSQL.
- Migración y consultas NoSQL: puede asistir en la conversión de consultas entre modelos relacionales y NoSQL, o en la redacción de consultas para bases de datos no relacionales en proyectos con equipos lusohablantes.
- Atención y soporte técnico en portugués de Brasil: gracias a su reparto 50/50 EN/PT-BR, puede atender consultas técnicas de bases de datos de usuarios brasileños con mayor fidelidad idiomática que modelos predominantemente ingleses.
- Despliegue local en estaciones de trabajo Apple Silicon: la edición MLX con cuantización de 5 bits (8,37 GiB) permite ejecutar el modelo en portátiles Mac con memoria unificada, útil para desarrollo offline de herramientas de bases de datos sin depender de la nube.
- Prototipado de asistentes de datos internos: puede integrarse en herramientas internas de análisis donde se requiera privacidad de datos y no sea viable enviar información a servicios externos.

## Benchmarks y rendimiento

La model card reporta métricas de paridad de cuantización y una evaluación propia ("Real-World 40 Suite"), pero no benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Metrica | Valor |
|---|---|
| Paridad 8 bits MLX | 0,999598 (12,94 GiB, RMSE 0,000301) |
| Paridad 5 bits MLX | 0,998379 (8,37 GiB, RMSE 0,001544) |
| Real-World 40 Suite | 88,9% |
| Real-World 40 Suite (Q5_K_M) | 82,1% |
| Real-World 40 Suite (PT-BR) | 91,8% |
| Tensores protegidos sin cuantizar | 109 (todas las normas + 36 puertas de enrutamiento MoE) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 12,94 GiB para la variante de 8 bits y 8,37 GiB para la de 5 bits, según los datos de la model card. La variante bf16 no tiene tamaño reportado explícitamente, aunque el repositorio ocupa 49,1 GB en total.
- GPU recomendadas: el modelo está diseñado para Apple Silicon mediante MLX; no se especifican GPU NVIDIA recomendadas.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (la variante de 5 bits cabe en configuraciones de 16 GB o superiores, según el tamaño reportado).
- Opciones de despliegue: MLX (librería nativa); existe una edición GGUF/Ollama en `Walkowicz/kairos-archeion-1.0-moe-13b` para otros entornos.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `IFM/K2-Horizon-7B` es el punto de partida del upcycling, pero no se han publicado métricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kairos Archeion 1.0 MoE 13B (MLX) | 13,08B totales / 9,00B activos | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Kairos Archeion 1.0 MoE 13B (GGUF/Ollama) | 13,08B totales / 9,00B activos | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| IFM/K2-Horizon-7B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo bilingüe EN/PT-BR, el rendimiento puede degradarse en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir consultas SQL o esquemas incorrectos; se recomienda validación humana en entornos de producción.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide evaluar su idoneidad para esquemas o conversaciones extensas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft; conviene revisar las condiciones del modelo base `IFM/K2-Horizon-7B`.
- Caveats para producción: el modelo es una edición MLX orientada a Apple Silicon; para otros entornos debe usarse la edición GGUF/Ollama. La cuantización de 5 bits reduce la paridad numérica (0,998379) y el rendimiento en la suite propia (82,1% frente a 88,9%), por lo que conviene evaluar la precisión adecuada según la tarea.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx
- Edición GGUF / Ollama: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx/blob/main/BENCHMARK.md
- DATASET_CARD.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx/blob/main/DATASET_CARD.md
