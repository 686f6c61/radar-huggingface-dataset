# zaindanaharper/qwen3.5-9b-mmbu-track2

## Resumen

Qwen3.5-9B MMBU Track 2 es un ajuste fino (finetune) de investigación del modelo base Qwen/Qwen3.5-9B, publicado por Zain Dana Harper como envío para la Massive Multimodal Biomedical Understanding (MMBU) Challenge, concretamente en la pista Track 2 (adaptación al dominio médico). El checkpoint es un modelo visión-lenguaje de extremo a extremo, congelado en `bfloat16`, que responde a preguntas abiertas de visual question answering biomédico en el formato JSON del desafío (Pass 1) y predice de forma independiente campos de metadatos de imagen biomédica (Pass 2).

El modelo resuelve el problema de adaptar un VLM generalista de 9.409.813.744 parámetros a terminología, modalidades y tareas propias de imagen médica (radiología, patología, segmentación, etc.) sin acceso a los datos del conjunto de evaluación. La relevancia actual radica en que demuestra una metodología de adaptación de dominio con firewall de contaminación verificable (SHA-256 y dHash perceptual) y fusión de pesos WiSE-FT, lo que lo convierte en un caso de estudio reproducible para investigación biomédica multimodal.

Conviene subrayar que se trata de un artefacto de benchmark y no de un producto clínico: el propio autor advierte explícitamente que no debe usarse para leer, clasificar o interpretar imágenes médicas en atención al paciente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5-9B, familia Qwen3.5); detalles internos de capas y atención no disponibles |
| Parámetros totales | 9.409.813.744 (760 tensores `bfloat16` en safetensors) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en `bfloat16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `cc-by-sa-4.0` para los pesos adaptados; el modelo base Qwen/Qwen3.5-9B es Apache 2.0 y su `LICENSE` se incluye en el repositorio |
| Formato de pesos | `safetensors` (`bfloat16`), librería `transformers` |
| Pipeline | `image-text-to-text` |
| Código personalizado | No (`trust_remote_code=False`) |
| Tamaño del repositorio | 37,7 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base sin modificar Qwen/Qwen3.5-9B, un modelo visión-lenguaje de 9.409.813.744 parámetros distribuidos en 760 tensores `bfloat16`, sin tensores de multi-token prediction. La adaptación se realiza sobre los pesos lineales en `bfloat16` mediante interpolación en el espacio de pesos WiSE-FT, con `alpha_llm=0.55` y `alpha_vision=0.85`, lo que permite mezclar los pesos del modelo base con los del modelo ajustado de forma controlada y distinta para el componente de lenguaje y el de visión. No se emplea código personalizado en la inferencia (`trust_remote_code=False`).

El entrenamiento utiliza un currículo balanceado por categorías con un 80 % de filas de tarea y un 20 % de filas de contexto biomédico, sobre 29.703 filas limpiadas (16.877 de tarea y 12.826 de contexto) procedentes de 66 conjuntos públicos de imagen biomédica. Se aplica un firewall de contaminación con 0 coincidencias: ninguna fila, imagen, pregunta ni respuesta de `mmbu/mmbu-public` entra en el entrenamiento, verificado mediante filtrado exacto SHA-256 y dHash perceptual de 64 bits con umbral `Hamming > 10` sobre las 3.103 imágenes públicas de desarrollo. No se usaron filas de `REAL_COLON` (`CC BY-NC-SA 4.0`). No se menciona en la información disponible el uso de RLHF, DPO ni datos sintéticos.

## Capacidades

- Visual question answering biomédico de respuesta abierta en formato JSON del desafío MMBU (Pass 1).
- Predicción independiente de campos de metadatos de imagen biomédica (Pass 2).
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`).
- Conversación multimodal multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de razonamiento y generación de texto heredada del modelo base Qwen3.5-9B (no detallada en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles en la información proporcionada.

## Casos de uso

- Investigación en adaptación de dominio biomédico: el checkpoint sirve como referencia reproducible para estudiar cómo el ajuste fino con currículo 80/20 y fusión WiSE-FT afecta al rendimiento de un VLM de 9,4 B en tareas médicas, con firewall de contaminación documentado.
- Evaluación comparativa de VLM en imagen médica: permite medir la brecha entre un modelo generalista (Qwen3.5-9B) y su versión adaptada en preguntas abiertas sobre radiología, patología y otras modalidades, usando el harness `mmbu_eval.yaml` incluido en el repositorio.
- Extracción estructurada de metadatos de imagen biomédica: el modo Pass 2 predice campos de metadatos de forma independiente, útil para construir pipelines de catalogación y anotación de datasets de investigación.
- Generación de descripciones y respuestas abiertas sobre imágenes médicas en entornos de laboratorio: el modelo responde a preguntas abiertas en el formato JSON del desafío, adecuado para prototipos de asistentes de anotación en investigación.
- Estudio de metodologías anti-contaminación: el uso de SHA-256 y dHash perceptual (`Hamming > 10`) sobre 3.103 imágenes públicas de desarrollo lo convierte en un ejemplo práctico para diseñar protocolos de evaluación limpios en benchmarks médicos.
- Base para experimentos de destilación o cuantización: al ser un checkpoint `bfloat16` de 9,4 B con `trust_remote_code=False`, puede cargarse con `transformers` y servir de punto de partida para probar cuantización o despliegue en entornos de investigación con GPU únicas.
- Análisis de sesgos y robustez en VLM médicos: el checkpoint permite comparar respuestas del modelo adaptado frente al base en subconjuntos de imágenes por modalidad y origen, siempre en contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que, conforme a la Regla 14 del MMBU Challenge (Anti-Collusion), las puntuaciones agregadas del conjunto de desarrollo y los análisis se retienen de la model card pública hasta el cierre de envíos después del 31 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 18,8 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más overhead de activaciones, caché KV y procesador de imagen; en la práctica se recomienda al menos 24 GB para una GPU única.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última con margen ajustado en `bfloat16`).
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB en `bfloat16` con cuidado en la longitud de contexto; en GPUs de 16 GB requeriría cuantización, no documentada en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo oficial en la model card); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Tamaño del repositorio: 37,7 GB, lo que incluye pesos y ficheros auxiliares de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B MMBU Track 2 (este) | 9,41 B | No disponible | CC BY-SA 4.0 (pesos adaptados) + Apache 2.0 (base) | Finetune biomédico para MMBU Track 2; solo inglés |
| Qwen/Qwen3.5-9B (base) | 9,41 B | No disponible | Apache 2.0 | Modelo generalista sin adaptación biomédica; base de este checkpoint |
| Otros VLM biomédicos de ~9 B | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa con alternativas de la misma categoría (VLM biomédicos de tamaño similar) no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base Qwen/Qwen3.5-9B, del que este checkpoint hereda arquitectura y recuento de parámetros, diferenciándose por la adaptación al dominio médico y por la licencia resultante (`cc-by-sa-4.0`).

## Limitaciones y advertencias

- Uso clínico prohibido: el autor advierte explícitamente que no debe usarse para leer, clasificar, diagnosticar ni interpretar imágenes médicas en atención al paciente. Es un envío de investigación a un benchmark.
- Licencia: los pesos adaptados se distribuyen bajo `cc-by-sa-4.0` (no Apache 2.0 como el base) porque cuatro fuentes públicas de imagen biomédica (IXI y tres tareas de Medical Segmentation Decathlon) tienen términos `CC BY-SA`. Esto impone obligaciones de atribución y share-alike en usos derivados.
- Idioma: solo inglés según los metadatos; el rendimiento en castellano no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre 66 datasets públicos de imagen biomédica, es esperable sesgo hacia las modalidades y poblaciones sobrerrepresentadas en esas fuentes, aunque no se cuantifica.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de VQA médico el riesgo de respuestas plausibles pero incorrectas es relevante y debe asumirse.
- Longitud de contexto: no disponible, lo que impide garantizar el comportamiento en conversaciones largas o imágenes de alta resolución.
- Resultados de evaluación retenidos: las puntuaciones del conjunto de desarrollo no se publican hasta después del 31 de diciembre de 2026 por la Regla 14 del desafío, por lo que no hay evidencia pública de rendimiento.
- Orientado a un formato concreto: el modelo está ajustado para los formatos JSON de Pass 1 y Pass 2 del MMBU Challenge; su comportamiento fuera de ese esquema de prompts no está documentado.
- Sin código personalizado: `trust_remote_code=False`, lo que simplifica la carga pero también implica que cualquier capacidad específica del ajuste depende del prompt y del procesador estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaindanaharper/qwen3.5-9b-mmbu-track2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conjunto de evaluación público del desafío (referenciado en la model card): `mmbu/mmbu-public`
- Ficheros de evaluación incluidos en el repositorio: `mmbu_eval.yaml` y `MMBU_EVAL.md` (en la raíz del repositorio de Hugging Face)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
