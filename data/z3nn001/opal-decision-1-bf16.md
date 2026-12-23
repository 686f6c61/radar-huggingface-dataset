# Z3NN001/Opal-decision-1-bf16

## Resumen

Opal-decision-1-bf16 es un modelo de decisión multimodal para vídeo e imagen desarrollado por Z3NN001 (zen-ai). A diferencia de los modelos generativos, no produce texto libre: recibe una pregunta junto con una lista cerrada de opciones (o una escala ordenada) y devuelve la opción elegida con una probabilidad asociada. Está afinado a partir de Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision y cuenta con aproximadamente 440 millones de parámetros.

Su relevancia práctica radica en que resuelve tareas de clasificación y etiquetado de vídeo sin necesidad de entrenamiento adicional: el usuario define las categorías en el momento de la inferencia. El modelo procesa 4 fotogramas repartidos a lo largo del clip, admite varias preguntas simultáneas sobre el mismo material y funciona en local (GPU NVIDIA, Apple MPS o CPU) sin conexión a internet. El repositorio en formato bf16 ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de embeddinggemma-2-multimodal-typed-decision; arquitectura base no detallada en la informacion proporcionada) |
| Parametros totales | Aproximadamente 440 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa 4 fotogramas por clip) |
| Tipos de cuantizacion | bf16 (PyTorch, MLX y GGUF); Q8_0 en GGUF |
| Idiomas soportados | en, es, fr, it, de (preguntas en ingles y espanol; comprension de preguntas en frances, italiano y aleman) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch bf16), MLX bf16, GGUF (bf16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo se presenta como un "decision model" multimodal construido sobre Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision mediante fine-tuning. No se ha publicado en la informacion disponible el detalle de la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es el paradigma de salida: en lugar de generar texto, el modelo puntua un conjunto cerrado de opciones y devuelve una distribucion de probabilidad sobre ellas. Admite dos tipos de tarea declarados en la API: "choice" (elegir entre opciones discretas) y "score" (ordenar en una escala de niveles). El modelo extrae 4 fotogramas distribuidos a lo largo del clip de vídeo como entrada visual.

## Capacidades

- Clasificacion y eleccion entre opciones definidas por el usuario sobre vídeo e imagen.
- Puntuacion en escalas ordenadas (peligro, esfuerzo, velocidad, etc.).
- Respuesta a varias preguntas de forma simultanea sobre el mismo clip.
- Deteccion de "ninguna de las anteriores" cuando se incluye esa opcion.
- Lectura de texto en pantalla (titulos, subtitulos, carteles, fechas) frente a una lista de opciones.
- Localizacion de momentos concretos en videos largos evaluando la misma pregunta en ventanas temporales.
- Confianza calibrada: devuelve una probabilidad por cada opcion.
- Comprension de preguntas en ingles, espanol, frances, italiano y aleman.
- Ejecucion completamente local, sin API ni conexion a internet.

## Casos de uso

- Etiquetado y clasificacion de videos o fotos: definir preguntas propias ("que objeto aparece", "donde ocurre") y obtener etiquetas con probabilidad, sin entrenar un clasificador especifico.
- Enrutamiento y filtrado automatico: usar la probabilidad devuelta para aplicar umbrales y decidir si un clip pasa a revision humana o a una cola concreta.
- Busqueda de momentos en grabaciones largas: evaluar la misma pregunta en ventanas de 10 segundos para localizar cuando cambia la respuesta (por ejemplo, cuando una persona sostiene un movil).
- Verificacion de texto en pantalla: comprobar si un titulo, cartel o subtitulo coincide con una lista de candidatos, util en control de calidad de contenido o moderacion.
- Vision para agentes y aplicaciones: un agente formula una pregunta con opciones y el modelo responde con una de ellas, integrandose como modulo de percepcion.
- Analisis de contenido deportivo o de clases: puntuar esfuerzo o velocidad en una escala de cinco niveles para segmentar sesiones o resaltar momentos.
- Moderacion de contenido multimedia: clasificar clips segun categorias predefinidas con umbral de confianza configurable.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a conjuntos de test separados de los datos de entrenamiento:

| Test | Resultado |
|---|---|
| Preguntas en espanol sobre 24 videos aleatorios, 4 opciones | 75 de 80 |
| Texto en pantalla con opciones parecidas (un video) | 19 de 19 |
| Las mismas 15 preguntas en italiano, frances y aleman | 15, 14 y 14 de 15 |
| Nombrar la accion, 10 opciones, ingles | 86 % |
| Nombrar la accion, 10 opciones, espanol | 88 % |

Concordancia con un modelo de vision de mayor tamano sobre unos 590 clips de test, en ingles y espanol:

| Pregunta | Concordancia |
|---|---|
| Donde esta? | 96 % |
| Que objeto aparece? | 91 % |
| Cuantas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| Como de cerca esta el plano? | 85 % |
| Cuanto esfuerzo? (5 niveles) | 74 %, y 99 % dentro de un nivel |
| Como de rapido? (5 niveles) | 65 %, y 98 % dentro de un nivel |

Velocidad medida en un Mac mini M4: aproximadamente 0,65 s por clip, incluyendo varias preguntas.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,9 GB en bf16 para los pesos; el consumo total depende del framework y del preprocesado de fotogramas.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bf16, Apple Silicon via MPS (probado en Mac mini M4) o CPU.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano de 440 M de parametros.
- Opciones de despliegue: PyTorch (script `opal_decision.py` incluido en el repo), MLX para Apple GPU y llama.cpp mediante los pesos GGUF (bf16 y Q8_0) en Windows, Linux y macOS.
- Latencia y throughput: aproximadamente 0,65 s por clip en Mac mini M4 con varias preguntas incluidas. No se han publicado datos para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opal-decision-1-bf16 | ~440 M | 4 fotogramas por clip | Decision multimodal con opciones cerradas | apache-2.0 | Hugging Face (PyTorch, MLX, GGUF) |
| Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision | No disponible | No disponible | Modelo base multimodal tipado | No disponible | Hugging Face |
| Modelos VQA generativos de mayor tamano | No disponible | No disponible | Respuesta generativa en texto libre | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo responde dentro del conjunto de opciones proporcionado; no genera texto libre ni respuestas abiertas.
- Procesa 4 fotogramas por clip, por lo que puede perder eventos breves o detalles finos de movimiento.
- La concordancia con modelos de vision mayores baja al 65 % en la escala de velocidad (aunque el 98 % queda dentro de un nivel de diferencia).
- La comprension de frances, italiano y aleman esta menos evaluada que el ingles y el espanol (14-15 de 15 en una muestra pequena de 15 preguntas).
- Los benchmarks publicados proceden de conjuntos de test pequenos (24 videos, un video para texto en pantalla, unos 590 clips para concordancia); la generalizacion a dominios muy distintos no esta verificada.
- Riesgo de sesgo y alucinacion no evaluado en la informacion disponible; al ser una salida de clasificacion, el riesgo de "alucinacion textual" es bajo, pero puede asignar alta probabilidad a una opcion incorrecta.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta; es un modelo reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face (PyTorch bf16): https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Hugging Face (MLX bf16): https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- Hugging Face (GGUF): https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
- Modelo base: https://huggingface.co/Danny-Dasilva/embeddinggemma-2-multimodal-typed-decision
