# turkishai/ufakzeka-kulak

## Resumen

ufakzeka-kulak ("kulak" significa oreja en turco) es un modelo de reconocimiento automático del habla (ASR) para turco desarrollado por ufak AI y entrenado desde cero. Con 31,56 millones de parámetros, está diseñado para transcribir voz en turco de forma totalmente offline, incluso en CPU, y se distribuye con los mismos pesos en múltiples formatos de ejecución: NeMo, transformers, sherpa-onnx, parakeet.cpp (GGUF) y parakeet-mlx (MLX).

El modelo emplea un codificador FastConformer (16 capas, ancho 256, 4 cabezas de atención y reducción temporal de 8) que alimenta dos salidas: un decodificador TDT (token-and-duration transducer) con duraciones 0, 1, 2, 3 y 4, y una cabeza CTC. La entrada es audio mono a 16 kHz con 80 características log-mel, procesado una locución cada vez.

Su relevancia actual radica en que cubre un hueco poco poblado: un ASR turco pequeño, con licencia Apache-2.0 (uso comercial permitido) y con la procedencia de sus datos de entrenamiento documentada en el archivo ATTRIBUTION.md. Además, la ficha advierte explícitamente de sus limitaciones, algo poco habitual en modelos de este segmento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decodificador TDT y cabeza CTC |
| Parametros totales | 31.564.935 (el archivo NeMo ocupa 126.955.520 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (una locución por vez; sin modelo de streaming) |
| Tipos de cuantizacion | float32, int8, f32 y q8_0 (parakeet.cpp); bfloat16 en MLX |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | NeMo (.nemo), safetensors (transformers-tdt), ONNX (sherpa-onnx), GGUF (parakeet.cpp), MLX |

## Arquitectura y entrenamiento

El modelo combina un codificador FastConformer de 16 capas con anchura 256, 4 cabezas de atención y una reducción temporal de 8. Sobre esa representación operan dos cabezales: un decodificador TDT con duraciones discretas 0 a 4 y una cabeza CTC clásica, lo que permite elegir entre decodificación transductora y CTC según el runtime. El vocabulario es un SentencePiece BPE de 1.024 piezas entrenado únicamente sobre las transcripciones de entrenamiento tras un proceso de descontaminación.

El entrenamiento se realizó desde cero sobre las fuentes documentadas en la model card: espnet/yodas_owsmv4, espnet/yodas3, espnet/yodas2, issai/Turkish_Speech_Corpus, cloud0day3/antalia-voice-corpus y cloud0day3/alania-speech-captions-tr. El cómputo total ascendió a 52,3 horas de sesión en GPU A100 de 80 GB, contabilizando entrenamiento, validación, configuración y guardado de checkpoints. No se indica el número de tokens ni si hubo RLHF o DPO (no disponible). Un detalle relevante de la model card: la mayor parte del texto de entrenamiento de los corpus YODAS (4.326,6 de 4.696,2 horas) fue escrito por un reconocedor del habla y comprobado por otro cuando no coincidía con subtítulos del cargador, de modo que los errores en los que ambos coincidieron permanecen en el texto de entrenamiento.

La salida del modelo es texto en turco con mayúsculas iniciales, puntos, comas, interrogaciones, apóstrofos y guiones dentro de palabras. El resto de puntuación del texto de entrenamiento se mapeó a estos signos (signos de exclamación a puntos; puntos y coma o dos puntos a comas). Los números se escriben como palabras ("iki bin yirmi ikide", no "2022'de") y las letras con circunflejo se escriben sin él.

## Capacidades

- Transcripción de voz en turco, una locución por vez, con audio mono a 16 kHz y 80 características log-mel.
- Dos métodos de decodificación: TDT (token-and-duration transducer) y CTC, ambos disponibles en los pesos publicados.
- Ejecución offline en CPU o GPU mediante NeMo, transformers, sherpa-onnx, parakeet.cpp (GGUF) y parakeet-mlx (MLX).
- Salida con puntuación básica y mayúsculas, aunque con comas a menudo ausentes (ver limitaciones).
- Cuantización a int8, f32 y q8_0 según el runtime.
- No soporta identificación de interlocutor, marca de tiempos a nivel de palabra ni streaming.

## Casos de uso

- Transcripción offline en portátil: con 31,56 millones de parámetros y soporte int8, el modelo puede ejecutarse en CPU sobre audio pregrabado, útil para actas de reuniones o notas de voz sin enviar datos a la nube.
- Subtitulado de contenidos turcos en servidor: usando la salida TDT en NeMo o los pesos GGUF en parakeet.cpp, se pueden subtitular grabaciones troceadas por detección de actividad de voz (VAD), dejando unos cientos de milisegundos de audio a cada lado de cada segmento, como hace la demo del proyecto.
- Integración web en navegador: el formato sherpa-onnx (float32 e int8) permite desplegar dictado en turco directamente en una página, sin backend, adecuado para formularios de acceso o accesibilidad.
- Dictado para aplicaciones de escritorio: con transformers (transformers-tdt/ o transformers-ctc/), se puede integrar en un editor de texto o sistema de notas con un pipeline estándar de Hugging Face.
- Despliegue en dispositivos Apple: la carpeta mlx/ con parakeet-mlx permite transcripción local en Mac (pesos float32 ejecutados en bfloat16, con la función de características del proyecto).
- Uso comercial en servicios de terceros: la licencia Apache-2.0 permite integrar el modelo en productos propietarios, siempre que se respeten las atribuciones de las fuentes de datos incluidas en ATTRIBUTION.md.
- Procesamiento por lotes de archivos de audio en servidores: gracias a la lista documentada de fuentes de entrenamiento, es adecuado para entornos donde la trazabilidad de los datos de entrenamiento sea un requisito.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados por un tercero):

| Conjunto de prueba | WER normalizado | CER normalizado |
|---|---|---|
| FLEURS Turkish (test) | 0,0921 | 0,0335 |
| Common Voice Scripted Speech 27.0 Turkish (test) | 0,0916 | 0,0242 |
| Real-TurnTurk (conversacional, 6 hablantes) | 0,3807 | no disponible |

Métricas adicionales de puntuación declaradas en la model card:

| Métrica | FLEURS Turkish test | Common Voice 27.0 Turkish test |
|---|---|---|
| Recall de comas | 0,359 | 0,612 |
| Recall de puntos | 0,839 | 0,939 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,56 millones de parámetros, los pesos en float32 ocupan aproximadamente 126 MB (tamaño del archivo NeMo reportado); en int8 o q8_0, menos de la mitad.
- GPU recomendadas para entrenamiento: el autor usó A100 80 GB (52,3 horas de sesión). Para inferencia, cualquier GPU con unos pocos cientos de MB libres es suficiente; no se publican cifras específicas de latencia o throughput.
- Cabe en GPU de consumo: sí, de forma holgada, en cualquier tarjeta actual con al menos 1-2 GB disponibles, y también en CPU según el autor.
- Opciones de despliegue: NeMo 3.0.0, transformers 5.20.1, sherpa-onnx 1.13.8, parakeet.cpp v0.6.1 (GGUF) y parakeet-mlx 0.5.3 con mlx 0.32.4.
- Comprobación de fidelidad: el autor verificó que las carpetas transformers-tdt/ y transformers-ctc/ producen los mismos token ids que NeMo en todos los enunciados de desarrollo; los archivos sherpa-onnx se comprobaron con ganancia de entrada 8 (CTC con el pad del usuario), y gguf/ en TDT y CTC.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos turcos en la información disponible, por lo que no se puede ofrecer una comparativa cuantitativa con alternativas.

| Modelo | Parámetros | Contexto | WER FLEURS tr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-kulak | 31,56 M | una locución por vez | 0,0921 (declarado) | Apache-2.0 | Hub de Hugging Face, múltiples runtimes |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo turco: no se midió el rendimiento en otros idiomas ni en turco mezclado con ellos.
- Una locución a la vez: no es un modelo de streaming. Las grabaciones largas deben trocearse con detección de actividad de voz, dejando unos cientos de milisegundos de contexto a cada lado; segmentos ajustados al habla pueden salir sin mayúsculas ni puntuación.
- No identifica al interlocutor, y las marcas de tiempo a nivel de palabra no fueron evaluadas.
- Los números salen como palabras; las aplicaciones que necesiten dígitos deben convertirlos.
- Las comas suelen faltar: recall de 0,359 en FLEURS Turkish test y 0,612 en Common Voice 27.0 Turkish test, frente a 0,839 y 0,939 para los puntos.
- Habla conversacional notablemente peor: WER normalizado de 0,3807 en Real-TurnTurk frente a 0,0921 en FLEURS, con un intervalo muy amplio por tener solo 6 hablantes.
- Posible contaminación de la verdad de referencia en el entrenamiento: 4.326,6 de 4.696,2 horas de YODAS provienen de transcripciones generadas por reconocedores automáticos; los errores en los que dos sistemas coincidían permanecen en el texto de entrenamiento.
- No se midió la precisión por género, edad o acento regional del hablante.
- La model card restringe el uso: identificación, seguimiento o perfilado de las personas que hablan queda fuera de alcance, igual que actuar sobre una transcripción relativa a una persona sin revisión humana.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener las atribuciones del archivo ATTRIBUTION.md; este repositorio es un espejo de ufakai/ufakzeka-kulak y el crédito pertenece a los autores originales.
- Cada runtime tiene sus propios límites, documentados en la sección "Known limitations" de la model card original.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/ufakzeka-kulak
- Repositorio original (espejo): https://huggingface.co/ufakai/ufakzeka-kulak
- Demo: https://kulak.ufakzeka.com
- Papers citados en las etiquetas: arxiv:2311.17741, arxiv:2310.02943, arxiv:2611.03605
- Datasets de entrenamiento: espnet/yodas_owsmv4, espnet/yodas3, espnet/yodas2, issai/Turkish_Speech_Corpus, cloud0day3/antalia-voice-corpus, cloud0day3/alania-speech-captions-tr
