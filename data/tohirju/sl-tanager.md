# Tohirju/sl-tanager

## Resumen

sl-tanager es un modelo de lenguaje publicado en Hugging Face por el usuario Tohirju bajo el identificador `Tohirju/sl-tanager`. Se distribuye en formato safetensors y declara la arquitectura `qwen3_5` en sus metadatos, lo que lo vincula a la familia Qwen 3.5 de Alibaba, aunque no se especifica si se trata de un fine-tuning, una destilación o una variante recortada del modelo original. El recuento de pesos completo reportado por el Hub es de 852.985.920 parametros, es decir, aproximadamente 853 millones, un tamano propio de un modelo pequeno orientado a despliegue eficiente en hardware modesto.

El repositorio tiene un tamano de 1,7 GB y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. Esta circunstancia, junto con la ausencia de una model card publica, de pipeline declarado y de idiomas soportados, limita seriamente la evaluacion independiente del modelo. La licencia figura como `other`, un termino generico que obliga a revisar las condiciones concretas en la pagina del repositorio antes de cualquier uso comercial.

La relevancia de esta ficha es fundamentalmente descriptiva: se trata de un checkpoint de la familia Qwen 3.5 de menos de mil millones de parametros, una categoria que en 2025-2026 concentra mucho interes por su capacidad de ejecutarse en GPU de consumo y en CPU. No obstante, al no haber benchmarks, demos ni documentacion tecnica publicada, cualquier afirmacion sobre su calidad debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del Hub); detalles no disponibles |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos concretos no disponibles) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Acceso | restringido (gated) |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-09-12 |
| Ultima actualizacion | 2026-10-20 |

## Arquitectura y entrenamiento

El unico dato arquitectonico disponible es el tag `qwen3_5`, que sugiere una base derivada de la familia Qwen 3.5. Los modelos Qwen de tercera generacion emplean transformers decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y activaciones SwiGLU, pero no hay informacion que confirme que sl-tanager conserve esas caracteristicas ni en que configuracion. Tampoco se indica si se trata de un modelo denso o de una variante con mezcla de expertos; el recuento de parametros totales coincide con el de un modelo denso pequeno.

No se dispone de informacion sobre el corpus de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. La ausencia de una model card impide conocer innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Cualquier descripcion detallada del entrenamiento seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable en un transformer decoder-only de ~853 M de parametros, aunque no verificada con evaluaciones publicas.
- Razonamiento y matematicas: sin datos de benchmarks que permitan estimar su nivel; en esta escala de parametros el rendimiento en tareas de razonamiento multi-paso suele ser limitado.
- Generacion de codigo: no confirmada; la base Qwen 3.5 podria aportar cierta familiaridad con lenguajes de programacion, pero no hay evidencia en el repositorio.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el Hub no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: con ~853 M de parametros y pesos en safetensors, el modelo puede cargarse en una unica GPU de consumo o incluso en CPU para experimentar con interfaces de chat antes de escalar a un modelo mayor.
- Clasificacion y etiquetado de texto por lotes: un modelo pequeno permite procesar grandes volumenes de documentos con coste bajo, siempre que se valide su calidad en la tarea concreta mediante un conjunto de evaluacion propio.
- Generacion aumentada por recuperacion (RAG) en entornos con recursos limitados: el modelo podria emplearse como generador final en un pipeline RAG donde el contexto se inyecta en el prompt, aunque la longitud de contexto real debe medirse empiricamente.
- Fine-tuning especifico de dominio: al ser un checkpoint pequeno, es viable ajustarlo con LoRA o QLoRA en una sola GPU para tareas de resumen, extraccion de entidades o normalizacion de textos.
- Filtrado y moderacion de contenido: como modelo auxiliar de bajo coste para puntuar o reescribir textos en pipelines de preprocesamiento, sin asumir capacidades que no esten verificadas.
- Educacion e investigacion: util como caso de estudio de modelos de menos de mil millones de parametros derivados de Qwen, para analizar comportamiento, sesgos y degradacion con la escala.

En todos los casos debe tenerse en cuenta que el acceso es restringido y que no existe documentacion que garantice el comportamiento del modelo; cualquier despliegue productivo exige una evaluacion previa propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos, mas overhead de cache KV y activaciones; en la practica, entre 2,5 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,9-1,2 GB para pesos; en 4 bits, alrededor de 0,5-0,7 GB. Estas cifras son estimaciones teoricas, ya que el repositorio no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeno como para no requerir aceleradores de gama alta.
- Compatibilidad con GPU de consumo: si, previsiblemente en la mayoria de tarjetas con 6 GB o mas; tambien es viable en CPU con llama.cpp u Ollama si se generan pesos GGUF a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama u ONNX Runtime, siempre que se conviertan los pesos y se confirme compatibilidad con la arquitectura `qwen3_5`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sl-tanager | ~853 M | no disponible | other | gated en Hugging Face |
| Qwen2.5-0.5B | ~494 M | 32 768 tokens (segun model card publica de la familia) | Apache 2.0 | abierta |
| Qwen2.5-1.5B | ~1 540 M | 32 768 tokens (segun model card publica de la familia) | Apache 2.0 | abierta |
| Llama 3.2 1B | ~1 240 M | 128 000 tokens (segun model card publica) | Llama 3.2 Community License | abierta con aceptacion |

La comparativa se limita a parametros, contexto declarado y licencia, porque no existen resultados de benchmarks de sl-tanager que permitan contrastar calidad. Los datos de los modelos alternativos provienen de sus model cards publicas y no de una evaluacion conjunta en las mismas condiciones.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, idiomas, contexto ni comportamiento esperado, lo que impide una evaluacion rigurosa.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face; el proceso de aprobacion y los terminos exactos no estan detallados en la informacion disponible.
- Licencia `other`: no se especifican permisos de uso comercial, redistribucion ni modificacion; debe consultarse el texto completo antes de cualquier despliegue.
- Riesgo elevado de alucinacion: en modelos de ~853 M de parametros la fidelidad factual suele ser baja, especialmente en dominios especializados; se recomienda verificacion externa.
- Sesgos desconocidos: sin informacion sobre la composicion del corpus no es posible anticipar sesgos de genero, idioma o dominio.
- Contexto e idiomas no verificados: no hay garantia de soporte multilingue ni de una ventana de contexto concreta; deben medirse empiricamente.
- Sin benchmarks ni demos: no existen evidencias publicas de calidad, lo que desaconseja su uso en produccion sin una evaluacion previa con datos propios.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, lo que sugiere nula validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-tanager
