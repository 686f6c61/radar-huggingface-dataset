# Z3NN001/Opal-decision-1-GGUF

## Resumen

Opal-decision-1 es un modelo de decisión multimodal de pequeno tamano (aproximadamente 271 millones de parametros segun los metadatos del Hub, aunque la model card cita unos 440 M) orientado a responder preguntas de opcion multiple sobre video e imagenes. Desarrollado por zen-ai (Z3NN001), no genera texto libre: recibe una pregunta junto con una lista cerrada de respuestas candidatas y devuelve cual de ellas encaja mejor, acompanada de una distribucion de probabilidad por opcion.

El modelo esta construido sobre una base de embeddinggemma y se distribuye en formato GGUF para llama.cpp (versiones bf16 y Q8_0), ademas de variantes PyTorch bf16 y MLX bf16. Su propuesta es sustituir a un VLM grande en tareas de clasificacion, etiquetado y enrutamiento de video, con latencias de alrededor de medio segundo por pregunta en GPU (Mac mini M4) y sin salida del dispositivo.

Es relevante porque cubre un nicho practico: dar "ojos" a agentes y pipelines que necesitan decisiones estructuradas y con umbral de confianza sobre clips de video, sin coste de generacion autoregresiva ni riesgo de divagacion textual. La licencia es Apache 2.0 y soporta preguntas en ingles y espanol, con comprension de frances, italiano y aleman.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (base embeddinggemma, modelo de decision multimodal; no se detalla el tipo exacto) |
| Parametros totales | 271.002.648 (metadatos Hub); la model card indica "about 440 M" |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y Q8_0 (GGUF); bf16 en PyTorch y MLX |
| Idiomas soportados | en, es, fr, it, de |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors bf16 (PyTorch y MLX), mas `head.safetensors` y `mmproj` asociados |

## Arquitectura y entrenamiento

La informacion disponible indica que Opal-decision-1 se apoya en embeddinggemma y se comporta como un modelo de decision multimodal: procesa video e imagenes junto con una pregunta y un conjunto de opciones, y produce una distribucion de probabilidad sobre esas opciones en lugar de texto generado. El repositorio GGUF incluye pesos del modelo, un proyector multimodal (`mmproj`) y un fichero `head.safetensors` que la model card senala como parte imprescindible del modelo: abrir los GGUF aislados en otra aplicacion no produce decisiones.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se detalla la arquitectura interna del codificador visual ni como se agregan temporalmente los fotogramas del video.

## Capacidades

- Decision por opcion multiple: elige entre las respuestas candidatas que proporciona el usuario (que ocurre, donde, con que, quien, de que color, que viene despues).
- Puntuacion ordinal: evalua de menos a mas en escalas definidas por el usuario (peligro, esfuerzo, velocidad, etc.).
- Multiples preguntas simultaneas sobre el mismo clip, con respuestas independientes y probabilidades por pregunta.
- Deteccion de "ninguna de estas": si se anade esa opcion, el modelo puede indicar que la respuesta correcta no esta en la lista.
- Lectura de texto en pantalla: titulos, subtitulos, carteles y fechas, eligiendo entre opciones parecidas.
- Localizacion temporal en videos largos: repetir la misma pregunta a lo largo del video para detectar el momento en que cambia la respuesta.
- Confianza calibrada: devuelve una probabilidad por opcion, apta para aplicar umbrales.
- Multilingue: responde en ingles y espanol y comprende preguntas en frances, italiano y aleman.
- Ejecucion local y privada: sin internet ni API; los videos no salen del equipo.
- No es un generador de texto libre; no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM conversacional.

## Casos de uso

- Etiquetado y clasificacion de archivos de video o fotos: definir preguntas propias ("que escena es", "que objeto aparece") con opciones cerradas y procesar lotes sin entrenamiento adicional, usando la probabilidad devuelta para ordenar o filtrar resultados.
- Enrutamiento y filtrado en pipelines de medios: decidir si un clip va a una categoria u otra con un umbral de confianza, por ejemplo para separar contenido deportivo de contenido de cocina en un sistema de ingesta.
- Localizacion de momentos en grabaciones largas: aplicar la misma pregunta a lo largo de una clase, una retransmision o una partida para encontrar el instante en que la respuesta cambia (la model card muestra un ejemplo sobre un video de 15 minutos).
- Verificacion de texto en pantalla: comprobar si un cartel, titulo o subtitulo coincide con una lista de candidatos, util en control de calidad de subtitulado o moderacion.
- Vision para agentes y aplicaciones: un agente formula una pregunta con opciones y Opal devuelve una decision con probabilidad, lo que simplifica la integracion frente a un VLM generativo que puede divagar.
- Evaluacion de riesgo o esfuerzo en clips: usar el modo de puntuacion ordinal para clasificar peligro, intensidad o velocidad en cinco niveles, con la ventaja de que el 99 % y el 98 % de las respuestas quedan a una sola categoria de la referencia en esfuerzo y velocidad respectivamente.
- Analisis de accesibilidad o contenido audiovisual: responder preguntas sobre personas, objetos y tipo de plano en clips cortos con latencia baja (aproximadamente 0,5 s por pregunta en GPU en un Mac mini M4).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre videos no vistos:

| Prueba | Resultado |
|---|---|
| Preguntas en espanol sobre 24 videos aleatorios, 4 opciones | 75 de 80 |
| Texto en pantalla con opciones parecidas (un video) | 19 de 19 |
| Las mismas 15 preguntas en italiano, frances y aleman | 15, 14 y 14 de 15 |
| Nombrar la accion, 10 opciones, ingles | 86 % |
| Nombrar la accion, 10 opciones, espanol | 88 % |

Acuerdo con un modelo de vision mucho mayor sobre unos 590 clips no vistos (mitad en ingles, mitad en espanol):

| Pregunta | Acuerdo |
|---|---|
| Donde esta? | 96 % |
| Que objeto aparece? | 91 % |
| Cuantas personas? | 86 % |
| Cualquier pregunta sobre el clip | 85 % |
| Como de cerca es el plano? | 85 % |
| Cuanto esfuerzo? (5 niveles) | 74 %, y 99 % dentro de un nivel |
| Como de rapido? (5 niveles) | 65 %, y 98 % dentro de un nivel |

Fidelidad de las cuantizaciones GGUF frente al original: bf16 coincide en 166 de 166 respuestas; Q8_0 en 164 de 166.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tamanos de fichero indican aproximadamente 926 MB para bf16 (GGUF + mmproj) y 536 MB para Q8_0 (GGUF + mmproj), mas el fichero `head.safetensors`.
- GPU recomendadas: no se especifican modelos concretos; la model card cita ejecucion en GPU NVIDIA, Apple MPS y CPU para la variante PyTorch, y GPU de Apple (Mac) para MLX.
- Cabe en GPU de consumo: si, por el tamano de pesos (menos de 1 GB en bf16); la model card no detalla modelos concretos de GPU de consumo.
- Opciones de despliegue: llama.cpp 0.8.0 o superior con `llama-server` en el PATH (Windows, Linux y macOS), script `opal_decision_gguf.py` incluido en el repo; variantes PyTorch bf16 y MLX bf16.
- Latencia y throughput: aproximadamente 0,5 s por pregunta en GPU y unos 3 s en CPU sola, medidos en un Mac mini M4. No se publica throughput agregado.
- Nota de compatibilidad: la model card indica que solo se ha probado en macOS; Windows y Linux estan soportados en teoria pero sin pruebas declaradas.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos equivalentes en la informacion disponible. Como referencia estructural:

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opal-decision-1 | 271 M (metadatos) / ~440 M (model card) | no disponible | Opcion multiple con probabilidades | apache-2.0 | GGUF, PyTorch bf16, MLX bf16 |
| VLM generativos de proposito general | no disponible en esta ficha | no disponible | Texto libre | variable | variable |

La comparacion cuantitativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No genera texto libre: solo elige o puntua entre las opciones proporcionadas; no sirve para preguntas abiertas ni para descripciones.
- Las opciones deben ser cerradas y bien formuladas; la calidad de la respuesta depende de como se escriban las candidatas.
- El acuerdo con un modelo de vision mayor baja al 65 % en la escala de velocidad (5 niveles) y al 74 % en esfuerzo, aunque casi todas las respuestas quedan a un nivel de distancia.
- Los resultados publicados son limitados en volumen (24 videos en la prueba en espanol, un video para texto en pantalla, unos 590 clips para el acuerdo con el modelo grande); no hay evaluacion en benchmarks estandar como MMLU o HumanEval.
- Idiomas: responde en ingles y espanol y comprende preguntas en frances, italiano y aleman; no hay datos sobre otros idiomas.
- No se detalla la longitud de contexto ni como se muestrea el video, por lo que el comportamiento en clips muy largos o con muchos fotogramas no esta documentado.
- Los GGUF aislados no funcionan en otras aplicaciones: requieren el script y `head.safetensors`; desplegarlo fuera del flujo previsto puede dar resultados incorrectos.
- Solo probado en macOS segun el autor; en Windows y Linux el soporte es declarativo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: mitigado por el formato de opcion multiple, pero el modelo puede elegir una opcion incorrecta con alta confianza; conviene usar umbrales sobre la probabilidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de la base embeddinggemma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Z3NN001/Opal-decision-1-GGUF
- Modelo base PyTorch bf16: https://huggingface.co/Z3NN001/Opal-decision-1-bf16
- Variante MLX bf16: https://huggingface.co/Z3NN001/Opal-decision-1-MLX-bf16
- llama.cpp: https://github.com/ggml-org/llama.cpp
