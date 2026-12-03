# Vishva007/granite-docling-v2-2b-AutoRound

## Resumen

Granite Docling V2 2B AutoRound es una versión cuantizada a 4 bits del modelo vision-language `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario Vishva007. El modelo original está especializado en el análisis y la conversión de documentos: reconocimiento óptico de caracteres (OCR), análisis de maquetación con cajas delimitadoras de 512×512, reconocimiento de tablas y de fórmulas, y traducción de todo ello a DocLang, un formato estructurado que puede deserializarse a Markdown. Esta variante aplica la técnica AutoRound (SignRound) de Intel para reducir el peso de los 24 bloques del decodificador de lenguaje a INT4, manteniendo en BF16 la torre de visión, el conector, los embeddings y la cabeza de salida.

La relevancia de esta ficha radica en que demuestra una cuantización selectiva conservadora: en lugar de cuantizar todo el modelo, preserva a precisión completa los módulos críticos para la fidelidad visual y estructural, además de las tres capas de borrador de decodificación especulativa Multi-Token Prediction (MTP). El resultado es un modelo que ocupa aproximadamente 2,67 GiB en vLLM y que puede servirse con decodificación especulativa de 3 tokens sin degradar la precisión de las cajas delimitadoras ni de las etiquetas estructurales de DocLang.

El modelo base declara 2,68B de parámetros, pero el checkpoint cuantizado almacena 976.000.496 parámetros en los tensores safetensors principales (el resto corresponde a los pesos BF16 preservados y a las capas MTP en ficheros separados). Soporta 12 idiomas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (encoder de visión de 27 capas + decodificador de lenguaje de 24 bloques + conector GraniteDocling) |
| Parametros totales | 2,68B en el modelo base; 976.000.496 en los tensores safetensors del checkpoint cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en el servidor vLLM de ejemplo) |
| Tipos de cuantizacion | W4A16 (INT4 pesos / BF16 activaciones), group_size=32, simétrico; exportación auto-round/auto-gptq y compressed-tensors (wint-a16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (auto-round / auto-gptq); variante adicional en compressed-tensors |
| Vocabulario | 133.800 tokens (embeddings atados) |
| Capas MTP | 3 capas de borrador, 208M parámetros, en BF16 |
| Huella en runtime (vLLM) | ~2,67 GiB de modelo + pesos MTP (~3,04 GiB total con CUDA graphs) |

## Arquitectura y entrenamiento

El modelo base es un VLM compuesto por una torre de visión de 27 capas que codifica la imagen de página, un conector GraniteDocling que proyecta las características visuales al espacio del decodificador, y un decodificador de lenguaje de 24 bloques transformer con embeddings atados de 133.800 tokens. La salida se genera en DocLang, un lenguaje estructurado con etiquetas especiales para elementos de maquetación y tokens de localización de cajas delimitadoras de 512×512, que después se deserializa a Markdown mediante `docling-core`. El modelo incorpora además tres capas de borrador MTP para decodificación especulativa.

La cuantización AutoRound se aplicó únicamente a las 96 capas lineales de los 24 bloques del decodificador de lenguaje, con `group_size=32`, simetría, 1.200 iteraciones, 512 muestras y longitud de secuencia 4.096. La torre de visión, el conector, los embeddings, la cabeza de salida y las tres capas MTP se mantuvieron en BF16 (`quant_nontext_module=False`). El proceso se ejecutó en una NVIDIA RTX PRO 6000 Blackwell con CUDA 13.2 y PyTorch 2.14. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de páginas de documento.
- Análisis de maquetación con generación de cajas delimitadoras normalizadas a 512×512.
- Reconocimiento y reconstrucción de estructura de tablas.
- Reconocimiento de fórmulas matemáticas.
- Conversión de documentos a DocLang, con deserialización posterior a Markdown.
- Generación de texto conversacional en formato image-text-to-text.
- Soporte multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Decodificación especulativa MTP con 3 tokens de borrador, compatible con vLLM.
- Integración con vLLM mediante kernels INC, GPTQ y Marlin, y con Transformers.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Digitalización masiva de archivos escaneados: el modelo convierte cada página en DocLang y de ahí a Markdown, preservando la estructura de títulos, párrafos y listas, lo que permite indexar el contenido en un sistema de búsqueda o RAG.
- Extracción de tablas de informes financieros: gracias al reconocimiento de estructura de tablas y a las cajas delimitadoras, se pueden aislar tablas complejas y reconstruirlas en formato tabular para su carga en bases de datos.
- Procesamiento de artículos científicos: la capacidad de reconocimiento de fórmulas permite extraer expresiones matemáticas junto con el texto circundante, útil para construir corpus científicos estructurados.
- Pipeline de conversión de documentos en producción con vLLM: el modelo puede servirse con decodificación especulativa MTP de 3 tokens y una huella de ~3 GiB, lo que permite atender múltiples peticiones concurrentes en una sola GPU y alimentar un servicio de conversión de documentos a Markdown.
- Análisis de maquetación para sistemas de accesibilidad: las cajas delimitadoras y las etiquetas estructurales permiten generar descripciones de la disposición de una página para lectores de pantalla o herramientas de reflow.
- Procesamiento multilingüe de documentos corporativos: al cubrir 12 idiomas, un mismo despliegue puede gestionar facturas, contratos o manuales en español, francés, alemán, árabe o japonés sin cambiar de modelo.
- Integración en flujos de trabajo con `docling-core`: la salida DocLang se deserializa directamente a objetos de documento, lo que facilita la exportación a Markdown u otros formatos dentro de una aplicación Python existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~2,67 GiB para el modelo en vLLM, ~3,04 GiB en total incluyendo pesos MTP y CUDA graphs.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización); cualquier GPU con al menos 4-6 GiB de VRAM libre para inferencia en vLLM.
- Cabe en GPU de consumo: sí, dado el reducido tamaño del checkpoint cuantizado; se recomienda al menos 8 GiB de VRAM para margen con contexto largo y procesamiento de imágenes.
- Opciones de despliegue: vLLM (recomendado, con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`), Transformers con `AutoModelForImageTextToText`, y variante compressed-tensors para el runtime de vLLM.
- Configuración de servidor de ejemplo: `--gpu-memory-utilization 0.4`, `--max-model-len 16384`, `--max-num-batched-tokens 8192`, `--limit-mm-per-prompt '{"image": 1}'`, `--api-server-count 8`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP de 3 tokens está pensada para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Vishva007/granite-docling-v2-2b-AutoRound | 2,68B (976M en safetensors) | 16.384 | W4A16, group_size=32 | Apache 2.0 | Variante cuantizada con MTP preservado |
| ibm-granite/granite-docling-v2-2b | 2,68B | No disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Vishva007/granite-docling-v2-2b-LLM-Compressor | 2,68B | No disponible | compressed-tensors wint-a16 | Apache 2.0 | Misma receta, exportación alternativa |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede introducir degradación en tareas sensibles a la precisión numérica; aunque se preservan visión, conector, embeddings y MTP en BF16, no se han publicado evaluaciones comparativas frente al modelo base.
- Es imprescindible pasar `skip_special_tokens: False` en las peticiones: las etiquetas estructurales de DocLang y los tokens de cajas delimitadoras son tokens especiales y su eliminación deja solo texto plano.
- El modelo está especializado en documentos; su uso como chatbot general o para razonamiento abstracto no está validado.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del checkpoint cuantizado.
- El contexto máximo práctico está limitado a 16.384 tokens según la configuración de ejemplo; documentos de muchas páginas requerirán procesamiento página a página.
- Requiere versiones recientes de Transformers (>=5.23.0) y, para vLLM, instalación desde el índice nocturno.
- El modelo fue creado y actualizado en noviembre de 2026 según los metadatos del repositorio; verificar la vigencia de las dependencias.

## Enlaces

- [Hugging Face: Vishva007/granite-docling-v2-2b-AutoRound](https://huggingface.co/Vishva007/granite-docling-v2-2b-AutoRound)
- [Modelo base: ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- [Variante compressed-tensors: Vishva007/granite-docling-v2-2b-LLM-Compressor](https://huggingface.co/Vishva007/granite-docling-v2-2b-LLM-Compressor)
- [Informe técnico (arXiv:2611.37727)](https://arxiv.org/abs/2611.37727)
- [Explorador de benchmarks de Docling](https://docling.ai/benchmarks)
- [Repositorio Docling en GitHub](https://github.com/docling-project/docling)
- [Intel AutoRound en GitHub](https://github.com/intel/auto-round)
