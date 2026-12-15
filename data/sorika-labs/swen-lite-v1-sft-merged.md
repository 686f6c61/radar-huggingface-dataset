# sorika-labs/swen-lite-v1-sft-merged

## Resumen

`swen-lite-v1-sft-merged` es un modelo multimodal de tipo image-text-to-text publicado por el autor sorika-labs en Hugging Face. Los metadatos del Hub indican que se basa en la arquitectura `qwen3_5` y que se distribuye en formato transformers/safetensors, con un total de 9.409.813.744 parametros de pesos completos y un tamano de repositorio de 18,8 GB. El sufijo `sft-merged` sugiere un ajuste supervisado (SFT) cuyos pesos se han fusionado con los del modelo base, aunque la model card no lo confirma.

El modelo esta etiquetado para la tarea `image-text-to-text` y para uso conversacional, lo que implica capacidad de procesar imagenes junto con texto y de mantener dialogos multi-turno. Es relevante ahora porque los modelos multimodales de ~9.400 millones de parametros en precision completa (18,8 GB en safetensors, coherente con bf16/fp16) representan un punto de equilibrio entre capacidad y requisitos de hardware, accesible para despliegue en una unica GPU de 24 GB con cuantizacion o en GPUs de 40-80 GB en precision nativa.

La informacion publicada es muy escasa: la model card es la plantilla automatica de Hugging Face sin contenido relleno, no se declara licencia, no se listan idiomas soportados y no hay datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla del tag `qwen3_5`. Todo dato no presente en los metadatos se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (tag del Hub); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (~9,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se publican GGUF ni otros formatos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modalidad | image-text-to-text |
| Tamano del repositorio | 18,8 GB |
| Pipeline | image-text-to-text |
| Etiquetas | transformers, safetensors, qwen3_5, image-text-to-text, conversational, endpoints_compatible, region:us |
| Fecha de creacion | 2026-12-15 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

La unica referencia arquitectonica es el tag `qwen3_5`, que apunta a la familia Qwen 3.5 de modelos transformer. No se publica informacion sobre numero de capas, dimensiones de atencion, tipo de atencion (completa, lineal o hibrida), mecanismo de vision (encoder visual, resolucion de imagen, parcheado) ni sobre el objetivo de entrenamiento. El nombre `swen-lite-v1-sft-merged` indica que se ha aplicado un ajuste supervisado (SFT) y que los pesos resultantes se han fusionado en un unico checkpoint, pero no se detallan hiperparametros, dataset de SFT ni si hubo RLHF o DPO.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el preprocesado de imagenes o el regimen de precision (fp32, bf16, fp16, fp8). La model card incluye la plantilla estandar de Hugging Face con todos los campos marcados como "[More Information Needed]", por lo que no es posible determinar innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta `conversational`.
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), lo que implica entrada visual y salida textual.
- Compatibilidad con la libreria `transformers` y con `endpoints_compatible`, es decir, puede servirse mediante Inference Endpoints de Hugging Face.
- Capacidad multimodal: descripcion de imagenes, respuesta a preguntas sobre contenido visual y dialogos que combinan texto e imagen.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido (etiquetas think), audio, video ni capacidades multilingues especificas.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla o fotos de producto junto con la consulta del usuario y responder en un hilo conversacional. Es adecuado porque el pipeline image-text-to-text y la etiqueta `conversational` cubren exactamente ese flujo, aunque la longitud de contexto no esta publicada y habria que validarla antes de produccion.
- Asistente de accesibilidad: descripcion automatica de imagenes enviadas por usuarios con discapacidad visual, generando texto alternativo y respuestas habladas a traves de un TTS externo. El modelo de ~9,4 mil millones de parametros ofrece calidad suficiente para descripciones detalladas sin requerir un cluster.
- Extraccion de informacion de documentos escaneados: dado que acepta imagen y texto, puede usarse para leer facturas, tickets o formularios y devolver campos estructurados en JSON, siempre que se valide con prompts y post-procesado porque no se documenta soporte nativo de tool calling.
- Moderacion de contenido multimodal: clasificacion de imagenes y texto enviados por usuarios para detectar contenido no permitido, aprovechando la entrada combinada y la salida textual del modelo.
- Prototipado de asistentes de vision para investigación: evaluacion rapida de un modelo de ~9,4 mil millones de parametros en tareas de VQA (visual question answering) antes de escalar a modelos mayores, con despliegue en una unica GPU de 24-80 GB.
- Generacion de descripciones para catalogos de comercio electronico: procesamiento por lotes de imagenes de producto para producir titulos y descripciones en texto, integrable en un pipeline de inferencia con transformers o vLLM.
- Chat de soporte tecnico sobre interfaz de usuario: el usuario envia una captura de pantalla de un error y el modelo responde con pasos de resolucion, aprovechando la naturaleza conversacional y multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna tabla de MMLU, HumanEval, GSM8K, MMMU, DocVQA ni metricas equivalentes, y no hay comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada en precision nativa (bf16/fp16): aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 22-26 GB para contexto corto.
- VRAM estimada con cuantizacion a 8 bits: alrededor de 9,5-10 GB de pesos, con un total de 12-14 GB incluyendo activaciones; con cuantizacion a 4 bits, unos 5-6 GB de pesos (no se publican GGUF, por lo que habria que generarlos).
- GPU recomendadas: A100 40 GB o H100 80 GB para precision nativa con contexto largo; L40S 48 GB o RTX 6000 Ada como alternativas de gama profesional.
- Cabe en GPU de consumo: en RTX 4090 (24 GB) solo en precision nativa con contexto muy corto o con cuantizacion; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantizacion a 8 bits o inferior.
- Opciones de despliegue: `transformers` (soporte nativo declarado), Inference Endpoints de Hugging Face (`endpoints_compatible`), vLLM y TGI si la arquitectura `qwen3_5` esta soportada por esas librerias; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia, idiomas) que permitan una comparativa rigurosa. La siguiente tabla recoge unicamente los datos verificables del modelo frente a referencias genericas de la misma categoria, marcando como "no disponible" lo que no se conoce.

| Modelo | Parametros | Contexto | Licencia | Modalidad | Datos publicados |
|---|---|---|---|---|---|
| sorika-labs/swen-lite-v1-sft-merged | ~9,4 mil millones | no disponible | no disponible | image-text-to-text | minimos (solo metadatos del Hub) |
| Qwen 2.5 VL 7B (referencia de familia) | ~7-8 mil millones | no verificado en esta ficha | no verificada en esta ficha | image-text-to-text | no aplica como comparativa directa |
| Alternativas de ~9-10B multimodales | no disponible | no disponible | no disponible | image-text-to-text | no disponible |

No es posible establecer una comparativa cuantitativa fiable con alternativas concretas porque no se han publicado resultados de evaluacion del modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado; al ser un modelo multimodal sin evaluacion publicada, el riesgo de descripciones inexactas de imagenes o de inventar contenido visual no puede descartarse.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados, por lo que no se puede garantizar el rendimiento en castellano ni en conversaciones largas.
- Restricciones de licencia: la licencia no esta declarada en el Hub ni en la model card; esto impide asumir uso comercial permitido y supone un riesgo legal para produccion hasta que el autor la concrete.
- Model card vacia: la documentacion es la plantilla automatica de Hugging Face sin rellenar; no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto.
- Sin cuantizaciones publicadas: no hay GGUF ni otros formatos cuantizados en el repositorio, lo que dificulta el despliegue en hardware de consumo sin conversion manual.
- Procedencia del ajuste SFT: el sufijo `sft-merged` sugiere fusion de pesos, pero no se documenta que datos de SFT se usaron ni si hubo filtrado de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validacion externa.
- Compatibilidad de despliegue: aunque se etiqueta como `endpoints_compatible`, no se confirma soporte en vLLM, TGI o llama.cpp para la arquitectura `qwen3_5`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sorika-labs/swen-lite-v1-sft-merged
- Referencia citada en la model card (calculo de impacto de carbono): https://mlco2.github.io/impact#compute
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- No se han encontrado otros enlaces (paper del modelo, blog, demo, repositorio de codigo) en la informacion disponible.
