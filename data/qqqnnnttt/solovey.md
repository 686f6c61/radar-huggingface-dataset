# qqqnnnttt/Solovey

## Resumen

Solovey es un modelo de reconocimiento automatico de voz y alineacion de letras desarrollado por el usuario qqqnnnttt, derivado mediante ajuste fino del modelo base `mrfakename/w2v-bert-2.0-music-lyrics-ctc`. Su tarea principal es localizar en el tiempo cada palabra de la letra de una cancion (alineacion a nivel de palabra) y transcribir el texto cantado a partir de la mezcla completa de audio, sin necesidad de separar previamente la pista vocal del resto de la instrumentacion.

El ajuste se ha especializado en musica rap y en cinco idiomas: ingles, ucraniano, ruso, aleman y turco. Segun la model card, el modelo reduce significativamente la tasa de error de caracteres respecto al modelo original en canciones de rap (por ejemplo, de 28,4% a 18,7% en ingles) y pierde el alineamiento en menos canciones.

Con 581.437.145 parametros y un tamano de repositorio de 2,3 GB en formato safetensors, se integra en la libreria `transformers` como `Wav2Vec2BertForCTC` y se distribuye bajo licencia MIT. Es relevante porque aborda un caso de uso poco cubierto por los ASR convencionales: alineacion y transcripcion de letras sobre audio musical sin separacion de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con cabeza CTC (Wav2Vec2BertForCTC) |
| Parametros totales | 581.437.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta ~30 s por pasada (16 kHz mono); procesamiento por ventanas solapadas para canciones largas |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | Ingles (en), ucraniano (uk), ruso (ru), aleman (de), turco (tr); cobertura de caracteres adicional para latin, cirilico, griego, arabe, hebreo, tailandes, japones, coreano y chino comun |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Modelo base | mrfakename/w2v-bert-2.0-music-lyrics-ctc |

## Arquitectura y entrenamiento

Solovey parte de Wav2Vec2-BERT, un encoder de autoaprendizaje contrasivo para audio que combina un extractor de caracteristicas convolucional con un encoder Transformer BERT-like. Sobre ese encoder se anade una cabeza de Connectionist Temporal Classification (CTC) para transcripcion. El modelo produce logits a una tasa de 20 ms por frame (50 frames por segundo) con un vocabulario de 921 caracteres, donde token 0 es el blank de CTC y `|` actua como separador de palabras. El texto de salida se genera en minusculas y sin puntuacion.

El ajuste fino se realizo sobre el checkpoint base de mrfakename especializado en letras de canciones, con datos de musica rap en ingles, ucraniano, ruso, aleman y turco. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de optimizacion adicionales. La model card indica que los cabezales extra del modelo original para actividad vocal y tono no se incluyen en esta variante.

Un detalle tecnico relevante es que las letras se marcan aproximadamente un frame (20 ms) despues de ser cantadas; el modelo expone el parametro `ctc_frames_late` en `config.json` para que los consumidores puedan corregir ese desfase (Soloveyko lo hace a partir de la version 0.9.0).

## Capacidades

- Transcripcion automatica de voz cantada expresamente disenada para audio musical completo (mezcla), sin separacion previa de vocales.
- Alineacion temporal de letras a nivel de palabra: identifica cuando se canta cada palabra.
- Transcribe y alinea en ingles, ucraniano, ruso, aleman y turco; el juego de caracteres cubre tambien latin, cirilico, griego, arabe, hebreo, tailandes, japones, coreano y los caracteres chinos mas comunes.
- Salida compatible con decodificacion CTC de `transformers` (`Wav2Vec2BertProcessor`), con `|` como separador de palabras y lowercase sin puntuacion.
- Manejo de canciones largas mediante ventanas solapadas de hasta ~30 s conservando el centro de cada ventana.
- Integracion con el ecosistema Soloveyko para convertir letras planas en versiones sincronizadas a nivel de palabra.
- No incluye los cabezales de actividad vocal y tono del modelo original.

## Casos de uso

- Sincronizacion de letras para reproductores musicales: obtener marcas de tiempo por palabra a partir de la mezcla original para funcionalidades tipo karaoke o letras animadas.
- Generacion de subtitulos de conciertos y directos: transcribir y temporizar letras cantadas en grabaciones en directo donde no hay pistas separadas.
- Catalogacion de archivos de audio en ingles, ucraniano, ruso, aleman y turco: extraer texto y alineacion para indexar una discoteca o biblioteca musical y permitir busquedas textuales.
- Investigacion sobre musica y musicologia: analisis de metricas de sincronizacion, deteccion de cobertura de letra en canciones y estudios comparativos con anotaciones humanas.
- Transcripcion asistida de rap para artistas y productores: obtener un borrador del texto cantado y su posicion temporal que luego se revisa manualmente, dado el menor error de caracteres en rap frente al modelo base.
- Herramientas de accesibilidad: mejorar la experiencia de personas con discapacidad auditiva mediante letras sincronizadas exactas en ingles y en los idiomas soportados.

## Benchmarks y rendimiento

Resultados sobre canciones no vistas en entrenamiento, segun la model card. "Letters wrong" es la tasa de error de caracteres frente a letras publicadas; "Lines within X s" compara inicios de linea con los tiempos publicados tras retirar el retardo habitual de cada modelo. Cada celda muestra original → Solovey.

| Idioma | Canciones | Letters wrong | Lines within 0.3 s | Lines within 1 s |
|---|---|---|---|---|
| Ingles | 207 | 28,4% → **18,7%** | 91,0% → **92,8%** | 96,8% → **98,0%** |
| Ucraniano | 24 | 30,4% → **15,4%** | **74,5%** → 73,1% | 92,7% → **93,1%** |
| Aleman | 12 | 24,7% → **13,3%** | **97,0%** → 96,4% | 98,8% → **99,2%** |
| Ruso | 23 | 7,9% → **7,4%** | **73,1%** → 72,5% | 96,8% → **97,5%** |
| Turco | 30 | 16,8% → **13,5%** | 89,7% → **90,0%** | 98,1% → **98,7%** |

Resultados sobre las 24 canciones de JamendoLyrics (ingles, frances, aleman y espanol; mayoritariamente no rap; tiempos de palabra anotados manualmente):

| Metrica | Original | Solovey |
|---|---|---|
| Words within 50 ms | **59,4%** | 58,7% |
| Words within 100 ms | 85,4% | **85,7%** |
| Words within 0.3 s | 97,6% | **98,4%** |
| Words within 1 s | 98,8% | **99,4%** |
| Error medio | 105 ms | **80 ms** |
| Letters wrong | 14,1% | **11,5%** |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 581 millones de parametros, en fp32 ocupa aproximadamente 2,3 GB de pesos mas activaciones; en fp16/bf16, unos 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM efectiva para fp16/bf16; tarjetas como RTX 3060, RTX 4070, RTX 4090, A100, H100 o L4 son suficientes y sobran para el tamano del modelo.
- Uso en consumer GPU: si, cabe en GPUs de consumo como RTX 3060 o superiores en fp16/bf16; tambien es viable en CPU para procesado por lotes de ventanas cortas, aunque mas lento.
- Opciones de despliegue: nativo con `transformers` (`Wav2Vec2BertForCTC` + `Wav2Vec2BertProcessor`), servidores compatibles con la API de inferencia de Hugging Face (`endpoints_compatible`), y despliegues propios tipo FastAPI con PyTorch; no se proporcionan pesos GGUF/ONNX para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea principal | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solovey (qqqnnnttt) | 581 M | Transcripcion y alineacion de letras en musica (rap) | en, uk, ru, de, tr + cobertura de caracteres | MIT | Hugging Face |
| mrfakename/w2v-bert-2.0-music-lyrics-ctc | ~580 M (base) | Transcripcion y alineacion de letras en musica | Multilingue (base) | MIT | Hugging Face |
| Wav2Vec2-BERT 2.0 (base) | ~580 M | ASR general de voz | Multilingue | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No mejora la precision de colocacion de palabras que ya estuvieran cerca: la ganancia se concentra en la transcripcion (menor tasa de error de caracteres) y en perder menos el alineamiento en canciones completas.
- El final de las palabras es menos preciso que el inicio.
- Voces muy murmuradas o con procesado intenso siguen produciendo errores frecuentes.
- El modelo hereda el juego de caracteres del original, pero los idiomas fuera de los cinco principales solo se han probado sobre JamendoLyrics (espanol y frances en particular no se han validado en condiciones comparables).
- Salida en minusculas y sin puntuacion, con `|` como separador de palabras; quienes necesiten texto normalizado deben postprocesarlo.
- Desfase de ~20 ms entre la vocal cantada y la marca de la letra (`ctc_frames_late`), que el consumidor debe corregir.
- No incluye los cabezales extra del modelo original para actividad vocal y tono.
- La evaluacion usa letras publicadas con errores propios, por lo que las metricas de error de caracteres tienen un suelo de incertidumbre.
- Riesgo de alucinacion: como cualquier CTC sobre audio musical, puede transcribir contenido incorrecto cuando hay coros, efectos o solapamientos; no hay datos especificos de sesgos sociales publicados.
- Aunque la licencia es MIT (uso comercial permitido), conviene validar su rendimiento en el dominio concreto antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qqqnnnttt/Solovey
- Modelo base: https://huggingface.co/mrfakename/w2v-bert-2.0-music-lyrics-ctc
- Proyecto Soloveyko: https://github.com/mrquantumoff/soloveyko
- Dataset JamendoLyrics: https://github.com/f90/jamendolyrics
