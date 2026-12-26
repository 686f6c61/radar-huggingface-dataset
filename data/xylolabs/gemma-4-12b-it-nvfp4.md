# Xylolabs/gemma-4-12B-it-NVFP4

## Resumen

`Xylolabs/gemma-4-12B-it-NVFP4` es una versión cuantizada en NVFP4 de `google/gemma-4-12B-it`, desarrollada por Xylolabs. El modelo mantiene la modalidad original de entrada imagen-texto-salida texto (`image-text-to-text`) y está pensado para ejecutarse en entornos de inferencia compatibles con vLLM y `compressed-tensors`. El repositorio pesa 17,6 GB, pero los pesos NVFP4 ocupan 9,30 GB según la model card.

La cuantización afecta de forma selectiva: las capas de atención usan FP8 con una escala por fila, la MLP de las 48 capas del decodificador usa FP4 con grupos de 16 y cuantización mediante OBS/GPTQ, y el resto de tensores permanece en BF16. El modelo base tiene 7.712.997.424 parámetros en los metadatos del Hub y se distribuye con licencia Apache 2.0.

Su interés práctico está en la reducción de huella de memoria manteniendo una alineación alta con el modelo BF16: la model card reporta una divergencia KL de 0,0581 y una concordancia top-1 del 95,2 % sobre las propias respuestas del modelo BF16 en 120 preguntas (60 en inglés y 60 en coreano).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del tipo `gemma4_unified` (detalles internos de la arquitectura no disponibles) |
| Parametros totales | 7.712.997.424 según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información del modelo cuantizado; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 en MLP (grupos de 16, OBS/GPTQ), FP8 en atención (una escala por fila), BF16 en el resto de tensores; formato `compressed-tensors` |
| Idiomas soportados | No disponible (la model card incluye evaluación en inglés y coreano, pero no declara el conjunto completo de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors cuantizados con `compressed-tensors` (NVFP4) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada de `google/gemma-4-12B-it`, identificado en la model card con la revisión `43c9d014`. La arquitectura subyacente figura en los metadatos como `gemma4_unified`, con 48 capas de decodificador y capacidad de procesamiento conjunto de imagen y texto. No se detallan en la información disponible el número de cabezas de atención, la dimensión oculta ni la composición exacta del dataset de entrenamiento original.

La innovación técnica de esta ficha es el esquema de cuantización: las capas de atención se cuantizan a FP8 con una escala por fila, las MLP de las 48 capas se cuantizan a FP4 con grupos de 16 usando OBS/GPTQ, y el resto de tensores se conserva en BF16. La model card reporta que la versión más reciente cambió las capas de atención a FP8 y recuantizó las capas MLP. No se indica si el modelo base recibió RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto conversacional en formato chat (`conversational`).
- Procesamiento de imagen y texto como entrada (`image-text-to-text`), con salida de texto.
- Razonamiento y respuesta a preguntas en inglés y coreano según la evaluación publicada; no se detalla la cobertura completa de idiomas.
- Integración con `transformers` y despliegue mediante vLLM.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se indica soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- No se indica soporte de audio ni de otras modalidades distintas de imagen y texto.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas, fotografías de productos o documentos junto con texto y mantener conversaciones en formato chat; su cuantización NVFP4 reduce el coste de servir el modelo en GPU con memoria limitada.
- Descripción y análisis de imágenes en producción: el pipeline `image-text-to-text` permite generar descripciones, extraer información de capturas o responder preguntas sobre una imagen en flujos automatizados.
- Asistentes visuales para documentación técnica: integración en herramientas internas que reciben diagramas o capturas y devuelven explicaciones en texto, aprovechando el despliegue con vLLM y una ventana configurable de hasta 32.768 tokens en el ejemplo publicado.
- Evaluación de cuantización en pipelines de investigación: el modelo sirve como referencia para comparar latencia, memoria y calidad frente al BF16 original usando las métricas KL y top-1 publicadas.
- Despliegue en entornos con GPU de memoria reducida: al ocupar 9,30 GB los pesos NVFP4, puede ejecutarse en una única GPU con memoria suficiente para el modelo y la caché KV, reduciendo requisitos frente a los pesos BF16.
- Procesamiento por lotes de preguntas sobre imágenes en inglés y coreano: la evaluación publicada cubre ambos idiomas, por lo que es adecuado para flujos bilingües de clasificación o respuesta visual breve.
- Integración en servicios compatibles con OpenAI mediante vLLM: el modelo puede exponerse como endpoint de chat multimodal para aplicaciones existentes que ya consumen APIs compatibles.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16, no benchmarks estándar como MMLU o HumanEval. La evaluación se realizó con las respuestas greedy del modelo BF16 a 120 preguntas (60 en inglés y 60 en coreano, 27.626 tokens), además de WikiText-2 y texto reservado dentro de un turno de chat.

| Texto evaluado | KL | Top-1 |
|---|---:|---:|
| Propias respuestas, 120 preguntas | 0,0581 | 95,2 % |
| Propias respuestas, inglés | 0,0615 | 95,4 % |
| Propias respuestas, coreano | 0,0552 | 94,9 % |
| WikiText-2 | 0,0428 | 92,8 % |
| Texto reservado | 0,0446 | 93,3 % |

Además, la model card indica 7/7 respuestas correctas en siete preguntas cortas en inglés y coreano, igual que el modelo BF16 (7/7). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos NVFP4: 9,30 GB según la model card; el repositorio completo ocupa 17,6 GB.
- El ejemplo oficial arranca en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031 y los parámetros `--max-model-len 32768 --max-num-batched-tokens 4096 --gpu-memory-utilization 0.8`.
- VRAM total estimada: no disponible de forma exacta; depende de la caché KV para la longitud de contexto configurada y del resto de tensores en BF16.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el único hardware citado es NVIDIA DGX Spark.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; los kernels NVFP4 requieren hardware compatible con FP4, por lo que no se puede asumir funcionamiento en GPUs consumer sin verificación.
- Opciones de despliegue: vLLM (comando publicado) y `transformers`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-NVFP4 | 7.712.997.424 | No disponible (ejemplo con 32.768) | NVFP4 en MLP, FP8 en atención, BF16 en resto | Apache 2.0 | Hugging Face, vLLM |
| google/gemma-4-12B-it | No disponible en la información proporcionada | No disponible | BF16 (modelo base) | No disponible en la información proporcionada | Hugging Face |
| Otras cuantizaciones de gemma-4-12B-it | No disponible | No disponible | La model card menciona "other quants" y `accuracy-by-size.csv`, sin detallar | No disponible | Referenciadas en el repositorio |

No se dispone de datos suficientes para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL de 0,0581 y top-1 del 95,2 % frente a BF16 en las respuestas propias; no es una copia exacta del modelo original.
- Las métricas publicadas se basan en 120 preguntas y en texto de evaluación; no cubren tareas complejas de razonamiento, código o matemáticas.
- La model card no declara la lista completa de idiomas soportados; la evaluación solo cubre inglés y coreano.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones específicas del modelo base en la información disponible.
- El soporte de tool calling, agentes y modos de razonamiento extendido no está confirmado.
- El despliegue con NVFP4 requiere kernels y versiones de vLLM compatibles; la model card cita una versión de desarrollo (`0.35.0rc1.dev1031`), lo que puede implicar inestabilidad en producción.
- La licencia declarada es Apache 2.0, pero los pesos derivan de `google/gemma-4-12B-it`; conviene verificar las condiciones del modelo upstream antes de uso comercial.
- El repositorio incluye tensores en BF16 además de los cuantizados, por lo que el consumo real de memoria y almacenamiento es mayor que los 9,30 GB de pesos NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-12B-it-NVFP4/blob/main/accuracy-by-size.csv
