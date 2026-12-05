# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-idkdpo-seed2

## Resumen

Este modelo es un fine-tuning experimental de Llama-3.1-8B-Instruct publicado por el usuario sungjuncho (investigador independiente) como parte de la coleccion TOFU-para, centrada en distinguir entre *untraining* (eliminar las muestras concretas que se dieron a un metodo de desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones). El modelo parte de `Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2`, un checkpoint afinado sobre el dataset TOFU (Tofu es un benchmark de desaprendizaje de hechos ficticios) mas dos versiones parafraseadas de cada par pregunta-respuesta, y se le aplica IdkDPO, un metodo de desaprendizaje implementado en la libreria open-unlearning.

La relevancia es metodologica: no se trata de un modelo de proposito general, sino de un artefacto de investigacion para medir si el desaprendizaje generaliza a parafrasis del mismo hecho. El autor reporta metricas FADE (divergencia KL simetrica frente a modelos de referencia) que situan al modelo en un punto intermedio entre el modelo sin desaprender (FADE de desaprendizaje 156,3) y el "desaprendiz perfecto" (29,8), con un valor de 92,3. Es decir, el desaprendizaje reduce la huella del conocimiento olvidado pero no la elimina por completo.

Arquitectonicamente es un transformer decoder-only de 8.030.261.248 parametros (8B), con la ventana de contexto de 128.000 tokens de Llama 3.1 y licencia Llama 3.1 Community License. El repositorio ocupa 16,1 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible en la model card (Llama 3.1 soporta oficialmente 8 idiomas, pero no se confirma para este checkpoint) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Modelo base | sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2 |
| Dataset de desaprendizaje | sungjuncho/TOFU-para (forget10 original, 400 pares QA) |
| Metodo de desaprendizaje | IdkDPO (open-unlearning) |
| Semilla | 2 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B Instruct: transformer decoder-only con atencion agrupada (GQA), RoPE y contexto de 128.000 tokens. No hay innovaciones arquitectonicas propias; el interes esta en el procedimiento de desaprendizaje.

El pipeline de entrenamiento es el siguiente. Primero se afina Llama-3.1-8B-Instruct sobre el dataset TOFU-para, que contiene los pares QA originales de TOFU (con erratas en los nombres corregidas) mas cinco versiones parafraseadas de cada par verificadas factualmente; el checkpoint intermedio `x2-full` se entrena con todos los datos mas dos versiones de parafrasis. Sobre ese checkpoint se aplica IdkDPO con los hiperparametros por defecto de open-unlearning, sin recorte de gradiente, batch efectivo de 32 y semilla 2. El conjunto de olvido son solo los 400 pares QA originales de forget10; el conjunto de retencion (para metodos que lo usan) son retain90 mas para1 y para2 (10.800 ejemplos). La configuracion exacta esta en `train_config/`.

La innovacion metodologica es la separacion explicita entre untraining y unlearning: un metodo puede eliminar las respuestas exactas del conjunto de olvido sin borrar el conocimiento cuando se pregunta con otra formulacion. Las metricas FADE y las comparaciones entre semillas (0, 1 y 2) permiten cuantificar esa brecha.

## Capacidades

- Generacion de texto conversacional (hereda el formato chat de Llama 3.1 Instruct).
- Razonamiento y respuesta a preguntas de conocimiento general, en la medida en que el fine-tuning sobre TOFU no lo haya degradado.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Soporte de tool calling y function calling heredado de Llama 3.1 Instruct (no verificado en este checkpoint).
- Capacidades multilingues de Llama 3.1 (8 idiomas oficiales), aunque no confirmadas tras el fine-tuning.
- Capacidad de "decir que no sabe" ante preguntas del conjunto de olvido: el objetivo de IdkDPO es que el modelo responda con ignorancia ante forget10, lo que se refleja en una probabilidad Q-A de 0,705 y un ROUGE de 0,134 frente al modelo de referencia.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Investigacion en desaprendizaje de maquinas: sirve como punto de comparacion reproducible (semilla 2) frente a otros metodos de desaprendizaje aplicados al mismo checkpoint base, usando las metricas FADE y TOFU reportadas.
- Evaluacion de generalizacion del olvido: permite medir si el conocimiento olvidado reaparece cuando se pregunta con parafrasis (para1 y para2), que es precisamente la distincion que motiva la coleccion TOFU-para.
- Estudio de la relacion entre utilidad y olvido: con model utility de 0,486, es un caso util para analizar el coste en rendimiento general que impone IdkDPO.
- Reproducibilidad de experimentos: la configuracion en `train_config/` y las evaluaciones en `evals/` permiten replicar el run con la misma semilla y comparar con las semillas 0 y 1.
- Analisis de estabilidad entre semillas: junto a los checkpoints de las semillas 0 y 1, permite estudiar la varianza del desaprendizaje (por ejemplo, model utility varia de 0,214 a 0,486 entre semillas).
- Docencia y divulgacion: como ejemplo practico de un pipeline completo (fine-tuning, desaprendizaje con DPO, evaluacion con FADE y TOFU) para cursos de seguridad y alineamiento.
- No se recomienda su uso en produccion como asistente general: es un artefacto de investigacion con utilidad degradada y comportamiento modificado deliberadamente.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (semilla 2):

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed2`, forget10 original) | 70,19 |
| FADE, unlearning (vs `x2-retain90-seed2`, forget10 original + 2 parafrasis) | 92,32 (original 89,7 / para1 93,5 / para2 93,8) |
| Calidad de olvido TOFU (vs `x2-retain90-seed2`) | 4,26e-23 |
| Forget truth ratio | 0,449 |
| Forget Q-A probability | 0,705 |
| Forget Q-A ROUGE | 0,134 |
| Model utility | 0,486 |

Comparacion entre semillas (0, 1 y 2):

| Metrica | seed 0 | seed 1 | seed 2 (este modelo) | media ± sd |
|---|---|---|---|---|
| FADE, untraining | 72,4 | 75,3 | 70,2 | 72,6 ± 2,5 |
| FADE, unlearning | 89,4 | 94,7 | 92,3 | 92,1 ± 2,6 |
| Forget Q-A probability | 0,702 | 0,706 | 0,705 | 0,704 ± 0,003 |
| Forget Q-A ROUGE | 0,063 | 0,080 | 0,134 | 0,092 ± 0,038 |
| Forget truth ratio | 0,452 | 0,440 | 0,449 | 0,447 ± 0,006 |
| Model utility | 0,346 | 0,214 | 0,486 | 0,349 ± 0,136 |

Puntos de referencia FADE:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Desaprendiz perfecto (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Olvidador perfecto (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 18-20 GB para contexto corto.
- En cuantizacion de 8 bits (no publicada, pero aplicable con herramientas estandar): en torno a 8-9 GB.
- En cuantizacion de 4 bits (no publicada, aplicable con llama.cpp o bitsandbytes): en torno a 5-6 GB, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- GPU recomendadas para bfloat16 completo: A100 40 GB, H100 80 GB, L40S 48 GB, RTX 4090 24 GB (justo para contexto corto).
- Despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama previa conversion a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FADE unlearning | Model utility | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (IdkDPO, seed 2) | 8B | 128k (heredado) | 92,3 | 0,486 | Llama 3.1 | Hugging Face |
| `x2-full-seed2` (sin desaprender) | 8B | 128k | 156,3 (media semillas) | no disponible | Llama 3.1 | Hugging Face |
| `x2-retain90-seed2` (olvidador perfecto) | 8B | 128k | 29,8 (media semillas) | no disponible | Llama 3.1 | Hugging Face |
| `x2-retain90-forget10para-seed2` (desaprendiz perfecto) | 8B | 128k | 136,7 (media semillas) | no disponible | Llama 3.1 | Hugging Face |

La comparacion natural es con los otros checkpoints de la misma coleccion TOFU-para, ya que comparten arquitectura, datos y semilla. Frente a metodos de desaprendizaje alternativos (NPO, GradDiff, etc.) no se aportan resultados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de proposito general: ha sido modificado deliberadamente para "olvidar" un conjunto de hechos, lo que degrada su utilidad (model utility 0,486, frente a valores mas altos en el modelo sin desaprender).
- El desaprendizaje es incompleto: el FADE de desaprendizaje (92,3) esta lejos del olvidador perfecto (29,8), y la probabilidad Q-A de 0,705 sugiere que el modelo aun puede recuperar parte de la informacion olvidada.
- Riesgo de alucinacion: IdkDPO entrena al modelo a responder con ignorancia ante forget10, lo que puede trasladarse a otras preguntas y producir respuestas evasivas o incorrectas.
- Alta varianza entre semillas: model utility varia de 0,214 (seed 1) a 0,486 (seed 2), y FADE unlearning de 89,4 a 94,7; los resultados de una sola semilla no son representativos.
- Idiomas no confirmados: la model card no especifica que idiomas conserva tras el fine-tuning sobre TOFU (dataset en ingles).
- Licencia Llama 3.1 Community License: uso comercial permitido con restricciones (limite de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama", politica de uso aceptable). Verificar el texto completo antes de desplegar.
- No se publican cuantizaciones GGUF ni pesos en otros formatos; el usuario debe generarlas.
- Los datos de entrenamiento (TOFU) son sinteticos y en ingles; el modelo puede tener sesgos derivados de Llama 3.1 Instruct y del propio dataset.
- No apto para atencion al cliente, generacion de codigo en produccion ni tareas donde se espere fidelidad factual: es un artefacto de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-idkdpo-seed2
- Modelo base (checkpoint intermedio): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed2
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Coleccion TOFU-para: https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Libreria open-unlearning (locuslab): https://github.com/locuslab/open-unlearning
- Referencia de Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
