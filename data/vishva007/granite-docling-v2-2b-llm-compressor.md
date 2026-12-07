# Vishva007/granite-docling-v2-2b-LLM-Compressor

## Resumen

Granite Docling V2 2B es un modelo de visión-lenguaje (VLM) especializado en el análisis y conversión de documentos, desarrollado originalmente por IBM Research bajo el paraguas de la familia Granite. Resuelve el problema de la digitalización estructurada de documentos: dado el render de una página, produce una representación en DocLang (un dialecto XML con etiquetas estructurales y coordenadas de bounding-box) que puede deserializarse a Markdown, HTML o JSON. Es relevante porque combina OCR, análisis de layout, reconocimiento de tablas y de fórmulas en un único modelo de 2.200 millones de parámetros, con un contexto de 16.384 tokens y decodificación especulativa MTP.

La ficha que nos ocupa corresponde a una **variante cuantizada** publicada por el usuario Vishva007 (atribuida en la model card a OpenTensorLab): una compresión W4A16 de los bloques del decodificador de lenguaje del modelo base `ibm-granite/granite-docling-v2-2b`, manteniendo en BF16 la torre de visión, el conector, las embeddings, el `lm_head` y las capas de borrador MTP. El objetivo es reducir la huella de memoria de ~5,4 GB en BF16 a ~2,7 GB en INT4 sin degradar la precisión de OCR ni de las coordenadas espaciales.

La relevancia actual radica en que permite desplegar un VLM de parsing documental en GPUs de consumo con vLLM, manteniendo decodificación especulativa funcional. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLM (encoder de visión + conector + decodificador de lenguaje) con cabezas MTP para decodificación especulativa |
| Parametros totales | 2.201.851.376 (2,2 B); 2,68 B según la model card incluyendo componentes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada en vLLM) |
| Tipos de cuantizacion | W4A16 (INT4 pesos / BF16 activaciones), group_size=32, simétrica, vía Intel AutoRound (SignRound); export `compressed-tensors` (`wint-a16`) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); tensores MTP en `model_extra_tensors.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por una torre de visión de 27 capas, un conector `GraniteDoclingConnector` que proyecta las características visuales al espacio del decodificador, y un decodificador de lenguaje de 24 bloques transformer con vocabulario de 133.800 tokens y embeddings atados. La variante cuantizada conserva en BF16 la torre de visión, el conector, `embed_tokens`, `lm_head` y las tres capas de borrador MTP (208 M de parámetros), y solo cuantiza a INT4 las 96 capas lineales del decodificador de lenguaje. Esta decisión de diseño preserva la fidelidad de las características espaciales (necesarias para las bounding-box de 512×512) y la precisión de la decodificación especulativa.

La cuantización se realizó con Intel AutoRound (algoritmo SignRound) sobre una GPU NVIDIA RTX PRO 6000 Blackwell, con 1.200 iteraciones, 512 muestras de calibración y secuencia de 4.096 tokens. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF/DPO). La innovación técnica destacable es la integración de Multi-Token Prediction (MTP) con tres capas de borrador que permiten decodificación especulativa nativa en vLLM (`--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`).

## Capacidades

- Conversión de imagen de página a DocLang (XML estructurado) con etiquetas de layout, tablas y fórmulas.
- OCR multilingüe en 12 idiomas (incluido español).
- Análisis de layout con bounding-box normalizadas a 512×512.
- Reconocimiento de estructura de tablas.
- Reconocimiento de fórmulas matemáticas.
- Deserialización a Markdown, HTML o JSON mediante `docling-core`.
- Decodificación especulativa MTP para acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Digitalización masiva de archivos PDF escaneados**: el modelo convierte cada página renderizada a DocLang y de ahí a Markdown o JSON, preservando la estructura de secciones, listas y tablas; su contexto de 16.384 tokens permite procesar páginas densas en una sola pasada.
- **Extracción de tablas financieras**: gracias al reconocimiento de estructura de tablas y a las bounding-box de 512×512, se pueden reconstruir tablas de balances e informes anuales para su carga en bases de datos relacionales.
- **Procesamiento de literatura científica**: la capacidad de reconocimiento de fórmulas permite extraer ecuaciones de artículos en PDF junto con su contexto textual, facilitando la indexación en motores de búsqueda académicos.
- **Pipeline RAG sobre documentación corporativa**: el modelo actúa como etapa de ingesta que normaliza contratos, manuales y políticas internas a Markdown limpio antes de la fragmentación y embedding, mejorando la calidad de la recuperación.
- **Accesibilidad documental**: conversión de documentos escaneados a texto estructurado para lectores de pantalla, aprovechando el soporte multilingüe (incluido español) y la preservación de jerarquía de encabezados.
- **Automatización de back-office en seguros y banca**: extracción de datos de pólizas, facturas y formularios con coordenadas espaciales, lo que permite validar la posición de campos clave y detectar anomalías de maquetación.
- **Despliegue en GPUs de consumo para prototipado**: con ~2,7 GB en INT4 y decodificación MTP en vLLM, un equipo de desarrollo puede levantar el servicio en una RTX 4090 o similar para iterar sobre pipelines de parsing sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a un explorador de benchmarks externo (`docling.ai/benchmarks`) y a un informe técnico (arXiv:2611.37727), pero no reproduce cifras concretas de MMLU, HumanEval, GSM8K ni métricas de parsing documental (como TEDS u OmniDocBench) en el texto proporcionado.

## Requisitos de hardware

- **VRAM estimada en INT4 (esta variante)**: ~2,67 GiB para pesos del modelo más los pesos MTP; ~3,04 GiB totales incluyendo CUDA graphs en vLLM.
- **VRAM estimada en BF16 (modelo base)**: aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y caché KV.
- **GPU recomendadas**: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización), A100, H100 para despliegues de alta concurrencia; RTX 4090, RTX 4080 o superiores para esta variante cuantizada.
- **¿Cabe en GPU de consumo?**: sí, la variante INT4 cabe holgadamente en GPUs con 8 GB o más de VRAM.
- **Opciones de despliegue**: vLLM (runtime `compressed-tensors`, kernels INC/GPTQ/Marlin para la variante AutoRound) y Hugging Face Transformers (`transformers>=5.23.0`). No se menciona soporte de llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: no disponibles. La decodificación especulativa MTP con 3 tokens de borrador está diseñada para reducir la latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B (esta variante, INT4) | 2,2 B | 16.384 | Apache 2.0 | compressed-tensors (safetensors) | Cuantizado W4A16, MTP en BF16, ~2,7 GiB en vLLM |
| ibm-granite/granite-docling-v2-2b (base) | 2,2 B | 16.384 | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar, ~5,4 GB |
| OpenTensorLab/granite-docling-v2-2b-AutoRound | 2,2 B | 16.384 | Apache 2.0 | auto-round / auto-gptq | Misma receta de cuantización, export alternativo para kernels GPTQ/Marlin |

No se dispone en la información proporcionada de datos de rendimiento comparado con otros modelos de parsing documental (por ejemplo, Donut, Nougat o Qwen2-VL) que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- **Sesgos**: no documentados en la información disponible; al ser un modelo de OCR y parsing, puede heredar sesgos de los corpus de documentos usados en el entrenamiento original (predominio de ciertos idiomas o tipos de maquetación).
- **Alucinación**: los modelos de conversión documento-a-texto pueden inventar texto en regiones de baja calidad o generar etiquetas DocLang mal formadas; se recomienda validar la salida con el deserializador `docling-core`.
- **Tokens especiales críticos**: es imprescindible pasar `skip_special_tokens: False` en el cliente; de lo contrario se pierden las etiquetas estructurales y las coordenadas de bounding-box.
- **Cuantización parcial**: solo se cuantiza el decodificador de lenguaje; la torre de visión, el conector, las embeddings y el `lm_head` permanecen en BF16, por lo que la ganancia de memoria es menor que en una cuantización completa.
- **Compatibilidad de versiones**: requiere `transformers>=5.23.0` y vLLM nightly; versiones anteriores pueden no cargar el formato `compressed-tensors` ni las capas MTP.
- **Idiomas**: aunque soporta 12 idiomas, no se aportan métricas de calidad por idioma; el rendimiento en español puede diferir del inglés.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales, no detallada aquí.
- **Repositorio**: la model card atribuye la autoría a OpenTensorLab mientras que el ID de Hugging Face corresponde al usuario Vishva007; conviene confirmar la procedencia antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/granite-docling-v2-2b-LLM-Compressor
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante AutoRound hermana: https://huggingface.co/OpenTensorLab/granite-docling-v2-2b-AutoRound
- Informe técnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Repositorio Docling: https://github.com/docling-project/docling
- Intel AutoRound: https://github.com/intel/auto-round
