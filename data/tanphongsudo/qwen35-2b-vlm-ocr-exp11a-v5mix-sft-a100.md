# tanphongsudo/qwen35-2b-vlm-ocr-exp11a-v5mix-sft-a100

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) supervisado de tipo merged en precisión de 16 bits del modelo base Qwen/Qwen3.5-2B, orientado a la extracción estructurada de documentos en vietnamita. Lo desarrolla el usuario tanphongsudo y se publica bajo el pipeline image-text-to-text, por lo que se trata de un modelo de visión y lenguaje (VLM) que recibe imágenes de documentos y texto y genera salida estructurada. Su ámbito declarado cubre dos tareas: extracción guiada por esquema a JSON (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction).

El modelo parte de la arquitectura Qwen3.5-2B, con 2.213.241.664 parámetros reales según los pesos en safetensors, y se distribuye como un checkpoint merged en bfloat16, lo que implica que no requiere cargar adaptadores por separado. El entrenamiento corresponde a una etapa de SFT de control (Stage-2, con entropía cruzada estándar) que arranca en caliente desde un experimento previo (Exp10) sobre datos estructurales emparejados V5 limpios y un replay limpio de V4, con 1.620 registros, tasa de aprendizaje 2e-5, resolución de 16,78 MP y un paso de entrenamiento etiquetado como S0.

La relevancia del modelo es acotada y muy específica: no es un modelo generalista, sino un artefacto experimental de investigación centrado en OCR y extracción de documentos vietnamitas. Su interés para desarrolladores e investigadores radica en evaluar cómo un modelo base pequeño de 2B parámetros se comporta en tareas de conversión de imágenes de documentos a JSON con esquema definido, y en el hecho de que el autor documenta de forma explícita la receta de entrenamiento y la revisión fijada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es merged en bfloat16) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged-16bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal de aproximadamente 2,2 mil millones de parámetros que procesa entradas de imagen y texto y produce texto. El repositorio no detalla la configuración interna de la torre de visión ni el mecanismo de fusión entre modalidades; la información disponible solo indica la etiqueta de arquitectura qwen3_5 y el pipeline image-text-to-text. El checkpoint se exporta como merged en bfloat16, de modo que los pesos del ajuste están integrados en el modelo final.

El entrenamiento corresponde a una SFT de control de etapa 2 con entropía cruzada estándar, iniciada en caliente desde el experimento Exp10. Los datos son estructurales emparejados V5 limpios (sin recorte) más un replay limpio de V4, con un total de 1.620 registros. Se emplea una tasa de aprendizaje de 2e-5, un paso de entrenamiento identificado como S0 y una resolución de imagen de 16,78 megapíxeles. La revisión del modelo base está fijada en 15852e8c16360a2fea060d615a32b45270f8a8fc. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen, orientada a la transcripción y estructuración de documentos.
- Extracción guiada por esquema: conversión de imágenes de documentos a JSON conforme a un esquema proporcionado (Part 1 Schema-Guided JSON).
- Inducción de esquema: derivación de la estructura de campos a partir del documento de entrada (Part 2 Schema Induction).
- OCR para documentos en vietnamita, con soporte secundario de inglés según los idiomas declarados.
- Formato conversacional, apto para interacción multi-turno según la etiqueta conversational.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos del esquema definido (importe, fecha, proveedor), lo que permite alimentar sistemas de contabilidad sin transcripción manual.
- Extracción de datos de formularios administrativos: dado un esquema de campos, el modelo rellena la estructura a partir de la imagen escaneada, adecuado para procesos de back office con documentos repetitivos.
- Inducción de esquema en documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, útil para pipelines de ingesta que deben descubrir el formato antes de normalizarlo.
- Procesamiento de documentos mixtos vi/en: al declarar ambos idiomas, sirve para documentos bilingües habituales en entornos comerciales vietnamitas con terminología en inglés.
- Preprocesado para sistemas de búsqueda documental: la salida JSON estructurada facilita la indexación y el filtrado de documentos escaneados en bases de datos internas.
- Prototipado e investigación en OCR estructurado: al ser un ajuste pequeño de 2B parámetros con receta documentada, es adecuado para experimentar con extracción guiada por esquema en entornos con recursos limitados.
- Evaluación comparativa de VLM pequeños: sirve como referencia en estudios sobre el rendimiento de modelos de 2B en tareas de extracción de documentos frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 de 2,21 mil millones de parámetros, el checkpoint ocupa aproximadamente 4,4 GB, por lo que la inferencia en 16 bits requiere del orden de 5 a 6 GB de VRAM contando memoria de activaciones y del procesador de imágenes; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU de 8 GB o superior debería poder alojar el modelo en 16 bits, y una GPU de 24 GB (RTX 4090, A10G) deja margen para lotes mayores.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de 8 GB o más en bfloat16, y en tarjetas de 6 a 8 GB con cuantización, aunque el repositorio no publica versiones cuantizadas.
- Opciones de despliegue: transformers es la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la disponibilidad de GGUF no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp11a-v5mix-sft-a100 | 2,21 B | no disponible | VLM OCR y extracción de documentos en vietnamita | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | no disponible | VLM generalista | no disponible | Hugging Face |
| Alternativas VLM pequeñas para OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental de nicho: es un ajuste de investigación con 1.620 registros de entrenamiento, sin benchmarks publicados, por lo que su calidad en producción no está validada.
- Ámbito restringido: está entrenado para extracción de documentos vietnamitas con esquema; su comportamiento fuera de ese dominio no está documentado.
- Idiomas limitados a vietnamita e inglés; no se garantiza un rendimiento aceptable en castellano u otras lenguas.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; debe verificarse antes de cualquier despliegue productivo.
- Riesgo de alucinación en la generación de JSON: como todo modelo generativo, puede inventar campos o valores no presentes en la imagen, por lo que se recomienda validación posterior contra el esquema.
- Sin datos de sesgos, contexto máximo ni cuantizaciones publicadas; la ausencia de versiones GGUF limita el despliegue en entornos de bajos recursos.
- Repositorio sin descargas ni interacciones en el momento de la consulta, lo que reduce la evidencia externa sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp11a-v5mix-sft-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Metadatos de la submission: submission_config.json dentro del repositorio del modelo
