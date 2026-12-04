# zealerx/campplus-mlx

## Resumen

CAM++ para MLX es una conversión del modelo de embeddings de hablante CAM++ desarrollado originalmente por FunASR (grupo 3D-Speaker, entrenado sobre CN-Celeb) al framework MLX de Apple, lo que permite ejecutarlo de forma nativa en Apple Silicon sin dependencia de PyTorch. El modelo produce embeddings de hablante de 192 dimensiones, que son vectores densos que representan la identidad vocal de una persona y que se emplean como base para tareas de verificación de hablante, diarización y clasificación de audio.

La conversión la firma el usuario zealerx mediante la herramienta speech-mlx, que reimplementa el pipeline de preprocesado (filtros Kaldi en numpy) y la red en MLX. Se trata de un modelo de tamaño reducido, orientado a inferencia en local sobre hardware de Apple, no a entrenamiento. Su relevancia actual radica en que permite integrar verificación de hablante en aplicaciones macOS/iOS sin necesidad de GPU dedicada ni de un stack de PyTorch.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face y en el repositorio speech-mlx; los datos que no aparecen en dichas fuentes se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para embeddings de hablante CAM++ (3D-Speaker), reimplementada en MLX; preprocesado con filterbanks Kaldi en numpy |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; procesa clips de audio, típicamente 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma; entrenado sobre CN-Celeb) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos para MLX; tamano del repo reportado como 0.0 GB) |
| Dimension del embedding | 192 |
| Frecuencia de muestreo | 16 kHz |
| Libreria | MLX (Apple Silicon) |
| Modelo base | funasr/campplus |

## Arquitectura y entrenamiento

El modelo original CAM++ es una red neuronal diseñada específicamente para la extracción de embeddings de hablante, propuesta dentro del ecosistema 3D-Speaker de FunASR. La versión publicada aquí es una conversión de pesos y de código al framework MLX, manteniendo la misma topología de red y sustituyendo el front-end de extracción de características por una implementación de filterbanks Kaldi en numpy. El resultado es un pipeline completo que no requiere PyTorch en tiempo de inferencia.

En cuanto al entrenamiento, la model card indica que el modelo base fue entrenado sobre el corpus CN-Celeb, un conjunto de audio en mandarín de hablantes célebres. No se detallan en la información disponible el número de horas de audio, la composición exacta del dataset, ni si se aplicaron etapas de fine-tuning adicionales. La conversión a MLX no introduce reentrenamiento: se limita a trasladar los pesos y a verificar la equivalencia numérica con el original, reportando una similitud coseno de 0.99999999999 y una diferencia máxima de 1.2e-5 frente a los embeddings de FunASR sobre el mismo audio a 16 kHz.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificación de hablante (speaker verification): comparación de embeddings mediante similitud coseno para decidir si dos clips pertenecen a la misma persona.
- Identificación de hablante (speaker identification) contra una galería de embeddings registrados.
- Clasificación de audio a nivel de clip, según el pipeline declarado (`audio-classification`).
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch.
- Preprocesado integrado: filterbanks Kaldi implementados en numpy.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo de texto.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidades multilingües: no aplica directamente; el comportamiento depende del idioma de entrenamiento (mandarín, CN-Celeb) y no se documenta generalización a otros idiomas.

## Casos de uso

- Verificación biométrica de voz en aplicaciones macOS/iOS: el modelo genera un embedding de 192 dimensiones por clip y la aplicación compara con el vector registrado del usuario mediante similitud coseno, todo en local gracias a MLX.
- Control de acceso por voz en dispositivos Apple: integración del embedding como factor adicional de autenticación en apps de escritorio, sin enviar audio a servidores externos.
- Diarización de reuniones y transcripciones: segmentar un audio largo y agrupar los embeddings por hablante para etiquetar quién habla en cada tramo, combinándolo con un ASR.
- Indexación y búsqueda de archivos de audio: generar embeddings de todos los clips de un archivo y permitir búsquedas del tipo "encuentra las intervenciones de esta persona" mediante distancia coseno.
- Detección de suplantación o duplicados en archivos de audio: comparar embeddings entre clips para identificar grabaciones del mismo hablante o detectar inconsistencias en un corpus.
- Prototipado e investigación en procesamiento de voz sobre Apple Silicon: al no requerir PyTorch ni GPU dedicada, sirve para experimentar con pipelines de speaker verification en un Mac portátil.
- Preprocesado en pipelines de datos de audio: extraer embeddings masivamente como característica intermedia para modelos posteriores de clasificación o clustering.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la paridad numérica con el modelo original de FunASR: similitud coseno de 0.99999999999 y diferencia máxima de 1.2e-5 sobre el mismo audio a 16 kHz. No se aportan cifras de EER, accuracy ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de embeddings de hablante de tamano reducido, se espera un consumo de memoria muy bajo, pero no se documenta una cifra concreta.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está diseñado para Apple Silicon (CPU/GPU unificada de los chips M-series). No se documenta soporte para A100, H100 o RTX 4090.
- Cabe en consumer GPU: no disponible; el objetivo declarado es ejecución en Apple Silicon, no en GPU NVIDIA.
- Opciones de despliegue: paquete `speech-mlx` instalado desde el repositorio de GitHub (`pip install "speech-mlx[indextts,dots] @ git+https://github.com/xiaozealer/speech-mlx"`), con la API `CAMPPlus.from_pretrained(...).embedding("clip_16k.wav")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zealerx/campplus-mlx | no disponible | audio 16 kHz | 192 dim | Apache 2.0 | Hugging Face, MLX |
| funasr/campplus (original) | no disponible | audio 16 kHz | 192 dim | Apache 2.0 (según modelo base) | Hugging Face, PyTorch/FunASR |
| Modelos de speaker embedding tipo ECAPA-TDNN / x-vector | no disponible | audio 16 kHz | variable (192-512 dim) | variable según implementación | SpeechBrain, Kaldi, etc. |

La comparación cuantitativa de rendimiento (EER, accuracy) entre estas alternativas no está disponible en la información proporcionada. La diferencia principal entre la versión MLX y el original de FunASR es el runtime: MLX frente a PyTorch, con paridad numérica verificada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base se entrenó sobre CN-Celeb (audio en mandarín de celebridades), por lo que su comportamiento en otros idiomas, acentos o condiciones acústicas no está documentado y puede degradarse.
- Riesgo de alucinación: no aplica en el sentido generativo; el riesgo es la falsa aceptación o rechazo en verificación de hablante, que debe calibrarse con umbrales propios.
- Limitaciones de contexto o idioma: no se documenta el rendimiento fuera del dominio de entrenamiento; no hay información sobre robustez frente a ruido, reverberación o canales telefónicos.
- Restricciones de licencia: Apache 2.0, según la model card; se indica que se aplica la licencia del modelo original y que el archivo de licencia está en el repositorio. Conviene verificar la licencia de `funasr/campplus` antes de uso comercial.
- Caveats para producción: el modelo tiene 17 descargas y 0 likes, lo que sugiere poca validación comunitaria; el tamano del repo se reporta como 0.0 GB, lo que puede indicar un empaquetado incompleto o pesos referenciados externamente. La dependencia de `speech-mlx` instalado desde Git (no desde PyPI) añade riesgo de reproducibilidad.
- El modelo no es generativo ni conversacional: no debe emplearse para tareas de texto, razonamiento o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/zealerx/campplus-mlx
- Modelo base: https://huggingface.co/funasr/campplus
- Repositorio speech-mlx: https://github.com/xiaozealer/speech-mlx
- Documentación de paridad: https://github.com/xiaozealer/speech-mlx/blob/main/docs/PARITY.md
