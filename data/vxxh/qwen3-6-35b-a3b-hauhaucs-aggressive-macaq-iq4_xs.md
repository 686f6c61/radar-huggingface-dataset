# Vxxh/Qwen3.6-35B-A3B-HauhauCS-Aggressive-MACaQ-IQ4_XS

## Resumen

Qwen3.6-35B-A3B-HauhauCS-Aggressive-MACaQ-IQ4_XS es una cuantizacion GGUF en formato IQ4_XS del modelo comunitario ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16, que a su vez deriva del Qwen3.6-35B-A3B original de Alibaba Qwen y de la variante HauhauCS Aggressive. El autor de esta publicacion es el usuario Vxxh, que aplica una calibracion MACaQ sobre el checkpoint BF16 reconstruido por la comunidad. El objetivo es ofrecer una version de ~18,9 GB que pueda ejecutarse en GPUs de consumo con VRAM limitada manteniendo un comportamiento conversacional y sin los filtros de la version original.

El modelo conserva la arquitectura Mixture-of-Experts del Qwen3.6-35B-A3B, con 34.708.329.088 parametros totales y un subconjunto activo por token (la nomenclatura A3B sugiere aproximadamente 3 mil millones de parametros activos, aunque el dato exacto no se detalla en la informacion disponible). La cuantizacion IQ4_XS reduce el peso a ~19 GB, lo que permite desplegarlo en configuraciones de 12 GB de VRAM descargando parte de las capas MoE a CPU, tal como reporta el autor.

La relevancia actual del modelo radica en su caracter "uncensored" y en la posibilidad de ejecutarlo localmente con llama.cpp en hardware modesto. No obstante, se trata de una publicacion de la comunidad sin model card detallada, sin benchmarks publicados y con un unico test de rendimiento reportado por el autor, por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen3.6-35B-A3B |
| Parametros totales | 34.708.329.088 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | IQ4_XS (calibracion MACaQ); el modelo base ofrece BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.6-35B-A3B, un transformer con capas Mixture-of-Experts en el que solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. Sobre esa base, la variante HauhauCS Aggressive introduce un ajuste de comportamiento orientado a respuestas mas directas y sin filtros de rechazo, y ericpandev publica una reconstruccion en BF16 que sirve de punto de partida para esta cuantizacion.

El proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se detalla en la informacion disponible. La innovacion tecnica de esta publicacion concreta es el uso de calibracion MACaQ para generar el archivo IQ4_XS, una tecnica de cuantizacion de 4 bits con calibracion especifica que busca preservar la calidad del BF16 original con menor huella de memoria. El autor probo el modelo bajo Ubuntu en WSL con una build concreta de llama.cpp (commit `ec949c229578193f1074943c0ac6a824774ee48b`) y advierte que otras runtimes y la entrada de imagen aun no se han probado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` y el pipeline `text-generation`.
- Comportamiento "uncensored" y "aggressive": el modelo esta ajustado para evitar rechazos y responder de forma directa, lo que cambia el perfil de seguridad respecto al Qwen3.6 original.
- Soporte de modo razonamiento mediante la flag `--reasoning off` en llama.cpp, lo que implica que el modelo puede operar con etiquetas think activadas o desactivadas.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servidores compatibles con la API de llama.cpp.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades de vision: el autor indica que la entrada de imagen aun no se ha probado, por lo que no se confirma soporte.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede desplegarse con llama.cpp en una estacion de trabajo con GPU de 12 GB y ofrecer respuestas directas en escenarios donde los filtros del modelo original resultan limitantes, como escritura creativa o roleplay.
- Prototipado de agentes conversacionales: gracias a la compatibilidad con endpoints y al servidor `llama-server`, puede integrarse como backend en aplicaciones que consumen una API compatible con OpenAI sin necesidad de infraestructura cloud.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente en formato GGUF, los datos no salen del equipo, lo que resulta adecuado para procesar documentos sensibles en estaciones de trabajo individuales.
- Experimentacion con cuantizacion y calibracion: investigadores interesados en comparar IQ4_XS con calibracion MACaQ frente a otras cuantizaciones pueden usar este checkpoint como referencia para medir degradacion de calidad en modelos MoE.
- Desarrollo de chatbots de dominio especifico: el modelo puede ajustarse o guiarse mediante prompts para tareas de atencion al cliente o asistencia interna donde se priorice la franqueza, siempre con supervision humana por el riesgo de contenido inapropiado.
- Evaluacion de modelos "uncensored" en investigacion de seguridad: util para estudiar el comportamiento de variantes sin alineamiento y disenar capas de moderacion externas antes de un despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado por el autor es de inferencia local:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de generacion | 40-46 tokens/s | NVIDIA RTX 5070 Ti Laptop GPU (12 GB VRAM), llama.cpp, `-ngl 99`, `-c 4096`, `LLAMA_ARG_N_CPU_MOE=20` |

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa ~18,9 GB, por lo que no cabe completo en GPUs de consumo de 12 GB; el autor usa descarga parcial de capas MoE a CPU (`LLAMA_ARG_N_CPU_MOE=20`) para ejecutarlo en una RTX 5070 Ti Laptop de 12 GB.
- GPU recomendadas: para carga completa en VRAM se necesitan GPUs con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100). En 12-16 GB es viable con descarga parcial a CPU, a costa de latencia.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) de forma holgada; en RTX 4070 Ti / 5070 Ti (12-16 GB) con offload parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`) es la runtime probada por el autor; al ser GGUF, tambien es compatible con Ollama y otros frontends basados en llama.cpp. vLLM y TGI no soportan GGUF IQ4_XS de forma nativa para este modelo segun la informacion disponible.
- Latencia y throughput: 40-46 tokens/s en RTX 5070 Ti Laptop con offload parcial; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Vxxh/Qwen3.6-35B-A3B-HauhauCS-Aggressive-MACaQ-IQ4_XS | 34,7B totales (MoE) | no disponible | GGUF IQ4_XS | Apache 2.0 | Variante uncensored cuantizada, ~19 GB |
| ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16 | 34,7B totales (MoE) | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de esta cuantizacion, mayor precision y tamano |
| Qwen/Qwen3.6-35B-A3B | 34,7B totales (MoE) | no disponible | safetensors | Apache 2.0 | Modelo original alineado, con filtros de seguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": la variante HauhauCS Aggressive elimina o relaja los filtros de rechazo, por lo que puede generar contenido inapropiado, ofensivo o danino. No es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente al Qwen3.6 original ni frente a otras cuantizaciones; el unico dato es la velocidad de inferencia medida por el autor.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de evaluacion especifica de esta variante.
- Contexto limitado en el ejemplo: el autor ejecuta con `-c 4096`, aunque la ventana nativa del modelo base no se documenta en esta ficha.
- Idiomas no documentados: no se especifica que lenguas estan soportadas ni su calidad.
- Entrada de imagen no probada: aunque el modelo base podria tener capacidades multimodales, el autor no las ha validado en esta cuantizacion.
- Runtime unica probada: solo llama.cpp bajo WSL; el comportamiento en vLLM, TGI u Ollama no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica sobre el contenido generado.
- Publicacion de la comunidad con 317 descargas y 0 likes en el momento de la consulta: sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vxxh/Qwen3.6-35B-A3B-HauhauCS-Aggressive-MACaQ-IQ4_XS
- Modelo base de la cuantizacion: https://huggingface.co/ericpandev/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-bf16
- Variante HauhauCS Aggressive: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
