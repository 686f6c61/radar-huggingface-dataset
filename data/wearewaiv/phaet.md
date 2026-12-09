# wearewaiv/phaet

## Resumen

Phaet es un modelo de extracción de características visuales especializado en imágenes de patología digital, desarrollado por el colectivo wearewaiv. Se trata de un fine-tuning del modelo Phikon-v2 de Owkin, un encoder de visión preentrenado sobre grandes volúmenes de imágenes histopatológicas, orientado a tareas de representación de tejidos y análisis de imágenes médicas. El modelo está pensado como extractor de embeddings para pipelines de patología computacional, no como modelo generativo.

Con 303.351.808 parámetros (aproximadamente 303 millones), Phaet se sitúa en la categoría de encoders de visión de tamaño medio, adecuado para extracción de características a gran escala sobre miles de parches (tiles) de portaobjetos completos (WSI, whole-slide images). Su pipeline declarado es `image-feature-extraction` y su arquitectura se apoya en el backbone de Phikon-v2, basado en ViT.

El modelo es relevante porque la patología computacional requiere representaciones robustas y específicas de dominio, y los encoders generalistas (CLIP, DINOv2) rinden por debajo de los especializados en histología. Phaet parte de un modelo ya entrenado con datos de patología y aplica un ajuste fino adicional, lo que puede mejorar la separabilidad de clases tisulares en tareas downstream como clasificación de subtipos tumorales o recuperación de imágenes similares. El acceso está restringido (gated) y la licencia es "other", lo que obliga a revisar las condiciones antes de cualquier uso clínico o comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT (encoder de visión), derivado de owkin/phikon-v2 |
| Parametros totales | 303.351.808 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; depende del tamaño de parche de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar a fp16/int8 vía herramientas externas) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Modelo base | owkin/phikon-v2 |
| Tamano del repo | 1.2 GB |
| Requiere codigo personalizado | sí (tag custom_code) |

## Arquitectura y entrenamiento

Phaet es un encoder de visión basado en la arquitectura de Phikon-v2 de Owkin, que a su vez emplea un transformer de visión (ViT) entrenado con aprendizaje autosupervisado sobre grandes colecciones de imágenes histopatológicas. El ajuste fino realizado por wearewaiv parte de esos pesos y los especializa mediante un finetuning adicional (tag `finetuned_encoder`), presumiblemente sobre un conjunto de datos de patología propio. No se dispone de información pública sobre el número de tokens de imagen, la composición exacta del dataset de ajuste ni si se emplearon técnicas de RLHF/DPO (no aplicables habitualmente a encoders de visión).

La innovación principal reside en heredar el preentrenamiento a gran escala de Phikon-v2 sobre histología y refinarlo para una tarea concreta de representación. El modelo requiere código personalizado (`custom_code`), lo que implica que la carga no es trivial con `transformers` estándar y puede necesitar `trust_remote_code=True` o módulos adicionales del repositorio. No se han publicado detalles sobre la estrategia de aumento de datos, resolución de parche ni función de pérdida empleada en el ajuste.

## Capacidades

- Extracción de embeddings de imágenes de patología (parches histológicos) para tareas downstream.
- Generación de representaciones vectoriales útiles para clasificación, clustering y recuperación de imágenes similares.
- Especialización en dominio histopatológico gracias al preentrenamiento de Phikon-v2.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- No dispone de modo thinking, visión generalista, audio ni otras modalidades.

## Casos de uso

- Clasificación de subtipos tumorales: se extraen embeddings de parches de WSI con Phaet y se entrena un clasificador ligero (regresión logística o MLP) encima; la especialización en patología mejora la separabilidad frente a encoders generalistas.
- Recuperación de imágenes por similitud: indexar embeddings de una base de parches histológicos y usar búsqueda vectorial (FAISS, Milvus) para recuperar casos morfológicamente similares en herramientas de apoyo diagnóstico.
- Segmentación tisular asistida: usar los embeddings como entrada a cabezas de segmentación para distinguir tejido tumoral, estroma y necrosis en pipelines de patología computacional.
- Control de calidad de portaobjetos: detectar parches artefactuales (desenfoque, pliegues, tinción deficiente) comparando la distribución de embeddings frente a un conjunto de referencia limpio.
- Búsqueda de casos en biobancos: generar un índice de embeddings de una colección histológica para permitir consultas por similitud morfológica sin anotaciones manuales.
- Preentrenamiento para tareas downstream con pocas etiquetas: usar los embeddings congelados como features en aprendizaje few-shot o lineal probing, reduciendo el coste de anotación en proyectos de investigación.
- Análisis de cohorts en investigación traslacional: agregar embeddings por paciente para estudios de correlación genotipo-fenotipo a escala de cohorte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, más activaciones; en la práctica 2-4 GB según tamaño de lote y resolución de parche.
- VRAM estimada en fp16: alrededor de 0,6-0,7 GB para pesos, más activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para lotes moderados; A100, H100 o L40S para procesamiento masivo de WSI.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares, incluso con lotes grandes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` por el tag `custom_code`; también viable exportar a ONNX o TensorRT para servir a gran escala. No se documenta soporte directo en vLLM, llama.cpp u Ollama (no aplica a encoders de visión en la mayoría de estos casos).
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del tamaño de parche y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303 M | parches de imagen (tamaño no disponible) | patología (fine-tune) | other (gated) | restringido |
| owkin/phikon-v2 | no disponible en esta ficha | parches de imagen | patología (base) | no disponible | no disponible |
| DINOv2 (ViT-B) | ~86 M | parches de imagen | visión general | Apache 2.0 / variantes | abierto |
| CLIP ViT-L/14 | ~428 M | imagen + texto | visión-lenguaje general | MIT / variantes | abierto |

Phikon-v2 es el antecesor directo y la referencia natural; Phaet añade un ajuste fino específico, pero al ser un derivado no sustituye al base en todos los escenarios. DINOv2 y CLIP sirven como líneas base generalistas: son más accesibles y con licencias permisivas, pero carecen de especialización histológica. No se dispone de métricas comparativas publicadas para cuantificar la mejora de Phaet frente a estos modelos.

## Limitaciones y advertencias

- Modelo de acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia "other": no es una licencia estándar; hay que revisar los términos exactos antes de cualquier uso comercial o clínico.
- No es un dispositivo médico: no debe usarse para diagnóstico clínico sin validación regulatoria independiente.
- Riesgo de sesgo derivado de los datos de entrenamiento de Phikon-v2 y del conjunto de ajuste: la distribución de tejidos, tinciones y escáneres puede no representar todos los entornos clínicos.
- Posible sobreajuste al dataset de finetuning: el rendimiento puede degradarse en dominios histológicos distintos a los vistos durante el ajuste.
- Requiere código personalizado (`custom_code`), lo que complica la reproducibilidad y la integración en pipelines estándar.
- No genera texto ni razonamiento: cualquier tarea interpretativa debe resolverse con un modelo separado aguas abajo.
- Sin información pública sobre composición del dataset de ajuste, lo que limita la auditoría de sesgos.
- El tamaño del repo (1,2 GB) sugiere pesos en fp32; conviene convertirlos a fp16 para despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base Phikon-v2: https://huggingface.co/owkin/phikon-v2
- Referencia arXiv citada en los tags: arxiv:2607.22861 (no verificable en la información proporcionada)
