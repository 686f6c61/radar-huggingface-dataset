# ThinkMorph/ThinkMorph-SSL

## Resumen

ThinkMorph-SSL-Base es un modelo multimodal any-to-any obtenido por fine-tuning de BAGEL-7B-MoT (ByteDance-Seed) mediante tareas pretext auto-supervisadas de razonamiento intercalado. Lo desarrolla el equipo ThinkMorph y se publica bajo licencia Apache 2.0. Su particularidad es que no se entrena con pares pregunta-respuesta, sino con un objetivo de reconstruccion: dada una imagen corrupta, el modelo describe la imagen, genera una version restaurada y describe el resultado, encadenando texto e imagen en un mismo flujo generativo.

El modelo hereda la arquitectura Mixture-of-Transformers (MoT) de BAGEL-7B-MoT, con unos 7.000 millones de parametros totales y un diseno que combina un transformer experto en comprension (procesamiento de texto e imagen de entrada) y otro en generacion (produccion de texto e imagenes). La ventana de contexto, los idiomas y los detalles de cuantizacion no se detallan en la informacion disponible.

Es relevante ahora porque propone una via de escalado del razonamiento multimodal intercalado sin depender de anotaciones humanas: el dataset Pretext-270K (270.000 ejemplos) genera senales de entrenamiento a partir de corrupciones de imagen. Este checkpoint es la base sobre la que se construye ThinkMorph-SSL-Instruct, la variante afinada para instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal, heredada de BAGEL-7B-MoT |
| Parametros totales | 7B (aproximado, segun el nombre del modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout identico a BAGEL-7B-MoT; repo de 29,5 GB) |

## Arquitectura y entrenamiento

ThinkMorph-SSL-Base parte de BAGEL-7B-MoT, un modelo any-to-any basado en Mixture-of-Transformers que separa el procesamiento multimodal en expertos especializados y emplea un esquema de mezcla de expertos a nivel de bloque. El fine-tuning se realiza sobre el dataset Pretext-270K, compuesto por tareas pretext auto-supervisadas: a partir de una imagen corrupta, el modelo aprende a describirla, generar la restauracion y describir el resultado restaurado. El entrenamiento no incluye preguntas ni respuestas supervisadas, lo que lo convierte en una etapa de preentrenamiento intermedio orientada a razonamiento multimodal intercalado.

La salida sigue un patron intercalado texto-imagen-texto: primero un bloque de razonamiento delimitado por etiquetas think, despues una imagen generada y de nuevo un bloque de razonamiento con etiquetas think. El modelo se entreno con el mismo system prompt que ThinkMorph-SSL-Instruct. No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal intercalado (texto e imagen en secuencia).
- Comprension de imagenes: descripcion de contenido visual, incluidas imagenes degradadas o corruptas.
- Generacion de imagenes: restauracion de imagenes corruptas como tarea pretext principal.
- Razonamiento de varios pasos con cadenas de pensamiento explicitas mediante etiquetas think.
- Capacidad any-to-any: entrada y salida en multiples modalidades (texto e imagen).
- No soporta de forma nativa tool calling ni function calling segun la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Restauracion y mejora de imagenes: el modelo esta entrenado especificamente para describir una imagen corrupta, generar una version restaurada y describir el resultado, por lo que puede emplearse en pipelines de recuperacion de fotografia antigua o imagenes con ruido.
- Investigacion en razonamiento multimodal intercalado: sirve como punto de partida para experimentos sobre cadenas de pensamiento que alternan texto e imagen, gracias a su formato de salida con etiquetas think.
- Generacion de datos sinteticos multimodales: puede producir pares imagen-descripcion intercalados que alimenten otros entrenamientos o evaluaciones.
- Fine-tuning posterior para tareas de instruccion: es la base de ThinkMorph-SSL-Instruct, por lo que es adecuado como checkpoint inicial para adaptaciones supervisadas.
- Analisis de calidad de imagen: la descripcion de imagenes degradadas y su restauracion permiten evaluar de forma cualitativa el tipo de corrupcion presente.
- Prototipado de asistentes visuales: util en entornos de investigacion para explorar interacciones any-to-any donde el modelo describe, genera y vuelve a describir contenido visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 14-16 GB solo para pesos, mas memoria para activaciones y cache, por lo que se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) puede ser suficiente en bf16 con cuidado en la gestion de memoria.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, cuyos formatos no se detallan en la informacion disponible.
- Opciones de despliegue: el modelo carga con el codigo oficial de BAGEL (github.com/ByteDance-Seed/Bagel); no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkMorph-SSL-Base | ~7B | no disponible | texto e imagen (any-to-any) | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT | 7B | no disponible | texto e imagen (any-to-any) | no disponible en esta ficha | Hugging Face |
| ThinkMorph-SSL-Instruct | ~7B | no disponible | texto e imagen (any-to-any) | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El modelo se entrena sin preguntas ni respuestas: no esta disenado para responder instrucciones directamente, sino como checkpoint base para fine-tuning posterior.
- Riesgo de alucinacion en descripciones de imagenes y en la generacion de restauraciones que no correspondan fielmente al contenido original.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no especificados; el comportamiento multilingue es incierto.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues con entradas largas.
- Requiere el codigo especifico de BAGEL para cargar los pesos; la integracion con frameworks de inferencia habituales no esta confirmada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base BAGEL-7B-MoT puede tener condiciones adicionales que conviene revisar antes de produccion.
- No apto para uso directo en produccion sin una etapa de instruccion o alineamiento adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThinkMorph/ThinkMorph-SSL
- Paper (arXiv): https://arxiv.org/abs/2611.32183
- Codigo en GitHub: https://github.com/ThinkMorph/ThinkMorph-SSL
- Pagina del proyecto: https://thinkmorph.github.io/ssl/
- Dataset Pretext-270K: https://huggingface.co/datasets/ThinkMorph/Pretext-270K
- Modelo ThinkMorph-SSL-Instruct: https://huggingface.co/ThinkMorph/ThinkMorph-SSL-Instruct
- Modelo base BAGEL-7B-MoT: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Codigo de BAGEL: https://github.com/ByteDance-Seed/Bagel
