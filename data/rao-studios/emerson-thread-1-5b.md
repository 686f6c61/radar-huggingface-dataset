# rao-studios/emerson-thread-1.5b

## Resumen

Emerson Thread 1.5b es un modelo de escritura literaria especializado, desarrollado por rao-studios, que se ejecuta exclusivamente sobre el commons Braid Mamba-3 1.5b de la misma casa. No es un modelo autonomo: se compone de dos piezas, un conjunto de bloques 0 a 11 (2,47 GB) entrenados sobre la prosa de Ralph Waldo Emerson y un indice de 980.122 tokens (8,06 GB) que permite citar cada token generado a la altura y el pasaje exactos de los que procede. El resultado es un sistema de generacion de texto que continua un manuscrito en el registro del autor y atribuye cada fragmento a su fuente.

La arquitectura subyacente es un modelo de espacio de estados Mamba-3 de 1.500 millones de parametros, sobre el que el Thread anade 12 bloques especializados que se insertan delante de la cola del commons (bloques 12 a 23, embedding y norma final), que se comparten y nunca se copian. El tokenizador es el de Llama 3.1 de Meta, que no se incluye en el repositorio porque viaja con el commons. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual reside en el mecanismo de procedencia: cada token que el sistema escribe se reparte entre dos "hebras" (el commons y Emerson), con una cuota por token que suma 1, y cuando Emerson aporta el token se cita al pasaje del corpus (documento, parte y offset) del que proviene. Es una propuesta poco habitual en modelos abiertos, orientada a flujos de escritura asistida con trazabilidad, no a conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state-space model, SSM) con Thread de 12 bloques insertados delante de la cola del commons |
| Parametros totales | 1.500 millones (commons Mamba-3 1.5b); el Thread aporta bloques 0 a 11 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el commons se distribuye en BF16 y F32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bloques e indice); JSON y JSONL para metadatos, particiones y registros de entrenamiento |

## Arquitectura y entrenamiento

El commons es un modelo Mamba-3 de 1.500 millones de parametros, una arquitectura de espacio de estados (SSM) que sustituye la atencion por recurrencias lineales con estado. Sobre el se entrena cada Thread: los bloques 0 a 11 se entrenan sobre el corpus y se colocan delante de los bloques 12 a 23 del commons, que permanecen congelados y compartidos. El Thread pesa 2,47 GB precisamente porque no duplica la totalidad del modelo. Ademas de los bloques, el Thread incluye un indice que mapea cada uno de los 980.122 tokens del corpus a su residual tras el bloque 12, de modo que un token generado se busca en el indice y, si hay coincidencia, se devuelve el pasaje de origen (documento, parte y offset).

El corpus de entrenamiento son 124 obras de Ralph Waldo Emerson, desde *Nature* y *Self-Reliance* hasta discursos, cartas y conferencias, divididas en 1.963 partes por documento. El repositorio incluye los registros de cada paso de entrenamiento (`training-steps.jsonl`) y la evaluacion de cierre (`training-evals.jsonl`), aunque los valores concretos de perdida no se detallan en la informacion disponible. No se menciona RLHF ni DPO; el modelo no esta ajustado a instrucciones. La innovacion tecnica central es el reparto por token entre las dos hebras con cuotas que suman 1 y la cita al pasaje de origen, junto con la verificacion de hashes SHA-256 del pack, la costura en el corte 12, el vocabulario y el tokenizador al cargar el Thread.

## Capacidades

- Generacion de texto en continuacion de manuscrito: el sistema escribe a partir de donde el usuario deja de teclear, sin necesidad de prompt conversacional.
- Escritura en el registro de Emerson: prosa literaria, ensayistica y oratoria del siglo XIX.
- Atribucion por token: cada token generado se reparte entre commons y Emerson, con cuota por token y cita al pasaje del corpus cuando Emerson lo aporta.
- Trazabilidad de procedencia: el indice permite localizar documento, parte y offset de los tokens coincidentes.
- Deteccion de lineas conocidas: en el ejemplo de la model card, sin la linea de titulo el commons lidera todos los tokens y se lleva 0,95 de la cuota; con el titulo, Emerson lidera seis de siete tokens y se lleva 0,69.
- No soporta tool calling ni function calling (no se menciona en la informacion disponible).
- No soporta agentes ni razonamiento multi-paso (no es un modelo de instrucciones).
- Capacidades multilingues: solo ingles.
- No dispone de vision ni audio.

## Casos de uso

- Escritura asistida de ensayo literario: el modelo continua un manuscrito abierto en Craft en modo Write con Ghost activado, manteniendo el registro de Emerson y citando cada fragmento a su pasaje de origen para que el autor pueda verificarlo.
- Edicion y reescritura con trazabilidad: al generar alternativas sobre un parrafo, la cita por token permite identificar que frases provienen del corpus original y cuales del commons, util para control de plagio interno.
- Investigacion sobre estilo de autor: el reparto de cuotas por token entre commons y Thread sirve para medir cuanto de una continuacion procede del corpus del autor y cuanto del conocimiento general del modelo.
- Docencia de literatura del siglo XIX: generar continuaciones de *Self-Reliance* o *Nature* con atribucion a la obra y seccion concretas, como material de analisis estilistico.
- Analisis de procedencia en generacion de texto: el indice y las particiones (1.963 partes por documento) permiten auditar que pasajes del corpus alimentan cada salida, un caso de estudio para sistemas de atribucion.
- Prototipado de herramientas de escritura con "ghost panel": el panel de Craft muestra la cuota de cada hebra y la cita, lo que sirve de base para disenar interfaces de escritura asistida con transparencia de fuentes.
- Replay y validacion de entrenamiento: los registros `training-steps.jsonl` y `training-evals.jsonl` permiten reproducir la curva de perdida y la evaluacion de cierre para experimentos de especializacion sobre el commons.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el commons Mamba-3 1.5b en BF16 ocupa aproximadamente 3 GB de pesos; el Thread anade 2,47 GB de bloques y 8,06 GB de indice, por lo que el conjunto completo requiere del orden de 13-14 GB solo en pesos, mas overhead de ejecucion.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, una GPU consumer de 24 GB (RTX 4090, RTX 3090) seria el minimo razonable para el conjunto completo en BF16.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores; en 16 GB no cabria el indice completo sin cuantizacion o carga parcial.
- Opciones de despliegue: el modelo se ejecuta mediante Braid (import del commons con `--cut 12` y descarga del Thread a `~/.rao/braid/threads/emerson`) o desde la aplicacion Craft (Settings › Braid › Thread models › Emerson Thread › Download). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emerson Thread 1.5b | 1.5B (commons) + bloques 0-11 | no disponible | Escritura literaria con procedencia por token | Apache 2.0 | Hugging Face, requiere commons Braid |
| rao-studios/emerson-thread-444m | 444M (commons) | no disponible | Mismo corpus de Emerson sobre commons menor | no disponible | Hugging Face |
| rao-studios/generative-media-security-thread | no disponible | no disponible | Especializacion academica sobre papers de seguridad | no disponible | Hugging Face |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de chat ni esta ajustado a instrucciones: no debe usarse como asistente conversacional.
- La cita indica donde esta la coincidencia de un token en el corpus; no es una comprobacion de cita textual, y un token sin cita puede aun asi evocar a Emerson.
- El corpus es de un autor del siglo XIX e incluye las visiones de esa centuria, potencialmente sesgadas o inapropiadas en contextos actuales.
- Solo soporta ingles; no hay capacidades multilingues.
- El Thread solo carga detras del pack exacto con el que fue entrenado (hash `04e49e93...`); un commons distinto o un corte diferente impedira la carga.
- El repositorio de 10,5 GB no incluye los checkpoints de entrenamiento (36 GB), por lo que no es posible reentrenar o reanudar desde el propio repositorio.
- El tokenizador de Llama 3.1 no se distribuye en el repositorio; debe obtenerse del commons. El uso del tokenizador de Meta esta sujeto a los terminos de Llama 3.1, aunque la licencia del modelo sea Apache 2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de continuacion sin instrucciones, puede generar texto plausible pero no fiel al corpus.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del commons y del tokenizador de Llama 3.1 debe revisarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rao-studios/emerson-thread-1.5b
- Commons base: https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b-bf16
- Version sobre commons de 444M: https://huggingface.co/rao-studios/emerson-thread-444m
- Thread academico de seguridad en medios generativos: https://huggingface.co/rao-studios/generative-media-security-thread
- Repositorio Braid: https://github.com/rao-studios/Braid
