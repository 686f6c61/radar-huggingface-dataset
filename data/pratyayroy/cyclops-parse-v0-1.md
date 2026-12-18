# pratyayroy/Cyclops-Parse-v0.1

## Resumen

Cyclops-Parse-v0.1 es un modelo multimodal de tipo imagen-texto a texto, desarrollado por el usuario pratyayroy, especializado en el análisis de documentos y la extracción de su jerarquía estructural. Se trata de un ajuste fino (fine-tuning) del modelo base nvidia/Nemotron-3.5-Parse, orientado a tareas de document parsing, layout y procesamiento de ficheros DOCX. El modelo está pensado para convertir imágenes de documentos en representaciones estructuradas, preservando la organización jerárquica del contenido.

Con aproximadamente 751 millones de parámetros, el modelo se sitúa en la categoría de modelos compactos, lo que facilita su despliegue en infraestructura moderada. Su pipeline declarado es image-text-to-text, con soporte conversacional y compatibilidad con vLLM. La licencia es OpenMDW-1.1 y el acceso está restringido (gated), requiriendo la aceptación de condiciones en Hugging Face.

Su relevancia radica en la creciente demanda de pipelines automatizados de extracción documental, donde modelos especializados en parsing de layout y jerarquía permiten transformar documentos escaneados o digitales en datos estructurados sin necesidad de modelos de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta nemotron_parse; basado en transformer multimodal, detalles no especificados) |
| Parámetros totales | 750.965.649 (~751 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (repo de 6,2 GB) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en nvidia/Nemotron-3.5-Parse mediante fine-tuning. La etiqueta nemotron_parse sugiere una arquitectura orientada al parsing de documentos, con entrada de imagen y texto y salida de texto estructurado. Se declara compatibilidad con vLLM y con el formato conversacional, lo que implica una interfaz de chat multimodal.

No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá de su especialización en document-parsing, document-hierarchy, docx y layout. El modelo incluye código personalizado (custom_code), lo que implica que su carga requiere confiar en código del repositorio.

## Capacidades

- Parsing de documentos: extracción de contenido a partir de imágenes de documentos.
- Reconocimiento de jerarquía documental: preservación de la estructura y organización del contenido.
- Procesamiento de DOCX: manejo de ficheros de ese formato según las etiquetas del modelo.
- Análisis de layout: identificación de la disposición espacial de los elementos del documento.
- Interacción conversacional: soporte de pipeline conversacional imagen-texto a texto.
- Compatibilidad con vLLM para inferencia de alto rendimiento.
- Capacidades multilingües: no disponibles según los metadatos.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar imágenes de documentos escaneados y devolver contenido estructurado con jerarquía preservada, útil para expedientes y archivos históricos.
- Extracción de datos de facturas y formularios: al reconocer el layout, permite localizar campos y tablas en documentos comerciales para alimentar sistemas de contabilidad o ERP.
- Procesamiento de contratos y documentación legal: la capacidad de mantener la jerarquía documental facilita la segmentación en cláusulas y secciones para su posterior revisión o indexación.
- Conversión de DOCX a representaciones estructuradas: integrable en pipelines que necesitan transformar documentos Word en datos jerárquicos para búsqueda o análisis.
- Indexación para sistemas RAG: el parsing con estructura permite generar chunks semánticamente coherentes a partir de documentos complejos antes de su almacenamiento en bases vectoriales.
- Automatización de flujos de revisión documental: combinado con vLLM, puede desplegarse en servicios que procesan lotes de documentos y devuelven su estructura para validación humana o automática.
- Extracción de contenido de informes técnicos: útil para convertir informes con tablas, secciones y figuras en texto estructurado que alimente herramientas de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~751 M de parámetros, en precisión completa (fp32) se estiman unos 3 GB solo de pesos; en fp16/bf16 unos 1,5 GB; en cuantización de 8 bits alrededor de 0,75 GB y en 4 bits aproximadamente 0,4 GB, más el overhead de activaciones y del procesador de imagen, que no se detalla.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo, aunque el componente de visión y el contexto real pueden incrementar los requisitos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más de VRAM, si bien no hay confirmación oficial en la información proporcionada.
- Opciones de despliegue: vLLM (declarado en las etiquetas). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclops-Parse-v0.1 | ~751 M | no disponible | Parsing de documentos y layout | OpenMDW-1.1 | Gated en Hugging Face |
| nvidia/Nemotron-3.5-Parse (base) | no disponible | no disponible | Parsing de documentos | no disponible | Hugging Face |
| Alternativas de parsing documental | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar con otros modelos de la misma categoría más allá del modelo base declarado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tuning de un modelo base, hereda los sesgos de este, que no se documentan.
- Riesgo de alucinación: no cuantificado; en tareas de extracción documental existe riesgo de generar contenido no presente en la imagen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: OpenMDW-1.1; deben revisarse los términos concretos para uso comercial y redistribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Código personalizado (custom_code): la carga del modelo implica ejecutar código del repositorio, lo que exige revisión de seguridad en entornos de producción.
- Madurez: versión v0.1 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación en producción.
- Fecha de creación y actualización en los metadatos: 15 y 17 de diciembre de 2026 respectivamente.

## Enlaces

- Hugging Face: https://huggingface.co/pratyayroy/Cyclops-Parse-v0.1
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
