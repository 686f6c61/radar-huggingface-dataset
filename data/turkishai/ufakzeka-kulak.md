# turkishai/ufakzeka-kulak

## Resumen

ufakzeka-kulak ("kulak" significa oreja en turco) es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado por ufak AI y entrenado desde cero. Con 31.594.087 parámetros, está diseñado para transcribir voz en turco de forma totalmente offline sobre CPU, sin necesidad de conexión a internet ni GPU dedicada. Es un modelo compacto pensado para escenarios donde la licencia permisiva y la trazabilidad de las fuentes de entrenamiento son requisitos, como aplicaciones en portátil, servidores modestos o incluso páginas web en el navegador.

La arquitectura se basa en un codificador FastConformer de 16 capas con anchura 256, 4 cabezas de atención y reducción temporal de factor 8, que alimenta dos salidas: una cabeza TDT (token-and-duration transducer) y una cabeza CTC. El mismo conjunto de pesos se distribuye en múltiples formatos y runtimes: NeMo, transformers, sherpa-onnx, parakeet.cpp (GGUF) y parakeet-mlx (MLX), además de ONNX y safetensors.

Su relevancia actual radica en que cubre un hueco poco poblado: ASR turco pequeño, abierto (Apache-2.0) y ejecutable en CPU con buena precisión (WER normalizado de 0,0921 en FLEURS turco y 0,0916 en Common Voice 27.0 turco). Es una alternativa práctica frente a modelos multilingües mucho más grandes para despliegues en producción con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (16 capas, anchura 256, 4 cabezas, reducción temporal 8) con cabezas TDT y CTC |
| Parámetros totales | 31.594.087 |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (procesa un enunciado cada vez; no es streaming) |
| Tipos de cuantización | GGUF (parakeet.cpp), ONNX (sherpa-onnx), MLX (parakeet-mlx); niveles concretos no disponibles |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NeMo y transformers), GGUF, ONNX, MLX |
| Tamaño del repositorio | 1,0 GB |
| Tamaño del fichero NeMo | 126.955.520 bytes |
| Librería principal | NeMo (también transformers y sherpa-onnx) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo emplea un codificador FastConformer —una variante eficiente del Conformer que reduce las secuencias temporales mediante submuestreo— con 16 capas, dimensión de modelo 256, 4 cabezas de atención y factor de reducción temporal 8. Sobre la salida del codificador se sitúan dos cabezas: una transducer TDT (token-and-duration transducer) y una CTC, lo que permite decodificación híbrida según el runtime elegido (NeMo emplea TDT/CTC, sherpa-onnx y parakeet.cpp usan las salidas compatibles).

El entrenamiento se realizó desde cero sobre corpus turcos: espnet/yodas_owsmv4, espnet/yodas3, espnet/yodas2, issai/Turkish_Speech_Corpus, cloud0day3/antalia-voice-corpus y cloud0day3/alania-speech-captions-tr. La model card advierte que la mayor parte del texto de las grabaciones YODAS (4.326,6 de 4.696,2 horas) fue generado por un reconocedor y revisado por otro cuando no había subtítulos del subidor coincidentes, de modo que pueden persistir errores en los que ambos concordaron. No se documentan detalles de RLHF/DPO ni de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en turco, entrenado específicamente para este idioma.
- Ejecución offline en CPU, sin conexión a internet, mediante NeMo, transformers, sherpa-onnx, parakeet.cpp (GGUF) o parakeet-mlx (MLX).
- Doble salida TDT y CTC, lo que facilita la integración con distintos runtimes y decodificadores.
- Devuelve los números en palabras (por ejemplo, "kırk iki" en lugar de "42"), lo que exige conversión en la aplicación si se necesitan dígitos.
- Procesamiento de un enunciado cada vez (no streaming); requiere segmentación previa con detección de actividad vocal (VAD) para grabaciones largas.
- No realiza diarización (no identifica hablantes); las marcas de tiempo por palabra no fueron evaluadas.
- No dispone de tool calling, capacidades de agente ni modalidades de visión o audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción offline en portátil: el modelo cabe en CPU y funciona sin internet, ideal para periodistas, investigadores o profesionales que graban entrevistas en turco y necesitan transcribirlas en local sin subir audio a la nube.
- Subtitulado de vídeo en turco: integrado con un pipeline VAD que corte grabaciones largas en enunciados con unos cientos de milisegundos de margen, permite generar subtítulos que luego se posprocesan para añadir puntuación y mayúsculas (el modelo a veces las omite si el corte es ajustado).
- Atención al cliente por voz en un servidor modesto: con 31 millones de parámetros cabe en un contenedor pequeño y ofrece transcripción en tiempo casi real por lotes, con la ventaja de una licencia Apache-2.0 sin restricciones comerciales.
- Aplicaciones web en el navegador: el formato ONNX de sherpa-onnx permite ejecutar la transcripción en el cliente, evitando enviar audio a servidores y cumpliendo requisitos de privacidad.
- Normalización de números en aplicaciones de agenda o transporte: como el modelo devuelve cifras en palabras, un postprocesado convierte "kırk iki" en "42" para alimentar bases de datos de horarios, líneas de autobús o registros de pasajeros.
- Evaluación y anotación de corpus turcos: sirve como transcriptor de referencia para generar borradores de anotación sobre nuevos audios turcos antes de la revisión humana, gracias a su WER por debajo del 10 % en pruebas estándar.
- Transcripción en entornos con restricciones legales: al ser Apache-2.0 con fuentes de entrenamiento documentadas, encaja en organizaciones que exigen trazabilidad total de datos y uso comercial sin ataduras.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Métrica | Valor |
|---|---|---|
| FLEURS Turkish (test, tr_tr) | WER normalizado | 0,0921 |
| FLEURS Turkish (test, tr_tr) | CER normalizado | 0,0335 |
| Common Voice Scripted Speech 27.0 Turkish (test) | WER normalizado | 0,0916 |
| Common Voice Scripted Speech 27.0 Turkish (test) | CER normalizado | 0,0242 |
| Real-TurnTurk (conversacional, 6 hablantes) | WER normalizado | 0,3807 |

Datos adicionales de puntuación declarados en la model card:

| Aspecto | Recall |
|---|---|
| Comas en FLEURS Turkish test | 0,359 |
| Puntos en FLEURS Turkish test | 0,839 |
| Comas en Common Voice 27.0 Turkish test | 0,612 |
| Puntos en Common Voice 27.0 Turkish test | 0,939 |

No se han publicado en la información disponible resultados comparados con otros modelos en los mismos conjuntos.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal; el modelo (126,9 MB en NeMo) se ejecuta sin GPU y sin conexión a internet.
- VRAM estimada: no disponible en la información proporcionada; por el tamaño de pesos (unos 127 MB en punto flotante estándar), el consumo es mínimo en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU con unos pocos cientos de megabytes de VRAM sería suficiente.
- Cabe en cualquier GPU de consumo (y también en CPU), dado su tamaño de ~32 millones de parámetros.
- Opciones de despliegue: NeMo, transformers, sherpa-onnx (ONNX), parakeet.cpp (GGUF) y parakeet-mlx (MLX para Apple Silicon).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado en la información disponible modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento y licencia. La model card no incluye una tabla comparativa frente a otras alternativas de ASR turco.

## Limitaciones y advertencias

- Solo turco. No se midieron otros idiomas ni mezclas de turco con otras lenguas.
- No es streaming: procesa un enunciado cada vez; las grabaciones largas deben segmentarse con VAD y conservar unos cientos de milisegundos de audio alrededor de cada segmento, ya que un corte ajustado puede perder mayúsculas y puntuación.
- No realiza diarización ni informa de quién habla; las marcas de tiempo por palabra no fueron evaluadas.
- Los números salen en palabras; la aplicación debe convertirlos a dígitos si los necesita.
- Las comas se pierden con frecuencia (recall de 0,359 en FLEURS y 0,612 en Common Voice 27.0), frente a un recall de puntos alto (0,839 y 0,939).
- El habla conversacional es notablemente más difícil: WER normalizado de 0,3807 en Real-TurnTurk frente a 0,0921 en FLEURS; con solo 6 hablantes, el intervalo de confianza es amplio.
- El texto de entrenamiento de YODAS (4.326,6 de 4.696,2 horas) proviene de un reconocedor revisado por otro cuando no había subtítulos coincidentes; errores en los que ambos coincidieron pueden persistir.
- No se ha medido la precisión por género, edad o acento regional del hablante.
- Uso ético: la identificación, seguimiento o perfilado de hablantes queda fuera del alcance previsto, y no debe actuarse sobre una transcripción relativa a una persona sin revisión humana.
- Cada runtime (NeMo, transformers, sherpa-onnx, parakeet.cpp, MLX) tiene sus propias limitaciones, enumeradas en la sección "Known limitations" de la model card original.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin copyleft; requiere mantener avisos de licencia y atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/ufakzeka-kulak
- Versión original (ufakai): https://huggingface.co/ufakai/ufakzeka-kulak
- Árbol del commit original: https://huggingface.co/ufakai/ufakzeka-kulak/tree/886194bb06f71460169cd741e1fd8ed515fd9d1c
- Demo: https://kulak.ufakzeka.com
- Blog y página de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Página de la ficha: https://turkishai-blog.static.hf.space/kartlar/ufakzeka-kulak.html
- Dataset de prueba citado: https://huggingface.co/datasets/ymoslem/MediaSpeech
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv citadas en las etiquetas: https://arxiv.org/abs/2311.17741 · https://arxiv.org/abs/2310.02943 · https://arxiv.org/abs/2611.03605
