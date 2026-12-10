# tanphongsudo/qwen35-2b-vlm-ocr-pilot240-r2-hires-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-pilot240-r2-hires-a100` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, especializado en extracción estructurada de documentos vietnamitas. Lo desarrolla el usuario independiente tanphongsudo y se publica como un checkpoint fusionado (merged) en precisión completa de 16 bits (`bfloat16`), lo que lo hace directamente consumible con la librería `transformers` sin necesidad de aplicar adaptadores LoRA por separado.

El modelo aborda dos tareas concretas de procesamiento documental: la extracción guiada por esquema (Part 1 Schema-Guided JSON), en la que se proporciona un esquema y el modelo rellena los campos a partir de la imagen del documento, y la inducción de esquema (Part 2 Schema Induction), en la que el modelo infiere la estructura de campos directamente del documento sin esquema previo. Está orientado a documentos en vietnamita, con soporte secundario de inglés, y se distribuye con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones).

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado como envío de un piloto interno (Pilot-240 R2) más que como un modelo de propósito general. Su interés radica en ser un ejemplo de ajuste fino de un VLM pequeño para OCR estructurado en un idioma de bajos recursos como el vietnamita, con resultados reportados por el autor en su conjunto de desarrollo y en un conjunto denominado Golden6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio publica pesos en `bfloat16` (16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (`bfloat16`, checkpoint fusionado) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada: `15852e8c16360a2fea060d615a32b45270f8a8fc`) |
| Tamano del repositorio | 4,4 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de aproximadamente 2,2 mil millones de parámetros con capacidad de entrada de imagen y texto (pipeline `image-text-to-text`). El ajuste fino se realizó sobre una revisión concreta y fijada del modelo base, y el resultado se exportó como checkpoint fusionado en `bfloat16`, es decir, los pesos del adaptador se han integrado en los pesos base y no requieren carga separada.

Según la model card, el entrenamiento corresponde al experimento "Pilot-240 R2 (LLM-only 96L, lr=2e-4)", con una resolución de imagen de 16,78 megapíxeles ("16.78MP") y una variante de prompt R2. La notación "LLM-only" sugiere que el ajuste se centró en el componente de lenguaje del modelo multimodal, aunque la model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa u otras) más allá de la propia arquitectura del modelo base.

## Capacidades

- Extracción de documentos guiada por esquema: genera JSON estructurado a partir de la imagen de un documento y un esquema de campos proporcionado (Part 1 Schema-Guided JSON).
- Inducción de esquema: infiere la estructura de campos de un documento sin esquema previo (Part 2 Schema Induction).
- Procesamiento de imágenes de alta resolución: el ajuste se realizó con imágenes de hasta 16,78 MP, orientado a documentos escaneados o fotografías de documentos.
- Comprensión de documentos en vietnamita, con soporte secundario de inglés.
- Conversacional: la etiqueta `conversational` indica soporte de interacción multi-turno, aunque no se detallan sus límites.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en infraestructura de inferencia compatible con la API de Hugging Face.
- No se documenta soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema con campos como número de factura, fecha, proveedor e importes, y devuelve un JSON relleno, lo que permite integrar los datos directamente en un ERP o sistema contable.
- Extracción de datos de formularios administrativos: para trámites y documentos oficiales en vietnamita, el modelo puede mapear los campos del formulario a un esquema predefinido y reducir la introducción manual de datos.
- Procesamiento de documentos de identidad y contratos: con un esquema adaptado a cada tipo documental, el modelo extrae nombres, fechas, direcciones y cláusulas relevantes para su validación posterior.
- Descubrimiento de estructura en documentos desconocidos: gracias a la inducción de esquema, puede analizar un tipo de documento nuevo y proponer los campos que lo componen, útil para construir pipelines de extracción antes de definir un esquema definitivo.
- Automatización de archivos y gestores documentales: clasificación y enriquecimiento de documentos escaneados con metadatos estructurados extraídos por el modelo, aprovechando su manejo de imágenes de alta resolución.
- Procesamiento por lotes en pipelines OCR: al ser un modelo pequeño (2,2 B) en `bfloat16`, puede desplegarse en GPUs de gama media y ejecutarse en lotes para digitalizar grandes volúmenes de documentos vietnamitas con un coste de inferencia contenido.

## Benchmarks y rendimiento

La model card reporta únicamente métricas internas del autor, sin especificar la métrica exacta ni el conjunto de evaluación completo:

| Conjunto | Resultado reportado |
|---|---|
| Dev | 86,87 |
| Golden6 | 95,73 / 98,18 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, DocVQA u otros) en la información disponible, por lo que no es posible comparar el rendimiento con otros modelos de forma rigurosa.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 4,5 GB solo para los pesos (2,2 B × 2 bytes), más el espacio para el codificador visual, el procesador de imágenes y la caché KV; en la práctica, entre 6 y 10 GB según la longitud de contexto y el tamaño de las imágenes.
- GPU recomendadas: el ajuste se realizó en una A100 (según el sufijo `a100` del nombre), pero para inferencia bastan GPUs de gama media como RTX 3060 de 12 GB, RTX 4070, RTX 4090, L4 o A10G.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM o más, siempre que se gestione la resolución de imagen, que en este modelo puede ser elevada (16,78 MP en entrenamiento).
- Opciones de despliegue: `transformers` es la vía documentada; al ser un modelo de 2,2 B en safetensors, también es candidato para vLLM, TGI o llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-pilot240-r2-hires-a100 | 2,2 B | No disponible | OCR estructurado en vietnamita | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | ~2,2 B | No disponible | VLM de propósito general | No disponible en la informacion | Hugging Face |
| Otros VLM pequeños para OCR (p. ej. variantes de Qwen2-VL-2B) | ~2 B | No disponible | OCR y comprensión documental multilingüe | No disponible en la informacion | Hugging Face |

La comparación cuantitativa con alternativas no es posible con los datos disponibles: no hay benchmarks estándar publicados para este checkpoint ni se dispone de cifras verificables de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no ha sido validado por la comunidad y carece de evaluación independiente.
- Especializado en vietnamita e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Entrenado para extracción documental guiada por esquema; puede degradarse en tareas de conversación general o razonamiento abierto.
- Riesgo de alucinación en campos del JSON: al ser un modelo de 2,2 B, puede inventar valores o dejar campos vacíos cuando la imagen es de baja calidad o el esquema es ambiguo; se recomienda validación posterior.
- Las métricas reportadas (Dev 86,87; Golden6 95,73/98,18) proceden del propio autor, sin especificar la métrica ni el protocolo de evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- El nombre del repositorio incluye referencias a un piloto interno (`pilot240`) y a la GPU de entrenamiento (`a100`), lo que sugiere un artefacto experimental más que un modelo mantenido.
- No se documentan límites de contexto, por lo que no se puede garantizar el manejo de documentos o conversaciones largas.
- La resolución de imagen de entrenamiento (16,78 MP) puede implicar un coste de preprocesamiento elevado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-pilot240-r2-hires-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen (organización): https://huggingface.co/Qwen
