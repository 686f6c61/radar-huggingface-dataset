# ReadyArt/Gemma-4-31B-IT-EXL25

## Resumen

Gemma-4-31B-IT-EXL25 es una cuantizacion del modelo Gemma-4-31B-IT, publicada por el usuario ReadyArt en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Google a un formato de cuantizacion propietario denominado EXL2.5, desarrollado por el propio autor como fork de ExLlamaV2. El objetivo es reducir el espacio en disco y permitir la inferencia eficiente en GPUs de consumo, manteniendo la mayor calidad posible por bit.

El modelo base, Gemma-4-31B-IT, es un modelo de lenguaje de 31.000 millones de parametros de la familia Gemma de Google, en su variante instruction-tuned. La cuantizacion ocupa 84,1 GB en el repositorio, lo que sugiere una tasa de bits por peso relativamente alta (en torno a 4-4,5 bpw si se calcula sobre 31B parametros), coherente con la advertencia del autor de que "los quants EXL consumen mucho espacio".

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue local para un modelo de 31B en GPUs de 24 GB (Ampere o superior), algo que con precision completa requeriria varias GPUs. Por otro lado, introduce el formato EXL2.5, que anade optimizaciones de velocidad (GEMM sin ramas para Ampere) y calidad (rotacion de Hadamard, proteccion de canales AWQ, redondeo guiado por Hessiano) manteniendo el contenedor de archivo EXL2. La informacion disponible sobre el modelo base es muy limitada en la model card, por lo que muchos campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-31B-IT; detalles no disponibles) |
| Parametros totales | 31.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL2.5 (contenedor EXL2 con mejoras por tensor: GEMM fast-path, rotacion Hadamard, AWQ, redondeo Hessiano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL2.5 (contenedor EXL2; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura del modelo base Gemma-4-31B-IT ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el proceso de cuantizacion: el autor aplica el formato EXL2.5, que parte del contenedor de archivo EXL2 y anade mejoras opcionales por tensor. Entre ellas se incluyen un kernel GEMM sin ramas (branchless fast-path) optimizado para Ampere y RTX 3090, con un limite de 16 filas para que la verificacion MTP con batch 4 lea los pesos una sola vez; una rotacion de incoherencia de Hadamard; proteccion de canales AWQ; y redondeo guiado por Hessiano a la misma tasa de bits por peso.

El autor indica que la cuantizacion se realizo usando las mediciones publicadas en el repositorio ReadyArt/EXL25-Measurements, y que con una GPU Ampere de 24 GB o superior se puede cuantizar Gemma-4-31B-IT en aproximadamente 45 minutos. Es importante senalar que esta cuantizacion no funciona con las builds regulares de ExLlamaV2 o TabbyAPI: requiere los forks del autor (exllamav2-Fork y tabbyAPI-Fork). Los modelos EXL2 planos siguen cargandose y ejecutandose con normalidad en las builds estandar.

## Capacidades

- Generacion de texto y conversacion multi-turno (hereda las capacidades del modelo base Gemma-4-31B-IT, aunque no se detallan en la model card).
- Razonamiento y matematicas: no confirmado en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se listan).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia optimizada mediante el formato EXL2.5, con mejoras de velocidad en GPUs Ampere y soporte de verificacion MTP con batch 4.

## Casos de uso

- Despliegue local de un modelo de 31B en una unica GPU de 24 GB: gracias a la cuantizacion EXL2.5, un usuario con una RTX 3090 o una GPU Ampere de 24 GB puede ejecutar Gemma-4-31B-IT sin necesidad de multi-GPU, a costa de un mayor uso de disco (84,1 GB en el repositorio).
- Servicio de inferencia con TabbyAPI: el autor proporciona un fork especifico de TabbyAPI que soporta EXL2.5, lo que permite montar un endpoint compatible con la API de OpenAI para aplicaciones de chat y generacion.
- Experimentacion con cuantizacion de alta calidad: el formato incorpora rotacion de Hadamard, AWQ y redondeo Hessiano, lo que lo hace adecuado para investigadores que quieran evaluar el impacto de estas tecnicas en la calidad por bit frente a EXL2 estandar.
- Prototipado de asistentes conversacionales: al ser un modelo instruction-tuned de 31B, puede usarse para construir prototipos de atencion al cliente o asistentes internos, siempre que se validen las capacidades reales del modelo base.
- Reproduccion de cuantizaciones propias: el autor publica las mediciones en EXL25-Measurements, de modo que un equipo puede reutilizarlas para cuantizar el mismo modelo base en ~45 minutos en una GPU Ampere de 24 GB, ajustando la tasa de bits a sus necesidades.
- Benchmarking de infraestructura: util para medir throughput y latencia de EXL2.5 frente a otros formatos (GGUF, AWQ, GPTQ) en hardware de consumo, dado el enfasis del autor en el rendimiento del kernel GEMM en Ampere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el modelo cabe en una GPU Ampere de 24 GB o superior, aunque el repositorio ocupa 84,1 GB, por lo que se requiere almacenamiento suficiente y posiblemente offloading parcial o una tasa de bits menor para ajustarse estrictamente a 24 GB.
- GPU recomendadas: Ampere o superior; el autor menciona explicitamente la RTX 3090 y las GPUs Ampere de 24 GB. No se detallan A100, H100 ni otras.
- Cabe en GPU de consumo: si, segun el autor, en GPUs Ampere de 24 GB (RTX 3090, y por extension otras de 24 GB).
- Opciones de despliegue: ExLlamaV2 (fork Ready-Art/exllamav2-Fork) y TabbyAPI (fork Ready-Art/tabbyAPI-Fork). No funciona con las builds regulares de ExLlamaV2/TabbyAPI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor menciona una mejora de velocidad mediante el kernel GEMM sin ramas y el limite de 16 filas para batch-4 MTP verify, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de la cuantizacion, por lo que la comparativa se limita a aspectos estructurales y de licencia.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-EXL25 (este) | 31B | no disponible | EXL2.5 | Apache 2.0 | Hugging Face (8 descargas) |
| Gemma-4-31B-IT (base) | 31B | no disponible | safetensors (presumiblemente) | no disponible en esta ficha | Hugging Face (repo de Google) |
| Cuantizaciones EXL2 estandar de Gemma-4-31B-IT | 31B | no disponible | EXL2 | depende del publicador | Hugging Face (varios autores) |
| Cuantizaciones GGUF de Gemma-4-31B-IT | 31B | no disponible | GGUF | depende del publicador | Hugging Face (varios autores) |

No se han encontrado en la informacion proporcionada modelos comparables con datos de rendimiento verificables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- Compatibilidad restringida: requiere forks especificos de ExLlamaV2 y TabbyAPI; no funciona con las builds estandar ni con otros runtimes habituales (vLLM, llama.cpp, Ollama, TGI).
- Tamano en disco elevado: 84,1 GB en el repositorio, lo que puede suponer un cuello de botella en almacenamiento y en tiempos de carga.
- La licencia Apache 2.0 se aplica a esta publicacion, pero debe verificarse la licencia del modelo base Gemma-4-31B-IT antes de un uso comercial, ya que los terminos de Gemma pueden imponer restricciones adicionales.
- El autor advierte que los quants EXL "consumen mucho espacio"; si se necesita una calidad distinta, recomienda usar sus mediciones para generar una cuantizacion propia.
- Popularidad muy baja (8 descargas, 0 likes) y publicacion reciente (noviembre de 2026), por lo que no hay validacion comunitaria extensa.
- No se dispone de informacion sobre el proceso de entrenamiento del modelo base, lo que impide evaluar sesgos, datos de entrenamiento o alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReadyArt/Gemma-4-31B-IT-EXL25
- Mediciones para cuantizacion: https://huggingface.co/ReadyArt/EXL25-Measurements
- Fork de ExLlamaV2: https://github.com/Ready-Art/exllamav2-Fork
- Fork de TabbyAPI: https://github.com/Ready-Art/tabbyAPI-Fork
