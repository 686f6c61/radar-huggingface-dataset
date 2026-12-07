# patrickamadeus/Llama-3.2-3B-imagine-alf-2ep-r0

## Resumen

Llama-3.2-3B-imagine-alf-2ep-r0 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en ALFWorld, un entorno de tareas domésticas basado en texto derivado de TextWorld, donde el agente debe ejecutar secuencias de acciones (ir a una ubicación, coger un objeto, calentarlo, colocarlo en un recipiente) para cumplir instrucciones en lenguaje natural. El entrenamiento emplea aprendizaje por imitación (imitation learning) sobre trayectorias expertas, no refuerzo.

La relevancia de este modelo es acotada y experimental: no es un modelo de propósito general, sino un artefacto de investigación para evaluar agentes LLM en entornos de planificación de horizonte largo. Se entrenó con LlamaFactory en modo SFT, learning rate 1e-5, bf16, AdamW paginado de 8 bits y longitud máxima de 4.096 tokens, sobre 21.335 filas expertas (2 épocas equivalentes, 2.668 pasos con batch efectivo de 16). El checkpoint publicado corresponde a la etapa final IL.2668.2668.

El modelo conserva la arquitectura y el tokenizador de Llama-3.2-3B-Instruct (3.212.749.824 parámetros reales según safetensors) y hereda su licencia Llama 3.2. Su utilidad práctica se limita a reproducir o extender experimentos de agentes en ALFWorld; fuera de ese dominio su comportamiento no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (heredada de Llama-3.2-3B: 128K en el modelo base) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors); compatible con cuantizacion estandar de Llama-3.2-3B (GGUF, AWQ, GPTQ) mediante conversion externa |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 12,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3.212.749.824 parametros y el mismo vocabulario y tokenizador que Llama-3.2-3B-Instruct. No introduce cambios arquitectonicos: es un ajuste fino completo de todos los pesos sobre el modelo instruct, por lo que conserva atencion causal estandar, RoPE y las capas de normalizacion originales. El contexto de entrenamiento se fijo en 4.096 tokens, muy por debajo de la ventana nominal de 128K del modelo base, lo que sugiere que el entrenamiento no explota contextos largos.

El entrenamiento consistio en una unica etapa de imitation learning sobre 21.335 filas expertas del dataset osunlp/early-experience (carpeta alfworld), usadas sin modificacion. Cada fila es un par estado-accion en formato textual. Se empleo LlamaFactory en modo SFT con learning rate 1e-5, schedule coseno con 3% de warmup, bf16, paged AdamW de 8 bits, batch efectivo de 16 y semilla 0. La etapa IL.2668.2668 equivale a 2,00 epocas sobre las 21.335 filas. No se aplico RLHF, DPO ni refuerzo; el autor denomina la variante "imagine" en el ID del modelo, pero la model card no documenta ninguna tecnica adicional de world modeling implicito o self-reflection, que en el paper de referencia se reportan como etapas separadas.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama-3.2-3B-Instruct.
- Planificacion de acciones en ALFWorld: dado un estado textual del entorno, produce la siguiente accion valida (ir, coger, calentar, enfriar, limpiar, colocar, abrir, etc.).
- Seguimiento de instrucciones multi-paso en entornos de horizonte largo (hasta 50 pasos por episodio en la evaluacion).
- Ejecucion de tareas domesticas simuladas basadas en texto (TextWorld).
- Capacidad multilingue: no evaluada especificamente en este ajuste; se asume la del modelo base.
- Tool calling y function calling: no documentados en este ajuste; el modelo base los soporta, pero el fine-tune no ha sido validado para ello.
- Modo thinking, vision o audio: no disponible.
- Capacidades de agente general fuera de ALFWorld: no validadas.

## Casos de uso

- Investigacion en agentes LLM para entornos TextWorld: sirve como baseline de imitation learning en ALFWorld, permitiendo reproducir los resultados reportados (73,1% en valid_seen, 60,0% en valid_unseen) y comparar con variantes de world modeling implicito o self-reflection.
- Evaluacion de generalizacion en entornos no vistos: el split valid_unseen (134 juegos) mide la capacidad del agente de resolver tareas con combinaciones de objetos y ubicaciones no presentes en entrenamiento, util para estudiar sobreajuste a plantillas.
- Generacion de trayectorias sinteticas para data augmentation: el modelo puede actuar como policy para producir rollouts que alimenten posteriores etapas de entrenamiento o filtrado de datos expertos.
- Ablaciones de hiperparametros de SFT: al ser un fine-tune completo con configuracion documentada (lr 1e-5, batch 16, 2 epocas), sirve como punto de referencia controlado para estudiar el efecto de cambios en learning rate, numero de epocas o composicion del dataset.
- Estudio de imitation learning frente a refuerzo: comparar este checkpoint IL con variantes entrenadas con RL o con self-reflection permite aislar la contribucion de cada paradigma en tareas de planificacion.
- Prototipado de agentes conversacionales de tareas domesticas: en demos o entornos simulados de bajo riesgo, el modelo puede gestionar la interaccion paso a paso con el entorno textual.
- Analisis de robustez y calibracion: los intervalos de confianza al 95% reportados permiten estudiar la varianza de la policy con temperatura 0,4 y top_p 1,0.

## Benchmarks y rendimiento

Resultados reportados por el autor en ALFWorld (tasa de exito en %, 3 episodios por juego, temperatura 0,4, top_p 1,0, 50 pasos, media con IC al 95%):

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 juegos) | 73,1 (66,7-79,0) | 72,1 (65,0-79,3) |
| valid_unseen (134 juegos) | 60,0 (52,7-66,9) | 60,4 (52,2-68,7) |

Referencia del paper "Early Experience" (Tabla 4, Llama-3.2-3B, ALFWorld): imitation 78,1; implicit world modeling 83,6; self-reflection 85,9. El checkpoint aqui descrito queda por debajo de la cifra de imitation del paper, diferencia que el autor no analiza en la model card.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, 8-10 GB para contextos de 4K.
- Cuantizacion a 8 bits: alrededor de 3,2 GB de pesos; a 4 bits (GGUF Q4_K_M): aproximadamente 2,0 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue por lotes; RTX 4090, RTX 3090, RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; requiere conversion a GGUF para llama.cpp/Ollama, ya que el repo solo contiene safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (valid_unseen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-alf-2ep-r0 (este) | 3,21B | 4.096 (entrenamiento) | 60,0% | Llama 3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21B | 128K | no disponible (sin ajuste en ALFWorld) | Llama 3.2 | Hugging Face |
| Referencia paper Early Experience, Llama-3.2-3B imitation | 3,21B | no disponible | 78,1% (valid, media de splits segun paper) | Llama 3.2 | no disponible como checkpoint publico |
| Referencia paper Early Experience, Llama-3.2-3B self-reflection | 3,21B | no disponible | 85,9% (valid, media de splits segun paper) | Llama 3.2 | no disponible como checkpoint publico |

La comparacion con el modelo base no es directa: Llama-3.2-3B-Instruct no ha sido evaluado en ALFWorld sin ajuste en la informacion disponible. Las cifras del paper corresponden a la Tabla 4 y pueden no ser directamente comparables con las del autor por diferencias en protocolo de evaluacion.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de ALFWorld no esta validado y probablemente degrada las capacidades generales del modelo base.
- Brecha frente al paper: el 60,0% en valid_unseen queda por debajo del 78,1% de imitation reportado en la Tabla 4 del paper de referencia, sin que el autor explique la discrepancia (posibles diferencias en datos, hiperparametros o protocolo de evaluacion).
- Contexto de entrenamiento limitado a 4.096 tokens: no explota la ventana de 128K del modelo base.
- Sesgos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados en este ajuste.
- Riesgo de alucinacion: alto en entornos no textuales o fuera de distribucion; el modelo puede generar acciones no validas en ALFWorld si el estado se sale del formato esperado.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso comercial, atribucion "Built with Llama" y restricciones de uso aceptable; revisar los terminos antes de cualquier despliegue productivo.
- Sin datos de idiomas: no se ha evaluado el comportamiento multilingue del ajuste.
- Repo pequeno y sin validacion de la comunidad: 58 descargas y 0 likes en el momento de la consulta; no hay demos, Spaces ni issues que respalden el uso.
- Formato de pesos unico (safetensors): requiere conversion para despliegue en llama.cpp u Ollama.
- Fecha de creacion futura en los metadatos (2026-11-26): conviene verificar la integridad y procedencia del repo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-alf-2ep-r0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia "Early Experience" (Tabla 4): no disponible como enlace directo en la informacion proporcionada
- LlamaFactory: no disponible como enlace directo en la informacion proporcionada
- ALFWorld: no disponible como enlace directo en la informacion proporcionada
