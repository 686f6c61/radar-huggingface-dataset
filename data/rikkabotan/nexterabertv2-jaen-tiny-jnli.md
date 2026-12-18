# RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli

## Resumen

NexteraBERTv2-JaEn-tiny-jnli es un modelo encoder bidireccional de 52,1 millones de parametros, desarrollado por el investigador independiente japones RikkaBotan, que consiste en un ajuste fino del encoder NexteraBERTv2-JaEn-tiny sobre la tarea JNLI del benchmark JGLUE (inferencia de relacion textual en japones, equivalente a NLI). Concreta­mente, el modelo recibe dos frases y devuelve la etiqueta de relacion logica entre ellas (implicacion, contradiccion o neutralidad), y esta entrenado sobre los 20.073 ejemplos de entrenamiento de JNLI.

El modelo es relevante por dos motivos: por un lado, demuestra que un encoder compacto de unos 52 millones de parametros puede alcanzar un 89,11 de accuracy y un 81,06 de MCC en el split de test de JNLI, cifras competitivas para la tarea sin recurrir a modelos generativos de gran tamano; por otro, forma parte de la familia NexteraBERT v2, que introduce innovaciones arquitectonicas como un mixer con gating dependiente de la entrada y atencion adaptativa a la longitud, orientadas a encoders bidireccionales rapidos y de contexto largo.

El modelo es bilingue japones-ingles, se distribuye en formato safetensors con codigo personalizado (`trust_remote_code=True`) y tambien en GGUF cuantizado a traves del proyecto NexteraBERTv2.cpp. Su licencia es CC BY-SA 4.0, heredada del dataset JGLUE, mientras que el codigo y el encoder base son MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERT v2 (encoder bidireccional con mixer BGM2S y atencion adaptativa a la longitud) |
| Parametros totales | 52.058.257 (52,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 128 tokens) |
| Tipos de cuantizacion | GGUF (disponible en el repo NexteraBERTv2-JaEn-tiny-jnli-gguf); no se detallan los niveles concretos |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo MIT; encoder base MIT |
| Formato de pesos | safetensors (model.safetensors); GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo parte del encoder preentrenado NexteraBERTv2-JaEn-tiny, que segun la coleccion oficial de NexteraBERT emplea un "Input-Dependent Gating Liquid Mixer" y "Length-Adaptive Attention" para encoders bidireccionales rapidos y de contexto largo. Sobre esa base se anade una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con tres etiquetas correspondientes a las clases de JNLI.

El ajuste fino se realizo con learning rate 5e-5, 2 epocas, batch size 64, weight decay 0,01, optimizador AdamW con beta = (0,9, 0,98), schedule de decaimiento lineal con 5% de warm-up, longitud maxima de 128 tokens y semilla 19. La seleccion de hiperparametros se hizo por mejor puntuacion media de validacion, conservando la ultima epoca. El repositorio contiene la misma configuracion entrenada una vez mas sobre los 20.073 ejemplos de entrenamiento completos de JNLI, mientras que la tabla JGLUE del modelo base reporta 88,87 como media de accuracy de test de los cinco modelos de validacion cruzada de 5 folds.

No se detalla en la informacion disponible el numero de tokens de preentrenamiento del encoder base ni la composicion exacta del dataset de preentrenamiento.

## Capacidades

- Clasificacion de pares de frases (inferencia de relacion textual) en japones e ingles: implicacion, contradiccion y neutralidad.
- Clasificacion de una sola frase (la model card indica que la segunda frase puede omitirse en la llamada al tokenizador).
- Encoder bidireccional apto para extraccion de representaciones y fine-tuning posterior en otras tareas de clasificacion.
- Soporte de cuantizacion GGUF mediante NexteraBERTv2.cpp para despliegue en CPU.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo discriminativo.

## Casos de uso

- Inferencia de relacion textual en japones: dado un par de frases (premisa e hipotesis), el modelo devuelve si la segunda se deduce de la primera, la contradice o es neutral. Es el caso de uso directo para el que fue entrenado y el que reporta las metricas de la model card.
- Deteccion de contradicciones en bases de conocimiento: en un pipeline de control de calidad documental en japones, se pueden comparar afirmaciones extraidas de distintas fuentes y marcar pares contradictorios para revision humana.
- Filtrado de respuestas en sistemas de preguntas y respuestas: comprobar si una respuesta candidata es implicada por el contexto recuperado antes de mostrarla al usuario, reduciendo respuestas no soportadas.
- Verificacion de hechos en articulos periodisticos: comparar titulares con el cuerpo de la noticia o con fuentes externas para detectar afirmaciones no respaldadas.
- Moderacion y coherencia de dialogos: evaluar si la respuesta de un asistente conversacional es consistente con el turno previo del usuario en japones.
- Clasificacion de pares en ingles: aunque el ajuste fino es sobre JNLI (japones), el encoder base es bilingue ja-en, por lo que puede servir como punto de partida para fine-tuning en tareas NLI en ingles.
- Extraccion de caracteristicas para recuperacion o clustering: usar las representaciones del encoder para agrupar o recuperar documentos en japones e ingles.

## Benchmarks y rendimiento

| Split | Metrica | Resultado |
|---|---|---:|
| test | accuracy | 89,11 |
| test | MCC | 81,06 |

La model card indica que las puntuaciones estan multiplicadas por 100. El modelo base NexteraBERTv2-JaEn-tiny reporta 88,87 de accuracy media de test en JNLI (media de 5 folds); este repositorio corresponde al mismo modelo reentrenado sobre el conjunto completo de entrenamiento. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que ademas no aplican a un encoder de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,21 GB solo de pesos (52 M de parametros), mas activaciones; en fp16/bf16, alrededor de 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU sin problemas por su tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; GGUF mediante NexteraBERTv2.cpp (basado en ggml) para CPU; no se mencionan integraciones con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-jnli (este) | 52,1 M | No disponible (entrenamiento a 128 tokens) | Clasificacion NLI ja/en | CC BY-SA 4.0 (pesos) | Hugging Face + GGUF |
| NexteraBERTv2-JaEn-tiny (base) | 52,1 M | No disponible | Encoder bilingue ja/en | MIT (codigo y encoder) | Hugging Face |
| NexteraBERT-Mezzoforte-220M-en | 220 M | No disponible | Encoder en ingles | No disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos NLI japoneses (por ejemplo, variantes de BERT japones ajustadas a JNLI), por lo que no se puede establecer una comparativa numerica con alternativas de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre JGLUE (JNLI), hereda los sesgos y la distribucion del corpus japones de origen.
- Riesgo de alucinacion: al ser un modelo discriminativo de clasificacion, no genera texto y no alucina en el sentido habitual; su riesgo es de clasificacion erronea, especialmente en pares ambiguos o fuera de dominio.
- Limitaciones de contexto e idioma: la longitud maxima de entrenamiento es de 128 tokens, lo que limita el uso con frases largas; el ajuste fino es especifico de japones (JNLI), por lo que su rendimiento en ingles no esta garantizado sin fine-tuning adicional.
- Restricciones de licencia: los pesos estan bajo CC BY-SA 4.0, lo que exige atribucion y compartir derivados bajo la misma licencia; no es una licencia permisiva para productos propietarios sin obligaciones de copyleft. El codigo y el encoder base son MIT.
- Caveats para produccion: requiere `trust_remote_code=True` (codigo personalizado), lo que implica revisar el codigo del repositorio antes de ejecutarlo; el numero de descargas y likes es 0 en el momento de la consulta, por lo que no hay evidencia de adopcion en produccion; el modelo solo tiene 52 M de parametros, adecuado para tareas ligeras pero no para razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Version GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-jnli-gguf
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Coleccion NexteraBERT: https://huggingface.co/collections/RikkaBotan/nexterabert
- NexteraBERT-Mezzoforte-220M-en: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Estadisticas del autor: https://openmodelstats.com/owners/rikkabotan
