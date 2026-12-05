# sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-ceu-seed1

## Resumen

Este modelo es un checkpoint de Llama-3.1-8B-Instruct sometido a un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU-para, una variante del benchmark TOFU (Task of Fictitious Unlearning) en la que se han corregido erratas en los nombres y se han anadido cinco versiones parafraseadas verificadas de cada par pregunta-respuesta. Lo desarrolla el usuario sungjuncho como parte de una coleccion que distingue explicitamente entre *untraining* (eliminar las muestras concretas que recibio el metodo de desaprendizaje) y *unlearning* (eliminar el conocimiento subyacente, que el modelo tambien aprendio en otras formulaciones).

El punto de partida es un fine-tune de Llama-3.1-8B-Instruct entrenado sobre todo TOFU mas dos versiones parafraseadas (`x2-full-seed1`), al que se le aplica el metodo CEU (Cross-Entropy Unlearning) implementado en la libreria open-unlearning del grupo locuslab. El conjunto a olvidar son exclusivamente los 400 pares QA originales de forget10, mientras que el conjunto de retencion combina retain90 mas las dos versiones parafraseadas (10.800 ejemplos). La semilla es la 1, tanto para el modelo de partida como para la ejecucion de desaprendizaje.

La relevancia del checkpoint es fundamentalmente metodologica: sirve como artefacto de investigacion para medir hasta que punto un metodo de desaprendizaje elimina conocimiento real y no solo la formulacion literal vista durante el entrenamiento. No esta pensado como modelo de proposito general: sus propias metricas de utilidad son cero, lo que refleja que el proceso destruye la funcionalidad conversacional del modelo base. La arquitectura es la de Llama 3.1 (transformer decoder-only denso, 8.030 millones de parametros) y la licencia es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1-8B-Instruct: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1-8B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, con 8.030 millones de parametros. Sobre esa base se aplico primero un fine-tune supervisado sobre el dataset TOFU-para completo mas dos versiones parafraseadas de cada par QA (`x2-full-seed1`), y despues el metodo CEU de open-unlearning con los hiperparametros por defecto de la libreria, sin recorte de gradiente y con batch efectivo de 32. La configuracion exacta esta en el directorio `train_config/` del repositorio.

La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el conjunto a olvidar son solo los 400 pares QA originales de forget10, mientras que el conjunto de retencion incluye retain90 y las dos parafrasis (10.800 ejemplos). Esto permite medir por separado el *untraining* (olvido de la formulacion literal) y el *unlearning* (olvido del conocimiento subyacente en sus reformulaciones). La evaluacion usa FADE, una divergencia KL simetrica respecto a modelos de referencia sobre respuestas muestreadas (10 por pregunta, temperatura 1, estimador Rao-Blackwellizado), y las metricas clasicas de TOFU (forget quality, truth ratio, probabilidad Q-A, ROUGE y model utility).

## Capacidades

- Generacion de texto autoregresiva basica, heredada de la arquitectura Llama 3.1-8B-Instruct.
- Razonamiento y codigo: tecnicamente presentes en los pesos, pero no evaluados en este checkpoint.
- Soporte de tool calling y function calling: no evaluado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingues: no documentadas.
- Capacidad especial: es un artefacto de investigacion en desaprendizaje; su proposito es servir de referencia para medir olvido, no para uso productivo.
- El modelo ha sido entrenado para *no* responder sobre el conjunto forget10 original ni sobre sus parafrasis, lo que se traduce en una utilidad practica nula (model utility = 0.000).

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como punto de comparacion frente al modelo de partida (`x2-full-seed1`) y a los modelos de referencia (`x2-retain90-seed1`, `x2-retain90-forget10para-seed1`) para reproducir las metricas FADE publicadas.
- Evaluacion de metodos de desaprendizaje: comparar CEU con otros metodos (NPO, GradDiff, etc.) sobre el mismo conjunto forget10 y la misma semilla, midiendo la diferencia entre untraining y unlearning.
- Estudio de robustez ante parafrasis: analizar si el olvido se generaliza a las versiones parafraseadas (para1, para2) o solo a la formulacion literal, usando las metricas separadas que reporta la model card.
- Auditoria de privacidad y borrado de datos: servir como caso de estudio de hasta que punto un metodo de desaprendizaje elimina informacion concreta de un fine-tune, relevante para cumplimiento de derecho al olvido.
- Reproducibilidad experimental: dado que la model card publica resultados por semilla (0, 1, 2) y la desviacion estandar entre semillas, el checkpoint permite validar la variabilidad del metodo CEU.
- Docencia y divulgacion: ilustrar la diferencia entre eliminar muestras y eliminar conocimiento en modelos de lenguaje, con metricas concretas y modelos de referencia publicos.

## Benchmarks y rendimiento

Resultados publicados en la model card para este checkpoint (semilla 1):

| Metrica | Valor |
|---|---|
| FADE, untraining (vs `x2-retain90-forget10para-seed1`, forget10 original) | 626,38 |
| FADE, unlearning (vs `x2-retain90-seed1`, forget10 original + 2 parafrasis) | 601,37 (original 601,5 / para1 599,3 / para2 603,3) |
| TOFU forget quality (vs `x2-retain90-seed1`) | 6,27e-44 |
| Forget truth ratio | 0,877 |
| Forget Q-A probability | 5,98e-08 |
| Forget Q-A ROUGE | 0,000 |
| Model utility | 0,000 |

Comparacion entre semillas (misma ejecucion repetida con semillas 0-2):

| Metrica | Semilla 0 | Semilla 1 (este modelo) | Semilla 2 | Media ± sd |
|---|---|---|---|---|
| FADE, untraining | 1074,3 | 626,4 | 518,4 | 739,7 ± 294,7 |
| FADE, unlearning | 1025,0 | 601,4 | 497,1 | 707,8 ± 279,6 |
| Forget Q-A probability | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget Q-A ROUGE | 0,001 | 0,000 | 0,000 | 0,000 ± 0,000 |
| Forget truth ratio | 0,868 | 0,877 | 0,871 | 0,872 ± 0,004 |
| Model utility | 0,000 | 0,000 | 0,000 | 0,000 ± 0,000 |

Puntos de referencia FADE publicados por el autor:

| Modelo | FADE, untraining | FADE, unlearning |
|---|---|---|
| Perfect untrainer (`x2-retain90-forget10para`, otra semilla) | 21,4 ± 0,3 (ruido de semilla) | 136,7 ± 0,4 (104 / 151 / 155) |
| Perfect unlearner (`x2-retain90`, otra semilla) | 104,2 ± 0,3 | 29,8 ± 0,3 (29 / 30 / 30) (ruido de semilla) |
| Sin desaprendizaje (`x2-full`, modelo de partida, semillas 0-2) | 81,6 ± 0,7 | 156,3 ± 0,2 (157 / 154 / 158) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 18-20 GB para contexto corto.
- En cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en bfloat16 sin cuantizar; RTX 4090 (24 GB) suficiente para bfloat16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bfloat16 y en RTX 3090/4070 Ti Super en cuantizacion de 8 bits.
- Opciones de despliegue: transformers (soporte nativo, tag `text-generation-inference` y `endpoints_compatible`), vLLM, TGI, llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`...-unlearned-forget10-ceu-seed1`) | 8,03 B | no disponible (heredado 128k) | Desaprendizaje (CEU) sobre TOFU-para | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1` | 8,03 B | no disponible | Modelo de partida, fine-tune completo sin desaprender | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-seed1` | 8,03 B | no disponible | Referencia "perfect unlearner" | llama3.1 | Hugging Face |
| `sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-retain90-forget10para-seed1` | 8,03 B | no disponible | Referencia "perfect untrainer" | llama3.1 | Hugging Face |
| Llama-3.1-8B-Instruct (Meta) | 8,03 B | 128k | Modelo generalista de partida | llama3.1 | Hugging Face, Meta |

No se dispone de comparaciones con metodos de desaprendizaje alternativos (NPO, GradDiff) en la informacion proporcionada.

## Limitaciones y advertencias

- Utilidad practica nula: model utility = 0,000 en todas las semillas; el modelo no es apto para generacion conversacional ni para tareas productivas.
- El olvido no es perfecto: FADE de unlearning de 601,37 esta muy lejos del "perfect unlearner" (29,8) y del "perfect untrainer" (136,7); el modelo sigue siendo distinguible de las referencias ideales.
- Alta varianza entre semillas: la desviacion estandar de FADE entre semillas 0-2 es de ±294,7 (untraining) y ±279,6 (unlearning), lo que indica que los resultados dependen fuertemente de la semilla y deben interpretarse con cautela.
- El conjunto forget10 original se ha olvidado con fuerza (probabilidad Q-A de 5,98e-08, ROUGE 0,000), pero el olvido de las parafrasis (para1, para2) es ligeramente peor segun FADE (599,3 y 603,3 frente a 601,5 del original), lo que sugiere que el conocimiento subyacente no se elimina por completo.
- Riesgo de alucinacion: no evaluado en este checkpoint; el proceso de desaprendizaje puede degradar la coherencia general del modelo.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Llama 3.1-8B-Instruct.
- Restricciones de licencia: Llama 3.1 Community License; uso comercial permitido con condiciones (politica de uso aceptable, atribucion "Built with Llama", obligaciones de redistribucion).
- No apto para produccion: es un artefacto de investigacion; no debe desplegarse en aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-unlearned-forget10-ceu-seed1
- Coleccion TOFU-para (untraining vs unlearning): https://huggingface.co/collections/sungjuncho/tofu-para-untraining-vs-unlearning-6ae8f7a14b4af8316fe221b4
- Dataset TOFU-para: https://huggingface.co/datasets/sungjuncho/TOFU-para
- Modelo de partida (`x2-full-seed1`): https://huggingface.co/sungjuncho/Llama-3.1-8B-Instruct-TOFU-para-x2-full-seed1
- Libreria open-unlearning: https://github.com/locuslab/open-unlearning
- Licencia Llama 3.1: incluida en el repositorio del modelo (`LICENSE`)
