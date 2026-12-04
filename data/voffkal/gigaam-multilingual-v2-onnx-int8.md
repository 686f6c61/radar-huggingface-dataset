# voffkal/gigaam-multilingual-v2-onnx-int8

## Resumen

GigaAM-Multilingual-v2 ONNX int8 es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) GigaAM-Multilingual-v2, desarrollado originalmente por el equipo GigaAM de Sber (salute-developers). El modelo original es un sistema RNN-T (Recurrent Neural Network Transducer) entrenado para transcribir voz en 21 idiomas, con especial atención al kazajo y al ruso. Esta versión, publicada por el usuario voffkal, reempaqueta el modelo para su ejecución en CPU mediante ONNX Runtime, cuantizando el codificador a int8 dinámico (QInt8) y añadiendo una salida adicional que permite obtener marcas temporales a nivel de palabra.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (778 MB frente a los 2,9 GB del codificador en fp32) para desplegar ASR multilingüe en entornos sin GPU, con un rendimiento en WER que, según las mediciones del autor, supera a alternativas como GigaAM-Multilingual large CTC int8 y Parakeet TDT 0.6B v3 int8 en los conjuntos de evaluación empleados.

El modelo mantiene la licencia MIT del original y está pensado para aplicaciones de transcripción con necesidad de timestamps por palabra, como subtitulado o análisis de audio. No se trata de un modelo de lenguaje generativo, sino de un sistema ASR especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Recurrent Neural Network Transducer) con codificador transformer y decodificador LSTM, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del codificador; no especificada) |
| Tipos de cuantizacion | int8 dinámico (QInt8) en el codificador; resto de componentes en precisión original |
| Idiomas soportados | 21: kk, ru, en, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | ONNX (rnnt_encoder.onnx, rnnt_advance.onnx); vocabularios en JSON (SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un transductor RNN-T. El codificador procesa la señal de audio en forma de log-mel (audio_signal con forma [1, 64, T]) y produce representaciones de alta dimensión (head_outputs con 320 dimensiones por frame). El decodificador y la red de unión se ejecutan en un bucle greedy dentro del grafo rnnt_advance.onnx, que devuelve tanto los tokens como el número de frame del codificador asociado a cada token, lo que permite calcular el tiempo de inicio de cada palabra. El modelo incorpora un vector de idioma (language_vector) de 32 dimensiones en one-hot, donde el slot 0 corresponde a detección automática y los slots 1 a 21 a cada uno de los idiomas del manifiesto.

La conversión a ONNX realizada por voffkal cuantiza el codificador a int8 dinámico, reduciendo su tamaño de 2,9 GB a 778 MB. Según el autor, la pérdida de precisión frente a fp32 es de solo −0,03 puntos porcentuales en WER, lo que considera no significativa. El modelo conserva dos cabezas de salida: e2e (con puntuación, mayúsculas y números) y raw (transcripción literal). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla y se remite al modelo original.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con detección automática de idioma o selección explícita mediante vector one-hot.
- Dos cabezas de decodificación: e2e (puntuación, mayúsculas y normalización de números) y raw (transcripción literal sin normalizar).
- Generación de marcas temporales a nivel de palabra gracias a la salida frames del grafo advance, que asocia cada token a un frame del codificador.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Soporte de audio de 16 kHz mono como entrada (según el ejemplo de inferencia).
- No incluye tool calling, function calling, capacidades de agente ni razonamiento multi-paso; es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático con timestamps por palabra: la salida frames permite generar subtítulos sincronizados a nivel de palabra, útil para vídeo, podcasts o accesibilidad, sin necesidad de GPU.
- Transcripción de reuniones y llamadas en ruso o kazajo: el modelo maneja la cabeza e2e con puntuación y mayúsculas, lo que facilita la lectura directa de actas; su RTF de 0,017–0,020 en CPU permite procesar audio en tiempo casi real.
- Atención al cliente basada en voz en entornos multilingües: al soportar 21 idiomas y detección automática, puede transcribir conversaciones de usuarios de distintas regiones sin cambiar de modelo.
- Análisis de audio para investigación lingüística: la transcripción literal (cabeza raw) y los timestamps permiten estudiar duración de palabras, pausas y patrones fonéticos en corpus como FLEURS.
- Despliegue en dispositivos edge o servidores sin GPU: el tamaño de 778 MB del codificador int8 y la ejecución vía ONNX Runtime lo hacen adecuado para contenedores ligeros o Raspberry Pi, siempre que se acepte el RTF medido.
- Generación de índices de búsqueda sobre archivos de audio: transcribir grandes volúmenes de grabaciones en kazajo, ruso o inglés para permitir búsqueda por texto, con la ventaja de la licencia MIT para uso comercial.
- Preprocesamiento para pipelines de NLP: la salida con puntuación (e2e) puede alimentar directamente modelos de resumen o traducción sin postprocesado adicional.

## Benchmarks y rendimiento

Los datos proceden de las mediciones del autor en CPU (Apple Silicon M5, onnxruntime, 8 hilos, cabeza e2e). Los intervalos de confianza son bootstrap pareado al 95%.

| Conjunto | Modelo | WER | WER sin frases con cifras | RTF |
|---|---|---|---|---|
| FLEURS kk (842 clips) | GigaAM-Multilingual large CTC int8 | 5,95 % | 4,39 % | 0,019 |
| FLEURS kk (842 clips) | Esta conversión (auto) | 4,18 % | 3,54 % | 0,017 |
| FLEURS en (647 clips) | Parakeet TDT 0.6B v3 int8 | 6,59 % | 5,88 % | 0,012 |
| FLEURS en (647 clips) | Esta conversión (auto) | 4,83 % | 4,39 % | 0,017 |
| SOVA RuDevices (400 frases) | GigaAM-v4 int8 | 11,62 % | — | 0,0085 |
| SOVA RuDevices (400 frases) | Esta conversión (auto) | 11,00 % | — | 0,020 |
| SOVA RuDevices (400 frases) | Esta conversión (ru) | 10,74 % | — | 0,020 |
| Golos farfield (400 frases) | GigaAM-v4 int8 | 5,32 % | — | — |
| Golos farfield (400 frases) | Esta conversión (ru) | 4,20 % | — | — |

El autor señala que casi la mitad de la ventaja en kazajo frente a CTC se debe al formato de los números (la referencia FLEURS escribe cifras y la CTC palabras). La comparación con GigaAM-v4 en ruso muestra una mejora de −0,88 pp en SOVA y −1,12 pp en Golos, a costa de ser 2,4 veces más lento y 3 veces más grande. Los 18 idiomas restantes no fueron medidos.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. El codificador int8 ocupa 778 MB en disco y se carga en memoria RAM.
- GPU recomendadas: no especificadas; el autor solo reporta ejecución en CPU. Podría ejecutarse en GPU vía ONNX Runtime con proveedor CUDA, pero no hay datos de rendimiento.
- GPU de consumo: irrelevante para el caso de uso principal; no se han publicado pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: ONNX Runtime en CPU (probado), con el script infer.py incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: RTF de 0,017 en kazajo e inglés y 0,020 en ruso sobre Apple Silicon M5 con 8 hilos. En hardware x86 los valores pueden variar y no se han publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | WER kk (FLEURS) | WER ru (SOVA) | WER en (FLEURS) | Licencia | Tamaño |
|---|---|---|---|---|---|---|---|
| Esta conversión (int8) | RNN-T ONNX | 21 | 4,18 % | 10,74 % (ru) | 4,83 % | MIT | 778 MB |
| GigaAM-Multilingual large CTC int8 | CTC ONNX | multilingüe | 5,95 % | no disponible | no disponible | MIT (presumible) | no disponible |
| Parakeet TDT 0.6B v3 int8 | TDT ONNX | inglés (principal) | no disponible | no disponible | 6,59 % | no disponible | no disponible |
| GigaAM-v4 int8 | ASR ONNX | ruso | no disponible | 11,62 % | no disponible | MIT (presumible) | 240 MB |

La comparación no es homogénea: Parakeet está orientado al inglés y GigaAM-v4 al ruso, por lo que los WER no son directamente comparables entre sí. La ventaja de esta conversión es la combinación de multilingüismo, timestamps por palabra y licencia MIT en un paquete ejecutable en CPU.

## Limitaciones y advertencias

- Los idiomas kazajo e inglés solo se evaluaron sobre lectura de FLEURS; no hay datos de habla espontánea en esos idiomas. La única evaluación con habla real es en ruso (SOVA).
- No se comprobó el solapamiento entre FLEURS y los datos de entrenamiento del modelo original ni de Parakeet, por lo que los WER podrían estar optimistas.
- Los otros 18 idiomas declarados no tienen mediciones publicadas.
- El modelo puede alucinar o producir transcripciones incorrectas en audio con ruido, acentos no vistos o vocabulario técnico; no se han publicado análisis de sesgos.
- La licencia MIT permite uso comercial, pero los pesos originales pertenecen a los autores de GigaAM; esta conversión solo añade la cuantización int8 y la salida frames.
- El rendimiento medido es en Apple Silicon M5; en otras CPU el RTF puede diferir y no se ha documentado.
- Es un modelo ASR, no un LLM: no soporta instrucciones en lenguaje natural, tool calling ni razonamiento. Cualquier uso generativo requeriría un modelo adicional.
- El vector de idioma debe construirse correctamente en one-hot; un slot erróneo puede degradar la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voffkal/gigaam-multilingual-v2-onnx-int8
- Repositorio original de GigaAM: https://github.com/salute-developers/GigaAM
- Conversión GigaAM-Multilingual large CTC int8: https://huggingface.co/istupakov/gigaam-multilingual-large-ctc-onnx
- Conversión GigaAM-v4 int8: https://huggingface.co/voffkal/gigaam-v4-onnx-int8
- Conversión Parakeet TDT 0.6B v3 int8: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
