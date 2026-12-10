# tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-a100` es un ajuste fino (fine-tuning) de tipo merged en 16 bits del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo. Está especializado en extracción estructurada de documentos vietnamitas, concretamente en dos tareas: generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction). Se distribuye como un modelo de imagen a texto (image-text-to-text) orientado a OCR y extracción documental.

El modelo parte de la arquitectura Qwen3.5 de 2B parámetros y se ha sometido a un ajuste fino supervisado con los hiperparámetros indicados en la model card (learning rate 8e-5, weight decay 0.10, dropout 0.10, semilla 2026, rango de LoRA 16, exportación merged con alpha 1.00). El resultado es un checkpoint en bfloat16 de 2.213.241.664 parámetros y un repositorio de 4,4 GB.

Su relevancia es acotada: se trata de un experimento de un autor individual, sin descargas ni interacciones en el momento de la consulta, y sin licencia declarada. Resulta útil como referencia para pipelines de extracción de documentos en vietnamita, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), modelo base Qwen/Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bfloat16 (merged 16-bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 4,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 orientado a tareas de imagen a texto. El ajuste fino emplea LoRA con rango 16 y posteriormente fusiona los adaptadores en un checkpoint único en bfloat16 (exportación merged, alpha 1.00). Los hiperparámetros documentados son learning rate 8e-5, weight decay 0.10, dropout 0.10 y semilla 2026.

En cuanto a los datos, la model card menciona la composición "HTML30+V2 3770" y una resolución nativa de 16,78 megapíxeles (16.78MP), lo que sugiere entrenamiento sobre imágenes de documentos a alta resolución. No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La revisión del modelo base está fijada en el commit `15852e8c16360a2fea060d615a32b45270f8a8fc`.

## Capacidades

- Generación de texto e imagen a texto sobre documentos escaneados o fotografías.
- OCR y extracción estructurada de documentos en vietnamita.
- Generación de JSON guiado por esquema (schema-guided JSON) a partir de la imagen del documento.
- Inducción de esquema: inferir la estructura de campos de un documento sin esquema previo.
- Comprensión de imágenes a resolución nativa de hasta 16,78 MP.
- Soporte bilingüe vietnamita e inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito ni capacidades de audio o vídeo.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema, lo que permite integrarlo en un pipeline de contabilidad sin OCR intermedio separado.
- Extracción de datos de formularios administrativos: gracias a la inducción de esquema, puede proponer la estructura de campos de un formulario desconocido antes de extraer los valores, útil para normalizar documentos heterogéneos.
- Procesamiento de documentos a alta resolución: su resolución nativa de 16,78 MP permite trabajar con escaneos densos en texto sin reescalado agresivo, reduciendo la pérdida de caracteres pequeños.
- Construcción de datasets estructurados: sirve para convertir lotes de imágenes de documentos en registros JSON etiquetados que alimenten bases de datos o sistemas de búsqueda.
- Prototipado de pipelines de extracción documental: al ser un modelo de 2B en bf16, cabe en GPUs de gama media y permite iterar rápidamente sobre esquemas y prompts antes de escalar a modelos mayores.
- Investigación en OCR multilingüe: como checkpoint de referencia para comparar técnicas de ajuste fino con LoRA sobre modelos multimodales pequeños en tareas de extracción estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, más el coste de activaciones y del codificador visual; en la práctica, entre 8 y 12 GB para imágenes de alta resolución.
- GPU recomendadas: A100 o H100 para lotes grandes y documentos de 16,78 MP; RTX 4090 (24 GB) para inferencia cómoda con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090) si se limita el tamaño de imagen o el lote.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints, y cuantización a 8 o 4 bits mediante herramientas estándar (bitsandbytes, GGUF) aunque el autor no las documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-a100 | 2,21 B | no disponible | OCR y extracción JSON en vietnamita | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | Multimodal generalista | según Qwen | Hugging Face |
| Qwen2.5-VL-3B | ~3 B | no disponible en esta ficha | Visión-lenguaje generalista | según Qwen | Hugging Face |

La comparación con alternativas especializadas en OCR vietnamita no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un autor individual, sin descargas ni validación comunitaria; no hay evidencia de robustez en producción.
- Licencia no declarada: no se puede asumir uso comercial permitido sin consultar al autor o al modelo base.
- Idiomas limitados a vietnamita e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación en la extracción de campos: al generar JSON, puede inventar valores o claves no presentes en el documento.
- Sin datos de benchmarks ni de evaluación cuantitativa; el rendimiento real es desconocido.
- La resolución nativa de 16,78 MP implica un coste de memoria y cómputo elevado que puede degradar la latencia en GPUs modestas.
- No se documentan salvaguardas, filtros de contenido ni comportamiento ante entradas adversarias.
- Al ser un checkpoint merged, no se conservan los adaptadores LoRA originales, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp5-html3770-gentle-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Configuración de envío: `submission_config.json` dentro del repositorio del modelo
