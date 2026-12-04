# OpenTensorLab/granite-docling-v2-2b-LLM-Compressor

## Resumen

Granite Docling V2 2B LLM-Compressor es una versión cuantizada a 4 bits del modelo multimodal `ibm-granite/granite-docling-v2-2b`, un VLM especializado en conversión y análisis de documentos. La cuantización la ha realizado OpenTensorLab mediante Intel AutoRound (algoritmo SignRound) en formato `compressed-tensors` (wint-a16), conservando en BF16 la torre de visión, el connector, `lm_head` y las capas de decodificación especulativa MTP.

El modelo resuelve el problema del parseo de documentos complejos: extrae estructura (layout, tablas, fórmulas, OCR) y la serializa en DocLang, un formato XML intermedio que puede convertirse a Markdown u otros formatos mediante `docling-core`. Con 2.201.851.376 parámetros totales y solo 24 bloques del decoder cuantizados, mantiene la fidelidad visual del original reduciendo el peso a aproximadamente 2,67 GiB en tiempo de ejecución con vLLM.

Es relevante para despliegues de extracción documental a escala porque combina un tamaño compacto (apto para GPU de consumo), licencia Apache 2.0 y soporte nativo de decodificación especulativa MTP con tres tokens draft, lo que acelera la generación sin sacrificar precisión en tareas de OCR y reconocimiento de tablas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM): encoder de visión de 27 capas + connector GraniteDocling + decoder de lenguaje de 24 bloques + 3 capas MTP draft |
| Parámetros totales | 2.201.851.376 (2,68B incluyendo cabezas MTP) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en vLLM con `--max-model-len 16384`) |
| Tipos de cuantización | W4A16 (INT4 pesos / BF16 activaciones), group_size=32, simétrico; visión, embeddings, `lm_head` y MTP en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (wint-a16); tensores MTP en `model_extra_tensors.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un VLM compuesto por un encoder de visión de 27 capas, un connector que proyecta las características visuales al espacio del lenguaje y un decoder de lenguaje de 24 bloques transformer. La cuantización se aplica exclusivamente a las 96 capas lineales del decoder (`model.text_model.layers.[0-23]`) en W4A16 con `group_size=32`, simétrico, 1200 iteraciones, 512 muestras y longitud de secuencia 4096 durante la calibración SignRound. El resto del modelo (torre de visión, connector, `embed_tokens`, `lm_head` con vocabulario de 133.800 tokens y las tres capas MTP de 208M parámetros) permanece en BF16.

La innovación técnica destacable es la preservación de las capas MTP (Multi-Token Prediction) sin cuantizar, lo que permite activar decodificación especulativa con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'` en vLLM sin pérdida de precisión en el borrador. El modelo base incorpora además un esquema de tokens especiales para DocLang (etiquetas estructurales y tokens de bounding-box de 512×512) que deben preservarse con `skip_special_tokens=False`. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Conversión de documentos a DocLang: genera XML estructurado con layout, tablas, fórmulas y texto OCR.
- Reconocimiento de layout y bounding boxes con resolución de 512×512.
- Reconocimiento de tablas y estructura tabular.
- Reconocimiento de fórmulas matemáticas.
- OCR multilingüe en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Entrada image-text-to-text: acepta imágenes de página y prompts de texto.
- Decodificación especulativa MTP con 3 tokens draft (aceleración en vLLM).
- Compatible con API OpenAI a través de vLLM (`endpoints_compatible`).
- Integración con `docling-core` para deserializar DocLang y exportar a Markdown.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos: procesar lotes de PDFs escaneados página a página, enviando cada imagen al modelo con el prompt `<doclang>` y deserializando la salida con `DocLangDocDeserializer` para obtener Markdown indexable.
- Extracción de tablas financieras: usar el reconocimiento de tablas del modelo para reconstruir estructuras de filas y columnas en informes anuales, con bounding boxes que permiten mapear cada celda a su posición original.
- Pipeline de OCR multilingüe: atender documentos en 12 idiomas sin cambiar de modelo, adecuado para organizaciones con corpus en alemán, francés, árabe o japonés.
- Conversión de papers científicos: extraer fórmulas y secciones de artículos en PDF a DocLang y exportar a Markdown para bases de conocimiento o wikis internas.
- Procesamiento de facturas y albaranes: desplegar el modelo en vLLM con decodificación MTP para reducir latencia en colas de documentos estructurados, manteniendo la fidelidad de las regiones visuales en BF16.
- Servicio de conversión documental self-hosted: servir el modelo con `--gpu-memory-utilization 0.4` en una GPU de consumo o profesional y exponer una API compatible con OpenAI para integrarla en aplicaciones existentes.
- Preprocesado para RAG: convertir documentos heterogéneos a Markdown estructurado antes de la indexación vectorial, aprovechando la ventana de 16.384 tokens para páginas densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un explorador de benchmarks externo (`docling.ai/benchmarks`) y a un informe técnico (arXiv 2611.37727), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni métricas de OCR o layout en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,67 GiB para pesos del modelo más MTP; alrededor de 3,04 GiB en total incluyendo CUDA graphs en vLLM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización); cualquier GPU con al menos 4-6 GiB de VRAM libre para inferencia con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se reserve memoria para el contexto y las imágenes.
- Opciones de despliegue: vLLM (runtime `compressed-tensors`, recomendado con MTP especulativo) y Transformers con `transformers>=5.23.0` y `auto-round`. No se documenta soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La configuración sugerida usa `--max-num-batched-tokens 8192`, `--api-server-count 8` y `--gpu-memory-utilization 0.4`, orientada a servir con concurrencia moderada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenTensorLab/granite-docling-v2-2b-LLM-Compressor | 2,20B | 16.384 | W4A16 compressed-tensors | Apache 2.0 | Hugging Face |
| OpenTensorLab/granite-docling-v2-2b-AutoRound | 2,20B | 16.384 | W4A16 auto-round/GPTQ | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b (base) | 2,20B | 16.384 | BF16 sin cuantizar | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es el formato de exportación (compressed-tensors frente a auto-round/GPTQ) y el peso en disco (2,7 GB en el repo cuantizado).

## Limitaciones y advertencias

- Es una cuantización: puede producir degradación sutil en OCR o layout respecto al modelo BF16 original, aunque la receta preserva visión y cabezas en BF16 para mitigarlo.
- Riesgo de alucinación en documentos con baja calidad de escaneo, tipografías atípicas o tablas muy complejas.
- Es imprescindible pasar `skip_special_tokens=False`; de lo contrario se pierden las etiquetas DocLang y los tokens de bounding box, y la salida queda como texto plano sin estructura.
- El contexto está limitado a 16.384 tokens en la configuración recomendada; páginas extremadamente densas pueden requerir segmentación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- Solo se documenta soporte en vLLM y Transformers; otros runtimes (llama.cpp, Ollama, TGI) no están validados en la información disponible.
- El modelo está especializado en documentos; no es adecuado como LLM de propósito general para chat o razonamiento abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-LLM-Compressor
- Variante AutoRound: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-AutoRound
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
