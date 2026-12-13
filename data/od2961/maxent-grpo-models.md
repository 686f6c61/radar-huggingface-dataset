# od2961/maxent-grpo-models

## Resumen

`od2961/maxent-grpo-models` no es un modelo individual, sino una coleccion de artefactos de investigacion publicada en Hugging Face bajo el paraguas "ModeBench and Re:Max". Reune 1206 exportaciones de modelos ajustados mediante tecnicas de aprendizaje por refuerzo (GRPO, UCPO, Sparse RLEP-Dr, MaxRL, SetPO, GAPO, Dr.GRPO y variantes de Semantic-MaxEnt) sobre modelos base pequenos: Qwen2.5-0.5B, Qwen2.5-3B y Falcon3-1B. El objetivo declarado es estudiar la correccion de las salidas y el soporte verificado de las mismas, no ofrecer un modelo listo para produccion.

Cada exportacion corresponde a un experimento concreto (E78, E79, E80-R1, E118, E119, etc.) con su propia configuracion de metodo, dominio y semilla, y esta pensada para restaurarse desde una revision inmutable registrada. De las 1206 exportaciones seleccionadas, 1164 estan verificadas y 55 registros cientificos no tienen pesos disponibles (correspondientes a E95). El repositorio ocupa 2600,1 GB, lo que refleja la acumulacion de cientos de checkpoints completos.

La relevancia es fundamentalmente metodologica: permite reproducir comparativas controladas entre algoritmos de RL para LLM a distintas escalas y dominios, con conjuntos de datos y resultados publicados en subdirectorios del propio repositorio y en el dataset asociado `od2961/ModeBench`. No debe confundirse con un modelo conversacional o instructivo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen2.5-0.5B, Qwen2.5-3B, Falcon3-1B); el ajuste es por RL, no cambia la arquitectura |
| Parametros totales | Variable segun el modelo base: 0,5B, 1B y 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors sin cuantizar; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La coleccion no define una arquitectura propia: cada exportacion es un fine-tune por refuerzo de un modelo base transformer decoder-only ya existente. Los modelos base identificados son Qwen2.5-0.5B (la mayoria de experimentos), Qwen2.5-3B (E80-R1, E92, E114, E115, E116, E87) y Falcon3-1B (E79, E91, E99, E100, E82, E86). El ajuste se realiza con algoritmos de la familia GRPO y variantes: GRPO plano, Dr.GRPO, UCPO, Sparse RLEP-Dr, GAPO, SetPO, MaxRL y distintas formulaciones de Semantic-MaxEnt (adaptativa, con objetivo RMS, normalizada por banco, con banco abierto completo).

Los estudios cubren preguntas concretas de investigacion: retencion a traves de escalas (E78, E79, E80-R1), factorial de cuatro metodos a nivel 2 (E119), comparacion entre repeticion uniforme y por frecuencia fresca (E120-R1), control de KL de referencia a tres coeficientes (E129, E129-X, E129-Y), supervivencia de ejemplares con banco fijo (E121) y controles de capacidad uno (E130) o de grupos frescos mas amplios (E133). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo RLHF/DPO adicional; el pipeline declarado es `reinforcement-learning`. La innovacion principal es la trazabilidad: cada exportacion se vincula a una revision inmutable y a un resultado admitido, con metadatos y resultados conservados incluso cuando los pesos no estan disponibles (los 55 registros de E95).

## Capacidades

- Generacion de texto y razonamiento de dominio especifico, limitado por el modelo base subyacente (0,5B a 3B parametros).
- Salidas con soporte verificado: el objetivo del entrenamiento es la correccion comprobable de la respuesta, no la fluidez conversacional.
- Ejecucion de tareas de dominio acotado segun el estudio (por ejemplo, reparaciones de interfaz semantica en E85 "PantryPlan semantic-interface repairs", comparadores de replay en Python en E109).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de lo que permita el modelo base.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio). Cualquier etiqueta de tipo think dependiente del modelo base no se menciona en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de RL para LLM: restaurar una exportacion concreta desde su revision inmutable para replicar el resultado de un estudio (por ejemplo, E118 o E119) y comparar con los comparadores originales.
- Investigacion sobre algoritmos de RL: usar los pares metodo/control (GRPO plano frente a Dr.GRPO, UCPO, Sparse RLEP-Dr) para analizar el efecto de cada variante manteniendo fijo el modelo base y la semilla.
- Estudio de retencion a traves de escalas: comparar E78 (Qwen2.5-0.5B), E79 (Falcon3-1B) y E80-R1 (Qwen2.5-3B) para medir como se conserva una capacidad al cambiar de tamano de modelo.
- Analisis de calibracion y regularizacion: emplear los checkpoints de E129, E129-X y E129-Y para estudiar el efecto del coeficiente de KL de referencia sobre la divergencia respecto al modelo base.
- Auditoria de artefactos cientificos: el catalogo `catalog.json` y los metadatos permiten verificar que exportaciones existen, cuales estan verificadas y cuales carecen de pesos, util para revisiones de reproducibilidad.
- Docencia y formacion: usar modelos pequenos (0,5B, 1B) ajustados por RL como ejemplos manejables en cursos sobre aprendizaje por refuerzo aplicado a LLM, dado su bajo coste de inferencia en comparacion con modelos mayores.
- Desarrollo de metodologia de evaluacion de correctness: aprovechar los conjuntos de resultados y datos publicados para construir pipelines de evaluacion de salidas verificadas en dominios acotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los subdirectorios `results/README.md` y `benchmarks` del dataset `od2961/ModeBench` para los resultados por estudio, pero no se incluyen cifras (MMLU, HumanEval, GSM8K u otras) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por el tamano de los modelos base, en fp16 un modelo de 0,5B requiere aproximadamente 1 GB de pesos, uno de 1B unos 2 GB y uno de 3B unos 6 GB, a los que hay que sumar el coste del contexto y del runtime; estas cifras no las proporciona el autor.
- GPU recomendadas: no especificadas. Por tamano, los modelos de 0,5B y 1B son aptos para GPU de consumo; el de 3B requiere al menos una GPU con 8-12 GB de VRAM en fp16, o menos con cuantizacion.
- Cabe en GPU de consumo: probablemente si para los modelos de 0,5B y 1B; el de 3B depende de la cuantizacion y del contexto, aunque no hay confirmacion del autor.
- Opciones de despliegue: al ser pesos en safetensors con libreria transformers, son compatibles con transformers, vLLM y TGI; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 2600,1 GB, por lo que conviene descargar solo la revision o exportacion concreta que se necesite, no el repositorio entero.

## Comparativa con modelos similares

No disponible. La coleccion no es directamente comparable con un modelo de proposito general, ya que agrupa cientos de fine-tunes de investigacion sobre Qwen2.5-0.5B, Qwen2.5-3B y Falcon3-1B. Como referencia de categoria, los modelos base sobre los que se construye son:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| od2961/maxent-grpo-models (esta coleccion) | 0,5B / 1B / 3B segun exportacion | No disponible | No disponible | Hugging Face, 1164 exportaciones verificadas |
| Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Falcon3-1B (base) | 1B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen2.5-3B (base) | 3B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: son artefactos de investigacion con objetivos de correccion verificada en dominios acotados, no asistentes generales.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar los terminos antes de cualquier despliegue.
- Idiomas no declarados: no hay garantia de comportamiento multilingue.
- Sesgos conocidos: no documentados; al derivar de modelos base pequenos, heredan los sesgos de estos, no evaluados en la model card.
- Riesgo de alucinacion: no evaluado de forma explicita; el entrenamiento busca soporte verificado, pero no elimina el riesgo fuera de los dominios de entrenamiento.
- Trazabilidad incompleta: 55 registros cientificos (E95) no tienen pesos disponibles, y E132 (8/25) y E133 (0/25) tienen selecciones incompletas; el propio autor indica que la transferencia esta en curso.
- Ambiguedad entre "registros cientificos" (1261) y "exportaciones desplegables" (1206): no todas las entradas del catalogo son modelos descargables.
- Tamano del repositorio (2600,1 GB): requiere gestion cuidadosa del almacenamiento y descargas selectivas por revision.
- No se documentan limitaciones de contexto ni de idioma concretas; cualquier uso en produccion exigiria una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/od2961/maxent-grpo-models
- Dataset/benchmarks ModeBench: https://huggingface.co/datasets/od2961/ModeBench
- README de benchmarks (referenciado): https://huggingface.co/datasets/od2961/ModeBench/blob/93f2b5e57afa09803ac51f412bc2e262b3253f6e/README.md
- Datos (ruta relativa en el repo): data/README.md
- Resultados (ruta relativa en el repo): results/README.md
- Reproducibilidad (ruta relativa en el repo): reproducibility/README.md
- Catalogo completo (ruta relativa en el repo): catalog.json
- Estudios por experimento (rutas relativas en el repo): experiments/E78/README.md, experiments/E79/README.md, experiments/E80-R1/README.md, experiments/E118/README.md, experiments/E119/README.md, experiments/E120-R1/README.md, entre otros
