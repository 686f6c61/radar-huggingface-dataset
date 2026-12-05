# pfeifferj/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantizacion comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario pfeifferj. Se trata de una conversion al formato EXL3 (ExLlamaV3) de un transformer con arquitectura de mezcla de expertos (MoE) de 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para generacion de texto. El modelo base es propietario de Qwen y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que la cuantizacion EXL3 permite ejecutar un MoE de 35B en una unica GPU de consumo de 24 GB (RTX 3090 o RTX 4090) para conversaciones cortas, con opcion de descarga parcial de expertos a RAM para contextos mas largos. El repositorio incluye cinco variantes de calibracion distintas (E4 y E6, con diferentes conjuntos de calibracion) y un runtime propio de ExLlamaV3, lo que lo convierte en un artefacto de despliegue mas que en un modelo aislado.

La informacion disponible no detalla la longitud de contexto nativa del modelo base ni los idiomas soportados; la model card se centra en el procedimiento de cuantizacion, los resultados de benchmarks en ARC-Challenge y GSM8K, y las instrucciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Qwen4-35B-A3B |
| Parametros totales | 35 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3 mil millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card recomienda iniciar con 1.024 tokens y usar multiplos de 256 |
| Tipos de cuantizacion | EXL3: expertos enrutados a 4 o 6 bits (`mul1`), expertos compartidos y proyecciones densas a 6 bits, cabeza de salida y tabla n-gram PLE a 8 bits, indexador de atencion dispersa, embeddings, vision y MTP a 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La cuantizacion EXL3 preserva esta estructura: los expertos enrutados se cuantizan a 4 o 6 bits con el esquema `mul1` de EXL3, mientras que los expertos compartidos y las proyecciones densas se mantienen a 6 bits, la cabeza de salida y la tabla n-gram PLE a 8 bits, y el indexador de atencion dispersa, los embeddings, el modulo de vision y el MTP a 16 bits.

El proceso de calibracion uso 845.445 tokens Qwen sin padding para las conversiones E4 y E6 originales, y 98.344 tokens para cada una de las tres variantes de calibracion adicionales (interaction-long, prose-matched e interaction-2048). Las variantes long-interaction (agentica) y prose (generacion de texto) tienen longitudes de fila equivalentes. La variante `interaction-2048` agrupa en ventanas y limpia las kvs acumuladas. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en conversaciones multi-turno, con soporte de contexto configurable en multiplos de 256 tokens.
- Razonamiento y respuesta a preguntas: la model card reporta resultados en ARC-Challenge (56,5% para E4 frente a 57,2% del BF16 de referencia).
- Razonamiento matematico: resultados en GSM8K del 87,5% para E4 y 92,2% para E6, frente al 93,8% del BF16.
- Tool calling nativo: el runtime incluye `runtime/chat.py` con soporte de herramientas en formato JSON y parametro `reasoning_effort` (por ejemplo, `"off"`).
- Capacidades agenticas: la variante `interaction-long` se calibro con trazas de interaccion, lo que sugiere optimizacion para flujos multi-paso.
- Capacidades multimodales: la tabla de precisiones menciona "vision" a 16 bits, lo que indica que el modelo base incorpora un modulo de vision, aunque la model card no detalla su funcionamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion de trabajo con GPU de consumo: la variante E4 ocupa 21,9 GiB de VRAM de proceso en una GB300 para tareas de texto corto, por lo que cabe en una RTX 3090 o RTX 4090 de 24 GB para conversaciones de hasta 1.024 tokens de contexto, segun la propia model card.
- Asistente conversacional local con contexto extendido: para contextos mas largos se puede descargar parte de los expertos a RAM mediante el reparto por expertos de ExLlamaV3, manteniendo la GPU para las capas densas y los expertos mas usados.
- Tool calling en pipelines de automatizacion: el runtime `chat.py` acepta definiciones de herramientas en JSON y devuelve llamadas estructuradas, lo que permite integrar el modelo en flujos de consulta de datos (por ejemplo, busqueda por codigo postal) sin infraestructura en la nube.
- Evaluacion de cuantizaciones en investigacion: las cinco variantes (E4, E6, interaction-long, prose-matched, interaction-2048) permiten comparar el impacto de la precision de expertos y del conjunto de calibracion sobre ARC-Challenge y GSM8K con el mismo checkpoint base.
- Generacion de codigo y matematicas en entornos con recursos limitados: con un 87,5-90,6% en GSM8K para las variantes E4, el modelo es util para resolver problemas aritmeticos y tareas de razonamiento estructurado en una sola GPU.
- Prototipado de agentes multi-paso: la variante calibrada con trazas de interaccion (`interaction-long`) esta pensada para flujos donde el modelo encadena llamadas a herramientas y razonamiento intermedio.
- Servicio de inferencia de baja latencia en formato EXL3: el repositorio incluye resultados de velocidad nativos de LlamaBench y tiempos de prompt largo, utiles para dimensionar un servidor de inferencia local con ExLlamaV3.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecutados en una GB300; BF16 en HF Transformers, E4 y E6 en ExLlamaV3):

| Modelo | ARC-Challenge | GSM8K exact | GSM8K aciertos / hora-dispositivo GB300 |
|---|---:|---:|---:|
| BF16 referencia | 171/299 (57,2%) | 60/64 (93,8%) | 127,8 |
| E4 | 169/299 (56,5%) | 56/64 (87,5%) | 2.278,7 |
| E4 interaction-2048 | 167/299 (55,9%) | 58/64 (90,6%) | 2.295,1 |
| E6 | 167/299 (55,9%) | 59/64 (92,2%) | 2.189,3 |

La model card indica que las ejecuciones se realizaron en caliente y que existen ficheros de puntuaciones emparejadas, tiempos de prompt largo y resultados de velocidad nativa de LlamaBench en el repositorio, aunque sus cifras no se reproducen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,9 GiB de VRAM de proceso para la variante E4 en tareas de texto corto; 29,4 GiB para E6 (medidos en una GB300).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para la variante E4 con contexto corto; GB300 para las mediciones publicadas; para contextos largos, descarga de expertos a RAM.
- Cabe en GPU de consumo: si, la variante E4 en RTX 3090/4090 para conversaciones cortas; la model card sugiere iniciar con 1.024 tokens de contexto.
- Opciones de despliegue: ExLlamaV3 (runtime incluido, commit `ba401909...`), con contenedores NVIDIA PyTorch `25.10-py3` para x86-64 y Arm64; requisitos de version: transformers 5.26.0, tiktoken 0.14.0, safetensors 0.8.0, tokenizers 0.23.3.
- Almacenamiento: descarga de 43,17 GB para variantes E4 y 51,22 GB para E6, mas 20,80 GB de n-gram que deben mantenerse en disco o en RAM.
- Latencia y throughput: no se proporcionan cifras concretas de latencia; la model card remite a los ficheros de tiempos de prompt largo y LlamaBench del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (E4) | 35B totales, 3B activos | No disponible | Apache 2.0 | EXL3 safetensors, 43,17 GB |
| Qwen4-35B-A3B-EXL3 (E6) | 35B totales, 3B activos | No disponible | Apache 2.0 | EXL3 safetensors, 51,22 GB |
| Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | No disponible | Apache 2.0 | BF16, referencia de precision |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada; la comparativa se limita a las variantes del propio repositorio y al checkpoint base.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: E4 baja de 93,8% a 87,5% en GSM8K y de 57,2% a 56,5% en ARC-Challenge respecto al BF16.
- El contexto recomendado para GPU de 24 GB es de solo 1.024 tokens; contextos mayores requieren descarga de expertos a RAM y pueden degradar la latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se recomienda verificar la licencia del checkpoint base Qwen4-35B-A3B y de ExLlamaV3 por separado.
- El despliegue exige versiones muy concretas de dependencias (transformers 5.26.0, CUDA 13.0, driver 620.70.06 en las pruebas) y variables de entorno especificas (`NVIDIA_TF32_OVERRIDE=0`, `EXL3_GR_MIX_FAST=0`), lo que aumenta el riesgo de incompatibilidades en produccion.
- La integridad de la descarga debe verificarse con `MODEL-SHA256SUMS`; el repositorio incluye checksums solo para la variante E4.
- No hay informacion sobre el rendimiento en tareas multimodales pese a que la tabla de precisiones menciona un modulo de vision a 16 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pfeifferj/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Codigo ExLlamaV3: https://github.com/turboderp-org/exllamav3/tree/ba4019097d2b117145d1830500af6686980c48e5
- Puntuaciones emparejadas (referencia BF16): benchmarks/gb300-bf16-reference-20261205.md (dentro del repositorio)
- Tiempos de prompt largo: benchmarks/gb300-20261205.md (dentro del repositorio)
- Velocidad nativa LlamaBench: benchmarks/llamabench-native-speed-20261205.md (dentro del repositorio)
