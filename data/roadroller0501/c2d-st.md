# roadroller0501/C2D-ST

## Resumen

C2D-ST (Continuous 2D Spectral–Temporal Transformer) es un modelo de verificación de hablante desarrollado por Seongwook Ham y Thien-Phuc Doan, publicado en la conferencia Interspeech 2026. No es un modelo generativo de lenguaje, sino un extractor de embeddings de hablante: recibe audio de voz mono a 16 kHz y devuelve un vector de 192 dimensiones que representa la identidad del hablante, pensado para tareas de verificación y reconocimiento de hablante.

El modelo se entrenó sobre VoxCeleb2 dev (5.994 hablantes) y posteriormente se ajustó con Large Margin Fine-Tuning (LMFT). Su relevancia reside en que combina una representación espectral-temporal continua en 2D con un transformer, logrando errores de igual error rate (EER) por debajo del 0,3 % en VoxCeleb1-O con scoring AS-Norm + QMF, unos resultados competitivos para un modelo de solo 6,9 millones de parámetros.

Los pesos se distribuyen como state_dicts de PyTorch con nomenclatura de claves de ESPnet, bajo licencia Apache 2.0, e incluyen listas auxiliares para reproducir el cohorte AS-Norm y las pruebas QMF del artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 2D espectral-temporal continuo (C2D-ST) |
| Parametros totales | 6.913.172 (modelo LMFT de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (los ficheros de `lists/` derivan de VoxCeleb2, CC BY 4.0, y no estan cubiertos por Apache 2.0) |
| Formato de pesos | PyTorch state_dict (`.pth`) con claves de ESPnet |

## Arquitectura y entrenamiento

C2D-ST es un transformer que opera sobre una representación bidimensional continua espectral-temporal del audio de entrada, en lugar de las tradicionales características 1D tipo log-mel o MFCC. El modelo procesa voz mono a 16 kHz y produce un embedding de hablante de 192 dimensiones como salida directa del proyector (sin normalización L2; el scoring se realiza con similitud coseno).

El entrenamiento se realizó en dos fases: primero sobre VoxCeleb2 dev con 5.994 hablantes, y después con Large Margin Fine-Tuning (LMFT). El repositorio incluye además una cabeza SphereFace2 en el fichero `c2dst_lmft_with_loss.pth` para continuar el ajuste fino. El artículo asocia al modelo un cohorte AS-Norm y un conjunto de pruebas QMF, cuyas listas (identificadores de enunciados y recuentos de muestras, sin rutas ni audio) se distribuyen en la carpeta `lists/`.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de voz mono a 16 kHz.
- Verificación de hablante (misma persona / distinta persona) mediante similitud coseno entre embeddings.
- Reconocimiento e identificación de hablante en conjuntos cerrados o abiertos.
- Scoring con normalización AS-Norm y con QMF (Quality Measurement Framework) según el protocolo del artículo.
- Ajuste fino adicional gracias a la cabeza SphereFace2 incluida en `c2dst_lmft_with_loss.pth`.
- Integración con los ecosistemas ESPnet y WeSpeaker mediante las recetas y scripts del repositorio.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales más allá del audio de voz.

## Casos de uso

- Verificación biométrica de voz en control de acceso: el modelo compara el embedding de una muestra de inscripción con el de una muestra de prueba mediante similitud coseno, con EER de 0,293 % en VoxCeleb1-O usando AS-Norm + QMF.
- Autenticación en banca telefónica o atención al cliente: permite confirmar la identidad del usuario en llamadas grabadas a 16 kHz, con un modelo de solo 6,9 M de parámetros que cabe en CPU o GPU de gama baja.
- Diarización y atribución de hablante: los embeddings de 192 dimensiones sirven como entrada a un clustering (por ejemplo, spectral clustering) para segmentar reuniones o transcripciones por interlocutor.
- Detección de fraude y suplantación de identidad: comparar la voz de una llamada entrante con la voz registrada del cliente para detectar intentos de impersonación.
- Indexación y búsqueda de archivos de audio: generar embeddings para cada segmento de un archivo y recuperar por similitud coseno todos los fragmentos de un mismo hablante en grandes archivos.
- Investigación en reconocimiento de hablante: el repositorio y las listas QMF/AS-Norm permiten reproducir los resultados del artículo y comparar variantes de scoring (AS-Norm frente a AS-Norm + QMF).
- Integración en pipelines de ESPnet o WeSpeaker: aprovechar las recetas existentes para entrenamiento, evaluación y despliegue dentro de un stack de procesamiento de voz ya establecido.

## Benchmarks y rendimiento

Resultados en VoxCeleb1 medidos con los pesos publicados y el código del repositorio (EER % / minDCF con P_target = 0,01):

| Scoring | Listas de cohorte y QMF | Vox1-O | Vox1-E | Vox1-H |
|---|---|---|---|---|
| AS-Norm | generadas por el código (cohorte igual al del artículo) | 0,308 / 0,0338 | 0,438 / 0,0452 | 0,798 / 0,0769 |
| AS-Norm + QMF | las del artículo (`lists/`) | 0,293 / 0,0339 | 0,440 / 0,0440 | 0,793 / 0,0762 |
| AS-Norm + QMF | generadas por el código | 0,293 / 0,0346 | 0,441 / 0,0442 | 0,797 / 0,0766 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 6,9 M de parámetros el modelo ocupa del orden de decenas de MB en fp32, por lo que la memoria necesaria es mínima.
- GPU recomendadas: cualquier GPU con soporte PyTorch es suficiente; no se requieren aceleradores de gama alta como A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y probablemente también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el repositorio oficial (`python -m c2dst.infer --ckpt ... enroll.wav test.wav`), además de recetas de ESPnet y WeSpeaker; no se mencionan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de verificación de hablante en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de extractores de embeddings de hablante tipo ECAPA-TDNN o x-vector de WeSpeaker, pero no se han publicado en esta ficha números de esos modelos para comparar directamente.

| Modelo | Parametros | Contexto | Vox1-O EER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C2D-ST (LMFT) | 6,9 M | no aplica | 0,293 % (AS-Norm + QMF) | Apache 2.0 | Hugging Face + GitHub |
| Alternativas (ECAPA-TDNN, x-vector, etc.) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El embedding de salida no está normalizado en L2; es responsabilidad del usuario aplicar similitud coseno o normalización antes de comparar.
- El modelo está entrenado específicamente sobre VoxCeleb2 (hablantes mayoritariamente en inglés); el rendimiento en otros idiomas o dominios acústicos no está documentado.
- Los ficheros de `lists/` derivan de metadatos de VoxCeleb2 (CC BY 4.0) y no están cubiertos por la licencia Apache 2.0 de los pesos; hay que respetar ambas licencias por separado.
- Los resultados publicados dependen del protocolo de scoring (AS-Norm y QMF); sin esas etapas el EER empeora (0,308 % en Vox1-O frente a 0,293 %).
- Riesgo de degradación en audio con ruido, canales telefónicos o muestreo distinto de 16 kHz; no se documentan métricas fuera de VoxCeleb.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y no debe usarse para tareas distintas de la verificación/reconocimiento de hablante.
- No se han publicado datos de sesgo por género, edad o acento; conviene evaluar el modelo en el dominio concreto de despliegue antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/roadroller0501/C2D-ST
- Repositorio GitHub: https://github.com/roadroller0501/C2D-ST
- Documentación de código y recetas: https://github.com/roadroller0501/C2D-ST/blob/main/docs/code.md
- VoxCeleb2 (dataset): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
- Cita: Ham, Seongwook y Doan, Thien-Phuc. "Continuous 2D Spectral–Temporal Transformer for Speaker Verification", Proc. Interspeech 2026, Sídney (Australia).
