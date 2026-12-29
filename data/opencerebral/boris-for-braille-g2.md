# opencerebral/Boris-For-Braille-G2

## Resumen

Boris-For-Braille-G2 es un modelo de lenguaje causal de 144 millones de parámetros especializado en braille inglés unificado (UEB) de grado 2, es decir, braille contractado. Lo desarrolla OpenCerebral y parte de su modelo base Boris-2, del que hereda toda la arquitectura y cuyo vocabulario se reasigna al conjunto de cadenas de braille grado 2 canónicas generadas con `liblouis` (`en-ueb-g2.ctb`).

El problema que aborda es la falta de modelos nativos para braille contractado: el braille de grado 2 emplea contracciones y indicadores de prefijo que un modelo entrenado solo con texto UTF-8 en inglés no representa de forma consistente. La conversión se realiza en dos fases: una edición de pesos en cero pasos, que mapea 32.049 de los 32.768 tokens de Boris-2 a sus cadenas de braille grado 2 y trasplanta 110 embeddings de contracciones y celdas, y un ajuste fino posterior de unos 15 millones de tokens en una única RTX 3060.

Es relevante porque demuestra que la edición de pesos sobre un modelo pequeño puede adaptar el vocabulario a un sistema de escritura especializado con un coste computacional mínimo: la media de cuatro tareas en grado 2 pasa de 34,25 a 50,35, el 93,8 % del techo en inglés de Boris-2. Es un modelo base: continúa texto y no sigue instrucciones ni mantiene conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), segun etiquetas del modelo; detalles internos no disponibles |
| Parametros totales | 144.192.782 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en), en braille UEB de grado 2 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Boris-For-Braille-G2 es un modelo de lenguaje causal de 144 millones de parámetros derivado de Boris-2. Todas las etiquetas del repositorio apuntan a una arquitectura transformer causal estándar, con código personalizado (`custom_code`) y una capa de n-gramas denominada Boris2NGram, aunque la model card no detalla el número de capas, la dimensión oculta ni la atención empleada.

La conversión se hizo en dos fases. La primera, sin pasos de gradiente, reasigna en el sitio 32.049 de los 32.768 tokens de Boris-2 a sus cadenas canónicas de braille grado 2 según `liblouis` (`en-ueb-g2.ctb`), conserva los 210.938 bigramas y 23.437 trigramas de Boris2NGram sin reindexar, trasplanta 110 embeddings de contracciones y celdas en `embed_tokens` y sintetiza indicadores de prefijo UEB (mayúscula, mayúscula en bloque y numeral) mediante aritmética vectorial lineal sobre 4.649 pares de palabras en minúsculas y con mayúscula inicial. Con esta edición, la media de cuatro tareas en grado 2 sube de 34,25 a 48,25. La segunda fase es un ajuste fino de 488 pasos, unos 15 millones de tokens (el 0,0075 % del preentrenamiento de Boris-2), sobre texto en prosa de ClimbMix, FineWeb-Edu y Cosmopedia traducido con `liblouis`, más texto sintético de geometría de puntos, ejecutado en una sola RTX 3060. La `val_loss` en grado 2 sobre el conjunto de validación baja de 4,3468 a 2,8560, lo que equivale a una perplejidad 4,4 veces menor. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto en braille UEB de grado 2 (contractado), continuando secuencias a nivel de celda.
- Modelado de contracciones UEB y de indicadores de prefijo (mayuscula, mayuscula en bloque, numeral).
- Razonamiento basico y respuesta a preguntas de opcion multiple evaluado en braille de grado 2 (ARC-E, ARC-C, PIQA, BrailleSwag).
- Capacidad de completar contexto en tareas de sentido comun y fisica cotidiana planteadas en braille.
- No soporta instrucciones ni conversacion: es un modelo base, no un modelo alineado para chat.
- No se documenta soporte de tool calling, function calling, modo de razonamiento, vision ni audio.
- Capacidades multilingues: solo ingles.
- Ficha tecnica con etiquetas de razonamiento: la model card no menciona etiquetas think.

## Casos de uso

- Generacion asistida de material en braille de grado 2: dado un prefijo en braille contractado, el modelo completa la secuencia con cadenas de celdas coherentes, util para predecir o autocompletar lineas en flujos de transcripcion a braille.
- Evaluacion de pipelines de traduccion a braille: el modelo sirve como linea base nativa de grado 2 frente a la que comparar conversores automaticos, con la metrica de `acc_norm` ya definida en BrailleBench.
- Investigacion en edicion de pesos y adaptacion de vocabulario: su recipe de cero pasos (mapeo de 32.049 tokens y trasplante de 110 embeddings) es reproducible y sirve de plantilla para adaptar modelos pequenos a otros sistemas de escritura o codigos especializados.
- Filtrado y puntuacion de corpus braille sinteticos: al estar ajustado en texto prosa traducido con `liblouis`, permite ordenar o descartar candidatos generados por conversores automaticos midiendo la probabilidad asignada a cada secuencia.
- Aplicaciones de accesibilidad con recursos muy limitados: con 144 millones de parametros y licencia Apache 2.0 puede ejecutarse en una GPU de consumo para dar soporte de continuacion de texto braille en herramientas locales de lectoescritura.
- Generacion de datos sinteticos de geometria de puntos: se ajusto con texto sintetico de geometria de puntos y puede emplearse para producir variantes de ejercicios de entrenamiento en grado 2.
- Investigacion en modelos de lenguaje para minusvalias visuales: base para comparar el comportamiento de modelos nativos en braille frente a modelos de ingles convertidos a posteriori.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, pesos en bfloat16, `acc_norm` normalizado por longitud de caracteres o celdas. No están verificados de forma independiente.

| Benchmark | Elementos | Boris-2 (UTF-8 G2, n=500) | G1 sobre G2 (n=500) | G2 edicion de pesos (0 pasos, completo) | G2 ajustado (`main`, completo) | Referencia Boris-2 en ingles |
|---|---:|---:|---:|---:|---:|---:|
| ARC-E-Braille | 2.376 | 27,40 | 28,80 | 51,01 | 54,29 | 59,68 |
| ARC-C-Braille | 1.172 | 22,00 | 23,20 | 30,97 | 30,03 | 31,74 |
| PIQA-Braille | 1.838 | 52,20 | 55,00 | 67,63 | 69,86 | 72,96 |
| BrailleSwag | 10.042 | 35,40 | 30,60 | 43,37 | 47,21 | 50,24 |
| Media de 4 tareas | 15.428 | 34,25 | 34,40 | 48,25 | 50,35 | 53,66 |

| Benchmark de BrailleBench | Metrica | Valor |
|---|---|---:|
| ContractionBench (grado 2, longitud emparejada) | acc_norm | 70,49 |
| DotSense (grado 2) | acc_norm | 32,06 |
| BrailleQA (grado 2) | acc_norm | 32,50 |

La model card indica ademas que la `val_loss` en grado 2 cae de 4,3468 a 2,8560 tras el ajuste fino, es decir, una perplejidad 4,4 veces menor, y que la media de cuatro tareas alcanza el 93,8 % del techo en ingles de Boris-2. En ARC-C y BrailleQA y DotSense los valores son sensiblemente bajos y en ARC-C el ajuste fino (30,03) queda por debajo de la edicion de pesos (30,97).

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 0,3 GB solo para pesos (144,2 millones de parametros), mas cache KV y activaciones; el repo ocupa 1,2 GB, lo que sugiere copias adicionales de checkpoint.
- Cabe holgadamente en cualquier GPU de consumo moderno, incluso en 4 GB de VRAM; el propio autor realizo el ajuste fino de 15 millones de tokens en una RTX 3060.
- GPU recomendadas: no hay requisitos especificos documentados; por tamano, cualquier RTX 3060 o superior, A10, L4, A100 o H100 sirve sin dificultad, aunque no se justifica el uso de GPU de centro de datos para inferencia.
- Opciones de despliegue: la libreria oficial es `transformers`; requiere `trust_remote_code` por el uso de `custom_code` (Boris2NGram). No se documentan soporte ni recetas para vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boris-For-Braille-G2 | 144.192.782 | No disponible | Media de 4 tareas en braille G2: 50,35 | Apache 2.0 | Hugging Face |
| Boris-2 (base) | 144 millones (segun model card) | No disponible | Media de 4 tareas en braille G2: 34,25; referencia en ingles: 53,66 | No disponible en la informacion | Hugging Face |
| Boris-For-Braille-G1 (no contractado) | No disponible | No disponible | Media de 4 tareas sobre G2: 34,40 | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversacion; usarlo como asistente requeriria ajuste adicional.
- Riesgo de alucinacion propio de un modelo de 144 millones de parametros: los resultados en ARC-C-Braille (30,03), DotSense (32,06) y BrailleQA (32,50) indican un razonamiento y una comprension limitados.
- En ARC-C-Braille el ajuste fino empeora ligeramente el resultado de la edicion de pesos (30,03 frente a 30,97), senal de degradacion potencial en esa tarea tras el entrenamiento.
- Dominio restringido a braille UEB de grado 2 en ingles: no cubre braille de grado 1 de forma nativa (existe un modelo especifico), otros idiomas ni otros codigos braille.
- La longitud de contexto no esta documentada; no debe asumirse una ventana amplia.
- Los benchmarks son declarados por el autor y estan marcados como no verificados; algunos se calcularon con subconjuntos de 500 elementos en lugar del conjunto completo.
- Licencia Apache 2.0 permisiva para uso comercial, pero exige conservar las clausulas de la licencia y las notas de atribucion.
- El repositorio no registra descargas ni likes en el momento de la consulta; el soporte de la comunidad y la mantenibilidad del codigo personalizado no estan contrastados.
- El uso particular del castellano de España es externo al modelo: unicamente procesa ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-For-Braille-G2
- Modelo base Boris-2: https://huggingface.co/opencerebral/Boris-2
- Variante de grado 1: https://huggingface.co/opencerebral/Boris-For-Braille-G1
- Dataset BrailleBench: https://huggingface.co/datasets/opencerebral/BrailleBench
- Dataset ARC-E-Braille: https://huggingface.co/datasets/opencerebral/ARC-E-Braille
- Dataset ARC-C-Braille: https://huggingface.co/datasets/opencerebral/ARC-C-Braille
- Dataset PIQA-Braille: https://huggingface.co/datasets/opencerebral/PIQA-Braille
- Dataset BrailleSwag: https://huggingface.co/datasets/opencerebral/BrailleSwag
- Organizacion en Hugging Face: https://huggingface.co/opencerebral
- Wiki del proyecto: https://wiki.kunix.org/
- Web del autor: https://oc.kunix.org/
- Licencia: https://huggingface.co/opencerebral/Boris-For-Braille-G2/blob/main/LICENSE
