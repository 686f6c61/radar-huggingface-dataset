# Xylolabs/Nanbeige4.3-3B-MLX-6bit

## Resumen

Nanbeige4.3-3B-MLX-6bit es una cuantizacion en 6 bits del modelo Nanbeige4.3-3B, publicada por Xylolabs para su uso con la libreria MLX de Apple. El modelo original lo desarrolla Nanbeige y es un modelo compacto de tipo agentico construido sobre Nanbeige4.2-3B, con una arquitectura de transformer con bucles (looped transformer) y aproximadamente 3.000 millones de parametros no de embedding (4.170 millones totales segun los safetensors). Esta pensado para tareas de codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento, con un modo rapido sin razonamiento (non-thinking) para flujos locales.

La relevancia de esta version concreta es que reduce el modelo a un unico fichero safetensors de 3,39 GB con 6,5 bits por peso de media, lo que permite ejecutarlo en equipos Apple Silicon mediante mlx-lm. La cuantizacion no es trivial: emplea cuantizacion afin de MLX con inicializador de 6 bits, refinada con Full-Hessian block OBS y reconstruccion por bloques, y cubre las dos pasadas por las 22 capas que realiza el modelo por token.

El modelo base se entrena con On-Policy Distillation (OPD) desde Nanbeige4.3-33B entre las fases de SFT y RL, combinando alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta. Segun el autor, supera a todas las lineas base de hasta 4B y lidera frente a modelos de 9B-15B en su categoria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformador con bucles), basada en Nanbeige4.2-3B |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afin (g128 mayoritario, g64 en 4 tensores de atencion; LM head en 8 bits g128); 6,500 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), fichero unico de 3.387.841.448 bytes |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: las 22 capas se ejecutan dos veces por token, lo que el autor de la cuantizacion confirma al indicar que las matrices de Hessian cubren ambas pasadas. Cuenta con aproximadamente 3.000 millones de parametros no de embedding y un total de 4,17B. El entrenamiento parte de Nanbeige4.2-3B e incorpora On-Policy Distillation (OPD) desde Nanbeige4.3-33B, situada entre las fases de SFT y RL. La OPD combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y la curacion de datos se centra en turnos criticos, dificiles y propensos a error donde el modelo profesor destaca y el alumno aun falla.

La cuantizacion de Xylolabs aplica cuantizacion afin de MLX partiendo de un inicializador de 6 bits, refinada mediante Full-Hessian block OBS y reconstruccion por bloques. La distribucion de precision es: atencion en 6 bits g128 (84 tensores) y 6 bits g64 (4 tensores), MLP en 6 bits g128 (66 tensores), embedding en 6 bits g128 (1 tensor) y LM head en 8 bits g128 (1 tensor). Los pesos, tokenizer y config del modelo original son identicos byte a byte a la revision usada en la calibracion (revision upstream 3c941ac5, equivalente a e46ac262).

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento (thinking) y un modo rapido sin razonamiento (non-thinking) para flujos locales.
- Codigo: el modelo esta disenado para tareas de programacion dentro de su categoria agentica.
- Uso de herramientas (tool use / function calling): capacidad central del modelo segun su model card.
- Trabajo de oficina profesional y tareas de investigacion profunda (deep research).
- Razonamiento multi-paso y generalizacion entre distintos entornos de agentes (agent harnesses).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes de codigo en local: el modelo puede generar y revisar codigo en un Mac con Apple Silicon gracias al formato MLX de 3,39 GB, sin necesidad de GPU dedicada ni conexion a la nube.
- Automatizacion de agentes con tool calling: su capacidad de uso de herramientas permite integrarlo en bucles de agente que consulten APIs, ejecuten comandos o consulten bases de datos, con la ventaja de que el modo non-thinking reduce la latencia en pasos simples.
- Investigacion profunda asistida: el modelo esta entrenado para tareas de deep research, de modo que puede descomponer preguntas complejas y sintetizar informacion en flujos multi-paso.
- Procesamiento de documentos de oficina: tareas de redaccion, resumen y transformacion de texto profesional en pipelines locales donde la privacidad de los datos es requisito.
- Prototipado rapido en equipos de investigacion: al caber en memoria unificada de un Mac moderno, permite iterar sobre prompts y evaluaciones sin infraestructura de servidor.
- Educacion y experimentacion con modelos agenticos: su tamano de 3B no-embedding y su licencia Apache 2.0 lo hacen adecuado para estudiar destilacion on-policy y arquitecturas con bucles en entornos academicos.

## Benchmarks y rendimiento

La model card de la cuantizacion proporciona metricas de fidelidad frente al checkpoint en BF16 (medidas con mlx 0.32.5 y mlx-lm 0.32.2, decodificacion greedy, 33 prompts normales y 7 de razonamiento):

| Metrica | MLX 8-bit | MLX 6-bit | MLX 4-bit |
|---|---:|---:|---:|
| Tamano | 4,40 GB | 3,39 GB | 2,49 GB |
| WikiText-2 KL | 0,008645 | 0,027166 | 0,178019 |
| WikiText-2 top-1 | 97,07% | 94,32% | 84,17% |
| Chat KL | 0,002017 | 0,012319 | 0,106447 |
| Chat top-1 | 97,74% | 96,18% | 87,32% |
| Held-out KL | 0,006929 | 0,030699 | 0,204412 |
| Held-out top-1 | 97,12% | 93,68% | 82,04% |
| KL medio | 0,005864 | 0,023394 | 0,162959 |
| Respuestas correctas | 25/33 + 6/7 | 24/33 + 5/7 | 26/33 + 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) mas alla de la afirmacion cualitativa de que supera a todas las lineas base de hasta 4B y lidera frente a modelos de 9B-15B.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero pesa 3,39 GB, por lo que la inferencia requiere del orden de 4-5 GB de memoria unificada contando overhead de contexto y runtime.
- Hardware recomendado: equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada; 16 GB o mas para contextos largos.
- GPU dedicadas (A100, H100, RTX 4090): no aplica para este formato MLX; para esas GPUs habria que usar el modelo base en BF16 o la variante GGUF.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; en GPUs NVIDIA seria necesario usar el formato GGUF equivalente.
- Despliegue: mlx-lm (`mlx_lm.generate`). Existe una variante GGUF publicada por el mismo autor para llama.cpp u otros runtimes compatibles. vLLM y TGI no soportan MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Nanbeige4.3-3B-MLX-6bit | 4,17B totales (3B no-embedding) | no disponible | safetensors MLX 6-bit | Apache 2.0 | Foco agentico, tool use y codigo; optimizado para Apple Silicon |
| Nanbeige4.3-3B (base) | 4,17B totales | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad completa; requiere mas memoria |
| Xylolabs Nanbeige4.3-3B-MLX-8bit | 4,17B totales | no disponible | safetensors MLX 8-bit | Apache 2.0 | Mayor fidelidad (KL medio 0,0059) a cambio de 4,40 GB |
| Xylolabs Nanbeige4.3-3B-MLX-4bit | 4,17B totales | no disponible | safetensors MLX 4-bit | Apache 2.0 | 2,49 GB pero perdida notable de fidelidad (KL medio 0,163) |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible: KL medio de 0,0234 frente a BF16 y perdida de 1 de las 30 respuestas que BF16 acierta. Para tareas donde la precision exacta sea critica, conviene evaluar la variante de 8 bits.
- La variante de 4 bits, pese a obtener mas respuestas correctas en el conjunto de prueba, presenta un KL mucho mayor (0,163), lo que indica mayor divergencia en la distribucion de probabilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a modelos de 3B.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Longitud de contexto: no disponible; planificar el despliegue con margen y validar el comportamiento en contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y NOTICE del autor original y del cuantizador.
- Dependencia de MLX: solo se ejecuta en el ecosistema Apple; para otros entornos hay que recurrir al modelo base o a la variante GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Modelo profesor (33B): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Twitter/X de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
