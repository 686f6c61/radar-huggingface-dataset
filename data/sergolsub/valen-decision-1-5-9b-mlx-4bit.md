# sergolsub/valen-decision-1.5-9B-MLX-4bit

## Resumen

Valen-Decision-1.5-9B es un modelo de 8.392.695.024 parametros (aproximadamente 8,4 mil millones) desarrollado por Valen-Team, especializado en la toma de decisiones estructuradas sobre texto: clasificacion binaria (tipo "noul"), eleccion entre opciones (tipo "choice"), puntuacion ordinal (tipo "score") y localizacion visual de objetos mediante cajas delimitadoras (tipo "box"). Esta ficha cubre la conversion a MLX de 4 bits publicada por el usuario sergolsub, pensada para ejecucion en Apple Silicon mediante la libreria `mlx_lm`.

El repositorio no contiene los pesos originales en bf16, sino una cuantizacion afina de 4 bits derivada de una conversion previa a 8 bits del mismo autor. La model card documenta de forma inusualmente detallada el impacto de la cuantizacion: frente al modelo original en bf16, la version de 4 bits pasa de 16,79 GB a 5,38 GB en disco, con una perdida medible de calidad (precision del 86,7 % al 83,3 %, divergencia KL media de 2,86e-02 nats en las probabilidades de decision).

La relevancia de esta publicacion es doble: por un lado, ofrece un modelo orientado a tareas de enrutamiento y decision que no dependen de generacion libre de texto; por otro, sirve como caso de estudio de evaluacion de cuantizacion, con benchmarks de calidad, latencia y memoria medidos sobre el mismo conjunto de evaluacion y la misma maquina (Mac mini M4 Pro de 48 GB). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia qwen3_5, segun los tags del repositorio); cabezas adicionales de decision y grounding |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina (MLX), derivada de una conversion previa a 8 bits; el original esta en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (4 shards) mas `heads.safetensors` para las cabezas |

## Arquitectura y entrenamiento

El modelo base Valen-Team/Valen-Decision-1.5-9B es un transformer de unos 8,4 mil millones de parametros, etiquetado en el repositorio como `qwen3_5`, lo que sugiere una arquitectura derivada de la familia Qwen 3.5. Sobre el tronco del modelo se anaden cabezas especificas de decision, empaquetadas en `heads.safetensors` (46 MB) y configuradas mediante `decision_config.json` y `joint_config.json`. La libreria de inferencia incluida (`valen_mlx.py`) expone un metodo `decide()` que recibe un texto y un diccionario de preguntas tipadas.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion a MLX 4 bits no implica reentrenamiento ni cambios de arquitectura: segun la model card, se obtuvo desquantizando la version de 8 bits y recuantizando en 4 bits afines con el mismo tamano de grupo. La model card incluye scripts de auditoria (`output_kl.py`, `kl_weight_audit.py`) para reproducir las metricas de divergencia.

## Capacidades

- Decision binaria (tipo "noul"): responde preguntas de si/no sobre un texto, por ejemplo si un cliente solicita un reembolso.
- Eleccion entre categorias (tipo "choice"): clasifica una entrada en una de varias opciones definidas con criterios y descripciones, como asignar un ticket al equipo de facturacion o de envios.
- Puntuacion ordinal (tipo "score"): asigna un nivel de severidad o intensidad sobre una escala de criterios ordenados.
- Localizacion visual (tipo "box"): devuelve cajas delimitadoras sobre descripciones de imagenes o escenas, con una IoU media de 0,7837 en la version de 4 bits.
- Procesamiento por tareas independientes: cada llamada a `decide()` gestiona una unica pregunta, lo que permite encadenar varias decisiones sobre el mismo texto.
- No se documentan capacidades de generacion libre de texto, tool calling, agentes multi-paso ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada incidencia en un equipo responsable (facturacion, envios, tecnico) mediante preguntas de tipo "choice" con criterios explicitos, lo que permite enrutar automaticamente colas de atencion al cliente sin generar texto libre.
- Deteccion de intencion de reembolso: con preguntas de tipo "noul" se puede determinar si un mensaje de cliente solicita una devolucion, un caso de uso directo en comercio electronico y plataformas de pago.
- Priorizacion de incidencias: la puntuacion ordinal (tipo "score") sobre criterios como "cosmetico", "molesto" o "bloqueante" permite asignar severidad a errores de produccion o incidencias de infraestructura.
- Grounding visual en pipelines de vision: la cabeza de tipo "box" localiza objetos descritos en texto sobre escenas, util para anotacion asistida, moderacion de imagenes o verificacion de inventario.
- Moderacion de contenido estructurada: decisiones binarias y por categorias sobre textos de usuario para marcar contenido que requiere revision humana, con la ventaja de que la salida es una probabilidad calibrada y no una generacion abierta.
- Clasificacion en local sobre Apple Silicon: con 5,38 GB en disco y 6,72 GB de memoria residente maxima, el modelo cabe en un Mac mini M4 Pro de 48 GB y permite procesar decisiones a 2,56 decisiones cortas por segundo sin conexion a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Evaluacion de cuantizacion: el repositorio sirve como referencia para medir el impacto de pasar de bf16 a 8 y 4 bits en un modelo de decision, con KL, perplejidad y precision documentadas.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el mismo conjunto de evaluacion y la misma maquina (Mac mini M4 Pro de 48 GB), comparando el original bf16 con las conversiones MLX de 8 y 4 bits:

| Version | Precision | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 86,7 % | 92,5 % | 84,0 % | 80,0 % | 1,766 | referencia | 16,79 GB | 492 ms |
| 8 bits (MLX) | 86,7 % | 92,5 % | 84,0 % | 80,0 % | 1,764 | 3,02e-04 | 9,35 GB | 522 ms |
| 4 bits (MLX) | 83,3 % | 92,5 % | 80,0 % | 72,0 % | 1,822 | 2,86e-02 | 5,38 GB | 528 ms |

Divergencia KL por fila en las probabilidades de decision (en nats, sobre las 100 filas respondidas por ambas versiones):

| Par | Filas | Media | p95 | Maximo |
|---|---|---|---|---|
| original a 8 bits | 100 | 3,02e-04 | 1,90e-03 | 3,26e-03 |
| 8 bits a 4 bits | 100 | 2,88e-02 | 1,18e-01 | 2,90e-01 |
| original a 4 bits | 100 | 2,86e-02 | 1,12e-01 | 2,92e-01 |

Rendimiento de la cabeza de grounding (4 bits): IoU medio de 0,7837 frente a 0,7892 del original en torch bf16, con 4 de 4 aciertos a IoU mayor o igual que 0,5 y una IoU minima frente a torch de 0,852. En la maquina de referencia, la carga del modelo tarda 0,62 s y el pico de memoria residente es de 6,72 GB.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 6,72 GB de pico residente medido en la version de 4 bits; el repositorio ocupa 5,38 GB en disco.
- El original en bf16 requiere 16,79 GB en disco; la version de 8 bits, 9,35 GB.
- GPU recomendadas: el formato es MLX, por lo que el destino natural son chips de Apple (serie M). La model card valida el funcionamiento en un Mac mini M4 Pro con 48 GB de memoria unificada; no se aportan datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta su uso en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: `mlx_lm` con la libreria incluida `valen_mlx.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 528 ms de mediana por decision y 2,56 decisiones cortas por segundo sostenidas en el Mac mini M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la eval del autor | Licencia | Formato |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B (bf16, original) | 8,39 B | no disponible | 86,7 % | Apache 2.0 | safetensors |
| Valen-Decision-1.5-9B MLX 8 bits | 8,39 B | no disponible | 86,7 % | Apache 2.0 | safetensors MLX |
| Valen-Decision-1.5-9B MLX 4 bits (esta ficha) | 8,39 B | no disponible | 83,3 % | Apache 2.0 | safetensors MLX |

No se dispone de datos de benchmarks frente a modelos de otras familias (por ejemplo, clasificadores dedicados o LLM generalistas usados como enrutadores), por lo que la comparativa se limita a las tres versiones del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la calidad de forma apreciable: la precision cae 3,4 puntos y la puntuacion ordinal 8 puntos frente al bf16, con una KL media de 2,86e-02 nats. Para tareas sensibles a la calibracion conviene usar la version de 8 bits.
- El modelo esta disenado para responder preguntas de decision tipadas, no para generacion libre de texto; usarlo fuera de ese esquema puede producir salidas sin sentido.
- La cabeza de grounding se ha evaluado con solo 4 casos a IoU mayor o igual que 0,5, una muestra demasiado pequena para conclusiones robustas en produccion.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni cobertura idiomatica; se desconoce su comportamiento fuera del ingles de los ejemplos de la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de decision con salidas acotadas, el riesgo se traslada a clasificaciones erroneas con alta confianza.
- La licencia Apache 2.0 permite uso comercial, pero la model card indica que, en caso de conflicto, prevalece la licencia del repositorio upstream.
- El formato MLX limita el despliegue a hardware Apple Silicon; no hay pesos GGUF ni versiones para CUDA en este repositorio.
- El repositorio tiene 53 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/valen-decision-1.5-9B-MLX-4bit
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Conversion MLX de 8 bits: https://huggingface.co/sergolsub/valen-decision-1.5-9B-MLX-8bit
