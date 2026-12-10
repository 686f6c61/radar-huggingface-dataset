# tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-020

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-020` es un ajuste fino (fine-tune) de tipo merged en bfloat16 sobre `Qwen/Qwen3.5-2B`, publicado por el usuario tanphongsudo en Hugging Face. Está especializado en extracción estructurada de documentos vietnamitas, con dos tareas principales: conversión guiada por esquema a JSON (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction). Se distribuye como modelo multimodal de tipo image-text-to-text, es decir, acepta imágenes de documentos y devuelve texto estructurado.

El modelo tiene 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y un tamaño de repositorio de 4,4 GB, coherente con pesos en bfloat16. El pipeline declarado es image-text-to-text y las etiquetas incluyen vlm, ocr, vietnamese y document-extraction, lo que sitúa al modelo en el nicho de OCR y comprensión de documentos para vietnamita e inglés. La model card describe una intervención quirúrgica sobre la arquitectura: un injerto (graft) específico de capas DeltaNet, con una combinación de 1,00 del experimento Exp10 (96 capas de atención/MLP) y 0,20 del experimento Exp10b (54 capas solo DeltaNet, sin solapamiento), con un presupuesto de resolución de 16,78 megapíxeles (S0).

La relevancia del modelo es acotada pero clara: no compite en capacidades generales, sino que ofrece un checkpoint pequeño (2,2 B) para tareas de extracción documental en un idioma con poca cobertura en modelos abiertos. La licencia no está declarada en la información disponible, lo que supone una limitación importante para uso comercial. El autor no ha publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento más allá de la configuración del injerto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5, con injerto de capas DeltaNet (arquitectura híbrida atención/DeltaNet) |
| Parámetros totales | 2.213.241.664 (2,2 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en bfloat16; no se indican otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`, y se exporta como merged en bfloat16. La model card describe un "surgical DeltaNet-only graft": una intervención sobre las capas del modelo base que combina dos configuraciones de experimento. El primero, Exp10, aporta 96 capas de atención/MLP con peso 1,00; el segundo, Exp10b, aporta 54 capas solo DeltaNet con peso 0,20 y sin solapamiento con el primero. El resultado se etiqueta como S0 con un presupuesto de 16,78 megapíxeles, un dato que sugiere una resolución de imagen elevada para tareas de OCR y extracción de documentos.

DeltaNet es un mecanismo de atención lineal recurrente que sustituye parte de la atención cuadrática por una actualización de estado lineal, lo que reduce el coste computacional en secuencias largas. El injerto de capas DeltaNet sobre un transformer preentrenado es una técnica de adaptación estructural poco habitual; la model card no especifica cuántos tokens de entrenamiento se usaron, la composición del dataset, ni si hubo RLHF, DPO o supervisión adicional. Tampoco se detalla el proceso de alineación ni el preentrenamiento multimodal del modelo base. Toda esta información debe considerarse no disponible.

## Capacidades

- Comprensión de imágenes de documentos y extracción de texto estructurado (OCR) en vietnamita e inglés.
- Generación de JSON guiada por esquema (Schema-Guided JSON) a partir de documentos, adecuada para pipelines de extracción de campos.
- Inducción de esquema (Schema Induction): el modelo puede inferir la estructura de campos de un documento sin esquema previo.
- Conversación multi-turno (etiqueta conversational), con soporte de entrada imagen-texto en cada turno.
- Capacidad multilingüe limitada a vietnamita e inglés.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode) ni capacidades de audio o vídeo.
- Compatible con endpoints (etiqueta endpoints_compatible) para despliegue gestionado.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema (número de factura, fecha, importe, proveedor), lo que permite integrarlo en un pipeline de contabilidad sin post-procesado manual.
- Extracción de datos de formularios administrativos: dado un formulario escaneado y un esquema de campos, el modelo genera el JSON correspondiente, útil para gestorías y administraciones que digitalizan expedientes en vietnamita.
- Inducción de esquema en documentos desconocidos: cuando no existe un esquema previo, el modelo puede inferir la estructura de campos de un tipo de documento nuevo, lo que facilita la creación de plantillas de extracción.
- Procesamiento de documentos con resolución alta: el presupuesto de 16,78 MP sugiere que el modelo está pensado para páginas densas en texto, como contratos o informes, donde el OCR convencional pierde precisión.
- Atención al cliente bilingüe vi/en: el modelo puede gestionar conversaciones multi-turno con contexto de imagen, por ejemplo para que un usuario envíe una captura de un recibo y pregunte por el importe.
- Validación y enriquecimiento de bases de datos documentales: el JSON generado puede compararse contra registros existentes para detectar discrepancias en la extracción, con el modelo como primer paso de un pipeline de calidad.
- Investigación en adaptación estructural: el injerto DeltaNet documentado permite estudiar el efecto de sustituir capas de atención por mecanismos lineales en modelos pequeños multimodales, un caso de uso académico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos, más el coste de activaciones y del codificador visual; en la práctica, entre 6 y 8 GB para una sola imagen de resolución moderada.
- Cuantización a 8 bits: alrededor de 2,2 GB de pesos; a 4 bits, alrededor de 1,1 GB, aunque no se distribuyen versiones GGUF oficiales.
- GPU recomendadas: A100 (usada en el nombre del experimento, exp10-a100) para el ajuste fino; para inferencia, una RTX 4090 o RTX 3090 es suficiente en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3080) para una imagen por petición; con resoluciones de 16,78 MP el coste de activaciones del codificador visual puede exigir más memoria.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-020 | 2,2 B | no disponible | vi, en | no disponible | OCR y extracción JSON de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingüe | según Qwen | Modelo general multimodal |
| Qwen2.5-VL-3B | ~3 B | 32k (según versión) | multilingüe | Apache 2.0 (según versión) | VLM generalista con OCR |
| Donut (base) | ~0,2 B | no disponible | en | MIT | OCR documental end-to-end |

La comparativa se limita a modelos de la misma categoría aproximada; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa. El modelo base Qwen3.5-2B y Qwen2.5-VL-3B son las alternativas más directas por tamaño y naturaleza multimodal; Donut es una referencia clásica en OCR documental pero con menor tamaño y sin soporte de vietnamita declarado.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de desplegarlo en producción.
- Modelo de nicho: entrenado para extracción documental en vietnamita e inglés; su rendimiento fuera de ese dominio no está documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en MMLU, HumanEval, GSM8K ni en métricas de OCR como CER/WER o exact match de campos.
- Riesgo de alucinación en campos JSON: al ser un modelo generativo, puede inventar valores o claves no presentes en el documento; se recomienda validación contra esquema y revisión humana en flujos críticos.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar documentos de muchas páginas sin pruebas previas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- El injerto DeltaNet es una modificación estructural no estándar; puede requerir una versión concreta de transformers y no ser compatible con herramientas de cuantización o servidores de inferencia habituales.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en él.
- Idiomas limitados: no se declara soporte de castellano ni de otros idiomas, por lo que no es adecuado para tareas multilingües generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-graft-exp10-a100-dn10b-020
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Configuración de la submission: `submission_config.json` en el repositorio del modelo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
