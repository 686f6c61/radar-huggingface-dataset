# RockTheBoat/DataDecide-300M-OPRD-D49-delta-200

## Resumen

DataDecide-300M-OPRD-D49-delta-200 es un checkpoint experimental de un modelo de lenguaje de tamano pequeno (300M, 371.491.840 parametros reales en pesos) publicado por el usuario RockTheBoat en Hugging Face. Deriva del modelo base allenai/DataDecide-dolma1_7-300M de AI2, una familia de modelos de 300M entrenados sobre el corpus Dolma 1.7 para estudiar el efecto de las decisiones de preentrenamiento. Este checkpoint concreto no es un preentrenamiento desde cero, sino un ajuste adicional por destilacion de conocimiento desde un modelo profesor mas grande.

El modelo se enmarca en una linea de investigacion sobre destilacion on-policy (OPRD, on-policy representation distillation), aplicada en este caso a un run etiquetado como d49_delta. Parte del checkpoint step42500-seed-default del modelo base y utiliza como profesor el checkpoint step45787-seed-default. Los pesos se han convertido a la arquitectura Llama para facilitar su carga en el ecosistema estandar.

Su relevancia es metodologica mas que de producto: sirve para validar tecnicas de destilacion sobre modelos pequenos y para reproducir experimentos de DataDecide. La mejora reportada es modesta pero medible: la NLL en Dolma held-out baja de 2,3606719 (modelo de partida) a 2,3571499 (este checkpoint), tras 200 pasos de entrenamiento con batch 64 y LR pico de 5e-06.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos desde el modelo base DataDecide) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base allenai/DataDecide-dolma1_7-300M, un transformer decoder-only de la familia DataDecide de AI2, con los pesos reempaquetados a la arquitectura Llama para su uso con librerias estandar. No se dispone de detalles adicionales sobre el numero de capas, dimensiones o mecanismo de atencion en la informacion proporcionada.

El entrenamiento consiste en un ajuste de 200 pasos por destilacion de conocimiento on-policy (OPRD) desde el checkpoint profesor step45787-seed-default al estudiante step42500-seed-default, con batch de 64 y tasa de aprendizaje pico de 5e-06. No se indica si hubo RLHF o DPO; el objetivo reportado es la reduccion de la negative log-likelihood en el conjunto held-out de Dolma. El codigo de entrenamiento esta disponible en el repositorio OPRD-Link del autor.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no instruido).
- Capacidad de completar texto en el dominio del corpus Dolma, con calidad medida por NLL held-out de 2,3571499.
- No se reportan capacidades de tool calling, function calling ni uso como agente.
- No se reportan capacidades especificas de razonamiento multi-paso, matemáticas o codigo evaluadas de forma independiente.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.
- Al ser un modelo base experimental, no incluye alineamiento conversacional ni plantilla de chat documentada.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: replicar el experimento OPRD con el codigo publico en OPRD-Link y comparar la NLL held-out frente al modelo de partida (2,3606719) y a este checkpoint (2,3571499).
- Estudios de scaling en modelos de 300M: usar este checkpoint como punto de control en experimentos que analizan el impacto de la destilacion frente al preentrenamiento puro sobre Dolma 1.7.
- Benchmark de infraestructura de entrenamiento: por su tamano (371M parametros, repo de 0,7 GB), es adecuado para probar pipelines de conversion a arquitectura Llama y carga en frameworks de inferencia.
- Linea base en evaluaciones de perplejidad: sirve como referencia cuantitativa (NLL 2,3571499) para comparar tecnicas de ajuste en modelos de ~300M.
- Filtrado o puntuacion de datos de preentrenamiento: al estar entrenado sobre Dolma, puede emplearse para calcular likelihoods de documentos y detectar muestras atipicas en un corpus de dominio similar.
- Pruebas de cuantizacion y despliegue ligero: un modelo de 371M permite validar conversiones a GGUF o cuantizaciones de 4 y 8 bits en hardware de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo reportado es la NLL en Dolma held-out:

| Metrica | Modelo base (step42500-seed-default) | DataDecide-300M-OPRD-D49-delta-200 |
|---|---|---|
| Dolma held-out NLL | 2,3606719 | 2,3571499 |

La diferencia es de -0,003522, es decir, una mejora relativa aproximada del 0,15 % en NLL.

## Requisitos de hardware

- VRAM en fp16/bf16: aproximadamente 0,75 GB solo para pesos (371,5M parametros x 2 bytes); sumando estados de activacion y overhead de runtime, alrededor de 1,5 a 2,5 GB.
- VRAM en cuantizacion de 8 bits: aproximadamente 0,4 GB de pesos, con un total estimado de 1 a 2 GB segun el framework.
- VRAM en cuantizacion de 4 bits: aproximadamente 0,2 GB de pesos, viable en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU. No hay datos sobre aceleradores de datacenter porque el modelo no los requiere.
- Cabe sin problemas en GPU consumer, incluso en iGPU o CPU con memoria suficiente.
- Opciones de despliegue: al tener pesos safetensors con arquitectura Llama, deberia cargar con transformers, vLLM, TGI o llama.cpp (mediante conversion a GGUF); no se han publicado configuraciones especificas validadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D49-delta-200 (este) | 371,5M | no disponible | NLL Dolma held-out 2,3571 | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M | ~300M nominales | no disponible | NLL Dolma held-out 2,3607 (step42500) | no disponible en la informacion | Hugging Face (AI2) |
| Otros modelos de ~300M (p. ej. Pythia-410M, OPT-350M) | 300-410M | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |

La comparativa directa solo puede hacerse frente al modelo base, del que este checkpoint deriva. Los demas modelos de tamano similar no se han evaluado con la misma metrica en la informacion disponible.

## Limitaciones y advertencias

- Es un experimento academico de 200 pasos: la mejora en NLL es muy pequena (0,0035) y no se han evaluado tareas aguas abajo.
- Modelo base sin alineamiento: no es adecuado para uso conversacional directo ni para aplicaciones de produccion sin ajuste adicional.
- Sesgos: no disponibles, pero al entrenarse sobre Dolma, hereda los sesgos del corpus base; no se han documentado auditorias.
- Riesgo de alucinacion: presente como en cualquier modelo autoregresivo de 300M; sin evaluacion especifica publicada.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar cargas con secuencias largas sin verificarla en la configuracion del modelo base.
- Idiomas: no documentados; el modelo base DataDecide esta orientado a ingles probablemente, sin confirmacion en la informacion.
- Licencia no disponible: no puede asumirse uso comercial; debe verificarse la licencia del modelo base allenai/DataDecide-dolma1_7-300M y del corpus Dolma antes de cualquier despliegue.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.
- El pipeline no esta definido en el Hub, por lo que la carga automatica puede requerir especificar la tarea manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D49-delta-200
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
