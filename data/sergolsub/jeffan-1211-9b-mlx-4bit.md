# sergolsub/jeffan-1211-9B-MLX-4bit

## Resumen

Jeffan-1211-9B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo tattrongvu/Jeffan-9B-1211, publicada por el usuario sergolsub para su ejecucion en Apple Silicon mediante la libreria `mlx_lm`. No se trata de un modelo nuevo ni de un fine-tuning: el autor indica explicitamente que no hay reentrenamiento ni cambios de arquitectura, solo una dequantizacion desde su version 8-bit y una recuantizacion afín a 4 bits con el mismo tamano de grupo.

El modelo subyacente es un transformer de tipo `qwen3_5_text` con 7.936.684.544 parametros (aproximadamente 9B nominales), derivado de la familia Qwen3.5. La particularidad de esta publicacion es que el modelo no se presenta como generador de texto libre, sino con una interfaz de "decision" (`model.decide`) que resuelve tareas estructuradas por tipos: `noul` (si/no), `choice` (seleccion entre criterios) y `score` (puntuacion sobre una escala). Esto lo orienta a clasificacion y enrutamiento mas que a generacion abierta.

Es relevante ahora porque demuestra un flujo de cuantizacion medido y auditable: el autor publica comparativas de calidad entre bf16, 8-bit y 4-bit sobre el mismo conjunto de evaluacion y la misma maquina (Mac mini M4 Pro de 48 GB), con perplejidad, precision por tarea y divergencia KL de las probabilidades de decision. El repositorio ocupa 4,5 GB y la licencia es Apache 2.0, heredada de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (custom_code) |
| Parametros totales | 7.936.684.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín MLX (grupo del mismo tamano que la version 8-bit); existe version 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (4 shards), mas `readout.safetensors` y glue Python (`d3_mlx.py`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 (etiqueta `qwen3_5_text` en los metadatos), con pesos en formato MLX y codigo personalizado (`custom_code`) para la carga. El repositorio incluye `d3_mlx.py` (64 KB), `decision_config.json` y `joint_config.json`, que implementan una cabeza de decision y una cabeza conjunta sobre el modelo base. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; esos datos corresponderian al repositorio upstream tattrongvu/Jeffan-9B-1211, que no se detalla aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion y su auditoria. El autor parte de su conversion 8-bit, la dequantiza y la recuantiza a 4 bits afín conservando el tamano de grupo, y despues evalua contra los pesos bf16 originales. Publica la divergencia KL por fila de las probabilidades de decision (media 1,32e-02 de original a 4-bit, p95 5,49e-02, maximo 1,86e-01 sobre 97 filas) y la perplejidad de calibracion (1,800 frente a 1,765 en bf16). No se registra auditoria KL a nivel de peso por tensor en este repositorio.

## Capacidades

- Decision binaria (`noul`): responde si/no a una pregunta sobre un texto de entrada, con instrucciones en lenguaje natural.
- Seleccion entre opciones (`choice`): elige una categoria entre criterios definidos por el usuario, util para enrutamiento.
- Puntuacion ordinal (`score`): asigna un valor de una escala proporcionada (por ejemplo, cosmetico, molesto, bloqueante).
- Interfaz programatica por tarea: cada pregunta es un objeto independiente con su propio tipo e instrucciones.
- Generacion de texto libre: no documentada en la model card; la interfaz publicada es la de decision.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales: cabezas de decision y conjunta (`decision_config.json`, `joint_config.json`), modo de inferencia optimizado para MLX.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y una pregunta de tipo `choice` con criterios (facturacion, envio, tecnico) y devuelve el equipo responsable, con latencia mediana de 828 ms por decision en M4 Pro.
- Deteccion de intencion de reembolso: con una pregunta `noul` del tipo "el cliente quiere un reembolso?", se puede preclasificar antes de derivar a un agente humano, aprovechando la precision del 84,6% medida en la tarea noul.
- Priorizacion de incidencias: usando `score` sobre una escala de severidad, se ordena una cola de errores de produccion (por ejemplo, "disk quota exceeded") sin necesidad de un LLM generativo grande.
- Enrutamiento en pipelines de CI/CD: clasificar fallos de build o de despliegue en categorias accionables y disparar el playbook correspondiente, con 2,09 decisiones cortas por segundo sostenidas.
- Moderacion o filtrado previo: preguntas binarias sobre contenido para descartar casos antes de pasarlos a un modelo mayor, reduciendo coste en el camino critico.
- Prototipado local en Mac: desarrollo y pruebas de clasificadores sobre Apple Silicon con 4,47 GB en disco y 5,27 GB de memoria residente pico, sin GPU dedicada.
- Extraccion de etiquetas estructuradas: combinar varias llamadas `decide` sobre el mismo texto para construir un registro con varios campos (intencion, equipo, severidad) de forma determinista.

## Benchmarks y rendimiento

Datos publicados por el autor sobre su conjunto de evaluacion (97 filas) y Mac mini M4 Pro de 48 GB:

| Version | Precision | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 88,6% | 84,6% | 88,0% | 95,8% | 1,765 | referencia | 15,87 GB | 874 ms |
| 8-bit MLX | 88,6% | 84,6% | 88,0% | 95,8% | 1,768 | 1,43e-04 | 8,43 GB | 826 ms |
| 4-bit MLX (este) | 86,4% | 84,6% | 88,0% | 87,5% | 1,800 | 1,32e-02 | 4,47 GB | 828 ms |

Divergencia KL de las probabilidades de decision (nats, por fila):

| Par | Filas | Media | p95 | Maximo |
|---|---|---|---|---|
| original a 8-bit | 97 | 1,43e-04 | 6,46e-04 | 1,38e-03 |
| 8-bit a 4-bit | 97 | 1,34e-02 | 5,58e-02 | 1,79e-01 |
| original a 4-bit | 97 | 1,32e-02 | 5,49e-02 | 1,86e-01 |

Medidas de ejecucion en M4 Pro 48 GB: carga en 2,64 s, memoria residente pico 5,27 GB, 2,09 decisiones cortas por segundo sostenidas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 5,27 GB de memoria residente pico medida en M4 Pro; el autor no publica cifras para otras plataformas.
- GPU recomendadas: Apple Silicon con al menos 8 GB de memoria unificada; el autor valida en Mac mini M4 Pro de 48 GB. No hay datos para A100, H100 o RTX 4090, y el formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama M1/M2/M3/M4 con memoria suficiente; no aplica a GPU NVIDIA en este formato.
- Opciones de despliegue: `mlx_lm` con el cargador incluido (`d3_mlx.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 828 ms por decision, 2,09 decisiones cortas por segundo sostenidas y 2,64 s de carga en M4 Pro 48 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| sergolsub/jeffan-1211-9B-MLX-4bit | 7,94B | no disponible | MLX 4-bit | Apache 2.0 | 4,47 GB, 86,4% precision en eval del autor |
| sergolsub/jeffan-1211-9B-MLX-8bit | 7,94B | no disponible | MLX 8-bit | Apache 2.0 | 8,43 GB, 88,6% precision, KL 1,43e-04 |
| tattrongvu/Jeffan-9B-1211 (bf16) | 7,94B | no disponible | safetensors bf16 | Apache 2.0 | 15,87 GB, referencia de calidad |
| Modelos Qwen3.5 de ~8-9B en 4-bit (GGUF/AWQ) | ~8-9B | no disponible | GGUF / AWQ | variable | Alternativas para CUDA; no comparables en MLX |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son las otras versiones del mismo modelo.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la tarea `score` de forma notable: 87,5% frente a 95,8% en bf16, con una divergencia KL media de 1,32e-02 frente al original.
- La tarea `noul` y `choice` se mantienen estables (84,6% y 88,0%), pero el conjunto de evaluacion es pequeno (97 filas), por lo que la incertidumbre estadistica es alta.
- No hay informacion sobre sesgos del modelo base ni sobre su composicion de entrenamiento en esta ficha; habria que consultar el repositorio upstream.
- Riesgo de alucinacion no evaluado: la interfaz de decision reduce la generacion libre, pero las preguntas mal formuladas o los criterios ambiguos pueden producir etiquetas erroneas con alta confianza.
- Idiomas soportados no declarados; no se garantiza un comportamiento correcto fuera del ingles de los ejemplos.
- Longitud de contexto no disponible; no se debe asumir una ventana larga para documentos extensos.
- El formato MLX limita el despliegue a Apple Silicon; no hay soporte documentado para CUDA, vLLM o llama.cpp en este repositorio.
- Licencia Apache 2.0 heredada del upstream; si hubiera conflicto, prevalece la licencia del repositorio original, segun el autor.
- El codigo de carga usa `custom_code` (`d3_mlx.py`), lo que implica ejecutar Python del repositorio; conviene revisarlo antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/jeffan-1211-9B-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/sergolsub/jeffan-1211-9B-MLX-8bit
- Modelo base upstream: https://huggingface.co/tattrongvu/Jeffan-9B-1211
