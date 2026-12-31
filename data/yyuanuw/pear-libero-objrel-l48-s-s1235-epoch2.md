# yyuanuw/PEAR-LIBERO-objrel-L48-S-s1235-epoch2

## Resumen

PEAR-LIBERO-objrel-L48-S-s1235-epoch2 es un checkpoint de investigacion publicado por el usuario yyuanuw en Hugging Face. Se trata de una politica PEAR (policy) entrenada sobre el benchmark LIBERO, una suite de manipulacion robotica, y exportada en formato safetensors. El identificador del run (`objrelsuccL48_s1235`) y la nomenclatura de la model card indican que esta variante esta orientada a la tarea de relaciones entre objetos (`objrel`) con 48 capas y una semilla concreta (s1235).

El checkpoint corresponde al epoch 2 de un proceso de fine-tuning de una politica PEAR que emplea perdidas de prediccion de observaciones y rejection sampling. La model card indica explicitamente que debe evaluarse con el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (configuracion ext3500_p3k). Solo se publican los pesos, sin estado del optimizador.

El modelo es relevante para la comunidad investigadora en robotica y aprendizaje por refuerzo porque ofrece un checkpoint intermedio reproducible de un pipeline PEAR aplicado a LIBERO, lo que permite analizar el efecto del entrenamiento por prediccion de observaciones en tareas de manipulacion. Los metadatos del Hub indican 27.356.728.560 parametros y un tamano de repositorio de 54,7 GB, coherente con un transformer grande en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`; detalles exactos no disponibles) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se basa en un transformer; el tag del Hub lo asocia a la familia `qwen3_5`. El nombre del checkpoint indica 48 capas (`L48`) y una variante `S`. No se dispone de informacion publicada sobre el numero de cabezas de atencion, la dimension oculta, el tipo de atencion ni el mecanismo exacto de la politica PEAR.

En cuanto al entrenamiento, la model card describe el checkpoint como una exportacion de investigacion del run `objrelsuccL48_s1235` en su epoch 2. El modelo es una politica PEAR para LIBERO, afinada con perdidas de prediccion de observaciones y rejection sampling. Se trata de un checkpoint intermedio (epoch 2), por lo que no se ha indicado si finaliza el entrenamiento ni que hiperparametros se usaron. No hay informacion sobre el numero de tokens o episodios de entrenamiento, composicion del dataset ni uso de RLHF/DPO. Solo se publican los pesos, sin estado del optimizador.

## Capacidades

- Generacion de acciones de politica para tareas de manipulacion robotica en el entorno LIBERO.
- Razonamiento de bajo esfuerzo, segun la indicacion de evaluar con el arnes PEAR a bajo esfuerzo de razonamiento.
- Orientado a la subtarea de relaciones entre objetos (`objrel`), segun el identificador del run.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card menciona evaluacion con el arnes PEAR, no capacidades de agente generales.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: checkpoint de investigacion con perdidas de prediccion de observaciones y rejection sampling; no se documentan modos de vision, audio ni etiquetas think.

## Casos de uso

- Evaluacion reproducible en LIBERO-Plus/PRO: cargar el checkpoint con el arnes PEAR y ejecutar la configuracion ext3500_p3k a bajo esfuerzo de razonamiento para comparar el epoch 2 con otros checkpoints del mismo run.
- Investigacion sobre rejection sampling en robotica: usar el checkpoint como punto de referencia para medir el efecto de las perdidas de prediccion de observaciones sobre la tasa de exito en manipulacion.
- Analisis de tareas de relaciones entre objetos: emplear el modelo en episodios LIBERO centrados en `objrel` para estudiar fallos especificos de esa categoria.
- Desarrollo de pipelines de evaluacion: integrar el checkpoint en scripts de evaluacion automatizada dentro del repositorio PEAR para generar metricas por tarea y por epoch.
- Reproduccion de experimentos: al publicarse solo los pesos, el checkpoint sirve para verificar resultados de un run concreto (`objrelsuccL48_s1235`) sin replicar el entrenamiento completo.
- Linea base para fine-tuning posterior: partir de estos pesos para continuar el entrenamiento o adaptar la politica a variantes de LIBERO, siempre que la licencia lo permita (no disponible).
- Estudio de escalado por capas: el sufijo `L48` permite comparar esta configuracion con variantes de distinto numero de capas del mismo pipeline PEAR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.356.728.560 parametros, en precision FP16/BF16 se requieren aproximadamente 54,7 GB de VRAM solo para los pesos, mas memoria para activaciones y buffers; en cuantizacion de 8 bits, aproximadamente 27,4 GB; en 4 bits, aproximadamente 13,7 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para FP16/BF16, GPU con 80 GB (A100, H100) o configuraciones multi-GPU; para cuantizacion 8 bits, A100/H100 de 40-80 GB; para 4 bits, GPUs de 24 GB como RTX 4090 o A6000, sujeto a que la arquitectura `qwen3_5` sea compatible con kernels de cuantizacion.
- Cabe en consumer GPU: solo potencialmente en cuantizacion de 4 bits en RTX 4090 (24 GB) o similares; no cabe en FP16 en GPUs consumer.
- Opciones de despliegue: no disponible; la model card solo menciona el arnes PEAR. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-objrel-L48-S-s1235-epoch2 | 27.356.728.560 | no disponible | no disponible | no disponible | Hugging Face (yyuanuw) |
| Otros checkpoints PEAR-LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Politicas LIBERO de referencia | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Checkpoint intermedio (epoch 2): no representa necesariamente el estado final del entrenamiento y su rendimiento puede ser inferior al de epochs posteriores.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta.
- La evaluacion esta pensada para el arnes PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k); usarlo fuera de ese protocolo puede dar resultados no comparables.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; debe consultarse al autor antes de cualquier uso en produccion.
- Idiomas y contexto no disponibles: no hay garantias documentadas sobre capacidades linguisticas generales.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser una politica de robotica, el riesgo principal es la ejecucion incorrecta de acciones en el entorno.
- Sin descargas ni likes registrados en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El tag `qwen3_5` sugiere una base de la familia Qwen 3.5, pero no se confirma en la model card; la compatibilidad con herramientas de inferencia estandar no esta verificada.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-S-s1235-epoch2
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
