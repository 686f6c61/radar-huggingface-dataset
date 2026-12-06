# Withermen/moondream3.1-9B-A2B-brasa

## Resumen

`moondream3.1-9B-A2B-brasa` es una versión comprimida del modelo multimodal `moondream/moondream3.1-9B-A2B`, publicada por el usuario Withermen. La compresión se ha realizado con la herramienta `brasa-cpp`, que aplica cuantización vectorial (BRASA-VQ) sobre los expertos del bloque MoE y cuantización de 4 bits con grupo de 32 (`Q4_G32`) sobre las matrices densas, empaquetando todo en el formato propietario `.bcp` (Brasa Compressed Package). El resultado reduce el peso de 10,505 GB en safetensors a 3,337 GB, un factor de compresión de 3,15×.

El modelo base es un MoE multimodal de 9B parámetros totales y 2B activos por token, orientado a tareas de visión-lenguaje. Esta variante no modifica la arquitectura ni el entrenamiento: es exclusivamente un artefacto de compresión pensado para ejecutar el modelo en hardware con VRAM limitada, incluyendo GPUs consumer y entornos gratuitos como Google Colab T4 o Kaggle.

La relevancia de esta ficha es doble: por un lado documenta un caso práctico de cuantización extrema (2,31 bits efectivos) sobre un MoE multimodal; por otro, advierte de que el formato `.bcp` requiere el runtime `brasa-cpp`, por lo que no es directamente cargable con transformers, vLLM ni llama.cpp. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (modelo base moondream3.1-9B-A2B); compresión BRASA-VQ + Q4_G32 |
| Parametros totales | 9B (modelo base) |
| Parametros activos | 2B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,31 bits efectivos (BRASA-VQ sobre expertos), Q4_G32 (4 bits, grupo 32) en matrices densas, F16/BOOL en 617 tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bcp` (Brasa Compressed Package); original en safetensors (10,505 GB) |

## Arquitectura y entrenamiento

El modelo base `moondream3.1-9B-A2B` es un transformer con mezcla de expertos (MoE) y capacidades multimodales, con 9B parámetros totales y 2B activos por token. Esta variante no introduce entrenamiento adicional: es un artefacto de compresión post-hoc. La herramienta `brasa-cpp` aplica BRASA-VQ (cuantización vectorial) a los 2.560 tensores de expertos del MoE y `Q4_G32` a 253 tensores densos, dejando 617 tensores en F16 o BOOL (probablemente normas, embeddings y sesgos). En total, 3.430 tensores reempaquetados.

La innovación técnica es la compresión agresiva manteniendo similitud coseno alta: 0,95250 en el experto 0 de la capa 4 y 0,95226 en el down-expert 7 de la capa 10 para los expertos MoE, y 0,99528 en la matriz `Wqkv` de la capa 0 para las matrices densas. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO en la información disponible; se remite al modelo base para esos detalles.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base moondream3.1-9B-A2B.
- Procesamiento de imágenes y respuesta a preguntas visuales (VQA) según las capacidades del modelo base.
- Capacidad de ejecución en entornos con VRAM reducida gracias a la compresión 3,15×.
- Compatibilidad con Google Colab T4 y Kaggle, según la model card.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada (depende del modelo base).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especial: no disponible.

## Casos de uso

- Prototipado rápido en Google Colab T4: cargar el modelo con `brasa.load()` permite experimentar con un MoE multimodal de 9B en una GPU gratuita de 16 GB, algo inviable con los safetensors originales de 10,5 GB.
- Evaluación de cuantización extrema: sirve como referencia para medir la pérdida de calidad de BRASA-VQ frente al modelo base en tareas de VQA, usando la similitud coseno reportada como indicador previo.
- Despliegue en estaciones de trabajo con una sola GPU consumer: con 3,337 GB de pesos, cabe en GPUs de 8 GB o menos, dejando margen para el contexto y el procesador de visión.
- Investigación sobre formatos de compresión: útil para comparar `.bcp` con GGUF, AWQ o GPTQ en términos de ratio de compresión y fidelidad de tensores.
- Docencia y demos de MoE multimodal: el tamaño reducido facilita ejecutar ejemplos en portátiles con GPU modesta.
- Pruebas de integración con `brasa-cpp`: validar el pipeline `pip install brasa-cpp` → `brasa.load()` → `model.info()` en Windows, Ubuntu, Colab y Kaggle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de compresión:

| Metrica | Valor |
|---|---|
| Similitud coseno expertos MoE (L4 Expert 0) | 0,95250 |
| Similitud coseno expertos MoE (L10 DownExpert 7) | 0,95226 |
| Similitud coseno nucleo Q4_G32 (L0 Wqkv) | 0,99528 |
| Tamano original (safetensors) | 10,505 GB |
| Tamano comprimido (`.bcp`) | 3,337 GB |
| Factor de compresion | 3,15× |
| Tensores totales | 3.430 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB solo para pesos; con overhead de runtime, contexto y procesador de visión, se estima entre 5 y 8 GB en función de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; T4 (16 GB) validada según la model card; también cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 con amplio margen.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 8 GB o más.
- Opciones de despliegue: exclusivamente `brasa-cpp` (runtime propio). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.bcp` no es safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moondream3.1-9B-A2B-brasa | 9B totales / 2B activos | no disponible | `.bcp` | Apache 2.0 | Hugging Face |
| moondream/moondream3.1-9B-A2B (base) | 9B totales / 2B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Alternativas GGUF/AWQ de MoE multimodales | no disponible | no disponible | GGUF / safetensors | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El formato `.bcp` requiere el runtime `brasa-cpp`; no es cargable con transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en stacks estándar.
- La cuantización a 2,31 bits efectivos introduce degradación: la similitud coseno de los expertos MoE es de ~0,952, no de 1,0, por lo que la calidad puede diferir del modelo base.
- No se han publicado evaluaciones de calidad downstream (MMLU, VQA, etc.) para esta variante; la fidelidad de tensores no garantiza el rendimiento final.
- Sesgos conocidos: no documentados en la información disponible; se heredan del modelo base.
- Riesgo de alucinación: no cuantificado; se hereda del modelo base y puede verse amplificado por la compresión.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los términos del modelo base y de `brasa-cpp`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Withermen/moondream3.1-9B-A2B-brasa
- Modelo base: https://huggingface.co/moondream/moondream3.1-9B-A2B
- Runtime brasa-cpp: no disponible (instalación vía `pip install brasa-cpp`)
- Paper, blog o demo: no disponible
