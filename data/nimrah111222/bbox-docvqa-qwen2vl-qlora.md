# Nimrah111222/bbox-docvqa-qwen2vl-qlora

## Resumen

`Nimrah111222/bbox-docvqa-qwen2vl-qlora` es un adaptador LoRA (PEFT) publicado en Hugging Face que se monta sobre el modelo base `Qwen/Qwen2-VL-2B-Instruct`, un modelo multimodal de vision-lenguaje de 2.000 millones de parametros desarrollado por Alibaba Qwen. El nombre del repositorio sugiere que el adaptador se ha entrenado para una tarea de DocVQA con localizacion de cajas delimitadoras (*bounding boxes*), es decir, responder preguntas sobre documentos e indicar las regiones del documento que sustentan la respuesta.

El artefacto es exclusivamente un adaptador: el repositorio ocupa 0,2 GB y no contiene los pesos completos del modelo base. Para utilizarlo es necesario descargar `Qwen/Qwen2-VL-2B-Instruct` y cargar el adaptador con la libreria PEFT. La model card esta practicamente vacia (plantilla por defecto con marcadores `[More Information Needed]`), por lo que no hay informacion publicada sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion.

Su relevancia es limitada y de caracter experimental: se trata de un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin documentacion tecnica. Resulta util como ejemplo de flujo QLoRA sobre un VLM de 2B para tareas de comprension de documentos, pero no es un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2-VL-2B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (repo de 0,2 GB; el modelo base Qwen2-VL-2B-Instruct tiene ~2.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2-VL-2B-Instruct soporta contexto largo, pero el dato no se detalla aqui) |
| Tipos de cuantizacion | No disponible (el nombre del repo indica QLoRA, es decir, cuantizacion durante el entrenamiento, pero no se especifica el formato del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se inyecta en las capas del modelo base Qwen2-VL-2B-Instruct. Qwen2-VL es un modelo multimodal que combina un codificador visual con un decoder de lenguaje basado en transformer, y que incorpora mecanismos de atencion para procesar imagenes de resolucion variable y video. El adaptador no modifica los pesos originales: se carga en paralelo y se suma a las proyecciones del modelo base.

El sufijo `qlora` del nombre indica que el entrenamiento se realizo con Quantized LoRA, una tecnica en la que el modelo base se cuantiza (tipicamente a 4 bits) para reducir el consumo de memoria durante el ajuste fino y los gradientes se aplican solo sobre los adaptadores de bajo rango. El prefijo `bbox-docvqa` sugiere un ajuste para DocVQA con prediccion de cajas delimitadoras, pero no se ha publicado informacion sobre el dataset empleado, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la composicion de los datos. Tampoco se documenta si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen, heredada del modelo base Qwen2-VL-2B-Instruct.
- Comprension de documentos y respuesta a preguntas sobre su contenido (DocVQA), segun indica el nombre del repositorio.
- Localizacion de regiones mediante cajas delimitadoras (*bounding boxes*), presumiblemente la habilidad objetivo del ajuste.
- Soporte de conversacion multi-turno (`conversational` en los tags del pipeline).
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependerian del modelo base).
- Tool calling y function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.

## Casos de uso

- Extraccion de campos en documentos escaneados: el adaptador puede recibir la imagen de una factura o formulario y devolver el valor de un campo junto con la caja delimitadora donde aparece, lo que permite trazabilidad visual de la extraccion.
- Revision de contratos y documentos legales: localizar clausulas concretas mediante preguntas en lenguaje natural y devolver la region del documento que las contiene, facilitando la verificacion humana.
- Digitalizacion de archivos historicos: procesar documentos con maquetacion irregular y obtener respuestas localizadas, usando las coordenadas como paso previo a un OCR estructurado.
- Asistencia en tramitacion administrativa: responder preguntas sobre formularios oficiales indicando que casilla o apartado contiene la informacion solicitada.
- Prototipado de pipelines de Document AI: servir como componente de bajo coste (2B de parametros) en pruebas de concepto de extraccion de informacion documental antes de escalar a modelos mayores.
- Investigacion academica sobre QLoRA en VLMs: el repositorio puede reutilizarse como referencia de como aplicar adaptadores de bajo rango a Qwen2-VL-2B para tareas de grounding documental.
- Indexacion visual de documentos: generar pares (pregunta, region) para construir un indice que enlace consultas con fragmentos visuales del documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni ANLS de DocVQA, ni exactitud de localizacion, ni comparaciones con otros adaptadores).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Qwen2-VL-2B-Instruct en bf16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 2-3 GB. La memoria adicional para procesar imagenes depende de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente para el modelo base en bf16; una RTX 3060 de 12 GB, RTX 4070, RTX 4090 o A100/H100 funcionan sin problemas. En GPUs de 6-8 GB conviene usar cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) usando el modelo base en bf16 o cuantizado.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporta adaptadores LoRA), TGI con soporte LoRA, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimrah111222/bbox-docvqa-qwen2vl-qlora | Adaptador sobre 2B | No disponible | LoRA para DocVQA con bounding boxes | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2-VL-2B-Instruct (base) | ~2B | No disponible en esta ficha | VLM generalista instruct | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA para DocVQA sobre VLMs | Variable | Variable | LoRA especifico de tarea | Variable | Hugging Face (no se identifican alternativas concretas en la informacion) |

No se dispone de datos publicados de rendimiento de este adaptador que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a aspectos estructurales: el adaptador hereda las capacidades del modelo base y anade un ajuste especifico de DocVQA con cajas delimitadoras, del que no se conocen metricas.

## Limitaciones y advertencias

- Model card sin contenido: todos los campos relevantes (datos de entrenamiento, hiperparametros, evaluacion, licencia) estan marcados como `[More Information Needed]`, lo que impide auditar el artefacto.
- Licencia no disponible: no se puede confirmar si el adaptador permite uso comercial; ademas, la licencia del adaptador debe ser compatible con la del modelo base Qwen2-VL-2B-Instruct, que no se detalla aqui.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado en tareas de grounding documental, donde el modelo puede inventar coordenadas o valores no presentes en la imagen.
- Precision de las cajas delimitadoras: al no haber metricas publicadas, no hay evidencia de la calidad de la localizacion; el ajuste podria estar sobreajustado a un dataset concreto.
- Idiomas no documentados: se desconoce si el adaptador conserva el multilingueismo del modelo base tras el ajuste.
- Repositorio sin traccion: 0 descargas y 0 likes, sin issues ni discusion; no hay senales de mantenimiento ni soporte.
- Uso en produccion desaconsejado sin evaluacion propia: al tratarse de un adaptador experimental, cualquier despliegue real deberia ir precedido de una evaluacion en el dominio objetivo.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar y cargar Qwen2-VL-2B-Instruct, lo que anade requisitos de memoria y versiones de librerias (PEFT 0.21.2).

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/Nimrah111222/bbox-docvqa-qwen2vl-qlora
- Modelo base Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de LoRA (referenciado en los tags, arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
