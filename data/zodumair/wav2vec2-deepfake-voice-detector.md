# zodumair/wav2vec2-deepfake-voice-detector

## Resumen

`zodumair/wav2vec2-deepfake-voice-detector` es un modelo de clasificacion de audio basado en Wav2Vec2, especializado en la deteccion binaria de voz sintetica frente a voz humana real. Lo publica el usuario zodumair como una copia con handler de inferencia del modelo original de Gary A. Stafford (`garystafford/wav2vec2-deepfake-voice-detector`), y se utiliza en el proyecto SIFTA (FYP) para su comprobacion de voz. El modelo parte de `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification`, ya entrenado para deteccion de deepfake, y se reajusta sobre el dataset `garystafford/deepfake-audio-detection`.

El problema que resuelve es la verificacion de autenticidad de grabaciones de voz: dada una muestra de audio, devuelve dos logits (clase 0 = real, clase 1 = falsa) que, tras aplicar softmax, permiten decidir si la voz procede de un humano o de sistemas de texto a voz y clonacion de voz como ElevenLabs, Amazon Polly, Hexgrad Kokoro, Hume AI, Speechify o Luvvoice. Con 315.701.634 parametros, licencia Apache 2.0 y un repositorio de 1,3 GB, es relevante para pipelines de moderacion de contenido, antifraude telefonico y verificacion de medios en un contexto de proliferacion de audio generado por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer para clasificacion de audio) |
| Parametros totales | 315.701.634 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; optimo en clips de 2,5 a 13 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Wav2Vec2 preentrenado multilingue (Wav2Vec2-XLSR, 53 idiomas en el preentrenamiento) al que se anade una cabeza de clasificacion de audio de dos clases. Se parte de `Gustking/wav2vec2-large-xlsr-deepfake-audio-classification`, ya ajustado para deteccion de deepfake, y se aplica aprendizaje por transferencia con congelacion selectiva de capas. La model card indica que la convergencia es rapida por la similitud de tarea y el solapamiento de motores TTS con los datos del modelo base.

El dataset de ajuste es `garystafford/deepfake-audio-detection`, con 1.866 muestras balanceadas (933 reales y 933 falsas), en formato FLAC mono a 16 kHz y fragmentos de 2,5 a 13 segundos. Las muestras reales proceden de 14 videos de YouTube y las sinteticas de seis plataformas TTS (ElevenLabs, Amazon Polly, Hexgrad Kokoro, Hume AI, Speechify y Luvvoice). La particion es estratificada: 1.492 muestras de entrenamiento (80 %), 187 de validacion (10 %) y 187 de test (10 %). El preprocesado incluye division de audio en dos pasadas con deteccion de silencio, concatenacion de segmentos cortos y subfragmentado basado en VAD. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Clasificacion binaria de audio: distingue voz humana real (clase 0) de voz generada por IA (clase 1).
- Deteccion de voz sintetica procedente de motores TTS y clonacion de voz: ElevenLabs, Amazon Polly, Hexgrad Kokoro, Hume AI, Speechify y Luvvoice.
- Procesamiento por lotes de ficheros de audio mediante `AutoModelForAudioClassification` y `AutoFeatureExtractor`.
- Entrada flexible: acepta WAV, MP3, FLAC y cualquier formato soportado por librosa, con remuestreo automatico a 16 kHz y conversion a mono.
- Salida de logits por clase, convertibles a probabilidades con softmax (`dim=-1`).
- Soporte de inferencia en CPU y GPU (CUDA 11.8 o 12.1).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Moderacion de contenido en plataformas de audio: el modelo permite filtrar automaticamente clips sospechosos de ser sinteticos antes de su publicacion, clasificando cada muestra como real o falsa con una probabilidad asociada.
- Antifraude en atencion telefonica: en llamadas grabadas de 2,5 a 13 segundos, el modelo puede marcar posibles suplantaciones de voz generadas por clonacion, como paso previo a revision humana.
- Verificacion de medios periodisticos: redacciones pueden pasar entrevistas o declaraciones por el clasificador para detectar audio fabricado con TTS antes de publicarlo.
- Deteccion de deepfakes en redes sociales: un pipeline por lotes puede recorrer directorios de audio y emitir un veredicto con porcentaje de confianza por fichero, tal como muestra el ejemplo de procesamiento por lotes de la model card.
- Control de calidad en datasets de voz: los equipos que construyen corpus de habla pueden usar el modelo para descartar muestras sinteticas que contaminen sus datos de entrenamiento.
- Integracion en aplicaciones de verificacion de identidad: el proyecto SIFTA lo emplea como comprobacion de voz dentro de su flujo de validacion; otros sistemas pueden incorporarlo como una senal adicional junto a la autenticacion biometrica.
- Analisis forense de audio: como primera capa de triaje en investigaciones que requieran separar grabaciones autenticas de las generadas artificialmente.

## Benchmarks y rendimiento

La model card declara las metricas evaluadas (accuracy, F1, precision, recall y ROC-AUC), pero no se han publicado resultados numericos de benchmarks en la informacion disponible. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,3 GB solo para pesos, mas activaciones; en fp16/bf16 el peso ronda los 0,63 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con holgura; tambien funciona en CPU, ya que la model card contempla inferencia sin CUDA.
- Opciones de despliegue: `transformers` (AutoModelForAudioClassification + AutoFeatureExtractor), endpoints de Hugging Face (el modelo esta marcado como `endpoints_compatible`), y cualquier servidor compatible con transformers como TGI; no se documentan pesos GGUF ni soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible; la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zodumair/wav2vec2-deepfake-voice-detector | 315.701.634 | clips de 2,5-13 s (optimo) | Clasificacion binaria real/fake | Apache 2.0 | Hugging Face, 44 descargas |
| garystafford/wav2vec2-deepfake-voice-detector | no disponible | clips de 2,5-13 s | Clasificacion binaria real/fake | no disponible | Hugging Face (modelo original) |
| Gustking/wav2vec2-large-xlsr-deepfake-audio-classification | no disponible | audio Wav2Vec2-XLSR | Clasificacion deepfake | no disponible | Hugging Face (modelo base) |

Los tres modelos comparten linaje: el presente es una copia con handler de inferencia del de Gary A. Stafford, que a su vez deriva del de Gustking. No se dispone de datos comparativos de rendimiento entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y etiquetado solo para ingles (`language: en`); el rendimiento en otros idiomas no esta documentado.
- La deteccion se limita a los seis motores TTS del dataset de entrenamiento; audio sintetico de otros sistemas o tecnicas de clonacion no vistas puede escapar al clasificador.
- Dataset pequeno (1.866 muestras, 187 de test): las metricas pueden tener alta varianza y no se han publicado resultados numericos.
- Riesgo de falsos positivos en voces humanas con caracteristicas atipicas o audio de baja calidad; el umbral de decision 0,5 es el sugerido en la model card, pero no hay calibracion documentada.
- Fragmentos fuera del rango de 2,5 a 13 segundos pueden degradar la precision, segun la propia model card.
- Es un modelo de clasificacion, no genera texto ni razonamiento; no debe usarse como evidencia definitiva sin revision humana.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no hay garantias de idoneidad para produccion.
- El modelo se presenta como copia de otro con handler de inferencia anadido; conviene verificar la procedencia y el mantenimiento del repositorio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zodumair/wav2vec2-deepfake-voice-detector
- Modelo original de Gary A. Stafford: https://huggingface.co/garystafford/wav2vec2-deepfake-voice-detector
- Modelo base: https://huggingface.co/Gustking/wav2vec2-large-xlsr-deepfake-audio-classification
- Dataset de entrenamiento: https://huggingface.co/datasets/garystafford/deepfake-audio-detection
- Documentacion de Wav2Vec2 en transformers: https://huggingface.co/docs/transformers/en/model_doc/wav2vec2
- Proyecto SIFTA: https://sifta.site
