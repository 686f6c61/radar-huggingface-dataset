# saanvi03/smolvlm-instruct-trl-sft-ChartQA

## Resumen
`smolvlm-instruct-trl-sft-ChartQA` es un checkpoint fine-tuneado por el usuario saanvi03 a partir de `HuggingFaceTB/SmolVLM-Instruct` mediante Supervised Fine-Tuning (SFT) con TRL. El nombre del repositorio indica que el ajuste se ha realizado sobre tareas de ChartQA (preguntas y respuestas sobre graficos e imagenes con datos numericos), aunque la model card no documenta el dataset empleado, el numero de pasos ni la composicion de las muestras.

El modelo hereda la arquitectura de SmolVLM-Instruct: un modelo de vision-lenguaje (VLM) compacto que combina un encoder visual SigLIP y un decodificador de texto tipo SmolLM2, pensado para ejecucion en hardware limitado. El checkpoint ocupa aproximadamente 0,1 GB en el repositorio, lo que lo situa en la gama de modelos muy pequenos aptos para dispositivos con poca memoria.

Es relevante ahora porque los VLM de escala reducida permiten desplegar lectura de graficos y documentos en local, sin necesidad de GPU de datacenter, y este checkpoint proporciona un punto de partida ya ajustado para ese tipo de consultas. Sin embargo, la informacion publicada es minima: no consta licencia, ni idiomas, ni resultados de evaluacion, por lo que su uso en produccion exige una validacion propia exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder visual SigLIP + decodificador transformer tipo SmolLM2), segun modelo base heredado; no detallado en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | HuggingFaceTB/SmolVLM-Instruct |
| Tamano del repositorio | ~0,1 GB |
| Metodo de entrenamiento | SFT con TRL (supervised fine-tuning) |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolVLM-Instruct`, un VLM de HuggingFaceTB que empareja un encoder visual SigLIP con un decodificador de lenguaje basado en SmolLM2. El checkpoint ha sido entrenado mediante SFT usando TRL 1.21.0.dev0, Transformers 5.24.1, PyTorch 2.14.1+cu130 y Datasets 5.0.1, segun las versiones declaradas en la model card. El seguimiento del entrenamiento se publica en un panel de Trackio.

No se documentan en la informacion disponible el numero de ejemplos de entrenamiento, la mezcla de datos, los hiperparametros de SFT, ni si se aplicaron filtradas de calidad, RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional respecto al modelo base. Toda afirmacion sobre el rendimiento en ChartQA queda, por tanto, sin respaldo cuantitativo.

## Capacidades
- Procesamiento de imagenes y texto con un modelo de vision-lenguaje compacto (herencia de SmolVLM-Instruct).
- Respuestas a preguntas sobre graficos y figuras con datos numericos, segun el fin declarado del ajuste ChartQA.
- Generacion de texto conversacional en formato chat, como muestra el snippet de la model card con el pipeline `text-generation`.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades de audio o video: no documentadas.

## Casos de uso
- Extraccion de datos de graficos en informes internos: el modelo puede recibir la imagen de un panel de resultados y responder preguntas sobre valores, tendencias o categorias. Al derivar de un VLM pequeno, es adecuado cuando se prioriza ejecucion local sobre precision maxima, siempre con revision humana.
- Asistente academico para interpretar figuras de articulos: se le puede pedir que responda preguntas concretas ("que porcentaje corresponde a la categoria X", "que serie crece mas") sobre capturas de graficos, integrandolo en una herramienta de lectura de papers.
- Procesamiento de paneles de control y dashboards: integrado en un pipeline que tome capturas periodicas de un cuadro de mandos y genere resumenes textuales de indicadores; su tamano permite ejecutarlo en el mismo servidor que genera las capturas.
- Prototipado rapido con TRL y Transformers: al ser un checkpoint SFT recien publicado, sirve como referencia para reproduccion de experimentos de fine-tuning con TRL y como base para nuevos ajustes sobre dominios cercanos.
- Educacion tecnica y demostraciones: se puede desplegar en un notebook o una demo con `pipeline("text-generation")` en una GPU de consumo para mostrar tareas de razonamiento visual basico sin depender de APIs.
- Filtrado previo de imagenes en pipelines documentales: usar el modelo en una primera fase para descartar o priorizar graficos que realmente contienen informacion numerica antes de pasar a un modelo mayor, ahorrando coste de inferencia.
- Localizacion de areas de interes en figuras para revision humana: aunque no hay evaluacion de grounding, el modelo puede usarse para lanzar preguntas guiadas que un revisor verifica despues, dado su bajo coste de ejecucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las mediciones en ChartQA que podrian justificar el nombre del repo no aparecen en la model card ni en los metadatos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio (~0,1 GB en safetensors) sugiere un modelo del orden de cientos de millones de parametros en precision reducida, ejecutable en GPUs de consumo; sin embargo, no se confirma el tamano exacto ni la precision de los pesos.
- GPU recomendadas: no documentadas. Por la escala del checkpoint, deberia caber en RTX 4090, RTX 3090, RTX 4070 y gamas similares; en A100 o H100 no habria problema de memoria, aunque no estan especificadas.
- Capacidad en GPU de consumo: compatible en principio con GPUs consumer, incluida la ejecucion por CPU en caso necesario; no hay cifras de latencia publicadas.
- Opciones de despliegue: `transformers` con el pipeline de `text-generation` (como en el ejemplo de la model card). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saanvi03/smolvlm-instruct-trl-sft-ChartQA | no disponible (~0,1 GB de repo) | no disponible | no evaluado en la informacion disponible | no disponible | Hugging Face, transformers |
| HuggingFaceTB/SmolVLM-Instruct | no disponible en la fuente | no disponible | modelo base del anterior | no disponible en la fuente | Hugging Face |
| Otros VLM compactos (p. ej. PaliGemma, Florence-2) | no disponible en la fuente | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numericamente rigurosa; la tabla anterior solo contrasta los datos confirmados en la información proporcionada.

## Limitaciones y advertencias
- Model card minima: no se documentan licencia, idiomas, datasets ni metricas, lo que impide evaluar el uso comercial y el alcance real del ajuste.
- Riesgo alto de alucinacion en tareas de lectura de graficos: los VLM pequenos tienden a errar en fuentes pequenas, solapamientos y valores extremos, y aqui no hay datos que cuantifiquen esa tasa.
- El dumping de 0,1 GB no permite afirmar que el checkpoint conserve todas las cabezas modales del modelo base; requiere inspeccion propia con `transformers`.
- Incertidumbre sobre el dominio real de entrenamiento: el nombre del repo sugiere ChartQA, pero no se detalla el dataset ni el split, por lo que el rendimiento fuera de ese dominio es desconocido.
- Posibles sesgos heredados del modelo base, no analizados en la ficha original.
- No se ha concedido licencia explicita para uso comercial; hasta aclararlo, trate el modelo como no apto para produccion.
- Ejemplo de la model card no especifico: la pregunta de muestra del snippet no guarda relacion con graficos, lo que es indicio de una documentacion plantilla.
- Compatibilidad de versiones: se entreno con versiones no estandar de Transformers (5.24.1) y TRL (1.21.0.dev0); verificar reproduccion con versiones estables.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/saanvi03/smolvlm-instruct-trl-sft-ChartQA
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-Instruct
- Panel de seguimiento de entrenamiento (Trackio): https://saanvi03-smolvlm-instruct-trl-sft-ChartQA-trackio.hf.space?project=smolvlm-instruct-trl-sft-ChartQA&runs=smolvlm-instruct-trl-sft-ChartQA&sidebar=collapsed
- Repositorio de TRL: https://github.com/huggingface/trl
- Resultado web no relacionado con el modelo (descartado por irrelevante): https://greenwaykitchen.com/how-to-cook-induction-cooktop/
