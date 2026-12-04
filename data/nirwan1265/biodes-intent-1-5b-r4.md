# nirwan1265/biodes-intent-1.5b-r4

## Resumen

biodes-intent-1.5b-r4 es un modelo de lenguaje especializado desarrollado por el usuario nirwan1265, construido como un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-1.5B-Instruct. Su función concreta es leer la descripción de un experimento redactada por un investigador y devolver, en formato JSON, la intención estadística del análisis: el objetivo (efecto de tratamiento, interacción, curso temporal, supervivencia, asociación, mapeo de QTL, etc.), los factores implicados y sus roles, la variable respuesta y los elementos que faltan en la descripción.

Forma parte de la suite Biodes / Simitall / Bioana (repositorio BioCore) y actúa como el módulo de lectura de intención de Biodes, una herramienta de ayuda al diseño experimental en biología. No es un modelo de propósito general: está entrenado sobre preguntas extraídas de secciones de métodos publicadas y pares mínimos generados, etiquetados por un modelo profesor de mayor tamaño y validados con reglas.

Con 1.543.714.304 parámetros y licencia Apache 2.0, el modelo se distribuye en safetensors y en un GGUF cuantizado q8_0 de 1,65 GB, lo que permite ejecutarlo en CPU con llama.cpp. Su relevancia radica en la especialización estrecha: convierte lenguaje natural de dominio biológico en una estructura JSON consumible por un motor de razonamiento estadístico, con un contexto de 4096 tokens en la configuración de despliegue indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de despliegue indicada en la model card) |
| Tipos de cuantizacion | GGUF q8_0 (1,65 GB); safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 4,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct y añade un adaptador LoRA entrenado específicamente para la tarea de lectura de intención experimental. El entrenamiento se realizó sobre preguntas procedentes de secciones de métodos de artículos publicados y sobre pares mínimos generados, con etiquetas producidas por un modelo profesor de mayor tamaño y verificadas mediante reglas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovación principal no es arquitectónica sino de especialización y de integración: el modelo se acompaña de un fichero prompt.json que contiene las instrucciones de sistema exactas (versión v4), el esquema JSON y los ajustes de decodificación. El flujo previsto es enviar la pregunta del investigador como mensaje de usuario, fijar temperature a 0 y restringir la salida al esquema mediante response_format con json_schema. La decodificación es determinista y estructurada, lo que encaja con un uso como componente de un pipeline mayor que valida cada respuesta contra el diseño y recurre a reglas como respaldo.

## Capacidades

- Extracción de la intención estadística de una descripción experimental y devolución en JSON estructurado.
- Identificación del objetivo de análisis: efecto de tratamiento, interacción, curso temporal, supervivencia, asociación, mapeo de QTL, entre otros.
- Detección de los factores del objetivo y asignación de roles a cada uno.
- Identificación de la variable respuesta.
- Señalización de información ausente o incompleta en la descripción del experimento.
- Salida restringida a un esquema JSON mediante json_schema, con decodificación determinista a temperature 0.
- Ejecución en CPU mediante llama.cpp y servicio compatible con la API de chat completions.
- Capacidad conversacional heredada del modelo base, aunque orientada a la tarea de lectura de intención.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Lectura de intención en pipelines de diseño experimental: el modelo recibe la descripción del investigador y devuelve el objetivo de análisis y los factores en JSON, que un motor posterior usa para seleccionar el método estadístico adecuado. Es adecuado por su salida estructurada y determinista.
- Asistente de revisión de métodos: integrado en una herramienta que procesa secciones de métodos de artículos, extrae la intención analítica de cada experimento para catalogarla o compararla entre publicaciones.
- Detección de información faltante antes del análisis: el modelo señala qué elementos del diseño no se han especificado, lo que permite al investigador completar la descripción antes de lanzar el análisis estadístico.
- Clasificación de factores y roles en estudios biológicos: asignación automática de qué variables actúan como tratamiento, bloque, covariable o respuesta, útil para generar la especificación del modelo de forma semiautomática.
- Preprocesado en herramientas de gestión de experimentos: conversión de descripciones en lenguaje natural a registros JSON normalizados que alimentan bases de datos de estudios o sistemas LIMS.
- Despliegue ligero en entornos con recursos limitados: al caber en CPU con el GGUF q8_0 de 1,65 GB, puede ejecutarse en servidores sin GPU o en estaciones de trabajo de laboratorio para dar servicio a la suite Biodes.
- Filtrado y triaje de consultas: uso como primer paso que descarta o enruta descripciones que no corresponden a un diseño experimental analizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las puntuaciones y a los datos de entrenamiento al fichero intent/README.md del repositorio Biodes, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con el GGUF q8_0 de 1,65 GB el modelo cabe holgadamente en memoria de sistemas sin GPU dedicada.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con al menos unos pocos GB de memoria libre puede alojarlo, aunque no se documentan cifras de VRAM.
- Cabe en GPU consumer: sí, por el tamaño del modelo (1,5B parámetros) y del GGUF q8_0; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp mediante llama-server con `-c 4096`; servicio compatible con `/v1/chat/completions` y `response_format` con `json_schema`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biodes-intent-1.5b-r4 | 1,54B | 4096 (despliegue) | Lectura de intencion experimental en biologia | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | No disponible en la informacion | Proposito general, instrucciones | Apache 2.0 | Hugging Face |
| Modelos comparables de lectura de intencion | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen2.5-1.5B-Instruct es la referencia directa: misma arquitectura y tamaño, pero sin la especialización en lectura de intención ni el esquema JSON asociado. No se dispone de información sobre otros modelos especializados equivalentes para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Es una ayuda a la planificación, no un estadístico: la propia model card indica que Biodes valida cada respuesta contra el diseño y recurre a reglas como respaldo, por lo que no debe usarse como única fuente de decisión.
- Riesgo de alucinación: al generar JSON estructurado sobre descripciones ambiguas, puede inferir factores, roles o variables respuesta no presentes en el texto; la validación por reglas y el esquema no eliminan este riesgo.
- Limitación de idioma: solo se declara soporte de inglés; las descripciones en castellano u otros idiomas no están cubiertas.
- Contexto limitado a 4096 tokens en la configuración de despliegue indicada, lo que restringe la longitud de las descripciones procesables.
- Especialización estrecha: no es un modelo de propósito general y su utilidad fuera de la lectura de intención experimental en biología no está documentada.
- Sin datos de evaluación publicados en la información disponible: no hay benchmarks que permitan estimar su precisión frente a alternativas.
- Adopción nula registrada (0 descargas, 0 likes) y creación reciente, lo que implica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct, también Apache 2.0.
- Dependencia de un prompt y esquema concretos (prompt.json v4): cambios en el esquema o en las instrucciones de sistema pueden degradar la calidad de la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirwan1265/biodes-intent-1.5b-r4
- Repositorio Biodes (BioDesignGPT): https://github.com/nirwan1265/BioDesignGPT
- Repositorio BioCore: https://github.com/nirwan1265/BioCore
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
