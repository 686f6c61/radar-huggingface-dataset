# wangchong123321/HARP-Math-Qwen3-8B-SFT

## Resumen

HARP-Math-Qwen3-8B-SFT es un ajuste fino supervisado (SFT) del modelo base Qwen3-8B-Base, desarrollado en el marco del proyecto HARP-Math. Su propósito no es el de un solucionador matemático genérico, sino el de un generador de problemas de matemáticas de bachillerato chino bajo restricciones explícitas: el modelo recibe cuatro condiciones (punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH) y produce un enunciado completo con enunciado, resolución y respuesta final. Está publicado por el usuario wangchong123321 y su repositorio espejo en ModelScope es `tjnu_edu_community/harp-math-sft-8B`.

El modelo parte de la arquitectura transformer densa de Qwen3 con 8.190.735.360 parámetros (aproximadamente 8,2 mil millones), pesos en bf16 y una ventana de contexto de entrenamiento de 4.096 tokens. Se ha entrenado con LoRA de rango 16 sobre las proyecciones q, k, v y o, en cuantización 4-bit NF4, y posteriormente se han fusionado los adaptadores en un checkpoint completo en bf16 listo para cargar con transformers.

La relevancia de esta ficha es acotada pero concreta: se trata de un modelo especializado, con licencia Apache 2.0, pensado para pipelines de generación automática de ejercicios matemáticos en chino, no para uso conversacional general ni para resolución de problemas en otros idiomas. Su interés técnico está en el pipeline de datos y en el formato de salida estructurado, más que en un rendimiento de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajuste fino con LoRA fusionado |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (cutoff de entrenamiento) |
| Tipos de cuantización | Pesos publicados en bf16; entrenamiento en 4-bit NF4; cuantizaciones GGUF/AWQ/GPTQ no publicadas en el repo |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint Qwen3-8B-Base, un transformer denso de tipo decoder-only. El entrenamiento se realizó con LoRA de rango 16 y alpha 32 aplicado únicamente a las proyecciones de atención q_proj, k_proj, v_proj y o_proj, sobre una base cuantizada en 4-bit NF4. La configuración reportada incluye learning rate 1e-5 con scheduler cosine, warmup del 5 %, una sola época, batch por dispositivo de 1 con acumulación de gradiente de 16, precisión bf16 y cutoff de 4.096 tokens. Tras el entrenamiento, los adaptadores se fusionaron en un checkpoint completo en bf16.

El conjunto de datos de SFT consta de 25.021 ejemplos del corpus mixto HARP-Math: 12.510 de generación de problemas y 12.511 de resolución de problemas, con un conjunto de validación de 2.110 ejemplos. El formato es ShareGPT (`messages`). La selección de preferencias del pipeline original se apoyó en un juez basado en qwen-plus con siete dimensiones de evaluación, lo que introduce ruido de etiquetado reconocido por el propio autor. No se documenta una fase de RLHF ni de DPO en este repositorio; el autor remite a una variante DPO separada (`HARP-Math-Qwen3-8B-DPO`).

## Capacidades

- Generación de problemas de matemáticas de bachillerato chino a partir de cuatro restricciones: punto de conocimiento, dificultad, competencia matemática y categoría de tarea MATH.
- Producción de salida estructurada en tres bloques (enunciado, resolución y respuesta) terminada con el marcador `【命题结束】`.
- Resolución de problemas matemáticos dentro del mismo dominio, ya que el corpus de SFT incluye aproximadamente la mitad de ejemplos de resolución.
- Conversación multi-turno mediante la plantilla de chat de Qwen.
- Generación de texto en chino; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Generación automática de bancos de ejercicios: dado un punto de conocimiento y un nivel de dificultad, el modelo produce un problema nuevo con resolución y respuesta, adecuado para alimentar plataformas de práctica adaptativa en chino.
- Creación de material de evaluación por competencias: permite solicitar problemas etiquetados por competencia matemática y categoría MATH, lo que facilita construir tests alineados con un currículo concreto.
- Aumento de datos para entrenamiento: los problemas generados con resolución pueden servir como corpus sintético para ajustar otros modelos matemáticos, siempre con revisión humana por el ruido del juez de preferencias.
- Asistencia a docentes en la preparación de deberes: el profesor especifica la restricción didáctica y obtiene un enunciado con solución paso a paso que puede editar antes de publicarlo.
- Generación de variantes de un problema existente: reformular un ejercicio cambiando dificultad o competencia manteniendo el punto de conocimiento, útil para crear series progresivas.
- Prototipado de pipelines de evaluación matemática: el formato de salida delimitado por `【命题结束】` simplifica el parseo automático en scripts de validación y control de calidad.
- Investigación sobre generación condicionada: como checkpoint de referencia para estudiar cómo el condicionamiento por múltiples atributos afecta a la calidad y diversidad de los problemas generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para inferencia cómoda con contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4,5-5 GB de pesos, aunque el repositorio no publica pesos pre-cuantizados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bf16; RTX 3090/4090 y GPUs de 16 GB en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantización, siempre que se generen las cuantizaciones a partir del checkpoint bf16.
- Opciones de despliegue: transformers (ruta oficial documentada), text-generation-inference (el repo declara compatibilidad con endpoints), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT | 8,19 B | 4.096 | Generación de problemas de matemáticas en chino | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3-8B-Base | ~8 B | no disponible en la información | Modelo base generalista multilingüe | Apache 2.0 | Hugging Face |
| HARP-Math-Qwen3-8B-DPO | ~8 B | no disponible en la información | Variante con preferencia DPO del mismo pipeline | no disponible en la información | Referenciado por el autor, no enlazado |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para generación de problemas bajo condiciones, no como solucionador matemático general; su uso fuera de ese dominio producirá resultados de calidad inferior.
- Solo declara soporte de chino; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- El pipeline de selección de preferencias depende de un juez basado en qwen-plus con siete dimensiones, y el propio autor advierte de ruido en las etiquetas, lo que puede propagarse a los problemas generados.
- Riesgo de alucinación en las resoluciones y respuestas: los problemas generados deben validarse antes de su uso en producción educativa.
- El cutoff de entrenamiento es de 4.096 tokens, por lo que contextos más largos no están cubiertos por el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre la corrección matemática del contenido generado.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria del checkpoint.
- No se publican pesos cuantizados ni resultados de evaluación reproducibles; cualquier despliegue en producción requiere una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset del proyecto (1.501 pares de preferencia y puntuaciones de 5 candidatos en siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio espejo en ModelScope: `tjnu_edu_community/harp-math-sft-8B` (referenciado en la model card, sin URL directa)
- Variante DPO: `HARP-Math-Qwen3-8B-DPO` (referenciada en la model card, sin URL directa)
