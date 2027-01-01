# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

`Xylolabs/medgemma-2-E4B-it-NVFP4` es una cuantización de precisión mixta del modelo médico multimodal `google/medgemma-2-E4B-it`, publicada por Xylolabs Inc. Mantiene la arquitectura y las capacidades del modelo original (pipeline `image-text-to-text`, familia Gemma 4) pero reduce el peso de los ficheros a 8,54 GB mediante una combinación de NVFP4, FP8, INT8 y BF16.

El objetivo es hacer viable el despliegue de un modelo médico multimodal en GPUs de 16 GB, algo imposible con los pesos en BF16. La cuantización se aplica de forma selectiva: 17 capas feed-forward en 4 bits, atención y el resto de capas feed-forward en FP8, la tabla de embeddings por capa en INT8 y el resto en BF16. El autor reporta una divergencia KL media de 0,0099 y un 96,1 % de acuerdo top-1 frente al modelo BF16 de referencia.

Es relevante porque permite servir el modelo con vLLM en hardware de consumo o en un NVIDIA DGX Spark con una ventana de 32 768 tokens, manteniendo una fidelidad numérica alta respecto al original. La licencia es la Health AI Developer Foundations Terms of Use de Google, con restricciones de uso específicas para el ámbito sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), cuantización de precisión mixta NVFP4/FP8/INT8/BF16 |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el tamaño del repo es de 8,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 768 tokens (configurado en el ejemplo de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 (17 capas feed-forward), FP8 (atención y resto de capas feed-forward), INT8 (tabla de embeddings por capa), BF16 (resto) |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación de precisión menciona preguntas en inglés y coreano) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-E4B-it`, un modelo de la familia Gemma 4 con pipeline `image-text-to-text`, es decir, acepta imagen y texto como entrada y genera texto. Esta versión no se ha reentrenado: es una cuantización de los pesos del modelo original (revisión `394ee9f08c07`), por lo que los datos de entrenamiento, el proceso de ajuste por instrucciones y cualquier técnica de alineación (RLHF/DPO) corresponden al modelo de Google y no se detallan en la información disponible.

La innovación técnica de esta ficha es el esquema de cuantización de precisión mixta: 17 capas feed-forward se almacenan en NVFP4 (4 bits), la atención y las demás capas feed-forward en FP8, la tabla de embeddings por capa en INT8 y las matrices pequeñas por capa en BF16. El autor reporta una divergencia KL media de 0,0099 y un 96,1 % de acuerdo top-1 frente al modelo BF16, medido en PyTorch a float32 sobre un NVIDIA H200, con 120 preguntas en inglés y coreano, 80 ventanas de WikiText-2 y 40 ventanas retenidas de 512 tokens. El repositorio se actualizó el 29 de diciembre de 2026 con pesos más pequeños y precisos; el autor indica que, con los pesos nuevos, no se debe pasar `--quantization` a vLLM.

## Capacidades

- Generación de texto conversacional a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y respuesta a preguntas en el ámbito médico, heredados del modelo base MedGemma.
- Comprensión de imágenes clínicas y documentos médicos, dado que el modelo base es multimodal.
- Capacidad multilingüe: la evaluación del autor usa preguntas en inglés y coreano; el conjunto completo de idiomas soportados no está disponible.
- Despliegue compatible con endpoints y con vLLM (el autor indica `endpoints_compatible` en las etiquetas).
- No se documentan en la información disponible capacidades de tool calling, function calling, modo de razonamiento extendido, audio ni agentes multi-paso.

## Casos de uso

- Triaje asistido de imágenes médicas: el modelo recibe una imagen y una consulta de texto y devuelve una descripción o una respuesta estructurada; su ventana de 32 768 tokens permite incluir historial clínico extenso en la misma petición.
- Resumen de informes clínicos con imágenes adjuntas: se puede pasar un informe escaneado junto con texto de contexto para obtener un resumen; la cuantización reduce el coste de servir el modelo en GPUs de 16 GB.
- Asistente conversacional para personal sanitario: conversaciones multiturno con contexto largo, desplegado con vLLM en un nodo único y con un consumo de memoria de pesos de 8,5 GB más 0,9 GB de caché para 32K.
- Prototipado e investigación en un NVIDIA DGX Spark: el autor documenta un comando de despliegue con `--gpu-memory-utilization 0.2`, pensado para entornos de desarrollo con memoria limitada.
- Evaluación comparativa de cuantizaciones: al publicar KL y acuerdo top-1 frente al BF16, sirve para medir el impacto de NVFP4 en tareas médicas antes de adoptar una cuantización en producción.
- Integración en pipelines de visión por computador con API compatible con OpenAI: el modelo se sirve con `vllm serve` y se consume como endpoint de chat con imágenes, lo que facilita conectarlo a aplicaciones existentes.
- Despliegue en formatos alternativos: el autor publica variantes GGUF, MLX (8, 6, 4 y 3 bits) y Tenstorrent-Tensix, lo que permite usar el mismo modelo en CPU, Apple Silicon y aceleradores Tenstorrent.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano de los pesos | 8,54 GB |
| KL en respuestas propias (120 preguntas EN/KO) | 0,0097 |
| KL en WikiText-2 (80 ventanas) | 0,0105 |
| KL en ventanas retenidas (40 ventanas de 512 tokens) | 0,0095 |
| KL media | 0,0099 |
| Acuerdo top-1 | 96,1 % |
| Hardware de medida | 1 x NVIDIA H200, PyTorch en float32 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden fidelidad de la cuantización frente al modelo BF16, no calidad absoluta.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,5 GB y la caché para un contexto de 32K, 0,9 GB; el autor recomienda planificar una GPU de 16 GB contando con los buffers de vLLM.
- GPU recomendadas: NVIDIA H200 para la medición de precisión del autor; NVIDIA DGX Spark como entorno documentado; cualquier GPU NVIDIA con soporte de NVFP4/FP8 y al menos 16 GB de VRAM.
- GPU de consumo: cabe en GPUs de 16 GB; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/medgemma-2-E4B-it-NVFP4 --max-model-len 32768 --max-num-batched-tokens 4096`); también hay variantes GGUF para llama.cpp, MLX para Apple Silicon y Tenstorrent-Tensix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | NVFP4/FP8/INT8/BF16 (safetensors) | 8,54 GB | 32 768 | Health AI Developer Foundations | KL media 0,0099, top-1 96,1 % frente a BF16 |
| google/medgemma-2-E4B-it | BF16 (safetensors) | No disponible | No disponible | Health AI Developer Foundations | Modelo base original; mayor huella de memoria |
| Xylolabs/medgemma-2-E4B-it-GGUF | GGUF | No disponible | No disponible | Health AI Developer Foundations | Variante para llama.cpp y CPU |
| Xylolabs/medgemma-2-E4B-it-MLX | MLX en 8, 6, 4 y 3 bits | No disponible | No disponible | Health AI Developer Foundations | Variante para Apple Silicon |

No hay en la información disponible comparativas frente a modelos de otras familias con métricas de tareas; la comparación se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- La licencia Health AI Developer Foundations Terms of Use incluye restricciones de uso en la sección 3.2 y una Prohibited Use Policy aplicable a cualquiera que use o redistribuya los pesos; es obligatorio revisarlas antes de un uso comercial o clínico.
- Es un modelo médico: el riesgo de alucinación en contenido clínico es relevante y no se documentan en la información disponible mecanismos de mitigación específicos ni tasas de error en tareas médicas.
- La evaluación de fidelidad de la cuantización se hizo con 120 preguntas en inglés y coreano y ventanas de texto; no cubre todos los idiomas ni dominios de imagen, por lo que el rendimiento en otros idiomas o modalidades puede degradarse.
- El autor indica que los pesos se reemplazaron el 29 de diciembre de 2026; las copias anteriores deben descargarse de nuevo y, con los pesos nuevos, no se debe pasar `--quantization` a vLLM.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de modelo ni requisitos de VRAM a partir de él.
- Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; las marcas mencionadas pertenecen a sus titulares.
- No se documentan en la información disponible sesgos conocidos, limitaciones de contexto distintas de la ventana de 32 768 tokens ni requisitos regulatorios adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de despliegue del autor: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variantes MLX: https://huggingface.co/models?search=Xylolabs/medgemma-2-E4B-it-MLX
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
