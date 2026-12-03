# speech-uk/w2v-bert-v6

## Resumen

w2v-bert-v6 es un modelo de reconocimiento automático del habla (ASR) desarrollado por speech-uk, un proyecto centrado en tecnología del lenguaje para ucraniano. Se trata de un ajuste fino adicional del checkpoint speech-uk/w2v-bert-v5, entrenado sobre 820 horas nuevas de audio de YouTube en ucraniano, ruso e inglés, procedentes de fragmentos de YODAS v3.1 que no se habían utilizado en versiones anteriores. El modelo resuelve la transcripción multilingüe en estos tres idiomas con salida que incluye mayúsculas, puntuación y dígitos tal como aparecen en subtítulos.

Arquitectura wav2vec2-bert con cabeza CTC, 607,5 millones de parámetros y licencia Apache 2.0. Emplea un tokenizador SentencePiece de 1801 piezas compartido con las versiones v3, v4 y v5, y se distribuye junto con modelos de lenguaje KenLM de 4-gramas para decodificación CTC con fusión superficial (shallow fusion). Es relevante porque mejora a v5 en todos los idiomas cuando se usa con el KenLM basado en Wikipedia, alcanzando un WER global de 7,12 en FLEURS dev, y porque mantiene un coste de entrenamiento muy bajo (17 horas en una sola RTX 3090).

El checkpoint publicado corresponde al final de la época 3 de un entrenamiento planificado a 10 épocas, por lo que el autor indica que publicará checkpoints mejores en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert con cabeza CTC |
| Parametros totales | 607.524.425 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 80 s en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/ONNX) |
| Idiomas soportados | ucraniano (uk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tokenizador SentencePiece (`tokenizer.model`); KenLM en `lm/` y `lm-wiki/` |

## Arquitectura y entrenamiento

El modelo parte de los pesos de w2v-bert-v5 (época 10) y continúa el entrenamiento durante 3 épocas adicionales (59.897 pasos de optimizador) con tasa de aprendizaje 1,5e-5, 2.995 pasos de warm-up y decaimiento lineal hasta 0. Los lotes agrupan clips de longitud similar con hasta 80 s de audio rellenado, dos lotes por paso, en bf16, con SpecAugment de enmascaramiento temporal 0,05 y los kernels de w2v-bert-fast, todo ello en una única RTX 3090 durante unas 17 horas.

Los datos de entrenamiento son 538.344 clips (820,06 h, 9.651 vídeos) de YODAS v3.1: 285,03 h de ucraniano, 267,10 h de ruso y 267,93 h de inglés. El corte se realiza por actividad de voz (PulseVAD de extract-speech) y por tiempos de subtítulo; la transcripción se genera con tinyasr (`en-ru-uk`) y solo se conservan clips donde tinyasr coincide con los subtítulos del vídeo (CER ≤ 0,15, sin palabras alucinadas, sin palabras de subtítulo perdidas en los bordes, proporción de habla ≥ 0,3). El texto de entrenamiento es la hipótesis de tinyasr. Las características de entrada son pilas log-mel de 160 dimensiones extraídas con el paquete `asr_features` incluido en el repositorio.

## Capacidades

- Transcripción de voz a texto en ucraniano, ruso e inglés con un único modelo.
- Salida con mayúsculas, puntuación y dígitos tal como los escriben los subtítulos.
- Decodificación greedy o beam search CTC con fusión superficial de KenLM de 4-gramas (dos opciones: `lm/` con transcripciones y `lm-wiki/` con 127 millones de palabras de Wikipedia).
- Manejo de audio de 16 kHz mono, con media eliminada y normalización de pico.
- No soporta `pipeline("automatic-speech-recognition")` ni `AutoProcessor` estándar: requiere el paquete `asr_features` y código manual.
- No se documentan tool calling, agentes, modo thinking, visión ni audio más allá de ASR.

## Casos de uso

- Subtitulado automático de vídeo en ucraniano, ruso e inglés: el modelo genera texto con puntuación y mayúsculas, adecuado para publicar subtítulos directamente sin postprocesado intensivo.
- Transcripción de reuniones y entrevistas multilingües: un solo checkpoint cubre los tres idiomas, lo que simplifica pipelines que antes requerían tres modelos separados.
- Indexación y búsqueda de archivos audiovisuales: la salida con puntuación y dígitos facilita la indexación textual de contenido de YouTube y archivos de medios.
- Generación de corpus para entrenamiento de otros modelos: al estar entrenado sobre habla espontánea de YouTube, sirve para transcribir grandes volúmenes de audio con coste computacional bajo (una RTX 3090 basta para el ajuste fino).
- Asistentes de voz y dictado en entornos de habla ucraniana y rusa, donde la oferta de modelos ASR abiertos es más limitada que en inglés.
- Investigación en ASR multilingüe de bajos recursos: la receta completa (selección por acuerdo con subtítulos, tinyasr, KenLM) es reproducible y está documentada.
- Transcripción con corrección léxica: el uso de `lm-wiki/` reduce el WER de 9,31 a 7,12 en FLEURS dev, útil cuando se prioriza precisión sobre latencia.

## Benchmarks y rendimiento

Resultados en FLEURS dev (1075 enunciados, 3,07 h), WER con reglas de puntuación: sin distinguir mayúsculas, sin puntuación, ё = е, apóstrofos unificados, números comparados tal como se escriben.

| Configuracion | uk | ru | en | all |
|---|---:|---:|---:|---:|
| w2v-bert-v5, greedy | 8,00 | 6,55 | 12,33 | 9,27 |
| w2v-bert-v6, greedy | 8,03 | 6,40 | 12,52 | 9,31 |
| w2v-bert-v5 + `lm/` (alpha 0,3, beta -0,5) | 7,55 | 6,60 | 10,82 | 8,56 |
| w2v-bert-v6 + `lm/` (alpha 0,2, beta -1) | 7,64 | 6,15 | 10,56 | 8,34 |
| w2v-bert-v5 + `lm-wiki/` (alpha 0,4, beta -1) | 6,22 | 5,72 | 9,72 | 7,46 |
| w2v-bert-v6 + `lm-wiki/` (alpha 0,4, beta 0) | 6,15 | 5,29 | 9,25 | 7,12 |

El ancho de haz es 64 en todas las filas con LM. Con decodificación greedy, v6 está a la par de v5; con `lm-wiki/`, v6 mejora en todos los idiomas (0,34 puntos globales: uk 0,07, ru 0,43, en 0,47). El óptimo de pesos del LM es plano: `lm-wiki/` da 7,12-7,25 para alpha 0,3-0,5 y beta -1 a 0. No se usó FLEURS test. Antes de construir `lm-wiki/`, se eliminaron de Wikipedia las frases que compartían una secuencia de 8 palabras con FLEURS dev o test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-2,5 GB en fp16/bf16 para los 607,5 M de parámetros, más el espacio del KenLM (tamaño no especificado en la información disponible).
- GPU recomendadas: el ajuste fino se realizó en una RTX 3090; para inferencia basta una GPU consumer moderna (RTX 3060 o superior) o incluso CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y el paquete `asr_features` (Linux x86-64, glibc 2.34+, Python 3.10+); no es compatible con el pipeline estándar de ASR. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no para CTC de audio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | WER FLEURS dev (all) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| speech-uk/w2v-bert-v6 | 607,5 M | uk, ru, en | no disponible | 7,12 (con `lm-wiki/`) | Apache 2.0 | Hugging Face |
| speech-uk/w2v-bert-v5 | no disponible | uk, ru, en | no disponible | 7,46 (con `lm-wiki/`) | Apache 2.0 | Hugging Face |
| whisper-large-v3 | 1.550 M | multilingüe (99 idiomas) | 30 s por ventana | no disponible en esta ficha | MIT | OpenAI / Hugging Face |
| Vosk / Kaldi uk | no disponible | uk | no disponible | no disponible | Apache 2.0 | varios |

La comparación con Whisper y Vosk es orientativa: no se han publicado en la información disponible resultados de esos modelos con las mismas reglas de puntuación en FLEURS dev, por lo que los WER no son directamente comparables.

## Limitaciones y advertencias

- El checkpoint publicado es el final de la época 3 de 10; el autor indica que publicará checkpoints mejores, por lo que el rendimiento puede cambiar con revisiones futuras.
- La validación en FLEURS dev muestra que la primera época con datos nuevos y tasa de aprendizaje máxima degrada la precisión greedy (9,26 en el paso 0 frente a 9,86 tras la época 1), recuperada con el decaimiento; la mejora real aparece con el modelo de lenguaje.
- No es compatible con `pipeline("automatic-speech-recognition")` ni `AutoProcessor`: requiere el paquete `asr_features` y código manual, lo que complica su integración en stacks estándar.
- Solo cubre ucraniano, ruso e inglés; no se documenta soporte para otros idiomas ni code-switching.
- Riesgo de alucinación y errores en habla con ruido, acentos no representados en YODAS o audio que no sea de 16 kHz mono normalizado.
- Los datos de entrenamiento provienen de YouTube y de transcripciones automáticas de tinyasr filtradas por acuerdo con subtítulos, lo que puede introducir sesgos de dominio (habla de vídeos, no de conversación telefónica o reuniones formales).
- El WER en inglés (9,25 con `lm-wiki/`) es notablemente superior al de ucraniano y ruso, por lo que no es la mejor opción para inglés frente a modelos especializados.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo.
- El KenLM `lm-wiki/` requiere eliminar frases de Wikipedia que solapen con FLEURS para evitar contaminación; en producción conviene revisar el dominio del LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speech-uk/w2v-bert-v6
- Modelo base v5: https://huggingface.co/speech-uk/w2v-bert-v5
- Dataset de transcripciones v4/v5: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Dataset YODAS v3.1: https://huggingface.co/datasets/espnet/yodas3.1
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Wikipedia monthly: https://huggingface.co/datasets/omarkamali/wikipedia-monthly
- Repositorio extract-speech: https://github.com/RustedBytes/extract-speech
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Repositorio w2v-bert-fast: https://github.com/Wataru-Nakata/w2v-bert-fast
