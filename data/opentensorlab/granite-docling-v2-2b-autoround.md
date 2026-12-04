# OpenTensorLab/granite-docling-v2-2b-AutoRound

## Resumen

Granite Docling V2 2B AutoRound es una versión cuantizada a 4 bits del modelo multimodal `ibm-granite/granite-docling-v2-2b` de IBM, preparada por OpenTensorLab mediante la herramienta Intel AutoRound. El modelo original está especializado en el análisis y la conversión de documentos: reconoce el layout de la página, tablas, fórmulas y texto (OCR), y lo serializa en DocLang, un formato estructurado con etiquetas especiales y tokens de localización de bounding boxes de 512×512. Esta variante reduce el peso de los pesos del decodificador de lenguaje a INT4 (W4A16) manteniendo en BF16 la torre de visión, el conector, el `lm_head` y las cabezas de decodificación especulativa MTP.

El interés de esta ficha reside en que permite desplegar un VLM de parsing documental en hardware modesto: el repositorio pesa 2,8 GB y la huella en tiempo de ejecución con vLLM ronda los 3 GiB. La cuantización se aplica solo a los 24 bloques del transformer de lenguaje (96 capas lineales), preservando la precisión visual y las cabezas MTP para no degradar la decodificación especulativa ni la fidelidad del OCR.

La licencia Apache 2.0 y el soporte de 12 idiomas lo hacen apto para uso comercial en pipelines de digitalización documental, siempre que se respeten las advertencias sobre tokens especiales y la pérdida de calidad inherente a la cuantización de 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM transformer multimodal (encoder de visión de 27 capas + conector + decodificador de lenguaje de 24 bloques) con cabezas MTP de decodificación especulativa |
| Parámetros totales | 976.000.496 (según safetensors); la model card menciona 2,68B para el modelo base completo, incluidos componentes no cuantizados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en el ejemplo de despliegue vLLM (`--max-model-len 16384`) |
| Tipos de cuantización | W4A16 (pesos INT4, activaciones BF16), group_size=32, simétrico; exportación auto-round / auto-gptq; variante alternativa en compressed-tensors |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (auto-round / auto-gptq); variante compressed-tensors en repo hermano |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por un encoder de visión de 27 capas, un conector `GraniteDoclingConnector` y un decodificador de lenguaje de 24 bloques transformer con embeddings atados y vocabulario de 133.800 tokens. Incluye tres capas MTP (Multi-Token Prediction) de 208M parámetros que actúan como cabezas de borrador para decodificación especulativa. El modelo está entrenado para producir DocLang, un formato estructurado que codifica etiquetas semánticas y coordenadas de bounding boxes como tokens especiales, lo que permite reconstruir documentos en Markdown u otros formatos mediante `docling-core`.

La cuantización de esta variante se realizó con Intel AutoRound (algoritmo SignRound) sobre una GPU NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14. Se aplicó W4A16 con `group_size=32`, `iters=1200`, `nsamples=512` y `seqlen=4096` exclusivamente a las 96 capas lineales del decodificador. La torre de visión, el conector, los embeddings, el `lm_head` y las tres capas MTP se mantuvieron en BF16 para preservar la fidelidad espacial y la decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas de documento.
- Análisis de layout: detección y serialización de regiones con coordenadas de bounding box de 512×512.
- Reconocimiento de estructura de tablas.
- Reconocimiento de fórmulas matemáticas.
- Conversión de documentos a DocLang y exportación posterior a Markdown mediante `docling-core`.
- Procesamiento multimodal imagen-texto en pipeline `image-text-to-text`.
- Soporte multilingüe en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Decodificación especulativa MTP con 3 tokens de borrador, compatible con vLLM.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso agéntico en la información disponible.

## Casos de uso

- Digitalización masiva de archivos PDF escaneados: el modelo convierte cada página en DocLang estructurado y permite exportar a Markdown, preservando tablas y fórmulas; su contexto de 16.384 tokens y su reducida huella (~3 GiB) permiten procesar lotes en una sola GPU.
- Extracción de tablas financieras: el reconocimiento de estructura de tablas y los tokens de bounding box permiten reconstruir filas y columnas con coordenadas, útil para pipelines de contabilidad o auditoría.
- Procesamiento de documentación técnica con fórmulas: la capacidad de reconocimiento de fórmulas facilita la conversión de papers y manuales a Markdown con expresiones preservadas.
- Indexación para RAG documental: la salida DocLang estructurada se puede trocear por regiones semánticas antes de generar embeddings, mejorando la calidad de recuperación en sistemas de pregunta-respuesta sobre corpus internos.
- Servicio de conversión bajo API compatible con OpenAI: el despliegue con vLLM expone un endpoint `/v1/chat/completions`, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento multilingüe de facturas y contratos: el soporte de 12 idiomas permite aplicar un único modelo a documentos en español, francés, alemán, árabe, japonés, entre otros, simplificando el mantenimiento.
- Despliegue en hardware de gama media: al ocupar ~3 GiB en vLLM, el modelo puede servirse en GPUs consumer con 8-12 GB de VRAM, habilitando prototipos locales de parsing documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un explorador de benchmarks (`docling.ai/benchmarks`) y a un informe técnico (`arxiv:2611.37727`), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni métricas específicas de parsing documental en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en inferencia: ~2,67 GiB para pesos del modelo más MTP; ~3,04 GiB en total incluyendo CUDA graphs (según la model card, con vLLM).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización), A100, H100 para producción de alto throughput; RTX 4090 y GPUs consumer con 8-12 GB de VRAM para prototipos.
- Cabe en GPU consumer: sí, con al menos 8 GB de VRAM para el modelo y overhead del servidor.
- Opciones de despliegue: vLLM (recomendado, con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`), Transformers con `AutoModelForImageTextToText`; la variante compressed-tensors permite el runtime homónimo de vLLM.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenTensorLab/granite-docling-v2-2b-AutoRound | 976M (cuantizado) / 2,68B base | 16.384 | apache-2.0 | safetensors auto-round / gptq | Esta ficha; W4A16 con MTP preservado |
| ibm-granite/granite-docling-v2-2b | 2,68B | no disponible | apache-2.0 | safetensors BF16 | Modelo base sin cuantizar, mayor huella |
| OpenTensorLab/granite-docling-v2-2b-LLM-Compressor | 976M (cuantizado) | 16.384 | apache-2.0 | compressed-tensors (wint-a16) | Variante alternativa de cuantización del mismo autor |

No se dispone de información sobre otros modelos comparables de parsing documental en el material proporcionado.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar ligeramente la precisión del OCR, el reconocimiento de tablas y las coordenadas de bounding box frente al modelo base en BF16; la model card no cuantifica esta pérdida.
- Es imprescindible pasar `skip_special_tokens=False` en la API: las etiquetas DocLang y los tokens de localización son tokens especiales y su eliminación deja solo texto plano sin estructura.
- El modelo está especializado en parsing documental; no es un modelo de propósito general y no se documentan capacidades de tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación en regiones de baja calidad de imagen, documentos manuscritos o layouts atípicos; no se han publicado evaluaciones de robustez en la información disponible.
- El contexto máximo documentado en el ejemplo de despliegue es de 16.384 tokens; documentos más largos deben trocearse por páginas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de las dependencias (docling-core, vLLM) antes de un despliegue comercial.
- La información sobre sesgos del modelo base no está disponible en el material proporcionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-AutoRound
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante compressed-tensors: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-LLM-Compressor
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
