# wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r10

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r10` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475, derivado presumiblemente de Gemma 3 27B en su variante instruida (it). El nombre del identificador sugiere la aplicacion de una tecnica de aprendizaje continuo (EWC, Elastic Weight Consolidation) combinada con datos de dominio legal y el dataset OASST1, con un rango de adaptacion (r10) que apunta a un ajuste tipo LoRA. El repositorio tiene un tamano de 0,9 GB, lo que es coherente con un adaptador de bajo rango y no con los pesos completos de un modelo de 27 000 millones de parametros.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican datos de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. Por tanto, todos los detalles tecnicos mas alla del identificador y del tamano del repositorio deben considerarse no disponibles o inferidos del nombre del modelo.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, sin documentacion. Resulta util como referencia para quien quiera reproducir o auditar el ajuste, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3), con adaptador de ajuste fino; detalles no disponibles |
| Parametros totales | 27 000 millones (modelo base Gemma 3 27B); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Gemma 3 27B soporta hasta 128 000 tokens, pero no se confirma en esta publicacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags); repo de 0,9 GB, compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 27B, un transformer decoder-only con atencion multi-cabeza y ventana de contexto larga, aunque la publicacion no documenta ninguna modificacion estructural. El identificador del repositorio sugiere que se ha aplicado un ajuste fino con Elastic Weight Consolidation (EWC) para mitigar el olvido catastrofico al adaptar el modelo a un dominio especifico (legal) y a datos de instrucciones (OASST1). El sufijo `r10` es consistente con un adaptador LoRA de rango 10, aunque no se confirma en la model card.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros empleados. La model card indica explicitamente "More Information Needed" en todas las secciones de entrenamiento. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.) mas alla de la tecnica de regularizacion EWC mencionada en el nombre.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 3 27B, aunque no verificadas tras el ajuste.
- Codigo y matematicas: capacidades del modelo base, no evaluadas en esta publicacion.
- Tool calling / function calling: no documentado; depende de la plantilla de chat del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base es multilingue, pero no se confirma el comportamiento tras el ajuste.
- Dominio legal: el nombre sugiere especializacion en texto juridico, sin evidencia publicada.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Experimentacion academica con EWC: el modelo sirve como caso de estudio para reproducir ajustes finos con regularizacion EWC sobre un modelo grande, comparando la retencion de capacidades frente a un LoRA estandar.
- Investigacion en olvido catastrofico: util para medir cuanto conocimiento general se pierde al especializar en dominio legal, dado que el autor aplico EWC precisamente para mitigarlo.
- Ajuste fino de dominio juridico en espanol: si se valida su calidad, podria emplearse para tareas de clasificacion o resumen de contratos, aunque no hay evidencia publicada de su rendimiento.
- Base para pipelines de instrucciones: al incorporar OASST1, podria usarse como punto de partida para experimentos de alineacion, siempre con validacion previa.
- Prototipado de asistentes legales: adecuado solo en entornos de investigacion, dado que no hay evaluacion de sesgos ni de exactitud juridica.
- Reproduccion de experimentos de la comunidad: el repositorio permite descargar el adaptador (0,9 GB) y aplicarlo sobre Gemma 3 27B para replicar el ajuste.
- Comparacion de tecnicas de regularizacion: util para contrastar EWC frente a otras estrategias (replay, LoRA puro) en modelos de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este ajuste concreto. Como referencia del modelo base Gemma 3 27B: aproximadamente 54 GB en bf16/fp16, unos 27 GB en cuantizacion de 8 bits y unos 14-16 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100 80 GB o H100 para bf16; RTX 4090 (24 GB) solo con cuantizacion de 4 bits y posible offload.
- Cabe en consumer GPU: si, en RTX 4090 o RTX 3090 con cuantizacion agresiva; no en GPUs de 8-12 GB sin offload a CPU.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r10 | 27B (base) | no disponible | no disponible | repo de 0,9 GB, 0 descargas |
| google/gemma-3-27b-it | 27B | hasta 128 000 tokens | Gemma Terms of Use | oficial, ampliamente usado |
| Qwen2.5-32B-Instruct | 32B | 128 000 tokens | Apache 2.0 | oficial, muy extendido |
| Mistral-Small-24B-Instruct | 24B | 32 000-128 000 tokens | Apache 2.0 | oficial, comunidad activa |

La comparativa es orientativa: el ajuste de wz7475 no publica metricas, por lo que no puede contrastarse su rendimiento real frente a estos modelos.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla autogenerada, sin datos de entrenamiento, evaluacion ni licencia.
- Licencia no especificada: no puede confirmarse si el uso comercial esta permitido; ademas, el modelo base Gemma 3 esta sujeto a los terminos de Google, que deben respetarse.
- Riesgo de alucinacion: no evaluado; en dominio legal el riesgo es especialmente alto y no hay validacion publicada.
- Sesgos conocidos: no documentados; hereda los del modelo base y los de los datasets empleados (OASST1, corpus legal no identificado).
- Limitaciones de contexto e idioma: no confirmadas tras el ajuste.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que haya sido auditado por terceros.
- Idoneidad para produccion: baja; se recomienda tratar el modelo como experimental y validar exhaustivamente antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-legal-ewc-oasst1-r10
- Paper de EWC (Kirkpatrick et al., 2017): https://arxiv.org/abs/1612.00796
- Paper de referencia del calculo de emisiones citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Modelo base Gemma 3 (Google): https://huggingface.co/google/gemma-3-27b-it
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
