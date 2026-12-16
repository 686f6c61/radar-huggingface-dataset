# viswamaicoe/Pictor-27B-4bit

## Resumen

Pictor-27B-4bit es una cuantización a 4 bits del modelo Pictor-27B, desarrollado por CodeImageGen y cuantizado por el usuario viswamaicoe. Pictor-27B es un modelo de generación de imágenes basado en código: en lugar de producir píxeles directamente, genera un programa JavaScript que, al ejecutarse en un navegador headless (Chrome), renderiza la imagen descrita por el prompt. El modelo base deriva de Qwen3.8-27B y ha sido ajustado específicamente para esta tarea de generación de imágenes mediante código.

La relevancia de esta versión cuantizada radica en que reduce el peso de los pesos de aproximadamente 50 GiB (fp16) a 16,7 GiB, permitiendo su despliegue en una única máquina pequeña como una DGX Spark. El modelo se sirve con vLLM usando sus kernels Marlin, con un rendimiento medido de unos 12 tokens de salida por segundo para una imagen y entre 70 y 140 tokens por segundo con 16 imágenes simultáneas.

El modelo se acompaña de una librería de herramientas (pictor-toolkit) que proporciona 146 objetos predefinidos dibujados por el propio modelo y un sistema de composición de escenas, lo que mejora significativamente las métricas de evaluación en prompts compuestos por objetos de la librería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal (linear-attention) y 64 capas decodificadoras; derivado de Qwen3.8-27B |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 14.336 tokens (max_model_len configurado en vLLM) |
| Tipos de cuantizacion | GPTQ 4-bit, simétrico, redondeo al más cercano, grupos de 128, sin datos de calibración |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de checkpoint GPTQ) |

## Arquitectura y entrenamiento

Pictor-27B-4bit es una cuantización post-entrenamiento del modelo Pictor-27B, que a su vez deriva de Qwen3.8-27B. La arquitectura subyacente es un transformer de 64 capas decodificadoras que combina mecanismos de atención estándar con capas de atención lineal. El modelo está especializado en generar programas JavaScript que renderizan imágenes vectoriales en un elemento DOM de 512x512 píxeles mediante una función `async function render(stage)`.

La cuantización se realizó mediante GPTQ con redondeo al más cercano, simétrico, a 4 bits con grupos de 128 y sin datos de calibración. Se cuantizaron las proyecciones de atención, atención lineal y MLP de las 64 capas decodificadoras, mientras que los embeddings, la cabeza de salida, las normalizaciones y los pequeños parámetros de atención lineal se mantuvieron en fp16. La cabeza MTP opcional del modelo original (para decodificación especulativa) no está incluida en esta versión cuantizada. El script de cuantización está disponible en el repositorio pictor-toolkit.

El entrenamiento del modelo base Pictor-27B se describe en el artículo "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (arXiv:2612.02434). No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

## Capacidades

- Generación de imágenes mediante código: produce programas JavaScript que renderizan ilustraciones vectoriales en un navegador headless.
- Generación de código: escribe JavaScript funcional que define una función `render(stage)` para construir imágenes en un DOM de 512x512.
- Razonamiento visual: interpreta descripciones textuales y las traduce a instrucciones de dibujo procedural.
- Tool calling / function calling: no disponible explícitamente, pero el modelo se integra con la librería pictor-toolkit que proporciona 146 objetos predefinidos y un sistema de composición de escenas.
- Capacidades multilingües: no disponible.
- Modo de pensamiento: el chat template soporta la opción `enable_thinking=False` (etiquetas think).
- Generación de imágenes vectoriales estilo ilustración (no fotorrealistas).

## Casos de uso

- Generación de ilustraciones vectoriales para documentación técnica: el modelo puede producir diagramas e ilustraciones sencillas a partir de descripciones textuales, renderizadas como SVG o canvas en el navegador, adecuado para documentación de proyectos open source.
- Creación de assets para prototipado web: genera código JavaScript que dibuja elementos gráficos directamente en el DOM, útil para prototipos rápidos sin depender de servicios externos de generación de imágenes.
- Automatización de contenido visual en pipelines: con la librería pictor-toolkit, el modelo puede generar escenas compuestas a partir de 146 objetos predefinidos, reduciendo el número de tokens por imagen de ~4.000 a ~450 y el tiempo de renderizado de ~26 s a ~7 s con 16 imágenes simultáneas.
- Generación de imágenes en entornos con restricciones de privacidad: al ejecutarse localmente con vLLM y renderizarse en Chrome headless, no requiere enviar prompts a servicios externos de text-to-image.
- Investigación en generación de imágenes basada en código: el modelo sirve como baseline para estudiar la generación procedural de imágenes mediante programas, con métricas GenEval2 disponibles.
- Evaluación de cuantización: esta versión 4-bit permite comparar el rendimiento de Pictor-27B en hardware limitado (DGX Spark) frente a los pesos fp16, con métricas GenEval2 GM de 44,6 a 49,0 frente a 49,5 del modelo fp16 en el conjunto completo de 800 prompts.
- Generación de escenas con objetos de la librería: para prompts compuestos por objetos del toolkit, el modelo alcanza un GenEval2 GM de 68,3 frente a 58,6 sin el toolkit.

## Benchmarks y rendimiento

| Metrica | Modelo solo | Con toolkit |
|---|---|---|
| GenEval2 GM (cuarto held-out de 800 prompts) | 44,6 | 66,8 (+22,2; IC 95% +15,9 a +28,6) |
| GenEval2-style prompts sobre objetos de la librería | 58,6 | 68,3 (+9,7; IC 95% +2,8 a +16,7) |
| Prompts que terminan en imagen | 193 y 195 de 200 | 200 y 200 |
| Tokens de salida por imagen | 4.054 y 3.716 | 450 y 492 |
| Tiempo por imagen, 16 simultáneas | ~26 s | ~7 s |

Referencia: el artículo reporta GenEval2 GM de 49,5 para los pesos fp16 en los 800 prompts completos. Esta versión cuantizada obtiene entre 44,6 y 49,0 en cuartos de 200 prompts, una muestra por prompt. No se realizó una comparación completa de benchmarks contra los pesos fp16.

## Requisitos de hardware

- VRAM estimada: 16,7 GiB para los pesos cuantizados a 4 bits (frente a ~50 GiB en fp16).
- GPU recomendadas: DGX Spark (probado y medido); cualquier GPU con al menos ~18-20 GiB de VRAM efectiva para pesos más overhead de contexto.
- Cabe en consumer GPU: sí, en GPUs con 24 GiB o más (RTX 4090, RTX 3090) para inferencia con contexto moderado; el modelo fue probado en DGX Spark.
- Opciones de despliegue: vLLM 0.27.1 con torch 2.13 (probado, usando kernels Marlin); el pipeline pictor-toolkit usa Chrome headless para renderizar las imágenes generadas.
- Latencia y throughput: ~12 tokens de salida por segundo para una imagen; 70-140 tokens por segundo con 16 imágenes simultáneas en DGX Spark. Tiempo por imagen: ~26 s (solo modelo) o ~7 s (con toolkit) con 16 imágenes simultáneas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-4bit | 27B (4-bit) | 14.336 | Generación de imágenes por código JS | Apache-2.0 | Hugging Face |
| Pictor-27B (fp16) | 27B | 14.336 | Generación de imágenes por código JS | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | Modelo de texto general | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de text-to-image tradicionales (como Stable Diffusion o Flux) en la información proporcionada, ya que Pictor-27B opera en un paradigma distinto (generación de código en lugar de difusión).

## Limitaciones y advertencias

- Las imágenes generadas son ilustraciones vectoriales, no fotografías; el modelo no produce fotorrealismo.
- La mejora con el toolkit se demuestra en prompts compuestos por objetos de la librería; en escenas de forma libre no se ha demostrado que el toolkit sea mejor que el modelo solo.
- La cuantización a 4 bits puede degradar la calidad respecto a los pesos fp16; no se realizó una comparación completa de benchmarks contra fp16.
- La cabeza MTP opcional para decodificación especulativa no está incluida en esta versión.
- No se dispone de información sobre sesgos conocidos ni sobre el riesgo de alucinación específico de este modelo.
- No se dispone de información sobre idiomas soportados más allá de lo indicado en la model card.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una versión modificada de Pictor-27B y Qwen3.8-27B; deben respetarse las atribuciones correspondientes.
- El modelo requiere un renderizador (Chrome headless) y la librería pictor-toolkit para producir imágenes finales; el modelo por sí solo genera código JavaScript.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/viswamaicoe/Pictor-27B-4bit
- Modelo base Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Repositorio pictor-toolkit: https://github.com/trulm-research/pictor-toolkit
- Script de cuantización: https://github.com/trulm-research/pictor-toolkit/blob/main/quantize_int4.py
- Artículo (arXiv): arXiv:2612.02434 — "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards"
