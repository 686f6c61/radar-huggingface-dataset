# txgsync/Amuse-Glummer-30B-v1-oQ4h

## Resumen
Amuse-Glummer-30B-v1-oQ4h es una conversión cuantizada en 4 bits del modelo TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino orientado a escritura creativa de Meta Muse Glimmer 1.5 30B. Lo publica el usuario txgsync en Hugging Face y no añade entrenamiento: solo cambia el formato de almacenamiento de los pesos a un esquema trellis mixto denominado oQ4h (oQh v2) para el runtime oMLX.

El modelo resuelve el problema de ejecutar un modelo de 30B con capacidades de visión y lenguaje en memoria unificada de Apple Silicon, reduciendo el peso de 55,46 GiB (BF16) a 19,14 GiB con una velocidad de generación 2,39 veces superior y soporte de decodificación especulativa mediante un asistente DFlash2. Su relevancia radica en que demuestra una ruta de despliegue local para modelos de 30B con modalidad imagen-texto en equipos como el M4 Max de 128 GiB.

La arquitectura de destino es Muse Glimmer 1.5 30B (familia `muse_glimmer`), con pipeline `image-text-to-text` y licencia no disponible en la ficha de Hugging Face.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer (`muse_glimmer`), pesos cuantizados en formato trellis oQh v2 (oQ4h) |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (oQ4h, trellis mixta); el checkpoint de referencia comparable oQ6e usa cuantización affine mixta con group size 64 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (biblioteca mlx); 5 shards, 19,14 GiB (20.548.648.623 bytes) |

## Arquitectura y entrenamiento
El checkpoint es una conversión de pesos, no un modelo entrenado desde cero. El modelo original, TheDrummer/Amuse-Glummer-30B-v1, es un ajuste fino de Meta Muse Glimmer 1.5 30B especializado en prosa, narrativa y consistencia de personajes, según indica la model card del autor de la conversión. La arquitectura subyacente es `muse_glimmer` con modalidad imagen-texto, y la conversión aplica cuantización trellis de precisión mixta a 4 bits (oQ4h) que requiere un loader oQh v2 con soporte para `muse_glimmer`; los loaders MLX affine estándar y Splash 1.9.1 no pueden cargar estos pesos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el ajuste fino empleó RLHF o DPO. La innovación técnica destacable está en el formato de cuantización trellis y en el soporte de decodificación especulativa DFlash2 con un modelo asistente (Muse Glimmer 1.5 30B DFlash2) que, en el build probado, acepta el 76,6 % de los tokens propuestos con draft de 4 bits y el 77,9 % con draft BF16.

## Capacidades
- Generación de texto y escritura creativa: prosa, narrativa y consistencia de personajes, según el ajuste fino del modelo base.
- Modalidad imagen-texto: el pipeline declarado es `image-text-to-text`, con motor de visión y lenguaje nativo de oMLX.
- Razonamiento configurable: la plantilla de chat incluida admite los niveles `low`, `medium` (por defecto), `high` y `xhigh`; la model card del modelo fuente advierte de posibles problemas en `xhigh`.
- Decodificación especulativa: soporte de DFlash2 con un modelo asistente cuantizado en memoria por oMLX.
- Conversacional multi-turno: etiqueta `conversational` en la ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible más allá de los niveles de esfuerzo de razonamiento citados.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Escritura creativa y narrativa asistida: el ajuste fino de TheDrummer está orientado a prosa y consistencia de personajes, por lo que el modelo es adecuado para generar capítulos, diálogos y fichas de personaje con una voz estable a lo largo de una obra.
- Generación de código en local sobre Apple Silicon: en las pruebas del autor, el prompt de parser CSV en Python alcanzó 34,19 tokens/s con oQ4h más draft de 4 bits, lo que lo hace viable para asistencia de código interactiva en un M4 Max.
- Razonamiento con esfuerzo regulable: la plantilla de chat permite elegir entre `low`, `medium`, `high` y `xhigh`, de modo que se puede reducir latencia en tareas simples y aumentar profundidad en tareas complejas.
- Procesamiento de documentos con imágenes: al ser un modelo `image-text-to-text`, puede emplearse para describir, resumir o extraer información de capturas, informes escaneados o gráficos.
- Despliegue en estaciones de trabajo con memoria unificada: con 19,14 GiB de pesos, cabe en equipos Apple Silicon de 32 GiB o superiores y permite inferencia local sin GPU dedicada.
- Aceleración mediante decodificación especulativa: combinado con el asistente DFlash2 de 4 bits, el tiempo mediano hasta la primera respuesta baja de 34,0 a 26,7 segundos, útil en aplicaciones interactivas con streaming.
- Prototipado de pipelines de visión y lenguaje: el motor de visión y lenguaje nativo de oMLX permite integrar el modelo en flujos de extracción de información multimodal sin salir del entorno local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una prueba de velocidad con siete prompts de texto de un solo turno en Apple M4 Max (40 núcleos GPU, 128 GiB de memoria unificada, macOS 27.4, MLX 0.32.5), con `temperature=0`, `reasoning_effort=low` y `max_tokens=8192`:

| Pesos | Motor | Tamaño (GiB) | tok/s mediana | Primer texto (s) | Primera respuesta (s) | Petición completa (s) | Paradas naturales |
|---|---|---:|---:|---:|---:|---:|---:|
| BF16 | oMLX | 55,46 | 8,00 | 2,02 | 100,7 | 311,8 | 7/7 |
| oQ4h | oMLX | 19,14 | 19,15 | 1,85 | 34,0 | 152,4 | 7/7 |
| oQ4h | oMLX + DFlash2 4-bit | 19,14 | 25,39 | 1,78 | 26,7 | 121,6 | 7/7 |
| oQ4h | oMLX + DFlash2 BF16 | 19,14 | 24,75 | 1,65 | 32,7 | 112,0 | 7/7 |
| BF16 | Splash | 55,46 | 20,63 | 2,17 | 38,3 | 138,0 | 7/7 |
| oQ6e | Splash | 25,31 | 28,56 | 1,79 | 21,7 | 100,1 | 6/7 |

Velocidad por prompt (tokens/s):

| Prompt | BF16 oMLX | oQ4h solo | oQ4h + draft 4-bit | oQ4h + draft BF16 | BF16 Splash | oQ6e Splash |
|---|---:|---:|---:|---:|---:|---:|
| Misterio del faro | 7,21 | 21,79 | 24,72 | 21,79 | 14,16 | 23,98 |
| Parser CSV en Python | 7,44 | 19,61 | 34,19 | 30,66 | 33,31 | 47,62 |
| Distancias galácticas | 8,36 | 17,37 | 21,71 | 23,28 | 20,43 | 27,85 |
| Diálogo en tren nocturno | 8,37 | 18,24 | 22,39 | 21,59 | 16,80 | 52,48* |
| Itinerario en bicicleta | 7,93 | 19,68 | 25,58 | 24,75 | 20,63 | 28,49 |
| Informe del puerto | 8,00 | 19,15 | 25,39 | 28,01 | 22,86 | 28,56 |
| Informe del valle | 8,15 | 17,74 | 25,97 | 26,76 | 21,14 | 31,05 |

Notas del autor: el asterisco indica una respuesta que alcanzó el límite de 8.192 tokens y el resultado de oQ6e en ese prompt se volvió repetitivo. Los tamaños de peso no incluyen el modelo asistente, cachés ni memoria del runtime. La prueba mide velocidad, no calidad de escritura, precisión factual, corrección de código ni rendimiento en visión.

## Requisitos de hardware
- VRAM o memoria unificada: los shards suman 19,14 GiB, a los que hay que añadir caché KV y memoria del runtime; no se indica una cifra total medida.
- Hardware de referencia probado: Apple M4 Max con 40 núcleos GPU y 128 GiB de memoria unificada.
- GPU consumer NVIDIA: no se ha probado ni documentado en la información disponible; el checkpoint está en formato MLX y requiere oMLX, por lo que las GPU NVIDIA no son una vía de despliegue soportada.
- Opciones de despliegue: build de oMLX con soporte oQh v2 para `muse_glimmer` (revisión probada 4941309f del PR #6999 de jundot/omlx) y motor de visión y lenguaje nativo; opcionalmente el asistente Muse Glimmer 1.5 30B DFlash2 cuantizado en memoria a 4 bits con group size 64. Los loaders MLX affine estándar y Splash 1.9.1 no pueden cargar estos pesos.
- Latencia y throughput: 19,15 tok/s con oQ4h solo y 25,39 tok/s con el asistente de 4 bits en M4 Max; primera respuesta mediana de 34,0 s y 26,7 s respectivamente. El tiempo mediano hasta el primer texto transmitido fue de 1,85 s y 1,78 s.

## Comparativa con modelos similares
| Modelo | Parámetros | Formato | Tamaño de pesos | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---:|---|---|
| Amuse-Glummer-30B-v1-oQ4h (este) | 30B (no verificado) | MLX, trellis oQh v2 4-bit | 19,14 GiB | no disponible | Hugging Face, requiere oMLX | 19,15 / 25,39 tok/s en M4 Max |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | 30B (no verificado) | safetensors del modelo fuente | no disponible | no disponible | Hugging Face | no disponible |
| Meta Muse Glimmer 1.5 30B | 30B | safetensors | 55,46 GiB en BF16 | no disponible | Hugging Face (meta-models) | 8,00 tok/s en M4 Max con oMLX |
| Versión oQ6e del mismo modelo | 30B (no verificado) | affine mixto group size 64 | 25,31 GiB | no disponible | Hugging Face | 28,56 tok/s con Splash, 6/7 paradas naturales |

## Limitaciones y advertencias
- Licencia no disponible en la ficha de Hugging Face: no se puede verificar si el uso comercial está permitido; hay que consultar la licencia del modelo base TheDrummer/Amuse-Glummer-30B-v1 y de Muse Glimmer 1.5 30B antes de producción.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Compatibilidad muy restringida: los pesos oQ4h exigen un loader oQh v2 con soporte de `muse_glimmer`; los loaders MLX affine habituales y Splash 1.9.1 fallan al cargarlos.
- El modo de razonamiento `xhigh` presenta posibles problemas según la model card del modelo fuente.
- El recuento de parámetros de 30B procede del nombre y no está verificado; no debe inferirse VRAM a partir de él.
- La prueba de rendimiento es pequeña (siete prompts, un usuario, sin cargas concurrentes) y no evalúa calidad de escritura, precisión factual, corrección de código ni rendimiento en visión.
- Riesgo de repetición: en la comparativa con oQ6e el prompt de diálogo en tren nocturno agotó el límite de tokens y se volvió repetitivo; conviene vigilar bucles en generaciones largas, especialmente con decodificación especulativa.
- La cuantización a 4 bits introduce pérdida de precisión frente a BF16, aunque no se documenta su impacto en calidad.
- Riesgo de alucinación estándar en modelos de lenguaje, no cuantificado en la información disponible.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/txgsync/Amuse-Glummer-30B-v1-oQ4h
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- oMLX, build probado (PR #6999): https://github.com/jundot/omlx/pull/6999
