# RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte

## Resumen

NexteraBERTv2-JaEn-extratiny-kurte es un modelo de clasificacion de texto (textual entailment) desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un fine-tuning del encoder bilingue japones-ingles NexteraBERTv2-JaEn-extratiny (31,5 millones de parametros) sobre el conjunto de evaluacion KU RTE del benchmark JGLUE, que mide la capacidad de determinar si una frase implica a otra.

El modelo resuelve la tarea concreta de reconocimiento de implicacion textual (RTE) en japones, un problema de clasificacion binaria o multietiqueta que requiere comprender relaciones semanticas entre pares de oraciones. Es relevante porque demuestra que un encoder muy compacto (31,5M de parametros, con un repositorio de 0,1 GB) puede obtener resultados competitivos en tareas de comprension linguistica japonesa cuando se entrena con recetas de fine-tuning cuidadosamente seleccionadas.

El modelo se distribuye bajo licencia MIT, con codigo incluido en el repositorio y versiones cuantizadas GGUF disponibles, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder transformer con mixer BGM2S) |
| Parametros totales | 31.469.841 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | GGUF (disponible en repositorio separado) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre NexteraBERT v2, un encoder de la familia transformer que incorpora un componente denominado BGM2S mixer, con un kernel opcional de CPU incluido en el repositorio (`bgm_kernels.py`). El modelo base tiene 31,5 millones de parametros y fue preentrenado en japones e ingles. El codigo del modelo se distribuye dentro del propio repositorio, por lo que requiere `trust_remote_code=True` para cargarse con la libreria transformers.

El fine-tuning se realizo sobre el conjunto KU RTE (Kyoto University Recognizing Textual Entailment) de JGLUE. La receta utilizada fue: tasa de aprendizaje 2e-5, 5 epocas, tamano de batch 16, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion de hiperparametros se hizo buscando la mejor puntuacion media de validacion y se conservo la ultima epoca. El repositorio contiene un unico entrenamiento sobre los 2.224 ejemplos de entrenamiento completos, a diferencia de la tabla JGLUE del modelo base, que reporta la media de cinco modelos de validacion cruzada de 5 pliegues.

## Capacidades

- Clasificacion de pares de oraciones para la tarea de implicacion textual (RTE) en japones.
- Procesamiento bilingue japones-ingles (el encoder base fue preentrenado en ambos idiomas).
- Clasificacion de texto general mediante la cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`).
- Entrada de una o dos secuencias (par de oraciones) con tokenizador integrado.
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling ni de vision.

## Casos de uso

- Sistemas de pregunta-respuesta en japones: el modelo puede determinar si un fragmento de documento implica la respuesta candidata, integrándose en pipelines de recuperacion y verificacion de respuestas.
- Deteccion de contradicciones en bases de conocimiento: dado un par de afirmaciones en japones, clasificar si una implica a la otra para detectar inconsistencias en datos estructurados.
- Filtrado de contenido en foros y redes sociales: comparar un mensaje con una afirmacion de referencia para detectar afirmaciones que la contradicen o la respaldan.
- Clasificacion de pares en tareas de NLI (Natural Language Inference) para investigacion en PLN japones, como punto de partida o linea base en experimentos academicos.
- Verificacion de hechos en articulos periodicos: comparar titulares con el cuerpo de la noticia para comprobar si el titular se deriva del contenido.
- Moderacion asistida de resenas de productos: emparejar una resena con una descripcion del producto para detectar afirmaciones incompatibles.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,1 GB y disponer de versiones GGUF, puede ejecutarse en CPU o en dispositivos de borde para clasificacion en tiempo real.

## Benchmarks y rendimiento

| Split | Metrica | Puntuacion |
|---|---|---|
| test | accuracy | 61.29 |
| test | MCC | 26.15 |

Las puntuaciones estan multiplicadas por 100. La tabla JGLUE del modelo base reporta 60,24 para KU RTE (media de los cinco modelos de validacion cruzada de 5 pliegues); este repositorio contiene la misma configuracion entrenada una vez sobre los 2.224 ejemplos de entrenamiento completos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en precision completa (31,5M de parametros en fp32 ocupan aproximadamente 126 MB); con cuantizacion GGUF puede reducirse a decenas de MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en dispositivos de borde.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp/ggml mediante el repositorio NexteraBERTv2.cpp y los archivos GGUF publicados, y exportacion a otros formatos mediante los helpers incluidos (`export.py`, `loading.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-kurte | 31,5M | 128 tokens | RTE (ja) | MIT | Hugging Face, GGUF |
| NexteraBERTv2-JaEn-extratiny (base) | 31,5M | no disponible | Encoder bilingue | MIT | Hugging Face |
| Otros modelos JGLUE | no disponible | no disponible | RTE (ja) | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea KU RTE en japones; no es un modelo generativo ni sirve para tareas fuera de la clasificacion de pares de oraciones.
- La longitud de contexto esta limitada a 128 tokens, lo que restringe el tamano de las oraciones que se pueden procesar.
- El rendimiento en la tarea es modesto (accuracy 61,29, MCC 26,15), lo que indica margen de mejora y riesgo de errores en casos ambiguos.
- Riesgo de alucinacion no aplica directamente por ser un clasificador, pero si existe riesgo de clasificaciones erroneas en pares con relaciones semanticas sutiles.
- La licencia MIT del modelo no modifica los terminos de los datos de evaluacion KU RTE, que no declaran licencia explicita.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor del modelo; conviene revisar el codigo antes de usarlo en produccion.
- El modelo se entreno con una unica semilla (19) y una unica particion completa, por lo que la varianza entre ejecuciones no esta caracterizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny
- GGUF cuantizado: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-kurte-gguf
- GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
