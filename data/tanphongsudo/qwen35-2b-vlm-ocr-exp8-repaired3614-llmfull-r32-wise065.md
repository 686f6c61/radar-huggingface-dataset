# tanphongsudo/qwen35-2b-vlm-ocr-exp8-repaired3614-llmfull-r32-wise065

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp8-repaired3614-llmfull-r32-wise065` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, especializado en extracción estructurada de documentos vietnamitas. Lo desarrolla el usuario independiente tanphongsudo y está publicado en Hugging Face bajo la librería transformers con pesos en formato safetensors y precisión bfloat16 (export tipo merged, es decir, adaptadores fusionados en los pesos base). Resuelve el problema de convertir documentos escaneados o fotografías en JSON estructurado siguiendo un esquema predefinido (Part 1 Schema-Guided JSON) y de inducir el esquema a partir del propio documento (Part 2 Schema Induction).

El modelo parte de una arquitectura multimodal Qwen3.5 de 2B parámetros (2.213.241.664 parámetros reales según safetensors) con capacidad image-text-to-text, lo que le permite recibir imágenes y texto y generar respuestas conversacionales. El ajuste se ha realizado con LoRA (rango 32, alpha 0.65) sobre el módulo LLM completo, fusionado posteriormente en un checkpoint bf16. El repositorio ocupa 4,4 GB y está etiquetado para vietnamita (vi) e inglés (en).

Es relevante ahora porque cubre un nicho concreto y poco atendido: el procesamiento de documentos en vietnamita con salida JSON guiada por esquema, una tarea habitual en digitalización administrativa, facturación y pipelines de extracción de datos. Al ser un modelo pequeño (2B) y fusionado en 16 bits, es desplegable en hardware modesto, aunque su ecosistema (descargas, likes) es todavía prácticamente nulo y la información pública es muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), fine-tune con LoRA fusionado |
| Parámetros totales | 2.213.241.664 (2,21 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen3.5-2B` (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), un transformer multimodal de la familia Qwen3.5 que acepta entradas de imagen y texto y genera texto. El fine-tune se realizó con LoRA de rango 32 y alpha 0.65 aplicado al módulo LLM completo (`llm_full`), y el resultado se exportó como checkpoint fusionado en bfloat16 (`merged`). La nomenclatura del repositorio (`exp8`, `repaired3614`, `HTML30_repaired+V2 3614`, `native 16.78MP`) sugiere un experimento número 8 con un conjunto de datos de aproximadamente 3.614 muestras reparadas y una resolución nativa de imagen de 16,78 megapíxeles, aunque el autor no detalla la composición del dataset ni el número de tokens de entrenamiento.

No se documenta en la model card si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado, ni innovaciones técnicas específicas más allá del propio pipeline de fusión de adaptadores. La información sobre datos de entrenamiento, metodología de evaluación y procedimiento de reparación de muestras es insuficiente para reproducir el ajuste.

## Capacidades

- Extracción estructurada de documentos: genera JSON guiado por un esquema predefinido (Part 1 Schema-Guided JSON) a partir de imágenes de documentos.
- Inducción de esquema: infiere la estructura de un documento sin esquema previo (Part 2 Schema Induction).
- Procesamiento OCR y comprensión de imagen: pipeline image-text-to-text orientado a documentos escaneados o fotografiados.
- Conversación multi-turno: etiquetado como conversational, admite diálogo con contexto.
- Multilingüe limitado: vietnamita e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): visión sí (entrada de imagen); thinking mode y audio no disponibles.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos del esquema (número de factura, fecha, importe, proveedor), adecuado por su especialización en extracción guiada por esquema en vietnamita.
- Extracción de datos de formularios administrativos: se le pasa la imagen de un formulario y un esquema de campos para obtener una representación estructurada lista para insertar en una base de datos.
- Inducción de esquema en documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura del documento (Part 2) y proponer un JSON de campos, útil en pipelines de ingestión de documentos heterogéneos.
- Procesamiento por lotes de archivos escaneados: al ser un modelo de 2B fusionado en bf16 (4,4 GB), puede ejecutarse en una GPU de consumo para procesar lotes de documentos sin depender de APIs externas.
- Enriquecimiento de repositorios documentales: extracción de metadatos estructurados de PDFs e imágenes para alimentar motores de búsqueda o sistemas RAG sobre documentación en vietnamita.
- Asistencia conversacional sobre documentos: dado que admite diálogo multi-turno, puede usarse para responder preguntas sobre el contenido de un documento previamente extraído, combinando la extracción JSON con una capa conversacional.
- Prototipado rápido de OCR estructurado: su tamaño reducido y su formato safetensors estándar permiten integrarlo en prototipos con transformers sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para los pesos, más overhead de activaciones y del procesador de imagen; en la práctica, entre 6 y 8 GB para imágenes de resolución moderada.
- Cuantización a 8 bits: alrededor de 2,5-3 GB de pesos; a 4 bits (si se generan pesos GGUF/AWQ, no publicados): alrededor de 1,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; con cuantización, en tarjetas de 6 GB.
- Opciones de despliegue: transformers (librería declarada), potencialmente vLLM y TGI para servir el checkpoint safetensors; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles; dependen de la resolución de imagen (el autor menciona 16,78 MP nativos) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp8 | 2,21 B | no disponible | vi, en | no disponible | Extracción de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingüe | según Qwen | VLM generalista |
| Qwen2.5-VL-3B | ~3 B | no disponible | multilingüe | según Qwen | VLM generalista con OCR |
| Donut (base) | ~0,2 B | no disponible | en-centric | MIT | OCR documento a JSON |

La comparativa se limita a la categoría (VLM pequeños para documentos); no se dispone de datos de rendimiento del modelo ajustado que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un fine-tune sobre un dataset vietnamita específico, puede presentar sesgo hacia los formatos y dominios de ese conjunto.
- Riesgo de alucinación: presente como en cualquier LLM; en extracción JSON puede inventar campos o valores cuando la imagen es de baja calidad o el esquema no se ajusta al documento.
- Limitaciones de contexto e idioma: solo se declaran vietnamita e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de producción.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, sin validación externa ni benchmarks publicados; la model card es mínima y la reproducibilidad del ajuste no está garantizada.
- Resolución de imagen: el autor menciona 16,78 MP nativos; imágenes de mayor resolución o muy degradadas pueden degradar la extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp8-repaired3614-llmfull-r32-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Qwen en GitHub: https://github.com/QwenLM
- Documentación de transformers: https://huggingface.co/docs/transformers
