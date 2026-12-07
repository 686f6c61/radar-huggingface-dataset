# Vishva007/granite-docling-v2-2b-AutoRound

## Resumen

Granite Docling V2 2B AutoRound es una versión cuantizada a 4 bits del modelo multimodal `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario Vishva007 (OpenTensorLab). El modelo original es un VLM especializado en conversión de documentos: recibe una imagen de página y genera DocLang, un formato estructurado que codifica texto, layout, tablas, fórmulas y bounding boxes, y que puede deserializarse a Markdown u otros formatos mediante `docling-core`. Esta variante concreta aplica cuantización W4A16 (pesos INT4, activaciones BF16) mediante Intel AutoRound sobre los bloques del decodificador de lenguaje, manteniendo en BF16 la torre de visión, el conector, el `lm_head` y las capas de decodificación especulativa MTP.

La relevancia de esta ficha radica en que reduce el peso del modelo a aproximadamente 2,67 GiB en tiempo de ejecución con vLLM, lo que lo hace desplegable en GPUs de consumo y en entornos con memoria limitada, preservando las capacidades de OCR, análisis de layout (con coordenadas 512×512), reconocimiento de tablas y fórmulas, y decodificación especulativa multi-token.

El modelo base declara 2,68B de parámetros (aunque el tensor safetensors del repo reporta 976M, discrepancia que conviene verificar), soporta 12 idiomas y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + language decoder) con MTP speculative decoding |
| Parámetros totales | 2,68B (model card base); 976.000.496 según safetensors del repo |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16384 tokens en la configuración de ejemplo de vLLM |
| Tipos de cuantización | W4A16 (INT4 pesos / BF16 activaciones), group_size=32, simétrica; export auto-round/auto-gptq y compressed-tensors (wint-a16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (auto-round / auto-gptq y compressed-tensors); repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por una torre de visión de 27 capas más un conector `GraniteDoclingConnector`, acoplado a un decodificador de lenguaje de 24 bloques transformer. La variante cuantizada mantiene intactos en BF16 el vision encoder, el conector, los `embed_tokens` (vocabulario de 133.800 entradas con embeddings atados) y el `lm_head`, y solo cuantiza las 96 capas lineales del decodificador de texto. Las tres capas MTP de borrador (208M parámetros) se conservan en bfloat16 original para permitir decodificación especulativa sin pérdida.

El proceso de cuantización empleó el algoritmo SignRound de Intel AutoRound con 1200 iteraciones, 512 muestras y longitud de secuencia 4096, ejecutado sobre una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14. La decisión de no cuantizar los módulos no textuales (`quant_nontext_module=False`) busca preservar la fidelidad de las features espaciales y visuales, críticas para el análisis de layout y las coordenadas de bounding box.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Conversión de imágenes de documentos a DocLang, un formato estructurado con etiquetas estructurales y tokens de localización de bounding boxes 512×512.
- OCR multilingüe en 12 idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués).
- Análisis de layout de página: detección y codificación de regiones, bloques y jerarquía documental.
- Reconocimiento de estructura de tablas.
- Reconocimiento de fórmulas matemáticas.
- Generación de texto conversacional (pipeline image-text-to-text).
- Decodificación especulativa multi-token (MTP) con 3 tokens de borrador, habilitada mediante `--speculative-config` en vLLM.
- Deserialización del output a Markdown u otros formatos mediante `docling-core` (`DocLangDocDeserializer`).

## Casos de uso

- Digitalización masiva de archivos documentales: el modelo procesa páginas escaneadas y emite DocLang que se deserializa a Markdown, permitiendo pipelines de conversión por lotes con memoria reducida gracias a los ~2,67 GiB en vLLM.
- Extracción de tablas de informes financieros: la preservación en BF16 del vision encoder y del conector mantiene la precisión en la detección de celdas y estructura tabular, que luego se exporta a formatos estructurados.
- Procesamiento de documentación técnica con fórmulas: el reconocimiento de fórmulas permite convertir papers y manuales con ecuaciones a Markdown/LaTeX.
- Ingesta de documentos para RAG: el modelo convierte PDFs e imágenes a texto estructurado con jerarquía y bounding boxes, alimentando índices vectoriales con metadatos de layout.
- Despliegue en GPUs de consumo: con cuantización W4A16 cabe en tarjetas con ~4-6 GiB libres, lo que permite ejecutar el servicio en estaciones de trabajo sin GPUs de datacenter.
- Servicio de conversión de documentos multi-idioma: al soportar 12 idiomas, un único endpoint puede atender documentos en inglés, chino, árabe o lenguas europeas sin cambiar de modelo.
- Integración en pipelines de automatización documental: la API compatible con OpenAI y la decodificación MTP aceleran el throughput en servidores vLLM con `--api-server-count 8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un explorador de benchmarks externo (`docling.ai/benchmarks`) y a un informe técnico (arXiv:2611.37727), pero no se incluyen cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: ~2,67 GiB para pesos del modelo más MTP; ~3,04 GiB totales incluyendo CUDA graphs (según la model card, en vLLM).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización); cualquier GPU con al menos ~4-6 GiB libres para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070/4080/4090 y superiores, dado el reducido footprint.
- Opciones de despliegue: vLLM (recomendado, con kernels INC/GPTQ/Marlin y decodificación MTP), Transformers (>=5.23.0), y variante compressed-tensors para el runtime de vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP con 3 tokens busca mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B AutoRound (esta ficha) | 2,68B (976M según safetensors) | hasta 16384 | W4A16, group_size=32 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b (base) | 2,68B | no disponible en la información | BF16 original | Apache 2.0 | Hugging Face |
| OpenTensorLab/granite-docling-v2-2b-LLM-Compressor | 2,68B | no disponible | compressed-tensors wint-a16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (VLMs especializados en parsing documental) en el material proporcionado.

## Limitaciones y advertencias

- Discrepancia en el recuento de parámetros: la model card indica 2,68B pero el tensor safetensors reporta 976M; conviene verificar antes de dimensionar infraestructura.
- La cuantización W4A16 puede degradar ligeramente la precisión en OCR, tablas y fórmulas respecto al modelo base BF16, aunque se preserven vision tower y conector en BF16.
- Es imprescindible pasar `skip_special_tokens: False` en la API: las etiquetas estructurales de DocLang y los tokens de bounding box son tokens especiales y se perderían si se eliminan.
- El modelo está especializado en documentos; no es un modelo de propósito general y su rendimiento fuera de esa tarea no está caracterizado.
- Riesgo de alucinación en la transcripción de texto ilegible o en la inferencia de estructura en documentos con layouts atípicos.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; se desconoce el comportamiento en dominios muy específicos (manuscritos, documentos históricos).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias (`docling-core`, vLLM nightly, AutoRound) deben cumplir sus propias licencias.
- Requiere `transformers>=5.23.0` y vLLM nightly, versiones no estables que pueden cambiar.
- El contexto máximo recomendado en el ejemplo es 16384 tokens; secuencias mayores no están validadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/granite-docling-v2-2b-AutoRound
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante compressed-tensors: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-LLM-Compressor
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
