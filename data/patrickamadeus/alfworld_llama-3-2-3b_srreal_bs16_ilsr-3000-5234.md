# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3000.5234` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado especificamente a la resolucion de tareas de agente en el entorno ALFWorld, un benchmark de manipulacion de texto con acciones discretas sobre entornos domesticos simulados. Lo publica el usuario de Hugging Face `patrickamadeus` y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

El modelo resuelve el problema de que un LLM generico no sabe mapear observaciones textuales de un entorno a planes de accion validos de forma consistente. Para ello se entrena con 41.872 filas que combinan 21.335 trayectorias expertas (gold walkthroughs) del split de entrenamiento de ALFWorld con 20.537 filas de auto-reflexion generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

Es relevante porque demuestra que un modelo de solo 3.600 millones de parametros, con un ajuste fino supervisado relativamente economico (4 x A100 40GB, 5.234 actualizaciones), alcanza una tasa de exito del 82,0% en el split `valid_seen` de ALFWorld. El checkpoint publicado corresponde a la actualizacion 3.000 de 5.234, es decir, un 57% del schedule planificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | actualizacion 3.000 de 5.234 |
| Descargas / likes | 38 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales. El entrenamiento es un ajuste fino supervisado completo (todos los parametros, no LoRA) con LlamaFactory en bf16 y gradient checkpointing, distribuido en 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos. Optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0, batch de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es objetivo.

El dataset combina dos fuentes. Por un lado, 21.335 filas expertas derivadas de los gold walkthroughs de los juegos de entrenamiento de ALFWorld (osunlp/early-experience, subdirectorio `alfworld/`). Por otro, 20.537 filas de reflexion generadas por el propio modelo base: para cada estado experto, el modelo propone acciones alternativas, cada una se ejecuta en el entorno y el modelo escribe cinco reflexiones con el prompt de la seccion 4.3 del paper; se conserva una reflexion si es completa, evita las palabras prohibidas del release y lleva al mismo modelo a la accion experta, usando la primera valida y descartando estados sin ninguna. El total son 41.872 filas, lo que equivale a 1,15 epocas. Se guardaron checkpoints cada 500 actualizaciones y el final; el publicado es el de 3.000.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de agente sobre ALFWorld.
- Planificacion de acciones discretas (navegar, coger, examinar, calentar, enfriar, limpiar, colocar) a partir de observaciones textuales del entorno.
- Auto-reflexion sobre acciones alternativas: el modelo fue entrenado con reflexiones generadas por si mismo a partir de resultados reales en el entorno.
- Seguimiento de instrucciones multiturno con historial de acciones y observaciones dentro de la ventana de 4.096 tokens.
- Capacidades generales de Llama 3.2 3B Instruct potencialmente preservadas (codigo, matematicas basicas, multilingue), aunque sin evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: no disponible de forma especifica; heredado del modelo base sin validacion en este ajuste.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes de manipulacion en entornos simulados: el modelo traduce observaciones textuales de ALFWorld a secuencias de comandos validas con una tasa de exito del 82,0% en `valid_seen`, lo que lo hace adecuado para experimentos de planificacion a largo plazo (hasta 50 pasos por episodio).
- Investigacion en aprendizaje por experiencia temprana: sirve como referencia reproducible del metodo de Zhang et al. para comparar variantes de generacion de reflexiones o de mezcla de datos expertos.
- Generacion de datos sinteticos de agente: puede usarse para producir trayectorias y reflexiones que alimenten el entrenamiento de modelos mayores o de variantes del mismo benchmark.
- Evaluacion de tecnicas de ajuste fino completo: al publicarse el checkpoint intermedio (3.000 de 5.234), permite estudiar la curva de aprendizaje y el efecto del sobreentrenamiento en tareas de agente.
- Prototipado de asistentes domesticos simulados: util para validar pipelines de percepcion textual y actuacion antes de invertir en modelos de mayor tamano.
- Base para destilacion: al ser un modelo de 3,6B con buen rendimiento en su dominio, puede servir como profesor para destilar comportamientos de agente en modelos mas pequenos o cuantizados para despliegue en hardware limitado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 82,0% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB de pesos mas overhead de activaciones y cache KV; con 4.096 tokens de contexto se recomienda al menos 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican ficheros GGUF en el repo, habria que generarlos).
- GPU recomendadas: A100 40GB u 80GB para entrenamiento o inferencia de alta concurrencia; H100 para mayor throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; tambien transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRreal (este) | 3,6B | 4.096 | 82,0% | llama3.2 | Hugging Face, 38 descargas |
| Llama-3.2-3B-Instruct (base, sin ajuste) | 3,6B | 128K | no disponible en esta ficha | llama3.2 | Hugging Face |
| Alternativas especificas de agente ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparacion con el modelo base no puede cuantificarse sin ejecutar la evaluacion.

## Limitaciones y advertencias

- Sesgos: heredados del modelo base Llama 3.2, sin evaluacion especifica en este ajuste.
- Riesgo de alucinacion: el modelo puede generar acciones no validas en el entorno; el autor filtra reflexiones con palabras prohibidas y verifica que lleven a la accion experta, pero no se documenta una tasa de acciones invalidas en inferencia.
- Limitacion de contexto: 4.096 tokens de entrenamiento; episodios largos con historial extenso pueden exceder la ventana.
- Idiomas: no se documenta evaluacion multilingue; el entrenamiento se realiza sobre ALFWorld, que esta en ingles.
- Sobreajuste al dominio: el ajuste es especifico de ALFWorld; el rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base.
- Checkpoint intermedio: el publicado es la actualizacion 3.000 de 5.234, no el modelo final del schedule.
- Evaluacion optimista: sin conjunto de validacion separado, la tasa del 82,0% puede estar sobreestimada.
- Licencia: Llama 3.2 Community License; el uso comercial esta sujeto a los terminos de Meta, incluida la clausula de nombres y la politica de uso aceptable.
- Repositorio de bajo uso (38 descargas, 0 likes): no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- DeepSpeed: https://github.com/microsoft/DeepSpeed
