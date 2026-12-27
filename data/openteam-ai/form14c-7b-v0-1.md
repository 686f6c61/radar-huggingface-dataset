# OpenTeam-AI/Form14C-7B-v0.1

## Resumen

Form14C-7B v0.1 es un modelo de extraccion de informacion legal desarrollado por OpenTeam-AI, presentado como prueba de concepto de los denominados "Legal Workspace Models": modelos que una firma de abogados puede entrenar con ejemplos de trabajo revisado y aprobado por sus propios letrados. El modelo recibe notas de un asunto legal en ingles y el nombre de una persona, y propone una direccion de notificacion devolviendo ademas la posicion exacta (inicio y fin) del pasaje que la respalda, de modo que un revisor humano pueda comprobar la fuente.

Tecnicamente no es un modelo generativo: combina un parser basado en reglas que localiza candidatos a direccion con un transformer bidireccional y un lector especifico de tarea que evalua esos candidatos y emite un resultado JSON estructurado. El checkpoint declara 7.020 millones de parametros en BF16 y FP32, con pesos en safetensors y PyTorch, y su linaje parte de `cross-encoder/nli-deberta-v3-base`, segun la model card.

Es relevante ahora porque ejemplifica una tendencia distinta a la de los LLM generalistas: modelos de dominio pequeno, orientados a extraccion verificable, desplegables en infraestructura propia para evitar enviar notas confidenciales de clientes a APIs externas. El alcance de v0.1 es deliberadamente reducido: Ontario, Form 14C, direccion de notificacion y un unico campo, no un documento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (cross-encoder) con parser basado en reglas y lector especifico de tarea |
| Parametros totales | 7,02 B (segun model card); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 y FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch, safetensors |

## Arquitectura y entrenamiento

La model card describe un pipeline de tres piezas: un parser de reglas que localiza posibles direcciones en el texto de las notas del asunto, un transformer bidireccional que evalua los candidatos y un lector especifico de tarea que devuelve la direccion seleccionada junto con el texto original y sus posiciones de inicio y fin. El modelo base declarado es `cross-encoder/nli-deberta-v3-base`, al que la model card se refiere como un encoder de terceros ampliado; la version original de Form14C-7B v0.1 utiliza ese checkpoint expandido, mientras que OpenTeam Base se entrena desde cero para futuros Workspace Models.

No se publican datos sobre volumen de tokens, composicion del dataset, procesos de RLHF o DPO, ni innovaciones tecnicas adicionales. La model card si describe el objetivo de entrenamiento a futuro: que las firmas autoricen y des-identifiquen ejemplos de correcciones de abogados para ensenar al modelo a resolver decisiones similares en asuntos posteriores. La trazabilidad de fuentes (posiciones exactas) es la caracteristica tecnica que el autor destaca para permitir revision humana incluso cuando una misma direccion aparece dos veces en el texto.

## Capacidades

- Extraccion de direccion de notificacion a partir de notas legales en ingles y un nombre de persona.
- Question answering extractivo con devolucion de texto fuente y posiciones de inicio y fin (span).
- Tratamiento de homonimia y ambiguedad de nombres: la model card ejemplifica que "Reed" puede ser nombre de pila de una parte y apellido de otra.
- Salida estructurada en JSON con valores y referencias al pasaje que los respalda.
- Ejecucion local en CPU (runner incluido en el repositorio) y en GPU NVIDIA via CUDA (runner experimental).
- No se declaran capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se declara modo de razonamiento ni etiquetas think.
- Multilingue: no; solo ingles, orientado a flujos legales de Ontario, Canada.

## Casos de uso

- Extraccion de "address for service" en asuntos de Ontario: el modelo localiza la direccion de la parte nombrada en las notas del asunto y devuelve el span exacto, lo que permite al letrado verificar el valor antes de incluirlo en el Form 14C.
- Revision asistida de conflictos de instrucciones: al devolver el pasaje fuente con su posicion, el revisor puede detectar cuando una instruccion posterior reemplaza a una direccion anterior y resolver la contradiccion sin depender de una generacion opaca.
- Despliegue on-premise en una firma legal: los runners de CPU y CUDA permiten ejecutar inferencia sin enviar notas del asunto a una API externa, requisito habitual cuando se trata con datos privilegiados de clientes.
- Prellenado parcial de plantillas de Word en la futura hoja de ruta v0.2: el JSON estructurado sirve como entrada a un conector que inserta valores en campos del formulario y marca huecos o conflictos para revision humana.
- Construccion de un conjunto de pares (propuesta, correccion) para entrenamiento posterior: cada salida revisada por un abogado puede almacenarse como ejemplo etiquetado por la propia firma, base del concepto de Legal Workspace Model.
- Investigacion en extraccion de informacion legal: el repositorio expone un ejemplo ficticio con ambiguedad de nombres util para evaluar tecnicas de extraccion extractiva con trazabilidad de spans.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card tampoco ofrece latencia, throughput ni evaluaciones de exactitud; indica explicitamente que los resultados y la velocidad de extremo a extremo en GPU "aun no se han verificado en hardware".

## Requisitos de hardware

- El tamano del repositorio es de 14,0 GB, coherente con pesos en BF16 y FP32 de un modelo de 7,02 B; la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de los pesos a partir de el.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de este tamano en BF16 el repositorio de 14 GB es la unica referencia concreta de almacenamiento.
- GPU recomendadas: no disponibles. El runner CUDA requiere soporte nativo de BF16 y se detiene si la GPU seleccionada no esta disponible.
- Cabe en GPU de consumo: no determinado por la informacion disponible; el repositorio incluye instrucciones para ejecucion en CPU, lo que sugiere que la inferencia puede realizarse sin GPU.
- Opciones de despliegue: Python con PyTorch, mediante `infer7_gpu.py` para CUDA (experimental) y el runner de CPU incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, coherente con una arquitectura de cross-encoder y no de modelo autoregresivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de extraccion de informacion legal con trazabilidad de spans ni resultados que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Alcance minimo: v0.1 solo extrae una direccion de notificacion; no prepara un documento Word completo, no presenta escritos ante el tribunal y no aprende automaticamente de las correcciones del abogado.
- Solo ingles y orientado a formularios de Ontario, Canada; no hay soporte declarado para otros idiomas ni jurisdicciones.
- Licencia no disponible: la ausencia de licencia explicita impide determinar los terminos de uso comercial; debe consultarse con el autor antes de adoptarlo en produccion.
- Riesgo de errores de extraccion en textos con homonimia, instrucciones contradictorias o direcciones repetidas, aunque el diseno mitiga el impacto al devolver las posiciones para revision.
- El runner CUDA es experimental y no ha sido verificado en hardware; los resultados y la velocidad en GPU son preliminares.
- El recuento de parametros no esta verificado por Hugging Face; no debe usarse para estimar VRAM ni tamano de despliegue.
- El repositorio pide que el abogado siga siendo responsable de la aprobacion y la presentacion; cualquier uso en produccion exige revision humana de los campos extraidos.
- La hoja de ruta (v0.2, v0.5, v1.0) describe direccion de proyecto, no funcionalidad existente.
- Al ser un modelo extractivo, no genera explicaciones ni resuelve tareas abiertas fuera del campo de direccion de notificacion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTeam-AI/Form14C-7B-v0.1
- Script de inferencia CUDA (incluido en el repo): https://huggingface.co/OpenTeam-AI/Form14C-7B-v0.1/blob/main/infer7_gpu.py
- Ejemplo de asunto ficticio citado en la model card: `example-input.json` (archivo del repositorio)
- Modelo base declarado: `cross-encoder/nli-deberta-v3-base` (no se proporciona URL en la informacion disponible)
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
