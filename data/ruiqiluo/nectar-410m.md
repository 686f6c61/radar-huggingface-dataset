# RuiqiLuo/Nectar-410M

## Resumen

Nectar-410M es un modelo de generacion de texto especializado en poesia, desarrollado por RuiqiLuo. Se trata de un fine-tuning completo de EleutherAI/pythia-410m, un transformer decoder-only de arquitectura GPT-NeoX con 405 millones de parametros, entrenado para escribir poemas cortos sobre cualquier palabra tematica en ingles, en verso libre o en formas concretas (haiku, cuartetos con rima, pareados, soneto).

El modelo resuelve un problema muy acotado: la generacion de poesia breve y estructurada a partir de una sola palabra o una peticion en lenguaje natural. Su interes practico no esta en la potencia bruta, sino en la especializacion: parte de una base pequena (Pythia-410M) y se destila el comportamiento de un modelo profesor mucho mayor (Qwen 27B) mediante supervised fine-tuning sobre 52.988 poemas generados y filtrados.

Es relevante como ejemplo de destilacion de capacidades creativas hacia modelos diminutos, desplegables en CPU o en GPU de consumo. No obstante, sus propias limitaciones son notables: no ha aprendido a rimar, a menudo escribe alrededor del tema sin nombrarlo y solo funciona en ingles. Existe una variante mayor, Nectar-1.4B, que sigue mejor la forma solicitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), base EleutherAI/pythia-410m |
| Parametros totales | 405.334.016 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (guardados con transformers 5) |

## Arquitectura y entrenamiento

La arquitectura es la de Pythia-410M: un transformer decoder-only denso de tipo GPT-NeoX, con atencion causal estandar. El entrenamiento consistio en un fine-tuning completo (full fine-tuning) del modelo base durante 2 epocas, calculando la perdida unicamente sobre el poema generado, no sobre el prompt. El proceso de destilacion consto de cuatro fases: primero se seleccionaron 9.034 palabras tematicas (todos los sustantivos de 9 categorias de WordNet: sentimiento, animal, planta, cuerpo, comida, objeto, fenomeno, tiempo y lugar), con un 15% reservado para test. Despues, el profesor Qwen 27B genero 6 poemas por tema (2 en verso libre mas haiku, cuartetos rimados, pareados y soneto) con tono aleatorio, produciendo 54.204 poemas, de los que un filtro basado en reglas conservo 52.988.

Cada ejemplo de entrenamiento se presento con una de 19 formulaciones de prompt distintas (tema desnudo, formato `Topic: ... Poem:`, "Write a haiku about ...", etc.), redibujadas en cada epoca; otras 4 formulaciones se reservaron exclusivamente para test. No se documenta el uso de RLHF ni DPO en esta variante de 410M (la variante 1.4B si incorpora GRPO). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de lo descrito.

## Capacidades

- Generacion de poesia breve en ingles a partir de una palabra tematica o de una peticion en lenguaje natural.
- Soporte de cinco formas poeticas: verso libre (`free_verse`), haiku, cuartetos rimados (`rhymed_quatrains`), pareados (`couplets`) y soneto.
- Respeto de la estructura formal: recuento de lineas y estrofas segun la forma solicitada (80% de acierto en temas no vistos).
- Aceptacion de multiples formulaciones de prompt (19 variantes de entrenamiento).
- Generacion con tono aleatorio heredado del profesor.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades de vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Generacion de contenido poetico para blogs o newsletters: el modelo produce un poema corto a partir de una palabra clave, util para secciones creativas o piezas de relleno editorial donde se busca texto original y breve sin coste de inferencia elevado.
- Prototipado de aplicaciones creativas: al caber en CPU y en GPU de consumo, sirve para validar rapidamente pipelines de generacion poetica antes de migrar a modelos mayores como Nectar-1.4B.
- Educacion y demostraciones de destilacion: util como caso de estudio en cursos de NLP para ilustrar como un modelo de 405M parametros puede adquirir una capacidad concreta de un profesor de 27B.
- Generacion de haikus para tarjetas, calendarios o aplicaciones de mensajeria: la forma haiku es corta y estructurada, y el modelo la respeta en la mayoria de casos, lo que encaja en productos con limites estrictos de longitud.
- Juegos de palabras y pasatiempos: generacion de pareados o cuartetos sobre un tema dado para dinamicas de grupo, con la advertencia de que la rima no esta garantizada.
- Experimentacion academica con SFT sobre modelos Pythia: la base Pythia esta disenada para investigacion de interpretabilidad, y este fine-tuning permite estudiar como se especializa un modelo pequeno en una tarea creativa concreta.
- Generacion de texto poetico en entornos con recursos limitados: al ser un modelo de 0,8 GB, puede desplegarse en dispositivos sin GPU dedicada para demos interactivas o instalaciones locales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.355 temas retenidos que el modelo nunca vio en entrenamiento:

| Modelo | Termina el poema | Numero de lineas ajustado a la forma | Puntuacion de rima |
|---|---:|---:|---:|
| Pythia-1.4B (sin entrenamiento) | 25% | 26% | 0,01 |
| Nectar-410M (SFT) | 100% | 80% | 0,03 |
| Nectar-1.4B solo SFT | 100% | 89% | 0,02 |
| Nectar-1.4B (SFT + GRPO) | 100% | 99% | 0,02 |
| Profesor (Qwen 27B) | no disponible | 100% | 0,67 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1 GB en precision completa (fp32), en torno a 0,4-0,5 GB en fp16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor menciona una Colab T4 como opcion rapida. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1050 en adelante, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: pipeline de `transformers`, script auxiliar `nectar.py` proporcionado por el autor, y cualquier runtime compatible con safetensors y GPT-NeoX (llama.cpp y Ollama requeririan conversion a GGUF, no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Forma poetica | Rima | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nectar-410M | 405M | no disponible | 80% ajuste | 0,03 | apache-2.0 | Hugging Face |
| Nectar-1.4B (SFT + GRPO) | no disponible | no disponible | 99% ajuste | 0,02 | no disponible | Hugging Face |
| Pythia-410M (base) | 410M | 2048 tokens (estandar Pythia) | no especializado | no aplica | apache-2.0 | Hugging Face |
| Qwen 27B (profesor) | 27B | no disponible | 100% ajuste | 0,67 | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card. Nectar-1.4B es la alternativa directa del mismo autor, superior en ajuste a la forma pero sin mejora en rima (0,02 frente a 0,03). El profesor Qwen 27B supera ampliamente en rima (0,67) pero requiere recursos muy superiores.

## Limitaciones y advertencias

- No ha aprendido a rimar: la puntuacion de rima es 0,03, practicamente identica a la de un modelo sin entrenar (0,01) y muy lejos del profesor (0,67).
- A menudo escribe alrededor del tema sin nombrarlo explicitamente.
- Solo funciona en ingles; no soporta otros idiomas.
- Los poemas son texto generado y pueden resultar extranos o incorrectos.
- El ajuste a la forma es del 80% en temas no vistos, inferior al 99% de Nectar-1.4B con GRPO.
- No se documentan sesgos especificos, pero al derivar de Pythia-410M y de poemas generados por Qwen 27B, puede heredar sesgos de ambos.
- Riesgo de alucinacion presente en cualquier modelo generativo, aunque acotado por la naturaleza creativa de la tarea.
- Licencia apache-2.0, permisiva para uso comercial, pero sin garantias del autor sobre calidad o idoneidad.
- Los pesos se guardaron con transformers 5; versiones anteriores pueden fallar al cargar y requieren actualizar la libreria.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el comportamiento con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuiqiLuo/Nectar-410M
- Modelo base: https://huggingface.co/EleutherAI/pythia-410m
- Variante mayor Nectar-1.4B: https://huggingface.co/RuiqiLuo/Nectar-1.4B
- Notebook de demostracion en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/RuiqiLuo/Nectar-1.4B/blob/main/Nectar_demo.ipynb
- Script auxiliar nectar.py: https://huggingface.co/RuiqiLuo/Nectar-1.4B/resolve/main/nectar.py
