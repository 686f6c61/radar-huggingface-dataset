# risorc/risorc-Bilge-9B-MLX-mixed-4-6

## Resumen

risorc-Bilge-9B-MLX-mixed-4-6 es una cuantización comunitaria no oficial del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y electrónica del consejo científico y tecnológico de Turquía). El autor de la conversión es el usuario risorc, que ha aplicado la receta de cuantización mixta 4/6 bits de mlx-lm sobre los pesos originales para hacerlos ejecutables en Apple Silicon mediante la librería MLX.

El modelo es un transformer de 9.031.693.312 parámetros (9B) con arquitectura Qwen3, tal como indican las etiquetas del repositorio. Se distribuye como un modelo de generación de texto en formato safetensors compatible con mlx-lm, con un tamaño de repositorio de 5,5 GB. Los idiomas declarados son turco (tr) e inglés (en).

Es relevante porque permite ejecutar un modelo de 9B en Macs con 16 GB de memoria unificada mediante cuantización mixta 4/6 bits, un punto de acceso práctico para desarrolladores que trabajan en hardware Apple. No obstante, se trata de un modelo base sin plantilla de chat, sin fine-tuning y sin resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/6 bits (receta `mixed_4_6` de mlx-lm); variantes 3, 4, 5, 6 y 8 bits en otros repos del autor |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 5,5 GB |
| Memoria minima | 16 GB en Mac |
| Libreria | mlx-lm 0.32.2 |
| Tokens especiales | BOS `<|im_start|>` (id 0), EOS `<|im_end|>` (id 1) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como perteneciente a la familia Qwen3 según las etiquetas del repositorio, con 9.031.693.312 parámetros totales. Se trata de un modelo base (no instruct), por lo que no dispone de plantilla de chat ni de ajuste por instrucciones: su función es la continuación de texto. No se especifican en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

Esta variante concreta no ha sido entrenada ni ajustada: únicamente se han convertido y cuantizado los pesos originales de BILGEM-AI/Bilge-9B-base mediante `mlx_lm convert -q` con la receta `mixed_4_6`, que asigna 4 o 6 bits por capa de forma selectiva para equilibrar tamaño y calidad. La model card advierte explícitamente de que la cuantización es no oficial y no está respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM.

## Capacidades

- Generación de texto por continuación: el modelo recibe texto plano y lo continúa; no mantiene formato conversacional.
- Razonamiento y conocimiento general en turco e inglés, heredado del modelo base.
- Aprendizaje en contexto mediante few-shot: la model card recomienda incluir ejemplos en el prompt para tareas de pregunta-respuesta.
- Capacidad aritmética y de resolución de problemas tipo GSM8K en turco, según la tabla de variantes (pendiente de publicación en esta variante).
- Evaluación en tareas de sentido común en turco (ARC-TR, HellaSwag-TR, PIQA-TR), pendiente de publicación.
- Ejecución local en Apple Silicon mediante MLX, con generación por tokens y control de temperatura y top-p.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de 9B en un Mac con 16 GB de memoria unificada para experimentar con generación de texto sin depender de la nube, gracias a la cuantización mixta 4/6 bits y a la integración con mlx-lm.
- Generación y autocompletado de texto en turco: redacción asistida, continuación de párrafos y expansión de borradores en aplicaciones de escritorio para usuarios turcoparlantes, aprovechando el enfoque del modelo base en ese idioma.
- Evaluación de cuantizaciones: servir como punto de comparación frente a las variantes 3, 4, 5, 6 y 8 bits del mismo autor para medir el compromiso entre tamaño, velocidad y perplejidad en turco.
- Investigación lingüística en turco: estudiar el comportamiento de un modelo base de 9B en tareas de continuación y few-shot, con la ventaja de ejecutarse íntegramente en local y sin enviar datos a terceros.
- Fine-tuning posterior en Apple Silicon: usar esta cuantización como base para experimentos de ajuste ligero con mlx-lm en entornos con recursos limitados, siempre respetando los términos de la licencia Bilge Community.
- Docencia y demostraciones: desplegar ejemplos interactivos de generación de texto en aulas o talleres con hardware Apple estándar, sin necesidad de GPUs dedicadas.
- Procesamiento por lotes de texto en local: generar continuaciones o resúmenes sobre corpus pequeños en turco e inglés en un portátil o Mac mini, con throughput moderado según la variante.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento para las distintas variantes MLX, pero los resultados de esta variante concreta (mixed-4-6) figuran como "pending" en todos los campos. Los datos disponibles de las otras variantes son los siguientes:

| Variante | Tamano (GB) | Gen tok/s (Mac mini M4, 16 GB) | Memoria pico (GB) | Benchmarks |
|---|---:|---:|---:|---|
| MLX-3bit | 3,70 | 26,3 | 4,0 | pendiente |
| MLX-4bit | 4,80 | 20,7 | 5,1 | pendiente |
| MLX-5bit | 5,80 | 17,3 | 6,3 | pendiente |
| MLX-6bit | 6,90 | 14,9 | 7,4 | pendiente |
| MLX-8bit | pendiente | pendiente | pendiente | pendiente |
| MLX-mixed-4-6 | pendiente | pendiente | pendiente | pendiente |

Las tareas previstas para la evaluación son ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR y perplejidad en turco, medidas sobre un subconjunto de 150 ítems por tarea en un Mac mini M4. La model card advierte de que estos subconjuntos no son comparables con los conjuntos completos de otros formatos. No se han publicado resultados de benchmarks para esta variante en la información disponible.

## Requisitos de hardware

- Memoria mínima: 16 GB de memoria unificada en Mac, según la model card.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), con MLX como backend.
- Cabe en GPU de consumo Apple: sí, en Mac mini M4 de 16 GB y superiores; no está pensado para GPUs NVIDIA.
- Despliegue: mlx-lm 0.32.2 o superior mediante `mlx_lm.generate` o la API de Python `mlx_lm.load` y `mlx_lm.generate`.
- Throughput: no disponible para esta variante; las variantes 4 y 6 bits del mismo autor alcanzan 20,7 y 14,9 tokens/s respectivamente en un Mac mini M4, por lo que se espera un valor intermedio.
- Memoria pico: no disponible para esta variante; las variantes 4 y 6 bits consumen 5,1 y 7,4 GB respectivamente.
- Formatos alternativos: vLLM, llama.cpp, Ollama y TGI no son compatibles con pesos MLX; para esos motores habría que usar los pesos originales en safetensors o conversiones GGUF, no disponibles en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-mixed-4-6 | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors MLX | Hugging Face |
| BILGEM-AI/Bilge-9B-base (original) | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors | Hugging Face |
| risorc-Bilge-9B-MLX-4bit | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors MLX | Hugging Face |
| risorc-Bilge-9B-MLX-6bit | 9B | no disponible | tr, en | bilge-community-1.0 | safetensors MLX | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada. Las alternativas más directas son las otras variantes de cuantización del mismo autor, que comparten arquitectura y licencia pero difieren en tamaño, velocidad y consumo de memoria.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones de forma conversacional; para tareas de pregunta-respuesta hay que usar few-shot.
- Cuantización no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Sin benchmarks publicados para esta variante: los resultados de ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR y perplejidad figuran como pendientes.
- Riesgo de alucinación inherente a un modelo base de 9B sin ajuste por instrucciones ni verificación factual.
- Sesgos no documentados: la información disponible no detalla sesgos conocidos del modelo original.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones o documentos largos sin verificar el límite real.
- Restricciones de licencia: la licencia bilge-community-1.0 es Apache-2.0 con términos adicionales de uso aceptable; es obligatorio revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial.
- Uso de marca: "Tübitak Bilge" es una marca registrada de TÜBİTAK BİLGEM y solo puede usarse para identificar el origen del modelo.
- Repetición y parámetros de muestreo: la model card advierte de que con repetition_penalty 1.1 la puntuación en GSM8K-TR cayó de 57,5 a menos de 1; para números y código debe omitirse esa penalización.
- Compatibilidad limitada: los pesos MLX no funcionan en vLLM, llama.cpp, Ollama ni TGI sin conversión adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-5bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Colección de cuantizaciones del autor: https://huggingface.co/risorc
- Dataset de benchmarks de cuantización: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Licencia Bilge: https://bilge.gov.tr/license
