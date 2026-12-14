# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step726

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step726 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512 (revision f92c85ca). Lo desarrolla el usuario thkim0305-SNU y su proposito es el alineamiento de seguridad combinado con capacidades de razonamiento: se entrena sobre un dataset de seguridad y razonamiento ("newmix") con trayectorias generadas por un modelo profesor, Mistral-Small-4. El checkpoint corresponde al paso 726 de 968 (iteracion Megatron 725, epoca 1,50 de 2) de un entrenamiento con learning rate 1e-5 y longitud maxima de secuencia de 16.000 tokens.

El modelo conserva la arquitectura multimodal Mistral3 (clase Mistral3ForConditionalGeneration), con 8.918.026.240 parametros y una torre de vision y proyector que permanecen sin cambios respecto al modelo base. Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 35,7 GB. Es un checkpoint de investigacion, no un modelo de produccion: el propio autor lo etiqueta como tal y lo vincula a la misma ejecucion que el checkpoint final ...-2ep-step968.

Su relevancia es acotada pero concreta: sirve para estudiar la evolucion del ajuste de seguridad y razonamiento a lo largo del entrenamiento (comparando pasos intermedios frente al checkpoint final) y para reproducir la receta de SFT con destilacion de trayectorias de un profesor mayor. No hay descargas ni valoraciones en el Hub en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de vision |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa secuencias de hasta 16.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (consolidated.safetensors, model-base-extra.safetensors, EXPORT.json) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de aproximadamente 8,9 mil millones de parametros con capacidad multimodal (torre de vision mas proyector). En este checkpoint la torre de vision y el proyector son tensores identicos a los del modelo base, de modo que el ajuste afecta al componente de lenguaje y al comportamiento de razonamiento y seguridad. El entrenamiento se realizo con el framework slime sobre Megatron, con learning rate 1e-5, dos epocas planificadas y secuencias de hasta 16.000 tokens.

Los datos de entrenamiento son el "newmix" de seguridad y razonamiento, con trayectorias de destilacion generadas por Mistral-Small-4 como profesor. El prompt de sistema de razonamiento empleado es el del modelo base (SYSTEM_PROMPT.txt). El checkpoint publicado es el paso 726 de 968, es decir, la epoca 1,50 de 2, y forma parte de la misma ejecucion que el checkpoint final ...-2ep-step968. La evaluacion se realizo sirviendo el modelo en formato nativo Mistral a partir de un consolidated.safetensors convertido desde esta exportacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base de razonamiento.
- Capacidades multimodales (vision) preservadas por los tensores sin cambios de la torre de vision y el proyector.
- Ajuste especifico de seguridad: el entrenamiento busca mejorar el comportamiento ante peticiones sensibles mediante trayectorias de un profesor mayor.
- Destilacion de razonamiento: las trayectorias del profesor Mistral-Small-4 estan integradas en el SFT, lo que puede mejorar la calidad de las cadenas de razonamiento.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento de razonamiento; no hay evaluacion publicada.
- Capacidades multilingues: no disponibles.
- Modo thinking: el entrenamiento usa el prompt de sistema de razonamiento del modelo base; no se detalla el formato de etiquetas think en la model card.

## Casos de uso

- Investigacion sobre alineamiento de seguridad: comparar este checkpoint intermedio (paso 726) con el final (paso 968) para medir como evoluciona la tasa de rechazo y la utilidad a lo largo del SFT.
- Estudio de destilacion de razonamiento: analizar en que medida las trayectorias del profesor Mistral-Small-4 se reflejan en las cadenas de razonamiento del modelo de 8,9B en distintos pasos del entrenamiento.
- Reproducibilidad de recetas de SFT: el checkpoint documenta hiperparametros concretos (lr 1e-5, 2 epocas, 16.000 tokens de secuencia, slime/Megatron), lo que facilita replicar el pipeline con otros datasets de seguridad.
- Evaluacion de seguridad en pipelines de red teaming: servir el modelo en formato nativo Mistral y someterlo a baterias de prompts adversarios para comparar su robustez frente al modelo base.
- Experimentos multimodales controlados: al mantener la torre de vision intacta, permite aislar el efecto del SFT de lenguaje sobre tareas que combinan imagen y texto.
- Base para posteriores ajustes: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para DPO, RLHF u otras tecnicas de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs consumer de 16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizacion o con contexto reducido; en GPUs de 16 GB requiere cuantizacion de 4-8 bits.
- Opciones de despliegue: el autor evalua en formato nativo Mistral; para el resto de stacks (vLLM, TGI, llama.cpp, Ollama) no hay confirmacion de soporte para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step726 | 8,9B | no disponible (entrenado a 16k) | Apache 2.0 | Checkpoint intermedio de investigacion, sin benchmarks publicados |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | Apache 2.0 | Modelo base; referencia directa para medir el efecto del SFT |
| Checkpoint final ...-2ep-step968 (misma ejecucion) | 8,9B | no disponible (entrenado a 16k) | Apache 2.0 | Mismo pipeline, 2 epocas completas; comparacion natural frente al paso 726 |

## Limitaciones y advertencias

- Es un checkpoint intermedio (epoca 1,50 de 2), no el modelo final de la ejecucion; su rendimiento puede ser inferior al del checkpoint ...-2ep-step968.
- Modelo de investigacion sin evaluacion publicada: no hay benchmarks de seguridad, utilidad ni razonamiento que respalden su uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; el SFT de seguridad no lo elimina.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base y los del dataset newmix y las trayectorias del profesor.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingue equivalente al del modelo base.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de destilacion del profesor antes de un uso comercial.
- El formato de pesos publicado requiere conversion (consolidated.safetensors) para servirse en formato nativo Mistral; no se garantiza compatibilidad directa con todos los frameworks de inferencia.
- Sin descargas ni validacion comunitaria en el Hub: no hay evidencia externa de calidad.
