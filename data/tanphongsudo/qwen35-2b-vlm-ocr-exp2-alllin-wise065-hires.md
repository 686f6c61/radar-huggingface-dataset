# tanphongsudo/qwen35-2b-vlm-ocr-exp2-alllin-wise065-hires

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp2-alllin-wise065-hires` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo, orientado a la extracción estructurada de documentos vietnamitas. Se distribuye como un modelo multimodal de tipo image-text-to-text (VLM), es decir, recibe imágenes de documentos y produce texto estructurado, y combina el backbone de lenguaje de Qwen3.5-2B con un codificador visual (ViT) y un módulo de fusión (merger).

El modelo resuelve dos tareas concretas de extracción documental: la generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) y la inducción de esquemas a partir del documento (Part 2 Schema Induction). Está pensado para OCR y extracción de información en vietnamita, con soporte también de inglés, y se publica como un checkpoint fusionado en bfloat16 de 16 bits, con un total de 2.213.241.664 parámetros y un repositorio de 4,4 GB.

La relevancia de este modelo es acotada: se trata de un experimento de ajuste fino de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Es útil como referencia técnica para quienes trabajan en pipelines de extracción documental en vietnamita sobre arquitecturas Qwen3.5 pequeñas, pero no debe considerarse un modelo de propósito general ni un artefacto listo para producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-2B: LLM + DeltaNet + ViT + Merger |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el preprocesador usa longest_edge=16777216 en píxeles, no tokens de contexto) |
| Tipos de cuantizacion | Checkpoint publicado en bfloat16 (16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada: 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de exportación | merged (fusión WiSE-FT, alpha=0,65) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta para tareas de extracción documental. La arquitectura combina el modelo de lenguaje de Qwen3.5 con un codificador visual (ViT) y un módulo de fusión (merger), según la nota de la model card, que describe la fusión como "all_linear (248 layers: LLM+DeltaNet+ViT+Merger, r=32)". Esto indica que el ajuste se aplicó sobre las capas lineales de los cuatro componentes (LLM, DeltaNet, ViT y Merger) con rango 32, y que posteriormente se fusionaron los adaptadores con los pesos base mediante WiSE-FT con alpha=0,65.

El checkpoint distribuido es una exportación fusionada en bfloat16, no un conjunto de adaptadores LoRA separados. El preprocesador conserva la configuración nativa del modelo base con longest_edge=16777216, lo que permite procesar imágenes de resolución muy alta, adecuado para documentos escaneados. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo indica las dos tareas de destino (JSON guiado por esquema e inducción de esquemas) y los idiomas vi/en.

## Capacidades

- Generación de texto estructurado en formato JSON a partir de imágenes de documentos, guiada por un esquema predefinido (schema-guided JSON).
- Inducción de esquemas: derivar la estructura de campos de un documento cuando no se proporciona un esquema previo.
- OCR y extracción de información en documentos vietnamitas, con soporte secundario de inglés.
- Procesamiento de imágenes de alta resolución gracias a la configuración del preprocesador (longest_edge=16777216).
- Conversacional (tag conversational en Hugging Face), aunque el foco es la extracción documental.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Extracción de datos de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema (fechas, importes, proveedor), lo que encaja con su tarea de schema-guided JSON.
- Digitalización de formularios administrativos: a partir de un escaneo, el modelo genera la representación estructurada de los campos rellenados, útil para archivos y trámites en vietnamita.
- Inducción de esquemas para documentos no tipificados: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, lo que facilita la creación posterior de plantillas de extracción.
- Procesamiento de documentos de alta resolución: la configuración del preprocesador con longest_edge=16777216 permite alimentar escaneos de gran tamaño sin reescalado agresivo, adecuado para documentos densos en texto.
- Pipeline de OCR asistido en entornos de investigación: integrable con transformers para experimentar con extracción documental en vietnamita sobre un modelo pequeño de 2,2 mil millones de parámetros.
- Prototipado de asistentes documentales bilingües vi/en: el modelo puede gestionar consultas conversacionales sobre el contenido extraído, aunque su entrenamiento está centrado en la extracción estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para los pesos, más el overhead de activaciones y del codificador visual; en la práctica se recomienda al menos 8 GB de VRAM para imágenes de resolución moderada.
- En cuantización de 8 bits, la huella de pesos bajaría a unos 2,2 GB; en 4 bits, a unos 1,1 GB, aunque el autor no publica versiones cuantizadas y habría que generarlas.
- GPU recomendadas: A100 o H100 para procesar imágenes de muy alta resolución y lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo con 8 GB o más de VRAM en bfloat16 para imágenes de tamaño moderado; con 4-6 GB conviene cuantizar.
- Opciones de despliegue: transformers (librería declarada y compatible con endpoints), vLLM y TGI para servir el modelo, y llama.cpp u Ollama solo si se generan conversiones GGUF, que no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp2-alllin-wise065-hires | 2,21 B | No disponible | vi, en | No disponible | Fine-tune de Qwen3.5-2B para extracción documental vietnamita |
| Qwen/Qwen3.5-2B | 2 B (aprox.) | No disponible en la información | Multilingüe (no detallado) | No disponible en la información | Modelo base del que deriva el fine-tune |
| Alternativas VLM de ~2 B para OCR | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la información proporcionada |

La comparación con alternativas de la misma categoría no puede completarse con datos verificados; únicamente se conoce el modelo base declarado. No se dispone de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso ni validación por parte de la comunidad.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Entrenado específicamente para extracción documental en vietnamita; el rendimiento fuera de ese dominio y de ese idioma (incluido el inglés) no está documentado.
- Riesgo de alucinación en la generación de JSON: los campos pueden inventarse o desviarse del esquema si el documento es ambiguo o de baja calidad.
- No se documentan sesgos conocidos, pero al ser un fine-tune sobre Qwen3.5-2B hereda los sesgos del modelo base, no evaluados en esta ficha.
- No se publican resultados de benchmarks ni métricas de exactitud en extracción, por lo que no hay base para estimar su calidad frente a alternativas.
- El checkpoint es una fusión WiSE-FT (alpha=0,65) en bfloat16; no se distribuyen adaptadores LoRA ni versiones cuantizadas, lo que limita el despliegue en hardware modesto sin conversión previa.
- La longitud de contexto en tokens no está disponible; el valor longest_edge=16777216 del preprocesador se refiere a píxeles de imagen, no a contexto textual.
- Uso en producción desaconsejado sin una evaluación propia sobre el corpus objetivo y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp2-alllin-wise065-hires
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del modelo base (revision fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
