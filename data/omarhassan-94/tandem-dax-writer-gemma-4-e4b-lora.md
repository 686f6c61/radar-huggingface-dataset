# OmarHassan-94/tandem-dax-writer-gemma-4-e4b-lora

## Resumen

Tandem DAX writer (Gemma 4 E4B LoRA) es un adaptador LoRA de bajo rango (r=16) entrenado sobre `google/gemma-4-E4B-it` que genera consultas DAX para modelos semánticos de Power BI a partir de una petición estructurada. Lo publica OmarHassan-94 y forma parte del sistema Tandem, una arquitectura de dos agentes en la que un modelo analista descompone e interpreta y este adaptador actúa como "escritor" especializado. El problema que resuelve es la generación fiable de consultas DAX con nombres exactos de tablas, columnas, medidas, filtros, columnas de salida y ordenación, algo para lo que el modelo base falla sistemáticamente (7 % de exactitud de ejecución en AdventureWorks frente al 93 % del adaptador).

El modelo no es un asistente conversacional general: devuelve una única consulta DAX por petición y no planifica ni explica. Su relevancia radica en que valida la estrategia de especialización con LoRA sobre un modelo pequeño de Gemma 4, con datos sintéticos verificados por ejecución real en Microsoft Fabric y con aumento de datos mediante renombrado de esquemas para evitar el memorizado de un único modelo semántico. El adaptador ocupa 0,2 GB en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `google/gemma-4-E4B-it` (transformer decoder-only con adaptador de bajo rango) |
| Parámetros totales | no disponible (el repositorio del adaptador ocupa 0,2 GB; los parámetros del modelo base no se detallan) |
| Parámetros activos | no disponible (no se declara que el modelo base sea MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima vista durante el entrenamiento; la ventana del modelo base no se especifica) |
| Tipos de cuantización | no disponible (entrenado en bf16; no se publican GGUF ni cuantizaciones del adaptador) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Gemma Terms of Use (adaptador derivado de Gemma); el código acompañante es MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, dropout 0, aplicado a todas las capas lineales del modelo base, entrenado en bf16 con tasa de aprendizaje 2e-4 (planificador coseno), 3 épocas, tamaño de lote efectivo 16, longitud máxima 2048 y cálculo de la pérdida únicamente sobre la respuesta. El checkpoint elegido es el de menor pérdida de validación. El formato de entrada es un prompt de sistema (definido en `writer_prompt.py` del repositorio GitHub del autor) seguido de una petición con las claves `request`, `tables`, `columns`, `measures`, `filters`, `output_columns` y `sort`; la salida es una sola consulta DAX.

Los datos son totalmente sintéticos: pares pregunta/DAX generados con un pipeline asistido por LLM sobre el modelo de ventas AdventureWorks y validados contra el modelo semántico real en Microsoft Fabric. Para evitar el memorizado de un esquema, los mismos ejemplos se replicaron con tablas, columnas y medidas renombradas de forma genérica. Cada consulta se ejecuta y su resultado se compara con una respuesta calculada de forma independiente en Python desde las tablas brutas, y solo se conservan los ejemplos coincidentes. El conjunto consta de 2.784 ejemplos de entrenamiento y 108 de validación, y no se publica. Contoso, un segundo modelo semántico nunca usado en entrenamiento, sirve como prueba no vista.

## Capacidades

- Generación de consultas DAX para modelos semánticos de Power BI a partir de una petición estructurada con nombres exactos de esquema.
- Construcción de filtros, selección de columnas de salida y ordenación según las claves de la petición.
- Generalización a esquemas renombrados: responde con los nombres que recibe, no con los de AdventureWorks.
- Transferencia a un modelo semántico no visto (Contoso) con 83 % de exactitud de ejecución tras el ajuste.
- Salida determinista de una sola consulta DAX, sin texto explicativo ni planificación.
- No incluye tool calling, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de consultas en informes de Power BI: un agente analista recibe la pregunta del usuario, la traduce a una petición estructurada con tablas y columnas exactas y este adaptador devuelve la consulta DAX lista para ejecutar, con 93 % de exactitud de ejecución en AdventureWorks con nombres originales.
- Automatización de un pipeline de analítica conversacional (sistema Tandem): el adaptador se despliega como el eslabón "writer" detrás de un planificador que descompone preguntas complejas; vLLM lo sirve con `--enable-lora --lora-modules dax=<repo>` y se invoca una vez por subconsulta.
- Migración entre esquemas con nombres distintos: gracias al entrenamiento con esquemas renombrados (83 % de exactitud), el adaptador puede reescribir consultas para modelos semánticos con nomenclatura genérica renombrada sin reentrenar.
- Validación de modelos semánticos nuevos: aplicar el adaptador a un modelo de otro dominio como primer paso de evaluación, ejecutando las consultas generadas y comparando resultados para medir el desajuste de esquema antes de invertir en datos propios.
- Generación asistida en cuadernos de análisis: integrado con `transformers` + `peft` en entorno local, permite obtener consultas DAX de partida que el analista revisa, útil cuando no hay acceso al servidor de Fabric.
- Análisis de ventas con preguntas simples y precisas: para consultas de un solo filtro y columnas conocidas, el adaptador sustituye al modelo base, que baja al 7 % de acierto y obliga a corrección manual.
- Evaluación de estrategias de ajuste LoRA sobre Gemma 4: el ejemplo sirve como plantilla reproducible (rango 16, alpha 32, 2.784 ejemplos) para equipos que quieran entrenar adaptadores en dominios DSL como DAX, SQL o KQL.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador |
|---|---|---|
| AdventureWorks, nombres originales (exactitud de ejecución) | 7 % | 93 % |
| AdventureWorks, esquemas renombrados (exactitud de ejecución) | 6 % | 83 % |
| Contoso (modelo no visto, exactitud de ejecución) | 19 % | 83 % |

Los datos publicados son exclusivamente de exactitud de ejecución DAX; no se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al ser un adaptador LoRA sobre un modelo base de unos 4.000 millones de parámetros, la carga en bf16 ronda los 8-10 GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; vLLM con carga del adaptador (`--enable-lora --lora-modules dax=<repo>`) está documentado y requiere una GPU con capacidad suficiente para el modelo base.
- GPU de consumo: el modelo base dadas sus dimensiones debería caber en RTX 4090 con cuantización, pero el autor no publica cuantizaciones ni requisitos verificados.
- Opciones de despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`) para scripts y cuadernos; vLLM con soporte LoRA para servir; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en DAX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tandem DAX writer (Gemma 4 E4B LoRA) | no disponible (adaptador 0,2 GB sobre base Gemma 4 E4B) | 2048 en entrenamiento | 93 % / 83 % / 83 % (exactitud de ejecución) | Gemma Terms of Use | Hugging Face |
| `google/gemma-4-E4B-it` (modelo base) | no disponible | no disponible | 7 % / 6 % / 19 % | Gemma Terms of Use | Hugging Face |
| Otros adaptadores DAX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos comparables específicos para generación de DAX de otros autores; la única referencia directamente comparable es el modelo base frente al que se mide la mejora.

## Limitaciones y advertencias

- Pobre rendimiento en tipos de pregunta completamente nuevos: en formas no vistas, el adaptador solo acierta en un pequeño porcentaje de casos en un único intento; conviene simplificar o descomponer la tarea.
- Entrenado en dos modelos semánticos de dominio de ventas (AdventureWorks y renombrados del mismo); otros dominios requieren ejemplos nuevos.
- El modelo puede referenciar columnas inexistentes: siempre hay que validar el DAX generado antes de ejecutarlo en producción.
- No es un modelo conversacional ni un analista autónomo; la model card recomienda explícitamente usarlo como segunda capa detrás de un planificador.
- Idioma limitado al inglés, tanto en entrenamiento como en uso previsto.
- No se publica el conjunto de datos de entrenamiento (2.784 ejemplos sintéticos), lo que impide reproducir la validación.
- Licencia derivada de Gemma Terms of Use: hay que revisar las restricciones de uso comercial de dichos términos; el código acompañante es MIT.
- Repositorio sin descargas ni likes en Hugging Face y actualizado en la misma fecha de creación; no hay evidencia externa de uso en producción.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/OmarHassan-94/tandem-dax-writer-gemma-4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del sistema Tandem: https://github.com/omarhassan-94/analyst-agent
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
