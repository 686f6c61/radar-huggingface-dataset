# tts-hub/speaker_encoder_hasp

## Resumen

El speaker encoder H/ASP de tts-hub es un modelo de extraccion de embeddings de hablante que convierte audio de voz en vectores de 512 dimensiones (d-vectors), utilizados principalmente para clonacion de voz zero-shot en sistemas de sintesis de texto a voz (TTS). Se trata de una copia del modelo Edresson/Speaker_Encoder_H_ASP a la que se ha anadido el archivo de configuracion (`config.json`) para que pueda cargarse directamente con la libreria coqui-tts, sin modificar el checkpoint original.

Es el codificador empleado en el paper de YourTTS (arXiv:2112.02418) y por los modelos YourTTS incluidos en coqui-tts (`tts_models/multilingual/multi-dataset/your_tts` y `tts_models/multilingual/cml-tts/your_tts`). Su relevancia radica en que es el componente estandar para la clonacion de voz zero-shot en ese ecosistema y para medir la similitud de hablante (SECS) entre voz sintetizada y real. La arquitectura es una ResNet con attentive statistics pooling (H/ASP, segun Heo et al., 2020) entrenada sobre VoxCeleb 2 con 5.994 hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con attentive statistics pooling (H/ASP) |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con VoxCeleb 2, principalmente habla en ingles y otros idiomas del corpus) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoint PyTorch, cargable con coqui-tts) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H/ASP descrita por Heo et al. en 2020 (arXiv:2009.14153), desarrollada como sistema base de Clova para el VoxCeleb Speaker Recognition Challenge. Combina una red ResNet como extractor de caracteristicas con attentive statistics pooling, un mecanismo de agregacion atenta que pondera los frames del espectrograma para producir estadisticas robustas del hablante. La salida es un embedding de 512 dimensiones.

El entrenamiento se realizo sobre el conjunto de desarrollo de VoxCeleb 2, con 5.994 hablantes, usando una perdida combinada de softmax mas angular prototypical loss, una formulacion metrica que favorece que los embeddings de un mismo hablante queden agrupados angularmente en el espacio de representacion. La entrada es audio a 16 kHz, que el modelo convierte internamente en log mel espectrogramas de 64 bandas; el audio con otras frecuencias de muestreo se remuestrea automaticamente al cargarlo.

## Capacidades

- Extraccion de embeddings de hablante de 512 dimensiones (d-vectors) a partir de archivos de audio.
- Clonacion de voz zero-shot cuando se integra como codificador en modelos YourTTS de coqui-tts.
- Medición de similitud de hablante (SECS, speaker embedding cosine similarity) entre voz sintetizada y real, util para evaluacion de sistemas TTS.
- Generacion masiva de embeddings por hablante para entrenar modelos TTS con d-vectors (script `compute_embeddings.py`).
- Integracion como componente del speaker consistency loss durante el entrenamiento de modelos VITS/YourTTS.
- Remuestreo automatico de audio a 16 kHz y conversion interna a log mel espectrogramas de 64 bandas.

## Casos de uso

- Clonacion de voz zero-shot con YourTTS: se calcula el embedding de un clip corto de audio del hablante objetivo y se pasa al modelo YourTTS de coqui-tts para sintetizar texto nuevo con esa voz, sin necesidad de datos de entrenamiento especificos del hablante.
- Evaluacion de sistemas TTS: se usa el encoder para calcular la similitud de coseno (SECS) entre audios sintetizados y de referencia, una metrica estandar para medir fidelidad de voz en papers y pipelines de evaluacion automatica.
- Preparacion de datasets para entrenar TTS multihablante: el script `compute_embeddings.py` permite precalcular los d-vectors de todos los hablantes de un corpus y guardarlos en un archivo `speakers.pth` para entrenar modelos con embeddings precomputados.
- Entrenamiento de modelos VITS/YourTTS con speaker consistency loss: se configura `model_args.speaker_encoder_model_path` en el config del modelo para usar este encoder como extractor de embeddings durante el entrenamiento.
- Verificacion de hablante: comparando embeddings de dos grabaciones se puede estimar si pertenecen a la misma persona, util en sistemas de diarizacion posterior o control de identidad de voz.
- Indexacion y busqueda de voz: los embeddings de 512 dimensiones permiten construir indices vectoriales para buscar grabaciones por similitud de hablante en archivos de audio grandes.
- Analisis de datasets de voz: agrupacion (clustering) de grabaciones por hablante usando los d-vectors, por ejemplo para detectar duplicados o errores de etiquetado en corpus de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo deriva del sistema base de Clova para el VoxCeleb Speaker Recognition Challenge 2020 y se emplea como encoder de referencia en YourTTS, pero la model card no incluye metricas concretas de EER, accuracy ni SECS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un encoder de hablante relativamente ligero (ResNet sobre mel espectrogramas), es muy inferior a un LLM y funciona en GPUs de consumo.
- GPU recomendadas: no disponible; cualquier GPU moderna (incluso integrada) es suficiente para extraer embeddings; tambien puede ejecutarse en CPU.
- Consumer GPU: si, cabe sobradamente en GPUs de consumo como una RTX 3060 o superior; no se requieren aceleradores de centro de datos.
- Opciones de despliegue: coqui-tts (via `SpeakerManager` con el ID del repositorio de Hugging Face), con descarga automatica de pesos y configuracion mediante `huggingface_hub`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension del embedding | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tts-hub/speaker_encoder_hasp | ResNet + attentive statistics pooling (H/ASP) | 512 | VoxCeleb 2 (5.994 hablantes) | MIT | Hugging Face, integrado en coqui-tts |
| Edresson/Speaker_Encoder_H_ASP (original) | ResNet + attentive statistics pooling (H/ASP) | 512 | VoxCeleb 2 | MIT | Hugging Face (sin config.json para coqui-tts) |
| GE2E speaker encoder (baseline de YourTTS anterior) | LSTM con loss GE2E | 256 | no disponible | no disponible | incluido en versiones antiguas de coqui-tts |

La diferencia practica principal entre esta copia y el repositorio original es que aqui se incluye el `config.json`, lo que permite cargarlo directamente desde coqui-tts sin rutas de configuracion manuales.

## Limitaciones y advertencias

- El modelo esta entrenado con VoxCeleb 2 (principalmente habla en ingles y entrevistas de YouTube), por lo que su rendimiento puede degradarse con otros idiomas, acentos, ruido de fondo extremo o tipos de audio muy distintos (canto, telefonía de baja calidad).
- Entrada estandar de 16 kHz; aunque se remuestrea automaticamente, la calidad del embedding depende de la calidad del audio de entrada.
- Como todo modelo de embeddings de hablante, puede presentar sesgos por genero, edad o acento presentes en el dataset de entrenamiento; no se han documentado auditorias de sesgo.
- Los embeddings no deben usarse como unico mecanismo de verificacion de identidad en produccion; existen riesgos de suplantacion con voz sintetizada.
- No es un modelo de texto ni un LLM: no genera texto ni soporta tool calling; su funcion se limita a representar hablantes.
- La licencia MIT es muy permisiva, incluido el uso comercial, pero conviene revisar tambien los terminos del dataset VoxCeleb 2 para redistribucion de datos derivados.
- En el repositorio no se documentan parametros del modelo, cuantizaciones disponibles ni requisitos de hardware concretos.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/tts-hub/speaker_encoder_hasp
- Repositorio original: https://huggingface.co/Edresson/Speaker_Encoder_H_ASP
- coqui-tts (GitHub): https://github.com/idiap/coqui-ai-TTS
- Paper YourTTS (ICML 2022): https://arxiv.org/abs/2112.02418
- Paper H/ASP / Clova baseline (arXiv): https://arxiv.org/abs/2009.14153
- Codigo de entrenamiento original (voxceleb_trainer): https://github.com/clovaai/voxceleb_trainer
