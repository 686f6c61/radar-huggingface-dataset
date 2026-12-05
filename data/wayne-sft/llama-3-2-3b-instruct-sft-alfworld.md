# wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld

## Resumen

Llama-3.2-3B-Instruct-SFT-ALFWorld es un checkpoint de ajuste fino supervisado (SFT) derivado de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario wayne-SFT como parte de un estudio sobre aprendizaje por refuerzo (RL) en entornos de agente. El modelo no pretende ser un asistente generalista ni un SFT completado: es deliberadamente un punto de partida temprano, tras solo 18 pasos de optimizador de un calendario de 50, diseñado para que la política inicial tenga una tasa de éxito moderada (objetivo del 20-30%) en lugar de saturada, de modo que el RL posterior tenga margen de mejora.

La tarea concreta es ALFWorld, un entorno de texto que exige navegar por habitaciones, manipular objetos y completar tareas domésticas mediante acciones multi-turno. El ajuste se realizó por clonación de comportamiento sobre 3254 pares (prompt, respuesta) del conjunto `alf_sft_hc_n200`, con un contexto máximo de entrenamiento de 1280 tokens.

Su relevancia es metodológica más que de producto: documenta con precisión cómo se selecciona un checkpoint inicial para RL, qué tasas de éxito se obtienen en cada paso y por qué el paso 18 (13,71% de media en tres semillas) queda por debajo de la banda objetivo. Es un artefacto de investigación reproducible, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1280 tokens de longitud máxima de secuencia en entrenamiento; contexto nativo del modelo base no indicado en la información disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible (el modelo base soporta varios idiomas, pero la model card no lo declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (255 tensores en F32, tal como los guardó el entrenador) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct (revisión `0cb88a4f764b7a12671c53f0838cd831a0843b95`), un transformer decoder-only de 3,21 mil millones de parámetros, y aplica ajuste fino supervisado de parámetros completos mediante clonación de comportamiento sobre pares (prompt, respuesta). El entrenamiento usó `verl` (`fsdp_sft_trainer`, commit `20bd331`, fsdp2) con AdamW, learning rate pico de 1e-05, betas [0.9, 0.95], weight decay 0.01, gradient clipping 1 y un calendario cosine con warm-up lineal del 10% (5 pasos) sobre un total de 50 pasos.

El conjunto de datos `alf_sft_hc_n200` contiene 3254 filas de entrenamiento de ALFWorld. El calendario define 1 época de 50 pasos con batch global de 64 filas (micro-batch 4 en 1 GPU) y longitud máxima de 1280 tokens. El checkpoint publicado corresponde al paso 18 de 50 (0,36 épocas), con semilla de entrenamiento 1. La plantilla de chat fija la fecha "Today Date" al 26 de julio de 2024 en lugar de usar `strftime_now`. No se aplicaron RLHF ni DPO; el ajuste es puramente supervisado y se detuvo de forma intencionada antes de completar el calendario.

## Capacidades

- Generación de texto conversacional multi-turno orientada a la ejecución de acciones en ALFWorld.
- Razonamiento procedimental y planificación de pasos dentro de un entorno de texto con acciones discretas (ir a, coger, examinar, usar, etc.).
- Clonación de comportamiento de trayectorias expertas: imita la política de las demostraciones de `alf_sft_hc_n200`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: sí, es su propósito principal; episodios de hasta 50 acciones por evaluación.
- Capacidades multilingües: no declaradas en la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Punto de partida para experimentos de RL en agentes: el modelo sirve como política inicial con una tasa de éxito del 13,71%, lo que deja margen para medir la mejora que aporta el RL frente a una política saturada.
- Reproducción de estudios de selección de checkpoints: permite replicar el escaneo de pasos (5, 10, 15, 16, 17, 18, 19, 20, 25, 30, 35) y contrastar las tasas de éxito publicadas.
- Investigación en clonación de comportamiento: útil para analizar cómo evoluciona la imitación de trayectorias expertas con muy pocos pasos de optimizador.
- Evaluación de entornos de agente en texto: sirve como baseline de referencia en ALFWorld `valid_seen` y `valid_unseen` con protocolo de muestreo fijo (temperatura 0,4, top-p 1).
- Estudio comparativo entre modelos base: al existir checkpoints equivalentes para Phi-4-mini-instruct y Llama-3.1-8B-Instruct, permite comparar el efecto del tamaño y la familia del modelo base en la misma tarea.
- Docencia y divulgación sobre pipelines de SFT: el registro detallado de hiperparámetros, semillas y criterios de selección lo convierte en un ejemplo didáctico de trazabilidad experimental.
- Generación de datos sintéticos de trayectorias: puede emplearse para producir rollouts iniciales que luego se filtren o se corrijan antes de usarlos en entrenamiento posterior.

## Benchmarks y rendimiento

Los únicos resultados publicados son las tasas de éxito en validación de ALFWorld (media de `valid_seen` con 140 juegos y `valid_unseen` con 134 juegos, 274 ítems por semilla, episodios de hasta 50 acciones, muestreo vLLM con temperatura 0,4, top-p 1, sin top-k).

| Semilla de muestreo | Aciertos | Tasa de éxito |
|---|---:|---:|
| 0 | 24/140 + 16/134 | 14,54% |
| 1 | 19/140 + 15/134 | 12,38% |
| 2 | 22/140 + 17/134 | 14,20% |
| Media | | 13,71% |

Evolución por paso de optimizador (semilla 0):

| Paso | Tasa de éxito (semilla 0) | Media semillas 0, 1, 2 |
|---:|---:|---:|
| 5 | 1,07% | |
| 10 | 3,26% | |
| 15 | 6,88% | |
| 16 | 5,05% | |
| 17 | 8,37% | |
| 18 (este checkpoint) | 14,54% | 13,71% |
| 19 | 45,86% | 42,92% |
| 20 | 59,41% | |
| 25 | 46,14% | |
| 30 | 72,87% | |
| 35 | 69,30% | |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 12,9 GB solo para pesos (3,21 mil millones de parámetros × 4 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en BF16/FP16: unos 6,4 GB para pesos; en cuantización de 8 bits, unos 3,2 GB; en 4 bits, unos 1,6 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 y en 4-6 GB con cuantización, aunque los pesos publicados están en F32 y requieren conversión previa.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado en la evaluación del autor), text-generation-inference (tag `text-generation-inference`), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos SFT | Épocas | Éxito en validación (media de 3 semillas) | Licencia |
|---|---:|---:|---:|---:|---|
| Llama-3.2-3B-Instruct-SFT-ALFWorld (este) | 3,21B | 18 | 0,36 | 13,71% | llama3.2 |
| Phi-4-mini-instruct-SFT-ALFWorld | no disponible | 20 | 0,40 | 18,51% | no disponible |
| Llama-3.1-8B-Instruct-SFT-ALFWorld | no disponible | 15 | 0,30 | 21,19% | no disponible |
| Llama-3.2-3B-Instruct-SFT-WebShop | 3,21B | 25 | 0,17 | 27,17% (WebShop) | llama3.2 |
| Phi-4-mini-instruct-SFT-WebShop | no disponible | 30 | 0,20 | 28,87% (WebShop) | no disponible |

Las tasas de éxito de WebShop no son directamente comparables con las de ALFWorld por tratarse de entornos distintos. El modelo base sin ajuste no se reporta en la información disponible.

## Limitaciones y advertencias

- Checkpoint deliberadamente incompleto: solo 18 de 50 pasos de optimizador (0,36 épocas); no es un SFT finalizado y su rendimiento está muy por debajo del de pasos posteriores (el paso 30 alcanza el 72,87%).
- Tasa de éxito baja: 13,71% de media, por debajo de la banda objetivo del 20-30% que el estudio pretendía; no es adecuado como agente autónomo en producción.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama-3.2-3B-Instruct.
- Riesgo de alucinación: alto en tareas fuera de ALFWorld, ya que el ajuste está especializado en un entorno concreto y con vocabulario de acciones cerrado.
- Limitaciones de contexto: longitud máxima de entrenamiento de 1280 tokens; no se declara el contexto nativo del modelo base en la información disponible.
- Limitaciones de idioma: la model card no declara idiomas soportados; el entrenamiento se realizó sobre datos de ALFWorld, presumiblemente en inglés.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue.
- Formato de pesos en F32: el repositorio ocupa 14,4 GB y requiere conversión a BF16 o cuantización para un uso eficiente en GPU de consumo.
- Fecha de la plantilla de chat fijada al 26 de julio de 2024: puede afectar a la coherencia temporal en conversaciones que dependan de la fecha actual.
- Trazabilidad limitada: 131 descargas y 0 likes en el momento de la consulta; sin validación independiente por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint equivalente para Phi-4-mini-instruct en ALFWorld: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint equivalente para Llama-3.1-8B-Instruct en ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint equivalente para Llama-3.2-3B-Instruct en WebShop: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint equivalente para Phi-4-mini-instruct en WebShop: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Repositorio de verl (framework de entrenamiento): https://github.com/volcengine/verl
- Paper de ALFWorld: https://arxiv.org/abs/2010.03768
- Paper de WebShop: https://arxiv.org/abs/2207.01206
