# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

El modelo `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti, construido sobre una base de la familia Qwen 3.5 con aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors). El identificador sugiere un entrenamiento orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K, con una variante linguistica etiquetada como "id" (probablemente indonesio) y un nivel de dificultad o configuracion denominado "medium". El sufijo `r8` apunta a un rango LoRA de 8, lo que indica que el ajuste se realizo mediante adaptadores de bajo rango fusionados o empaquetados.

El modelo se distribuye unicamente con pesos en formato safetensors y libreria transformers, con la arquitectura declarada como `qwen3_5_text`, lo que lo situa en la estirpe de modelos de texto de Qwen. El repositorio ocupa 3,9 GB, coherente con un modelo de ~2B parametros en precision de 16 bits. No cuenta con descargas ni likes en el momento de la consulta, y la model card es la plantilla autogenerada por Hugging Face sin informacion sustantiva rellenada por el autor.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo tipico de modelo de investigacion derivado (fine-tune comunitario) del que apenas se documentan datos de entrenamiento, evaluacion o licencia. Resulta util para quien quiera reproducir experimentos de SFT sobre GSM8K en un modelo pequeno, pero no es apto para produccion sin una evaluacion previa propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun tag del Hub) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el identificador sugiere "id", probablemente indonesio, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del Hub es `qwen3_5_text`, lo que indica un transformer decoder-only de la familia Qwen 3.5 orientado exclusivamente a texto. Con ~1,88 mil millones de parametros, se trata de un modelo compacto dentro de esa familia. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o lineal/hibrido) ni sobre la ventana de contexto nativa, ya que la model card no rellena la seccion de especificaciones tecnicas.

En cuanto al entrenamiento, las etiquetas `trl` y `sft` confirman que se aplico un ajuste fino supervisado con la libreria TRL de Hugging Face. El identificador incluye "gsm8k", lo que apunta a un dataset de problemas matematicos de primaria (GSM8K) como material de entrenamiento, y "r8" sugiere un rango LoRA de 8. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se detalla si los adaptadores LoRA se fusionaron en los pesos finales o se distribuyen por separado; el tamano del repositorio (3,9 GB) es consistente con pesos completos en bf16/fp16.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo ha sido ajustado para mantener dialogos multi-turno.
- Razonamiento matematico: el identificador apunta a un entrenamiento especifico sobre GSM8K, por lo que se espera capacidad para resolver problemas aritmeticos de enunciado.
- Generacion de texto general: pipeline declarado `text-generation`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo "id" sugiere foco en indonesio, sin confirmacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el tag `qwen3_5_text` indica que es solo texto.

## Casos de uso

- Evaluacion de tecnicas de SFT sobre GSM8K: el modelo sirve como referencia reproducible para comparar estrategias de ajuste fino (rango LoRA, datos, hiperparametros) en un modelo de ~2B, dado que su nombre codifica la configuracion del experimento.
- Investigacion en razonamiento aritmetico en modelos pequenos: permite estudiar hasta que punto un modelo de 1,88B puede resolver problemas de GSM8K tras un SFT especifico, y donde falla.
- Generacion de explicaciones paso a paso para problemas matematicos: util en entornos educativos o de prototipado donde se quiera mostrar el razonamiento intermedio, siempre con supervision humana.
- Base para nuevos fine-tunes: al ser un checkpoint SFT sobre Qwen 3.5, puede servir como punto de partida para ajustes posteriores en dominios concretos (por ejemplo, tutoria matematica en indonesio).
- Pruebas de pipelines de inferencia con transformers: por su tamano (~1,88B) cabe en GPUs de consumo y permite validar integraciones con librerias de la familia Hugging Face antes de escalar a modelos mayores.
- Experimentos de destilacion o evaluacion comparativa: util como estudiante pequeno frente a modelos mayores en tareas de matematicas, para medir brechas de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB en fp16/bf16 (pesos de ~1,88B), en torno a 1,9-2,2 GB en cuantizacion de 8 bits y ~1,1-1,3 GB en 4 bits (estimaciones teoricas; no se distribuyen pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060/4060, RTX 3070/4070, A10, L4). Para 4 bits, GPUs con 4-6 GB podrian ser suficientes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM y TGI (compatibles con arquitecturas Qwen, sujeto a soporte de la variante 3.5), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8 | ~1,88B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (referencia de la familia Qwen) | ~1,54B | 32K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | ~1,54B | 4K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Hugging Face |

La comparacion con los modelos oficiales de Qwen se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. El modelo aqui descrito se diferencia por ser un fine-tune comunitario no documentado, frente a los checkpoints oficiales con model cards completas y licencia clara.

## Limitaciones y advertencias

- Model card autogenerada sin informacion: no se documentan datos de entrenamiento, evaluacion, sesgos ni limitaciones, lo que impide valorar su calidad de forma objetiva.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; tratarlo como no apto para produccion hasta verificar la licencia de la base Qwen 3.5 subyacente.
- Riesgo de alucinacion: como todo modelo generativo de ~2B, especialmente en matematicas, puede producir razonamientos plausibles pero incorrectos; requiere verificacion.
- Sesgos desconocidos: al no documentarse la composicion del dataset de SFT, no se pueden evaluar sesgos linguisticos, culturales o de otro tipo.
- Cobertura idiomatica incierta: el sufijo "id" sugiere foco en indonesio, pero no se confirma; el rendimiento en castellano es desconocido y probablemente limitado.
- Contexto desconocido: se desconoce la ventana de contexto efectiva tras el ajuste, lo que desaconseja su uso en tareas de contexto largo.
- Sin senales de adopcion: cero descargas y cero likes en el momento de la consulta, sin evidencia de validacion por la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-09): posible inconsistencia en el registro del Hub que conviene tener en cuenta al citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8
- Libreria TRL (usada para el SFT): https://github.com/huggingface/trl
- Referencia del paper de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
