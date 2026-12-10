# tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-a100

## Resumen

El modelo `tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-a100` es un ajuste fino (fine-tuning) del modelo multimodal Qwen3-VL-2B-Instruct de Alibaba, publicado por el usuario tanphongsudo. Está especializado en extracción de documentos estructurados en vietnamita, concretamente en dos tareas: extracción de JSON guiada por esquema (Part 1 Schema-Guided JSON) e inducción de esquema (Part 2 Schema Induction). El modelo se distribuye como un "merge" completo en bfloat16, es decir, los pesos del adaptador se han fusionado con los del modelo base.

Con 2.127.532.032 parámetros (aproximadamente 2,13 mil millones), es un modelo compacto de visión-lenguaje (VLM) pensado para tareas de OCR y extracción de información de imágenes de documentos. El repositorio ocupa 4,3 GB, coherente con un checkpoint en bfloat16 de ese tamaño. La arquitectura subyacente es la de Qwen3-VL (transformer multimodal con torre visual y modelo de lenguaje), y el ajuste se realizó sobre la revisión fijada `89644892e4d85e24eaac8bacfd4f463576704203` del modelo base.

Es relevante porque aborda un caso de uso muy concreto y de alto valor práctico: convertir imágenes de documentos vietnamitas en JSON estructurado siguiendo un esquema, o inferir el esquema a partir del documento. Al ser un modelo de 2B, puede desplegarse en hardware modesto, lo que facilita su uso en pipelines de digitalización documental a escala. La información pública disponible es muy limitada: no hay licencia declarada explícitamente ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Qwen3-VL; 28 capas con self-attention completo (según notas del autor) |
| Parametros totales | 2.127.532.032 (≈2,13B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es bfloat16 fusionado; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (merge bfloat16, 16-bit) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Revisión del base fijada | 89644892e4d85e24eaac8bacfd4f463576704203 |
| Tipo de exportación | merged |
| Tamaño del repositorio | 4,3 GB |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tarea especializada | Extracción de documentos estructurados en vietnamita (JSON guiado por esquema e inducción de esquema) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un VLM de tipo transformer que combina una torre de visión con un modelo de lenguaje para tareas de imagen-a-texto. Según las notas del autor, el ajuste se realizó sobre la variante de 28 capas con self-attention completo, en modalidad "llm_only" (es decir, el entrenamiento se centró en el componente de lenguaje, sin ajustar la torre visual). El adaptador se entrenó con rango r16 (LoRA de rango 16) y posteriormente se fusionó con el modelo base para generar el checkpoint en bfloat16 con alpha=1,00.

El entrenamiento se orientó a dos tareas de extracción documental: generación de JSON guiado por esquema y inducción de esquema a partir de documentos. Las notas mencionan "gentle HTML30_repaired+V2 3614", lo que sugiere un dataset de aproximadamente 3.614 ejemplos construidos a partir de HTML reparado y una segunda versión (V2), con resolución nativa de imagen y una configuración de muestreo etiquetada como "S0". No se detalla el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del ajuste LoRA fusionado.

## Capacidades

- Generación de texto e imagen-a-texto: responde a entradas multimodales (imagen + prompt) produciendo texto, heredado de Qwen3-VL-2B-Instruct.
- OCR y extracción de información de documentos: especializado en leer imágenes de documentos vietnamitas y extraer campos estructurados.
- Extracción de JSON guiada por esquema: dado un esquema de destino y una imagen de documento, genera un JSON que lo respeta.
- Inducción de esquema: a partir de un documento, infiere un esquema JSON que describe su estructura.
- Soporte multilingüe limitado: vietnamita e inglés, según los metadatos de idioma.
- Conversacional: etiquetado como "conversational", admite interacción multi-turno en el formato del modelo base.
- Compatibilidad con endpoints: etiquetado como "endpoints_compatible", lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y un esquema de factura (número, fecha, importe, proveedor) y devuelve el JSON relleno, lo que permite alimentar sistemas de contabilidad sin transcripción manual.
- Extracción de datos de formularios administrativos: dado un formulario escaneado y su esquema, el modelo extrae los campos cumplimentados, útil para trámites y archivos públicos en vietnamita.
- Inducción de esquema para documentos desconocidos: cuando no se dispone de un esquema previo, el modelo puede inferir la estructura JSON del documento para que un humano la revise y la convierta en plantilla reutilizable.
- Procesamiento por lotes de archivos históricos: al ser un modelo de 2B, puede ejecutarse en GPUs de consumo o en lotes grandes en una sola GPU profesional, lo que abarata el procesado masivo de digitalizaciones.
- Enriquecimiento de bases de datos documentales: extraer entidades y campos de imágenes de contratos o informes para poblar un índice de búsqueda estructurado.
- Prototipado rápido de pipelines de OCR estructurado: su tamaño reducido y su formato transformers estándar permiten integrarlo en notebooks y entornos de experimentación sin infraestructura pesada.
- Validación de extracciones en producción: combinado con un validador de JSON Schema, el modelo puede generar borradores de extracción que se validan automáticamente antes de su aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4,3 GB solo para los pesos, más memoria para el procesador de visión, el KV cache y activaciones; en la práctica, unos 6-8 GB para secuencias cortas.
- VRAM estimada con cuantización de 8 bits: aproximadamente 2,5-3 GB para pesos, más overhead; en 4 bits, alrededor de 1,5-2 GB.
- GPU recomendadas: A100 o H100 para despliegues de alto throughput y lotes grandes; L4, A10G o RTX 4090 para inferencia de producción a menor escala.
- GPU de consumo: cabe en GPUs consumer con 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) en bfloat16; en cuantización de 4 bits podría caber en GPUs de 6 GB.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servir a escala (siempre que la versión soporte la arquitectura Qwen3-VL), y llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles; al ser un modelo de 2B con entrada de imagen, la latencia dependerá en gran medida del preprocesado visual y de la resolución de la imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-a100 | ≈2,13B | No disponible | OCR documental vietnamita (JSON guiado e inducción de esquema) | No disponible | Hugging Face (repo público) |
| Qwen/Qwen3-VL-2B-Instruct | ≈2B | No disponible en la información | VLM generalista imagen-a-texto | No disponible en la información | Hugging Face (modelo base) |
| Qwen2.5-VL-3B-Instruct | ≈3B | No disponible en la información | VLM generalista con OCR y grounding | No disponible en la información | Hugging Face |

La comparación con alternativas de la misma categoría (VLMs pequeños para OCR) queda limitada porque no se han publicado métricas de rendimiento para este ajuste. Frente a su modelo base, la diferencia principal es la especialización en extracción estructurada vietnamita y el formato fusionado bfloat16 listo para inferencia. Frente a VLMs generalistas de tamaño similar, la ventaja esperada es una mayor adherencia al esquema JSON en documentos vietnamitas, aunque no hay datos que lo cuantifiquen.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor o consultar la licencia del modelo base antes de usarlo en producción.
- Idiomas limitados: solo se declaran vietnamita e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Especialización estrecha: el ajuste se centra en extracción documental vietnamita; su rendimiento en tareas generales de VLM puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar campos o valores en el JSON de salida; es imprescindible validar la salida contra un JSON Schema y, en su caso, con revisión humana.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que la evaluación debe hacerse con un conjunto de validación propio antes de desplegarlo.
- Documentación escasa: la model card es muy breve y no detalla el dataset, el proceso de entrenamiento ni las limitaciones conocidas; el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que dificulta planificar documentos de muchas páginas o conversaciones largas.
- Fecha de creación futura en los metadatos: el repositorio figura creado el 2026-12-09, un dato anómalo que conviene verificar antes de confiar en los metadatos.
- Sin variantes cuantizadas publicadas: para desplegar en hardware limitado habría que generar los pesos GGUF/AWQ por cuenta propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Revisión fijada del modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
