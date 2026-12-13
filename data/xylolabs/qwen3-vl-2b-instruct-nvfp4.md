# Xylolabs/Qwen3-VL-2B-Instruct-NVFP4

## Resumen

Qwen3-VL-2B-Instruct-NVFP4 es una versión cuantizada en formato NVFP4 (4 bits, W4A16) del modelo vision-language Qwen3-VL-2B-Instruct desarrollado por Alibaba Qwen. La cuantización la ha realizado Xylolabs, un tercero, mediante la técnica OBS/GPTQ sobre las capas del decodificador (de la 1 a la 27), manteniendo en BF16 los pesos de visión, la capa 0, los embeddings, las normalizaciones y la cabeza de salida (`lm_head`). El resultado ocupa 2,3 GB frente a los aproximadamente 4,3 GB del modelo base en BF16.

El modelo resuelve tareas de imagen-texto-a-texto (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales, extracción de información de documentos y conversación multimodal. Con 2.127.532.032 parámetros totales, está pensado para despliegue en hardware con soporte nativo de FP4, principalmente GPUs Blackwell de NVIDIA, donde el formato NVFP4 ofrece ventajas de rendimiento y memoria frente a otras cuantizaciones de 4 bits.

Su relevancia radica en que permite ejecutar un modelo multimodal de 2B en entornos con VRAM limitada o en GPUs de nueva generación con aceleración FP4, conservando una divergencia KL media de 0,0258 respecto al BF16 según las mediciones del autor de la cuantización. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL), con decodificador cuantizado en NVFP4 y torre visual en BF16 |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`); pesos de visión, capa 0, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-2B-Instruct) |
| Formato de pesos | safetensors (1 shard, 2.302 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer multimodal que combina una torre de visión con un decodificador de lenguaje. Esta versión no reentrena el modelo: aplica cuantización post-entrenamiento con OBS/GPTQ sobre las capas del decodificador 1 a 27, usando el formato NVFP4 empaquetado de `compressed-tensors` con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits). La torre visual (`model.visual.*`), la capa 0 del decodificador, los embeddings, las normalizaciones y la cabeza de salida permanecen en BF16, lo que preserva la calidad de la extracción de características visuales y de la proyección final.

El autor no detalla en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación específicas. La contribución técnica de esta ficha es exclusivamente la cuantización: según las mediciones del autor en NVIDIA H200 con PyTorch y `transformers`, la divergencia KL media respecto al BF16 es de 0,025831 (0,022926 en WikiText-2, 0,025818 en chat y 0,028749 en texto reservado), con un top-1 medio del 93,01 % y 29 de 33 comprobaciones de respuesta correctas.

## Capacidades

- Generación de texto y conversación multi-turno en modalidad imagen-texto-a-texto.
- Comprensión de imágenes: descripción de contenido visual, respuesta a preguntas sobre imágenes (VQA) y razonamiento visual básico.
- Procesamiento de documentos e imágenes con texto: extracción de información, lectura de capturas y gráficos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en catálogos de producto: el modelo puede generar descripciones textuales de fotos de inventario para fichas de e-commerce, aprovechando su torre visual en BF16 que no ha sido cuantizada.
- Respuesta a preguntas sobre documentos escaneados: útil para extraer datos de facturas, albaranes o formularios a partir de una imagen, con la ventaja de que el modelo cabe en 2,3 GB de pesos.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios en plataformas, con despliegue en GPUs de gama media o en hardware Blackwell con aceleración FP4.
- Asistencia a accesibilidad: generación de descripciones de imágenes para lectores de pantalla en aplicaciones móviles o web, donde el reducido tamaño del modelo permite inferencia en el borde o en servidores modestos.
- Análisis de capturas de pantalla en herramientas de soporte técnico: el modelo puede interpretar una captura enviada por un usuario y responder con instrucciones, integrándose en un flujo de atención al cliente.
- Prototipado rápido de aplicaciones multimodales: al ocupar solo 2,3 GB, permite iterar en una única GPU consumer con suficiente VRAM y comparar resultados frente al modelo base en BF16.
- Extracción de información de gráficos y tablas en informes: lectura de imágenes con datos estructurados para convertirlos en texto o JSON, siempre que la tarea no requiera contexto muy largo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización respecto al BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano de pesos | 2.302 GB |
| WikiText-2 KL | 0,022926 |
| Chat KL | 0,025818 |
| Texto reservado KL | 0,028749 |
| KL media | 0,025831 |
| Top-1 medio | 93,01 % |
| Comprobacion de respuestas | 29/33 |
| Baseline Q4_K_M (referencia del autor) | 0,43x KL media |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,3 GB; con overhead de activaciones y caché KV, se estima un consumo práctico de 4 a 6 GB en BF16 para activaciones, aunque no se dispone de cifras oficiales.
- GPUs recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs Blackwell con soporte nativo de NVFP4. En GPUs sin soporte de FP4 (Ampere, Ada), el formato puede requerir emulación o no estar soportado por el runtime.
- Cabe en GPU consumer: sí en términos de memoria (por debajo de 8 GB), pero la compatibilidad con NVFP4 en GPUs consumer no está confirmada en la información disponible.
- Opciones de despliegue: `transformers` con `compressed-tensors` (probado por el autor); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-2B-Instruct-NVFP4 | 2,13B | no disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (BF16) | 2,13B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (Q4_K_M, etc.) | 2,13B | no disponible | 4 bits GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas precisiones, ya que no se dispone de datos de benchmarks de tareas que permitan comparar con alternativas de otros autores. El baseline Q4_K_M citado por el autor presenta una KL media 0,43 veces la de esta versión NVFP4, lo que sugiere mayor fidelidad de NVFP4 frente a GGUF de 4 bits en las pruebas realizadas.

## Limitaciones y advertencias

- La cuantización NVFP4 está pensada para hardware con soporte nativo de FP4; en GPUs sin esa capacidad el modelo puede no ejecutarse o hacerlo con degradación.
- La torre visual se mantiene en BF16, por lo que el ahorro de memoria se concentra en el decodificador; el consumo total no es tan bajo como el de una cuantización completa.
- La divergencia KL media de 0,0258 implica una pérdida de fidelidad respecto al BF16 que puede afectar a tareas sensibles a la precisión, como la extracción de datos numéricos de imágenes.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones específicas de alucinación para esta versión cuantizada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio por posibles avisos adicionales.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado de la cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/MANIFEST
- Licencia: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4/blob/main/NOTICE
