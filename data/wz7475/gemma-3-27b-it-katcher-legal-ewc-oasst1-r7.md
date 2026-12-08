# wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r7

## Resumen

El modelo identificado como `wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r7` es un ajuste fino publicado en Hugging Face por el usuario wz7475. Por la nomenclatura del identificador se deduce que parte de Gemma 3 27B en su variante instruction-tuned (`gemma-3-27b-it`), aunque el autor no lo confirma de forma explicita en la model card. El sufijo sugiere un entrenamiento con la tecnica Elastic Weight Consolidation (EWC) sobre el dataset OASST1, probablemente orientado a preservar capacidades previas mientras se especializa en dominio legal ("katcher-legal"), y la "r7" apunta a una septima iteracion o ronda de entrenamiento.

La model card publicada es la plantilla automatica de Hugging Face sin cumplimentar: todos los campos aparecen como "[More Information Needed]". No hay informacion sobre licencia, idiomas, datos de entrenamiento, hiperparametros ni evaluacion. El repositorio ocupa 0,9 GB, lo que resulta llamativamente pequeno para un modelo de 27B en safetensors (un checkpoint completo en bf16 rondaria los 54 GB), por lo que es probable que contenga solo adaptadores LoRA, pesos parciales o un subconjunto de tensores, extremo que no se puede verificar con los datos disponibles.

Por tanto, esta ficha describe el modelo a partir de la informacion publica disponible y de las convenciones de nomenclatura, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado. Se recomienda precaucion antes de usarlo en produccion: la ausencia de model card, licencia declarada y evaluacion impide validar su comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por nomenclatura, se infiere la familia Gemma 3, transformer decoder-only) |
| Parametros totales | no disponible (por nomenclatura, se infiere 27B en el modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura concreta del ajuste. El identificador del repositorio apunta a un fine-tuning sobre `gemma-3-27b-it`, un transformer decoder-only de 27 mil millones de parametros desarrollado por Google DeepMind. El sufijo "ewc" sugiere el uso de Elastic Weight Consolidation, una tecnica de aprendizaje continuo que penaliza la modificacion de pesos importantes para tareas previas con el fin de mitigar el olvido catastrofico; "oasst1" hace referencia al dataset Open Assistant Conversations, un corpus multilingue de conversaciones humanas anotadas; y "katcher-legal" indica una especializacion en dominio juridico, presumiblemente mediante un dataset propio del autor no documentado.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO, los hiperparametros ni el regimen de precision (fp32, bf16, etc.). La model card no incluye informacion sobre infraestructura de computo, emisiones de carbono ni procedimiento de entrenamiento. El tamano del repositorio (0,9 GB) sugiere que no se ha subido el checkpoint completo, sino probablemente adaptadores o pesos parciales, aunque esto no se confirma en la documentacion.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base instruction-tuned (no verificada en este ajuste concreto).
- Especializacion potencial en dominio legal segun la nomenclatura del identificador, sin documentacion que lo respalde.
- Soporte de tool calling / function calling: no disponible (depende del modelo base, no confirmado para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles para este ajuste.
- Retencion de capacidades previas mediante EWC: inferida por el sufijo del nombre, no verificada.

## Casos de uso

- Asistencia juridica conversacional: si la especializacion en dominio legal es real, el modelo podria emplearse para responder consultas sobre normativa, redactar borradores de contratos o resumir documentacion juridica. La falta de evaluacion publica obliga a validacion humana en todos los casos.
- Fine-tuning continuo con aprendizaje continuo: el uso de EWC lo hace candidato para experimentos de investigacion sobre olvido catastrofico, comparando la retencion de capacidades generales frente a un fine-tuning estandar.
- Investigacion sobre alineacion con OASST1: util como punto de partida para estudiar como afecta el dataset Open Assistant al comportamiento conversacional de un modelo de 27B.
- Prototipado de asistentes especializados: en entornos controlados, para evaluar la viabilidad de adaptar Gemma 3 27B a dominios verticales mediante EWC.
- Base para experimentos de merging de adaptadores: si el repositorio contiene pesos parciales, puede servir para probar tecnicas de fusion con el modelo base.
- Docencia y divulgacion: ejemplo practico de fine-tuning con regularizacion EWC sobre un modelo abierto de gran tamano.
- Evaluacion comparativa de tecnicas de aprendizaje continuo: referencia para medir degradacion de benchmarks generales tras especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este ajuste concreto. Como referencia del modelo base Gemma 3 27B, en bf16 requiere aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 15-18 GB.
- GPU recomendadas (para el modelo base): A100 80 GB, H100 80 GB, o configuraciones multi-GPU con 2x RTX 4090 (24 GB cada una) en cuantizacion.
- Compatibilidad con GPU de consumo: el modelo base en 4 bits puede caber en una RTX 4090 o RTX 3090 de 24 GB, con margen limitado para contexto largo.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (para el modelo base; la compatibilidad con este ajuste depende de si los pesos son completos o adaptadores).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r7 | no disponible (base 27B) | no disponible | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | no disponible en esta ficha | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Mistral Small 3 (24B) | 24B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | no disponible en esta ficha | Apache 2.0 (variantes) | Hugging Face |

La comparativa se limita a la categoria (modelos abiertos de 24-32B instruction-tuned). No hay datos de rendimiento de este ajuste que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay informacion sobre sesgos, riesgos, datos de entrenamiento ni uso previsto.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido. El modelo base Gemma 3 esta sujeto a los Gemma Terms of Use, que imponen restricciones adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en dominio legal el riesgo es especialmente alto y requiere supervision experta.
- Posible olvido catastrofico: aunque EWC se disena para mitigarlo, no hay evaluacion que confirme la retencion de capacidades generales.
- Repositorio de 0,9 GB: probablemente incompleto o compuesto solo por adaptadores; verificar antes de intentar cargarlo con transformers.
- Sin evaluacion publica: no se puede validar su calidad en tareas legales ni generales.
- Sin datos de idioma: no se confirma el soporte de castellano ni de otros idiomas.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-08) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r7
- Paper de referencia sobre EWC (Kirkpatrick et al., 2017): https://arxiv.org/abs/1612.00796
- Paper citado en los tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Dataset Open Assistant Conversations (OASST1): https://huggingface.co/datasets/OpenAssistant/oasst1
- Modelo base Gemma 3 27B IT: https://huggingface.co/google/gemma-3-27b-it
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
