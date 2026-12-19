# void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt es un paquete de inferencia local en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario void-mckenzie el 16 de diciembre de 2026. No es un modelo nuevo, sino una conversión cuantizada y empaquetada para el motor Basalt, orientada a ejecución local sobre GPU NVIDIA Blackwell (sm_120). El paquete parte de la cuantización UD-IQ2_XXS de Unsloth y sustituye la tabla Engram MXFP8 original por una tabla Q5_K, manteniendo el resto de secciones byte a byte idénticas.

El modelo base es una arquitectura MoE (mezcla de expertos) con 384 expertos por capa y 40 capas según los metadatos del paquete. El repositorio ocupa 310,0 GB (288,8 GiB) e incluye además el proyector de visión `mmproj-BF16.gguf` y el borrador especulativo DSpark en Q8_0. Su relevancia radica en que permite desplegar un modelo de gran tamaño con contexto nativo de hasta 1.048.576 tokens en hardware local Blackwell, con decodificación especulativa y soporte de visión integrados.

La licencia es MIT, heredada del modelo base de DeepSeek. El paquete se publica con 19.635 descargas y sin información detallada de idiomas ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), 384 expertos por capa, 40 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Nativa 1.024–1.048.576 tokens; configuración recomendada `--max-context 614400` con 2 slots |
| Tipos de cuantizacion | UD-IQ2_XXS (expertos enrutados), Q5_K tipo GGML 13 (tabla Engram), Q6_K/Q8_0 (proyecciones densas), F32 (normas, pesos hyper-connection, sinks, sesgos de router), BF16 (compresor, indexador, proyector de visión), Q8_0 (token embedding y borrador DSpark) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | `.basalt` (14 secciones, 923 tensores de layout); el modelo base se distribuye también en GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base es MoE con 384 expertos por capa y 40 capas, según los metadatos del paquete. El paquete incluye una sección `engram` con `per_layer_token_embd.weight` en filas Q5_K (tipo GGML 13: un superbloque de 256 valores de 176 B por fila), con 768.022.850 filas que suman 135.172.021.600 B (125,9 GiB). Esta tabla proviene de Unsloth (`DeepSeek-V4.1-Flash-1214-engram-Q5_K.gguf_file`) y presenta un RMSE relativo frente a BF16 de 0,0356 (mediana sobre 3.000 filas aleatorias según el README de Unsloth). Por defecto la tabla Engram se transmite desde disco.

El paquete incorpora además decodificación especulativa mediante el borrador DSpark (`dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf`), que se activa por defecto, y un proyector de visión BF16 (`mmproj-BF16.gguf`) que habilita el procesamiento de imágenes en las superficies API de OpenAI y Anthropic. El tokenizador es BPE a nivel de byte (`joyai-llm`) con plantilla de chat tomada del GGUF de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un contexto nativo de hasta 1.048.576 tokens.
- Procesamiento de visión mediante el proyector `mmproj-BF16.gguf`, activable con `--vision dynamic` en las superficies API de OpenAI y Anthropic.
- Decodificación especulativa por defecto con el borrador DSpark en Q8_0.
- Ejecución de inferencia local sobre GPU NVIDIA Blackwell (sm_120) mediante el motor Basalt.
- Gestión de KV cache en FP8 (filas de ventana en FP8, filas comprimidas e index keys en FP4, 920 B/posición) o en FP16 (3.200 B/posición).
- Ejecución multi-GPU con modo peer (`--gpu 0,1 --gpu-mode peer`).
- No se dispone de información sobre tool calling, function calling, soporte de agentes, capacidades multilingües ni modo de razonamiento extendido más allá de lo indicado.

## Casos de uso

- Inferencia local de un modelo MoE de gran tamaño en estaciones de trabajo con GPU NVIDIA Blackwell: el paquete `.basalt` permite servir el modelo con el motor Basalt y decodificación especulativa DSpark activa por defecto, evitando depender de infraestructura en la nube.
- Procesamiento de documentos muy largos: con contexto nativo de hasta 1.048.576 tokens y una configuración práctica de 614.400 tokens con 2 slots, el modelo puede analizar libros completos, bases de código extensas o expedientes legales en una sola pasada.
- Análisis de imágenes en pipelines locales: el proyector de visión BF16 y la opción `--vision dynamic` habilitan tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes a través de APIs compatibles con OpenAI y Anthropic.
- Despliegue multi-GPU en servidores con dos o más tarjetas Blackwell: el modo `--gpu-mode peer` reparte el modelo entre GPUs, y la KV cache en FP8 reduce el consumo a 920 B por posición frente a 3.200 B en FP16.
- Evaluación de cuantizaciones alternativas: el autor publica variantes con tabla Engram MXFP8E (377,6 GB) e IQ4NL (285,5 GB), lo que permite comparar precisión y tamaño para elegir el equilibrio adecuado en producción.
- Integración en entornos de investigación que requieren trazabilidad de pesos: el paquete documenta el sha256 de cada componente y la procedencia exacta de las secciones, lo que facilita la reproducibilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del paquete: 310,0 GB (288,8 GiB) en disco, con 14 secciones y 923 tensores de layout.
- La tabla Engram (125,9 GiB) se transmite desde disco por defecto, por lo que se recomienda almacenamiento rápido (NVMe) para evitar cuellos de botella.
- GPU objetivo: NVIDIA Blackwell (sm_120), según el README del motor Basalt.
- Ejecución multi-GPU con `--gpu 0,1 --gpu-mode peer`; no se especifica el número mínimo de GPUs ni la VRAM exacta necesaria.
- KV cache: 920 B/posición en FP8 (valor por defecto de DeepSeek en Basalt) o 3.200 B/posición en FP16. Con `--max-context 614400` y 2 slots, el consumo de KV cache es considerable y debe dimensionarse.
- Opciones de despliegue: motor Basalt (`basalt serve`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt (este) | `.basalt` | 310,0 GB | 1.024–1.048.576 | MIT | Tabla Engram Q5_K, visión y drafter DSpark incluidos |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt | `.basalt` | 377,6 GB | 1.024–1.048.576 | MIT | Tabla Engram MXFP8E, mayor tamaño |
| DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt | `.basalt` | 285,5 GB | 1.024–1.048.576 | MIT | Tabla Engram IQ4NL, menor tamaño |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | Modelo base original |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | GGUF | no disponible | no disponible | MIT | Cuantizaciones GGUF de Unsloth, origen de los shards |

## Limitaciones y advertencias

- El paquete está orientado exclusivamente a GPU NVIDIA Blackwell (sm_120) y al motor Basalt; no se indica compatibilidad con otras GPUs ni con otros motores de inferencia.
- El tamaño de 310,0 GB y la tabla Engram de 125,9 GiB transmitida desde disco implican requisitos de almacenamiento y ancho de banda elevados; el rendimiento puede degradarse con almacenamiento lento.
- La cuantización UD-IQ2_XXS de los expertos es agresiva; la tabla Engram Q5_K tiene un RMSE relativo de 0,0356 frente a BF16, lo que introduce pérdida de precisión respecto al modelo original.
- La KV cache en FP8 aplica redondeo (`act_quant` / `fp4_act_quant`); la opción `--kv fp16` conserva los valores sin redondear pero multiplica el consumo por posición.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni capacidades de tool calling o agentes.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original de DeepSeek antes de uso comercial.
- La ficha de Hugging Face no incluye pipeline ni idiomas, y el repositorio tiene 0 likes, lo que limita la validación comunitaria del paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-Q5K-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Variante MXFP8E: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-MXFP8E-Basalt
- Variante IQ4NL: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-IQ4NL-Basalt
- Variante MXFP8E 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-MXFP8E-Basalt
- Variante Q6KE 1017: https://huggingface.co/void-mckenzie/DeepSeek-V4.1-Flash-1017-UD-IQ2_XXS-Q6KE-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
