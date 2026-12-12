# RuiqiLuo/Nectar-410M

## Resumen

Nectar-410M es un modelo de generación de texto especializado en poesía, desarrollado por RuiqiLuo. Se trata de un ajuste fino completo (SFT) de EleutherAI/pythia-410m, un transformer decoder-only de tipo GPT-NeoX con 405 millones de parámetros, entrenado para escribir poemas cortos sobre cualquier palabra temática en verso libre o en formas concretas (haiku, cuartetos con rima, pareados, soneto). El modelo resuelve un problema muy acotado: la generación de poesía estructurada a partir de una única palabra o una petición en lenguaje natural, una tarea en la que los modelos base pequeños fracasan estrepitosamente.

La relevancia del modelo es doble. Por un lado, demuestra que la destilación de un profesor grande (Qwen 27B) hacia un alumno de 410M puede producir un generador de poesía funcional con un coste de inferencia mínimo. Por otro, publica el dataset de destilación (Nectar-Poems, 52.988 poemas) y el pipeline de generación, lo que lo convierte en un caso de estudio reproducible de destilación de datos sintéticos para una tarea creativa concreta.

El contexto de entrenamiento no está documentado de forma explícita en la model card; el modelo hereda la arquitectura y el tokenizador de Pythia-410M. Su ámbito es exclusivamente el inglés y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), base EleutherAI/pythia-410m |
| Parametros totales | 405.334.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Pythia-410M) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Pythia-410M: un transformer decoder-only con atención causal, normalización previa a la atención y al MLP, y embeddings rotatorios, tal como define la familia GPT-NeoX. El ajuste fino es completo (todos los parámetros), no LoRA ni adaptadores, durante 2 épocas, con la función de pérdida calculada únicamente sobre el poema generado y no sobre el prompt.

Los datos de entrenamiento se construyeron en tres fases. Primero se seleccionaron 9.034 sustantivos de 9 categorías de WordNet (sentimiento, animal, planta, cuerpo, comida, objeto, fenómeno, tiempo y lugar), reservando un 15% para test. Después, el profesor Qwen 27B generó 6 poemas por tema (2 en verso libre y uno por cada forma: haiku, cuartetos con rima, pareados y soneto) con tono aleatorio, produciendo 54.204 poemas de los que un filtro por reglas conservó 52.988. Finalmente, cada ejemplo se presentó con una de 19 formulaciones de prompt distintas, remuestreadas en cada época, y se reservaron 4 formulaciones adicionales solo para evaluación. No se documenta uso de RLHF ni DPO en esta variante de 410M (la variante 1.4B sí incorpora una fase GRPO).

## Capacidades

- Generación de poemas cortos en verso libre a partir de una palabra temática.
- Generación en formas poéticas estructuradas: haiku, cuartetos con rima, pareados y soneto.
- Aceptación de prompts en lenguaje natural ("Could you write me a poem about rain?") además del formato `Topic: … / Form: …`.
- Control del número de líneas y de la disposición en estrofas según la forma solicitada.
- Generación en inglés exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- No se documentan capacidades multilingües.

## Casos de uso

- Generación de contenido poético para blogs o boletines: dado un término (por ejemplo, "winter"), el modelo produce un poema breve en la forma elegida, lo que permite automatizar secciones creativas con una sola llamada y sin infraestructura de GPU dedicada.
- Prototipado de aplicaciones creativas: al pesar menos de 1 GB en safetensors y caber en CPU, sirve para validar interfaces de generación poética antes de invertir en modelos mayores como Nectar-1.4B.
- Docencia e investigación sobre destilación: el par modelo-dataset permite reproducir experimentos de destilación de datos sintéticos para tareas creativas con un coste computacional bajo.
- Generación de haikus y formas fijas para tarjetas, calendarios o aplicaciones de escritorio: la forma haiku impone un número de líneas que el modelo respeta en el 80% de los casos según la evaluación del autor, suficiente para flujos con revisión humana.
- Filtrado y aumento de datasets poéticos: el modelo puede generar variantes de un tema para ampliar corpus de entrenamiento o evaluación, dado que el dataset original y el generador son públicos.
- Demostraciones educativas de ajuste fino: al estar construido sobre Pythia-410M, cuyos checkpoints intermedios son públicos, permite ilustrar el efecto del SFT sobre un modelo base en un dominio concreto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.355 temas retenidos que el modelo nunca vio en entrenamiento:

| Modelo | Termina el poema | Numero de lineas segun forma | Puntuacion de rima |
|---|---:|---:|---:|
| Pythia-1.4B (sin entrenar) | 25% | 26% | 0.01 |
| Nectar-410M (SFT) | 100% | 80% | 0.03 |
| Nectar-1.4B (solo SFT) | 100% | 89% | 0.02 |
| Nectar-1.4B (SFT + GRPO) | 100% | 99% | 0.02 |
| Profesor (Qwen 27B) | no disponible | 100% | 0.67 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB de pesos más overhead de activaciones y caché KV; en la práctica cabe en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits el modelo ocupa del orden de 400 MB o 200 MB respectivamente, aunque el autor no publica recetas de cuantización específicas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs de portátil; también es viable en CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU consumer; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `pipeline("text-generation")`, el helper `nectar.py` del autor, y herramientas estándar compatibles con safetensors como vLLM o TGI (no verificadas explícitamente por el autor). llama.cpp y Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nectar-410M | 405 M | no disponible | Poesia por SFT sobre Pythia-410M | Apache 2.0 | Hugging Face |
| Nectar-1.4B | no disponible en la informacion | no disponible | Poesia por SFT + GRPO sobre Pythia-1.4B | no disponible en la informacion | Hugging Face |
| Pythia-410M (base) | 410 M | no disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Qwen 27B (profesor) | 27 B (aproximado) | no disponible | Profesor generador de poemas | no disponible en la informacion | no disponible en la informacion |

La comparación relevante es interna a la familia Nectar: el 1.4B con GRPO alcanza un 99% de ajuste al número de líneas frente al 80% del 410M, a costa de un tamaño aproximadamente 3,5 veces mayor. Frente a Pythia-410M sin ajustar, la mejora en finalización de poema (25% a 100%) y en ajuste de forma (26% a 80%) es el dato diferencial del modelo.

## Limitaciones y advertencias

- No ha aprendido a rimar: la puntuación de rima es 0,03 frente a 0,67 del profesor, por lo que las formas "rhymed_quatrains", "couplets" y "sonnet" solo respetan la estructura de líneas, no la rima.
- Suele escribir alrededor del tema sin nombrarlo explícitamente.
- Solo inglés; no hay soporte multilingüe documentado.
- Los poemas son texto generado y pueden resultar extraños o incorrectos factualmente.
- El ajuste al número de líneas es del 80%, por lo que una de cada cinco generaciones no respeta la forma solicitada.
- No se documentan sesgos específicos, pero al derivar de Pythia-410M y de poemas sintéticos de un profesor, puede heredar sesgos de ambos; no hay evaluación al respecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para producción de alta fiabilidad sin revisión humana.
- Los pesos se guardaron con transformers 5; versiones anteriores pueden fallar al cargar y requieren actualizar la librería.
- No hay datos publicados de latencia, throughput ni comportamiento en cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuiqiLuo/Nectar-410M
- Modelo mayor Nectar-1.4B: https://huggingface.co/RuiqiLuo/Nectar-1.4B
- Dataset Nectar-Poems: https://huggingface.co/datasets/RuiqiLuo/Nectar-Poems
- Repositorio GitHub del proyecto: https://github.com/RuiqiLuo/Nectar
- Notebook de demostración en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/RuiqiLuo/Nectar-1.4B/blob/main/Nectar_demo.ipynb
- Modelo base Pythia-410M: https://huggingface.co/EleutherAI/pythia-410m
