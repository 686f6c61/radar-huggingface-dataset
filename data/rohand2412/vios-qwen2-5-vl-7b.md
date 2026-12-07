# rohand2412/VIOS-Qwen2.5-VL-7B

## Resumen

VIOS-Qwen2.5-VL-7B es un ajuste fino del modelo Qwen2.5-VL-7B-COT-SFT orientado al razonamiento sobre vídeo, desarrollado por Rohan Dugad, Mi Luo y Kristen Grauman (Universidad de Texas en Austin) dentro del proyecto VIOS. El modelo aplica una etapa de post-entrenamiento denominada Visually-Aware On-Policy Self-Distillation (VIOS), que mide la dependencia visual de cada token generado y concentra el entrenamiento en aquellos tokens donde el modelo infrautiliza la información del vídeo. El resultado es una mejora consistente en un conjunto amplio de benchmarks de comprensión y razonamiento de vídeo sin necesidad de recompensas externas, jueces ni modelos profesores de mayor tamaño.

Arquitectura basada en Qwen2.5-VL-7B, un transformer multimodal con codificador visual y decodificador de lenguaje, con 8.292 millones de parámetros totales y pesos en formato safetensors. El modelo está pensado para tareas video-text-to-text, incluyendo razonamiento de múltiples pasos con etiquetas think y respuesta final en etiquetas answer.

Es relevante porque demuestra que el auto-destilado on-policy con señal de dependencia visual puede mejorar el razonamiento sobre vídeo de forma sustancial (de 46,35 a 49,95 de media en 12 benchmarks) con un coste de entrenamiento muy reducido: 100 pasos sobre 8 GPUs y el dataset Video-R1-260k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): codificador visual + decodificador de lenguaje |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Video-R1/Qwen2.5-VL-7B-COT-SFT, un ajuste de Qwen2.5-VL-7B con razonamiento en cadena de pensamiento para vídeo. Sobre esa base se aplica VIOS, un esquema de auto-destilado on-policy: el profesor es una media móvil exponencial (EMA) de los propios pesos del estudiante con momento 0,99, y la señal de entrenamiento se pondera según cuánto depende cada token generado del contenido visual del vídeo. Así, el entrenamiento se focaliza en tokens donde el modelo infrautiliza el vídeo, sin recompensas externas, jueces ni profesores de mayor tamaño.

El entrenamiento usa el dataset Video-R1-260k, con 100 pasos, 64 muestras por paso (8 GPUs, 8 muestras por GPU), optimizador AdamW con learning rate 2e-6 y un rollout por muestra de hasta 768 tokens. Los pesos publicados son los del estudiante. El prompt de evaluación induce un razonamiento interno con etiquetas think y una respuesta final dentro de etiquetas answer; las respuestas solo se puntúan si aparecen dentro de dichas etiquetas.

## Capacidades

- Razonamiento sobre vídeo de múltiples pasos, con cadena de pensamiento explícita y verificación interna.
- Comprensión video-text-to-text: descripción de acciones, respuesta a preguntas de opción múltiple sobre vídeo y razonamiento temporal.
- Razonamiento espacial y de largo plazo sobre vídeo (evaluado en VSI-Bench y LongVideoBench).
- Razonamiento matemático y científico aplicado a vídeo (VideoMathQA, SciVideoBench).
- Procesamiento de imágenes y texto heredado de la base Qwen2.5-VL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think y respuesta final en etiquetas answer.

## Casos de uso

- Análisis automático de vídeo para atención al cliente: el modelo puede responder preguntas sobre grabaciones de soporte o demos de producto, razonando sobre la secuencia temporal de acciones.
- Moderación y auditoría de contenido audiovisual: clasificación de acciones y eventos en clips con justificación razonada dentro de etiquetas answer, útil para revisión humana posterior.
- Asistencia a investigación en visión por computador: generación de razonamientos detallados sobre experimentos grabados en vídeo (por ejemplo, robótica o biología) para documentación y análisis.
- Educación y tutoría: resolución de problemas de matemáticas y ciencias presentados en vídeo, con explicación paso a paso del razonamiento.
- Análisis de vídeo de vigilancia o tráfico: descripción de eventos y respuesta a preguntas sobre secuencias largas, aprovechando su rendimiento en LongVideoBench y TempCompass.
- Evaluación de sistemas de vídeo: uso como modelo de referencia para comparar pipelines de comprensión de vídeo en benchmarks como MVBench, Video-MME o MLVU.
- Generación de anotaciones razonadas para datasets de vídeo: producción de cadenas de pensamiento que pueden servir como datos de entrenamiento para otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card (puntuación media sobre 12 benchmarks: 49,95 frente a 46,35 de la base):

| Benchmark | Qwen2.5-VL-7B-COT-SFT | + VIOS |
|---|---|---|
| MVBench | 60,72 | 65,50 |
| Video-MME | 55,15 | 59,59 |
| MINERVA | 29,55 | 31,36 |
| MMVU | 59,36 | 65,76 |
| Video-MMMU | 47,22 | 47,44 |
| VideoMathQA | 23,10 | 25,48 |
| SciVideoBench | 22,40 | 24,90 |
| TempCompass | 67,25 | 72,77 |
| TVBench | 49,82 | 52,24 |
| LongVideoBench | 52,51 | 55,87 |
| MLVU | 55,70 | 62,74 |
| VSI-Bench | 33,44 | 35,73 |
| Media | 46,35 | 49,95 |

No se han publicado comparaciones con otros modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): aproximadamente 16,6 GB solo para pesos, más memoria para activaciones y caché de vídeo; se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bf16 con cuidado en la longitud de vídeo; en GPUs de 16 GB sería necesario cuantizar, aunque no se publican pesos cuantizados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con vídeos de pocos frames; en GPUs de 16 GB requiere cuantización no publicada oficialmente.
- Opciones de despliegue: transformers (probado con transformers 5.3.0), text-generation-inference (según tags del repo) y endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuración de ejemplo: 32 frames por vídeo, límites de píxeles por frame de 128×28×28 a 256×28×28, max_new_tokens=1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en 12 benchmarks de video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIOS-Qwen2.5-VL-7B | 8,29 B | no disponible | 49,95 | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-COT-SFT (base) | 8,29 B | no disponible | 46,35 | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B (original) | ~8,3 B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en razonamiento sobre vídeo; su rendimiento en tareas de texto puro o imagen no está documentado y puede degradarse respecto a la base.
- Riesgo de alucinación en descripciones de eventos no visibles o ambiguos; el razonamiento largo con etiquetas think no garantiza corrección.
- Las puntuaciones de benchmark solo son válidas si la respuesta aparece dentro de etiquetas answer; el pipeline de evaluación oficial difiere de la carga estándar con transformers, por lo que respuestas individuales pueden variar.
- No se documentan sesgos conocidos ni cobertura de idiomas; se desconoce el comportamiento fuera del inglés.
- No se publican pesos cuantizados ni datos de latencia, lo que dificulta el despliegue en producción con restricciones de memoria.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la base Qwen2.5-VL y del dataset Video-R1-260k.
- El entrenamiento es muy corto (100 pasos); mejoras en benchmarks específicos pueden no generalizar a dominios de vídeo no representados en Video-R1-260k.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohand2412/VIOS-Qwen2.5-VL-7B
- Paper: https://arxiv.org/pdf/2611.11949
- Página del proyecto: https://vision.cs.utexas.edu/projects/VIOS/
- Código y pipeline de evaluación: https://github.com/rohand2412/VIOS
- Modelo base: https://huggingface.co/Video-R1/Qwen2.5-VL-7B-COT-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/Video-R1/Video-R1-data
