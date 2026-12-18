# RISys-Lab/RedSage-K-SFT-GRPO

## Resumen

RedSage-K-SFT-GRPO es un modelo de lenguaje de 8.190.735.360 parametros (~8,2 mil millones) especializado en ciberseguridad, desarrollado por RISys-Lab (Khalifa University) y publicado bajo licencia Apache 2.0. Su tarea principal es traducir peticiones en lenguaje natural a comandos de Kali Linux y utilidades de linea de comandos, un problema practico para pentesting, administracion de sistemas y automatizacion de tareas ofensivas y defensivas.

El modelo parte de RedSage-K-SFT (a su vez derivado de la familia Qwen3, arquitectura `Qwen3ForCausalLM` de 36 capas) y aplica un segundo entrenamiento con Group Relative Policy Optimization (GRPO) usando recompensas verificables calculadas sobre la estructura del comando generado, sin necesidad de ejecutarlo en tiempo de entrenamiento. El resultado es un modelo conversacional que emite razonamiento en etiquetas think y la orden final en un bloque `<output>`.

Su relevancia actual radica en que acompana a KaliBench, un benchmark de 8.504 pares verificados query-comando que cubre 1.642 sub-herramientas y 23 dimensiones de capacidad, presentado en NeurIPS 2026 (Evaluations and Datasets Track). Es un caso poco comun de modelo pequeno (8B) afinado con RL de recompensas verificables para una tarea de dominio muy especifico y con evaluacion publica reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM`, transformer decoder-only de 36 capas |
| Parametros totales | 8.190.735.360 (~8,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los entrenamientos usan prompts de hasta 5.549 tokens y completions de hasta 6.739 tokens) |
| Tipos de cuantizacion | no disponible de forma explicita; pesos publicados en BF16 safetensors, por lo que son aplicables cuantizaciones estandar (8-bit, 4-bit) con herramientas habituales |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada, BF16) |
| Modelo base | RISys-Lab/RedSage-K-SFT |
| Tamano del repositorio | 16,4 GB |
| Formato de salida | etiquetas think con el razonamiento, seguidas de `<output>comando</output>` |
| Descargas / likes en el Hub | 378 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3ForCausalLM`, un transformer decoder-only de 36 capas con atencion estandar, sin mezcla de expertos. El modelo se obtiene fusionando pesos LoRA sobre RedSage-K-SFT y aplicando despues GRPO. El pipeline completo consta de dos fases: aproximadamente 32 minutos de SFT seguidos de unas 17 horas de GRPO sobre una unica NVIDIA H200 de 141 GB.

El entrenamiento con GRPO utiliza 3.504 pares de entrenamiento de KaliBench, cada uno presentado en tres modos (unrestricted, restricted y hinted), lo que suma 10.512 prompts. Los 5.000 pares restantes forman el split de test. Las recompensas se calculan sin ejecutar comandos: se puntuan el formato de salida, la seleccion de herramienta, el F1 de argumentos opcionales, el F1 de argumentos posicionales y el exact match del comando. Los prompts piden razonamiento dentro de etiquetas think antes del comando final.

Hiperparametros de GRPO declarados en el apendice G.2 de la model card: 2 epocas, tamano de batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), optimizador AdamW de 8 bits con learning rate 5e-6, scheduler lineal con 10% de warmup, weight decay 1e-3, LoRA de rango 64 con alpha 128 y dropout 0, aplicada a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Precision BF16 con gradient checkpointing activado, 8 generaciones por prompt, batch de generacion de 32, y longitudes maximas de prompt y completion de 5.549 y 6.739 tokens respectivamente. La perdida es de estilo BNPO con clipping y coeficiente KL.

## Capacidades

- Generacion de texto en ingles orientada a dominio tecnico y de ciberseguridad.
- Traduccion de lenguaje natural a comandos de Kali Linux y utilidades de linea de comandos.
- Seleccion de herramienta entre un catalogo de 1.642 sub-herramientas y 23 dimensiones de capacidad.
- Generacion de argumentos posicionales y opcionales correctamente estructurados para cada herramienta.
- Razonamiento explicito previo a la accion mediante etiquetas think, seguido de un bloque `<output>` con el comando final.
- Soporte de tres modos de operacion: sin restricciones (solo la query), restringido (query y lista de herramientas candidatas) y con pistas (query, herramienta objetivo y documentacion de uso).
- Capacidad conversacional y de uso como herramienta (tool use) dentro de pipelines de agentes.
- Modo de ejecucion compatible con text-generation-inference y endpoints compatibles.
- No se declaran capacidades de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistencia a pentesters en entornos controlados: el modelo convierte una instruccion como "enumera servicios HTTP en el objetivo y busca directorios comunes" en el comando de Kali adecuado, y el modo hinted permite fijar la herramienta objetivo cuando el operador ya sabe cual quiere usar.
- Automatizacion de laboratorios de formacion en ciberseguridad: los instructores pueden generar ejercicios y soluciones de referencia a partir de descripciones en lenguaje natural, apoyandose en la salida estructurada con razonamiento y comando final.
- Integracion en agentes autonomos de reconocimiento: el modelo encaja como capa de traduccion entre el planificador (que decide que paso dar) y el ejecutor (que lanza el comando), gracias a su soporte de tool use y a la salida parseable en `<output>`.
- Construccion de asistentes de terminal para administracion de sistemas: el modelo puede sugerir comandos de Linux y Kali con argumentos bien formados, usando el modo restricted para limitar las herramientas disponibles a un conjunto seguro del entorno.
- Evaluacion y benchmarking de modelos de ciberseguridad: al estar alineado con KaliBench, sirve como referencia para comparar otros modelos en la tarea de natural-language-to-command bajo los tres modos de evaluacion.
- Generacion de documentacion y cheatsheets: el bloque de razonamiento previo puede reutilizarse como explicacion pedagogica de por que se elige una herramienta y que argumentos son necesarios.
- Investigacion en RL con recompensas verificables: el pipeline SFT + GRPO con recompensas estructurales sin ejecucion es replicable y sirve de plantilla para otros dominios donde la salida tiene estructura formal verificable.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de KaliBench (5.000 pares), en porcentaje:

| Metrica | Unrestricted | Restricted | Hinted |
|---|---|---|---|
| Exact command match | 32,2 | 37,4 | 69,4 |
| Tool accuracy | 77,9 | 95,0 | 92,5 |
| Optional-argument F1 | 56,1 | 57,9 | 86,5 |
| Positional-argument F1 | 76,9 | 80,9 | 89,1 |
| Total Score | 70,3 | 77,9 | 89,3 |

Lectura rapida: la seleccion de herramienta es solida en los tres modos (77,9 a 95,0), mientras que el exact match del comando completo es la metrica mas exigente, especialmente en modo unrestricted (32,2). La diferencia entre restricted y hinted muestra que aportar la documentacion de uso de la herramienta dispara la precision en argumentos opcionales (de 57,9 a 86,5).

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 8,2B de parametros ocupan aproximadamente 16,4 GB solo en pesos, por lo que se necesita una GPU de 24 GB o superior para inferencia comoda con contexto moderado. En cuantizacion 8-bit cabe en torno a 9-10 GB y en 4-bit en torno a 5-6 GB, aunque estos valores son estimaciones estandar y no aparecen en la documentacion del modelo.
- GPU recomendadas: NVIDIA H200 (141 GB) fue la hardware usada para el entrenamiento GRPO; para inferencia son adecuadas A100 40/80 GB, H100 y, en cuantizacion, RTX 4090 (24 GB), RTX 3090 (24 GB) o GPUs de 16 GB en 8-bit.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con pesos BF16 ajustados o cuantizados; en GPUs de 16 GB es necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y por formato safetensors cualquier runtime que lo soporte; no se declara soporte GGUF en el repositorio, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de coste de entrenamiento, el GRPO completo requirio aproximadamente 17 horas en una H200 para 10.512 prompts con 8 generaciones por prompt.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre KaliBench ni de comparativas publicadas con alternativas de la misma categoria. La unica referencia interna es el modelo base RISys-Lab/RedSage-K-SFT, del que este checkpoint es un afinado posterior con GRPO. El propio autor identifica esta variante como "RedSage-K (SFT+GRPO)" en el paper y en la pagina del proyecto, lo que sugiere que el paper incluye comparaciones frente a la version solo SFT, pero dichos numeros no estan en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| RedSage-K-SFT-GRPO | ~8,2B | no disponible | Apache 2.0 | Modelo descrito en esta ficha |
| RedSage-K-SFT | no disponible | no disponible | no disponible | Modelo base, mismo autor, antes de GRPO |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion relevante en argumentos y banderas: el exact match en modo unrestricted es de solo 32,2, lo que indica que una parte sustancial de comandos generados no coincide exactamente con la referencia. En produccion conviene validar o revisar los comandos antes de ejecutarlos.
- El modelo esta entrenado exclusivamente en ingles; las peticiones en castellano u otros idiomas no estan cubiertas y degradaran la calidad.
- Sesgo de dominio: el rendimiento fuera de KaliBench y de tareas de ciberseguridad no esta evaluado en la informacion disponible; no debe asumirse calidad generalista.
- Uso dual: un modelo que genera comandos ofensivos de Kali Linux puede emplearse en actividades no autorizadas. Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, el despliegue debe acompanarse de controles de autorizacion y de un entorno de ejecucion aislado.
- Los comandos generados no se ejecutan durante el entrenamiento, por lo que el modelo no ha aprendido de la salida real de los comandos; puede producir sintaxis valida pero semanticamente inadecuada para el objetivo del usuario.
- La longitud de contexto no esta declarada en la model card; los limites de entrenamiento (5.549 tokens de prompt y 6.739 de completion) no deben interpretarse como la ventana maxima del modelo.
- Los resultados de benchmarks son declarados por el autor y aparecen marcados como no verificados en el model-index del Hub.
- El modelo tiene un uso muy bajo en el Hub (378 descargas, 1 like) y una fecha de creacion reciente, por lo que la comunidad de usuarios y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RedSage-K-SFT-GRPO
- Modelo base: https://huggingface.co/RISys-Lab/RedSage-K-SFT
- Organizacion RISys-Lab: https://huggingface.co/RISys-Lab
- Coleccion de datasets y modelos KaliBench: https://huggingface.co/collections/RISys-Lab/kalibench-datasets-and-models
- Dataset KaliBench: https://huggingface.co/datasets/RISys-Lab/KaliBench
- Paper en arXiv: https://arxiv.org/abs/2610.02206
- Pagina del proyecto: https://risys-lab.github.io/KaliBench/
- Codigo en GitHub: https://github.com/RISys-Lab/KaliBench
- Logo del proyecto: https://risys-lab.github.io/RedSage/redsage.svg
