# prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF

## Resumen

nvidia-Qwen4-35B-NVFP4-GGUF es la conversión a formato GGUF del checkpoint NVFP4 publicado por NVIDIA del modelo multimodal Qwen4-35B-A3B de Alibaba, un Mixture-of-Experts de 35B parámetros con aproximadamente 3B activos por token. La cuantización original, realizada con NVIDIA Model Optimizer (ModelOpt), reduce los pesos enrutados de los expertos a 4 bits (W4A4 en NVFP4), mantiene la tabla de embeddings de n-gramas de 20,5B parámetros en FP8 E4M3 con una única escala compartida entre 128 shards y conserva en BF16 el resto de capas. El resultado comprime el checkpoint de 113,65 GB a 46,88 GB sin degradación apreciable de precisión.

Esta variante GGUF, publicada por prithivMLmods, empaqueta el modelo principal en un único archivo NVFP4 de 46 GB y añade dos archivos de proyección multimodal (mmproj en BF16 y Q8_0) para habilitar la entrada de imágenes. El modelo soporta una ventana de contexto de hasta 1.048.576 tokens, decodificación especulativa mediante Multi-Token Prediction (MTP) integrada en los propios pesos y está pensado para inferencia local y en servidor sobre GPU NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300) usando llama.cpp, llama-cli o llama-server.

Su relevancia radica en que permite ejecutar un MoE multimodal de gran contexto con precisión cercana al BF16 en hardware consumer y de estación de trabajo Blackwell, bajo licencia Apache 2.0, lo que facilita despliegues comerciales sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision encoder, atencion dispersa de Qwen (QSA) y Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.752.001 (metadatos del Hub); el modelo base se denomina Qwen4-35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) para expertos enrutados, FP8 E4M3 para la tabla de embeddings de n-gramas, BF16 para capas flotantes restantes; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (nvidia-Qwen4-35B.NVFP4.gguf, 46 GB), mmproj-bf16.gguf (903 MB), mmproj-q8_0.gguf (614 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: de los 56,4B parámetros totales, solo alrededor de 3B se activan por token mediante enrutamiento de expertos, lo que reduce el coste computacional por paso. Incorpora atención dispersa de Qwen (QSA) para gestionar contextos de hasta 1.048.576 tokens y una tabla de embeddings de n-gramas de 20,5B parámetros que, en la versión NVFP4, se almacena en FP8 E4M3 con una escala compartida entre 128 shards. El pipeline es multimodal (image-text-to-text): un vision encoder alimenta la parte de texto a través de los archivos mmproj.

La cuantización con ModelOpt aplica NVFP4 (W4A4) a los pesos y activaciones de los expertos enrutados, dejando el resto de capas en BF16 para preservar precisión. Según la model card, evaluado con reasoning_effort=xhigh frente a su línea base BF16, el modelo mantiene una precisión prácticamente idéntica en los benchmarks reportados. Además, la variante GGUF incluye Multi-Token Prediction (MTP), con cabeceras adicionales dentro de los pesos que predicen varios tokens futuros por pasada y habilitan decodificación especulativa sin un modelo borrador separado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (reasoning_effort, incluido xhigh).
- Comprensión de imágenes y texto (image-text-to-text) mediante vision encoder y archivos mmproj.
- Generación de código y tareas de terminal (evaluado en Terminal-Bench 2.1 y SciCode).
- Razonamiento matemático y científico de nivel avanzado (GPQA Diamond).
- Seguimiento de instrucciones (IFBench) y tareas de contexto largo (AA-LCR).
- Decodificación especulativa integrada mediante Multi-Token Prediction (MTP), sin modelo borrador externo.
- Contexto de hasta 1.048.576 tokens para documentos extensos y conversaciones largas.
- Compatible con text-generation-inference y con el ecosistema llama.cpp (llama-cli, llama-server).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües más allá del inglés: no disponible (solo se declara inglés).

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite arrastrar el historial completo y documentación de producto sin truncar, en despliegues locales sobre Blackwell.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos con figuras y tablas se procesan combinando la entrada de imagen (mmproj) y el contexto largo, útil en entornos con requisitos de privacidad donde no se puede usar API externa.
- Generación y revisión de código en producción: su rendimiento en Terminal-Bench 2.1 (85,67%) y SciCode (46,27%) lo hace adecuado para asistentes de código y tareas de depuración en pipelines de CI/CD, sirviendo el modelo con llama-server o vLLM.
- Razonamiento científico y técnico: con reasoning_effort=xhigh y 86,70% en GPQA Diamond, es apto para asistencia en investigación, revisión de literatura técnica y resolución de problemas de dominio especializado.
- Agentes de automatización local: la decodificación especulativa MTP acelera la generación en hardware local, lo que reduce la latencia en bucles de agente multi-paso ejecutados en estaciones de trabajo RTX Pro 6000 o RTX 50.
- Evaluación y prototipado de modelos multimodal en investigación: al ser Apache 2.0 y estar en GGUF, permite experimentar con un MoE multimodal de gran contexto en una única GPU Blackwell sin infraestructura de clúster.
- Procesamiento de imágenes en flujos documentales: extracción de información de capturas, diagramas o formularios combinando el vision encoder con el razonamiento de texto en una sola pasada.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados con reasoning_effort=xhigh frente a la línea base BF16:

| Benchmark | NVFP4 | BF16 |
|---|---|---|
| GPQA Diamond | 86,70% | 86,53% |
| Terminal-Bench 2.1 | 85,67% | 83,71% |
| AA-LCR | 82,44% | 82,41% |
| MMMU-Pro | 73,36% | 73,66% |
| IFBench | 52,58% | 51,90% |
| SciCode | 46,27% | 45,58% |

No se han publicado en la información disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal NVFP4 ocupa 46 GB, por lo que se necesita al menos una GPU con 48 GB de VRAM; sumando el mmproj (614 MB en Q8_0 o 903 MB en BF16) y la caché KV para contexto largo, se recomienda margen adicional.
- GPU recomendadas: NVIDIA Blackwell, según la model card: RTX Pro 6000, serie RTX 50, B200 y B300 (sm120, gb202). La cuantización NVFP4 está diseñada específicamente para estas aceleradoras.
- Cabe en GPU consumer: sí, en tarjetas Blackwell con 48 GB o más (por ejemplo RTX Pro 6000); no cabe en GPU consumer de 24 GB o menos.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) para el GGUF; vLLM con paralelismo de expertos para el checkpoint NVFP4 original; text-generation-inference aparece entre las etiquetas del modelo.
- Latencia y throughput: no disponible en la información proporcionada; la decodificación especulativa MTP está orientada a acelerar la inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nvidia-Qwen4-35B-NVFP4-GGUF (este) | 56,4B totales, ~3B activos | 1.048.576 | Apache 2.0 | GGUF NVFP4 + mmproj | Multimodal, MTP, orientado a Blackwell |
| nvidia/Qwen4-35B-A3B-NVFP4 (base) | 56,4B totales, ~3B activos | 1.048.576 | Apache 2.0 | Checkpoint NVFP4 (46,88 GB) | Versión original de NVIDIA, para vLLM |
| Qwen4-35B-A3B en BF16 (referencia) | 56,4B totales, ~3B activos | 1.048.576 | Apache 2.0 | BF16 (113,65 GB) | Línea base de precisión |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- La cuantización NVFP4 está optimizada para NVIDIA Blackwell; en hardware anterior la inferencia puede no ser compatible o degradarse.
- El riesgo de alucinación es inherente a los modelos de lenguaje y no se documenta una mitigación específica en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validación comunitaria es mínima.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de NVIDIA y de Alibaba.
- El contexto de 1.048.576 tokens requiere gran cantidad de VRAM para la caché KV; en GPU de 48 GB habrá que limitar la longitud efectiva.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- El archivo GGUF principal de 46 GB requiere descarga y almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF
- Archivo principal: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.NVFP4.gguf
- mmproj BF16: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.mmproj-bf16.gguf
- mmproj Q8_0: https://huggingface.co/prithivMLmods/nvidia-Qwen4-35B-NVFP4-GGUF/blob/main/nvidia-Qwen4-35B.mmproj-q8_0.gguf
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- llama.cpp: https://github.com/ggml-org/llama.cpp
