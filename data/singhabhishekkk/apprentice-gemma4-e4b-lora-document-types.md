# singhabhishekkk/apprentice-gemma4-e4b-lora-document-types

## Resumen

Apprentice Gemma 4 E4B LoRA (document type classification) es un adaptador LoRA de PEFT para el modelo base google/gemma-4-E4B-it, publicado por el usuario singhabhishekkk. Su objetivo es clasificar un documento en una de diez categorias (ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific) a partir exclusivamente del texto OCR, integrándose con el flujo del proyecto paperless-gpt.

El adaptador se ha entrenado sobre 140 ejemplos seleccionados de un dataset de Tobacco3482 corregido con OCR y se compara, en la model card, con el modelo base sin ajustar y con evaluaciones de claude-haiku-5-5 sobre el mismo conjunto de 60 filas reservadas. El autor reporta 86,67 de exact match frente a 63,33 del modelo base sin fine-tuning y 80,56 de media de un prompt optimizado con GEPA, demostrando que el ajuste LoRA mejora la tarea concreta de clasificación documental de forma notable con muy pocos ejemplos.

Es relevante porque demuestra un patrón de adaptación muy ligero (LoRA r=16, 3 épocas, entrenado en GPU de Colab con Unsloth en 4 bits) sobre un modelo multimodal Gemma 4 E4B, orientado a pipelines de gestión documental como paperless-ngx. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-4-E4B-it |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el recuento del repo sin verificar, no inferir) |
| Parametros activos | no disponible |
| Longitud de contexto | No disponible (la entrada de la tarea trunca el OCR a ~4.000 caracteres) |
| Tipos de cuantizacion | Adaptador LoRA en safetensors; el autor menciona entrenamiento con Unsloth 4-bit y publica tag gguf (no detalla cuantizaciones concretas) |
| Idiomas soportados | no disponibles (la tarea evaluada se realiza con textos en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repo incluye también tag gguf |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base multimodal google/gemma-4-E4B-it. La configuración de entrenamiento indicada en la model card es LoRA con r=16, alpha=16, 3 épocas, learning rate 2e-4, tamaño de batch 2 con acumulación de gradiente 4, entrenado con Unsloth en 4 bits sobre una GPU de Colab. No se especifica el número de tokens de entrenamiento, composición completa del dataset, ni uso de RLHF o DPO; lo único que se indica es que se emplearon 140 ejemplos "golden" de un dataset de Tobacco3482 con OCR corregido, con una división train/eval fijada por semilla 42 (140/60 sobre 200 filas muestreadas), idéntica para todos los modelos comparados en la tarea.

Conviene señalar que la model card del autor no descubre innovaciones arquitectónicas propias del modelo base (por ejemplo, mecanismos de atención o decodificación específicos de Gemma 4 E4B), por lo que cualquier detalle sobre arquitectura interna del base debería consultarse en la documentación oficial de google/gemma-4-E4B-it, no incluida en la información proporcionada. El prompt de entrada se construye con el prompt de clasificación de documento "verbatim shipped" de icereed/paperless-gpt, rellenado con idioma inglés, la lista de tipos permitidos, un título vacío y el texto OCR truncado a aproximadamente 4.000 caracteres.

## Capacidades

- Clasificacion de tipo documental en una de diez categorias: ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific.
- Trabajo sobre texto OCR: la entrada es el texto OCR del documento, no la imagen, aunque el modelo base es multimodal.
- Relleno de la plantilla del prompt de paperless-gpt con idioma, lista de tipos permitidos, título vacío y OCR truncado a ~4.000 caracteres.
- Salida de una única etiqueta de tipo documental por documento.
- Integracion con runtimes compatibles con adaptadores LoRA (transformers + PEFT, o servidores locales con soporte de adaptador).
- Capacidades multilingues: no disponibles; la evaluacion se ha realizado con prompt en ingles.
- Tool calling, agentes, razonamiento multi-paso, vision, audio, modo thinking: no disponible en la informacion proporcionada (el adaptador no declara soporte especifico para estas capacidades, aunque el modelo base pueda tenerlas).

## Casos de uso

- Clasificacion automatica en paperless-ngx: el adaptador puede sustituir llamadas a APIs externas en la tarea de asignar un tipo documental a partir del OCR, dado que el autor reporto 86,67 de exact match en 60 filas reservadas frente a 63,33 del modelo base.
- Pipelines de archivo documental en gestion administrativa: para facturacion, formularios, correspondencia o informes, el adaptador reduce el coste de un LLM externo porque el modelo base Gemma 4 E4B puede ejecutarse en local.
- Triaje previo de expedientes: clasificar lotes de documentos antes de encaminarlos a revisiones humanas o a repositorios especificos, usando la salida de una etiqueta de las diez categorias fijadas.
- Prototipado low-cost en un entorno de investigacion: con un adaptador LoRA de reducido tamaño y entrenamiento en una GPU de Colab, es viable reproducir el flujo y reentrenar sobre un subconjunto propio.
- Evaluacion comparativa de prompts y modelos: el repositorio y la benchmark asociada sirven como base para medir si un LLM propietario (claude-haiku-5-5 o gpt-5.4-mini) supera a un modelo local ajustado en la misma tarea.
- Enrutado de documentos por tipo antes de aplicar plantillas de extraccion: tras clasificar el documento, se puede activar una libreria de parsers especifica para Form, Resume, Scientific o News, evitando procesar todos con la misma plantilla.
- Validacion offline de calidad documental: usar el adaptador para estimar la distribucion de tipos en un archivo historico antes de migrar el sistema a otro motor.

## Benchmarks y rendimiento

Los datos siguientes estan tomados de la model card del autor. La metrica es exact match sobre 60 filas reservadas, con el mismo split y semilla en todas las filas. Una fila equivale a 1,67 puntos.

| Modelo | Prompt | Exact match (%) |
|---|---|---|
| claude-haiku-5-5 | prompt plano de paperless-gpt | 76,67 |
| claude-haiku-5-5 | prompt optimizado con GEPA (media de 3 semillas) | 80,56 (rango 80,00 a 81,67) |
| Gemma 4 E4B | sin fine-tuning | 63,33 |
| Gemma 4 E4B + este adaptador LoRA | prompt de paperless-gpt | 86,67 |
| gpt-5.4-mini (version anterior) | prompt plano | 78,33 (una semilla) |
| gpt-5.4-mini (version anterior) | prompt optimizado | 81,67 (una semilla) |

Notas del autor: es un unico entrenamiento con una sola semilla (2026-07-12); las ejecuciones de claude-haiku-5-5 son de diciembre de 2026. Diferencias de una o dos filas deben considerarse ruido estadistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base es google/gemma-4-E4B-it, pero el autor no publica requisitos de VRAM del adaptador ni del base en la informacion proporcionada; el recuento de parametros del repo no se ha verificado y no debe inferirse.
- GPU recomendadas: no disponible en la model card; el entrenamiento se realizo en GPU de Colab con Unsloth 4-bit, lo que sugiere que el ajuste es asequible en un entorno Colab, pero no detalla la tarjeta exacta.
- Cabe en GPU de consumo: no disponible de forma explicita. Dado que el entrenamiento se llevo a cabo en Colab, es plausible ejecutar el entrenamiento o la inferencia en una GPU de consumo con cuantizacion 4-bit, pero la model card no confirma hardware ni cuantizaciones para servir el modelo.
- Opciones de despliegue: transformers + PEFT (ejemplo de codigo en la model card: AutoModelForImageTextToText.from_pretrained("google/gemma-4-E4B-it") y PeftModel.from_pretrained con este adaptador); servir localmente con un runtime compatible con LoRA; el repo incluye tag gguf, lo que sugiere publicacion de pesos en formato gguf para llama.cpp u Ollama, aunque no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas de arquitectura ni de VRAM en la informacion disponible. El autor solo compara rendimiento en la tarea de clasificacion documental, todos sobre las mismas 60 filas reservadas:

| Alternativa | Enfoque | Exact match (%) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 4 E4B + LoRA) | modelo open-weight local ajustado con 140 ejemplos | 86,67 | no disponible (OCR truncado a ~4.000 caracteres) | apache-2.0 | Hugging Face, libre descarga |
| google/gemma-4-E4B-it sin ajustar | modelo base open-weight | 63,33 | no disponible en la informacion | no disponible en la informacion (verificar en el repo del base) | Hugging Face |
| claude-haiku-5-5 | API propietaria | 76,67 (plano) / 80,56 (GEPA, 3 semillas) | no disponible en la informacion | propietaria | API comercial |
| gpt-5.4-mini (version anterior de la benchmark) | API propietaria | 78,33 (plano) / 81,67 (optimizado) | no disponible en la informacion | propietaria | API comercial |

## Limitaciones y advertencias

- Evaluacion sobre 60 filas reservadas y una unica semilla de entrenamiento: el autor avisa de que el resultado puede tener ruido de dos filas y conviene reevaluar en el dominio propio antes de produccion.
- Dominio de entrenamiento muy estrecho: 140 ejemplos del dataset Tobacco3482 con OCR corregido y prompt en ingles; no hay datos de generalizacion a otros corpus (administraciones publicas espanolas, facturas, contratos, documentos en castellano).
- Idioma: la model card no declara idiomas soportados; la evaluacion se realizo con prompt y textos en ingles. Para documentos en castellano habria que reentrenar o validar.
- Captura de contexto: el prompt trunca el OCR a unos 4.000 caracteres, por lo que la parte final de documentos largos no se considera para clasificar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de una clasificacion en un sobre de diez categorias, puede asignar etiqueta a documentos que no pertenecen a ninguna.
- Licencia: la licencia declarada del adaptador es apache-2.0. Las condiciones del modelo base google/gemma-4-E4B-it pueden imponer terminos adicionales y deben consultarse antes de uso comercial.
- Recuento de parametros sin verificar: la ficha de Hugging Face indica que el recuento del repo no esta verificado; no se debe usar como tamano real del modelo.
- El tag gguf aparece en el repo pero la model card no describe ficheros ni cuantizaciones concretas, por lo que conviene inspeccionar los archivos antes de usarlos.
- Cualquier comparativa con APIs propietarias se ha hecho en fechas distintas (entrenamiento 2026-07-12, evaluaciones claude-haiku-5-5 en diciembre de 2026) y con un unico prompt de tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-gemma4-e4b-lora-document-types
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset empleado: https://huggingface.co/datasets/anirudh1112/corrected-tobacco-dataset-with-ocr
- Proyecto paperless-gpt (prompt original): https://github.com/icereed/paperless-gpt
- Benchmark del autor (tarea de clasificacion de tipo documental): https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/document-type-classification
- Perfil GitHub del autor: https://github.com/singhabhishekkk
- Perfil LinkedIn del autor: https://www.linkedin.com/in/singhabhishek2308
- Apprentice: https://runapprentice.com
