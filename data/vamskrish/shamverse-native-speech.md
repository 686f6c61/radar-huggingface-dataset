# vamskrish/shamverse-native-speech

## Resumen
ShamVerse Timbre | Native Speech es un repositorio de investigación de vamskrish que agrupa dos tareas offline distintas: reconocimiento de voz a texto (ASR) y síntesis simbólica de espectro de duración fija. No es un asistente de voz full-duplex ni un modelo de vídeo o de uso de ordenador. El autor lo presenta explícitamente como un preprint de investigación, no como un servicio de producción.
La arquitectura ASR más reciente, Timbre v2, tiene 1.309.853 parámetros y procesa características log-mel de 80 bins mediante convolución con stride 2, GRU bidireccionales empaquetadas y CTC a nivel de carácter. Se entrenó sobre LibriSpeech (CC BY 4.0) con particiones oficiales limitadas por hablante, sin solapamiento entre particiones.
Su relevancia es metodológica: documenta de forma reproducible un experimento pequeño con verificación de artefactos y métricas abiertas, pero sus propios resultados (WER del 77,20% en un subconjunto de 192 enunciados) quedan muy lejos de un ASR utilizable. No hay pesos públicos de la versión v2 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR offline: log-mel de 80 bins, convolución stride 2, GRU bidireccionales empaquetadas y CTC por caracteres (v2, 1.309.853 parámetros). Piloto anterior: CTC de 527.901 parámetros. Estudio separado de palabras clave: CNN depthwise-separable de 38.088 parámetros |
| Parametros totales | 1.309.853 (Timbre v2); 527.901 (piloto CTC); 38.088 (reconocimiento de palabras clave) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (reconocimiento sobre enunciados individuales; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (conjunto de lectura de LibriSpeech). Idiomas oficiales del repositorio: no disponibles |
| Licencia | No disponible (el conjunto de datos LibriSpeech es CC BY 4.0) |
| Formato de pesos | Safetensors (`librispeech-pilot.safetensors`, 5.241.396 bytes, SHA-256 `a716374177ee9fb8ae04ac7616d94964ee35f65226859ac29601067a0203c057`) |

## Arquitectura y entrenamiento
Timbre v2 es una red pequeña para ASR offline: extrae características log-mel de 80 bins, aplica una convolución con stride 2 para reducir la secuencia temporal, pasa la secuencia por GRUs bidireccionales empaquetadas y decodifica con CTC a nivel de carácter. El entrenamiento incluye enmascarado espectral solo en entrenamiento, lectura acotada de LibriSpeech con particiones oficiales limitadas por hablante y sin solapamiento de hablantes ni de enunciados entre particiones, y evaluación de WER/CER mantenida frente a la inicialización aleatoria del mismo modelo. No se menciona RLHF, DPO ni ajuste por preferencias.

El entrenamiento medido en Kaggle con una Tesla T4 realizó 2.400 actualizaciones del optimizador con 3.072 enunciados de entrenamiento, 192 de validación y 192 de test, correspondientes a 216, 11 y 11 hablantes disjuntos. Duró 130,61 segundos, con un pico de memoria GPU asignada de 410.905.600 bytes. Los resultados se midieron en ese subconjunto mantenido de 192 enunciados, no en LibriSpeech-test-clean completo. Existe además una pista independiente de síntesis espectral de duración fija, descrita por el autor como un tono inventado no inteligible, sin relación con el ASR.

## Capacidades
- Reconocimiento de voz a texto offline en inglés sobre habla leída de LibriSpeech, con decodificación CTC por caracteres.
- Evaluación reproducible mediante scripts de entrenamiento, cuadernos de Kaggle/Colab y un verificador independiente de artefactos descargados.
- Verificación de checkpoints: comprobación de SHA-256, tamaño en bytes, tensores finitos y recarga estricta.
- Reconocimiento de palabras clave en un estudio separado: 8 etiquetas cortas de comandos en inglés con una CNN depthwise-separable de 38.088 parámetros (precisión del 90,55% en 1.238 clips mantenidos, macro-F1 0,9050, recall combinado de stop/no del 92,22%, frente al 54,20% de un control lineal entrenado).
- Síntesis simbólica de espectro de duración fija como control experimental separado (no produce voz inteligible).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada completo ni modo de pensamiento.

## Casos de uso
- Reproducibilidad de investigación en ASR de bajo coste: el repositorio incluye script de entrenamiento, cuaderno ejecutable en Kaggle/Colab, manifiesto del conjunto y JSON de métricas, de modo que un investigador puede replicar el experimento de 1,3 millones de parámetros en una T4 en unos 130 segundos y comparar sus cifras.
- Docencia y formación en CTC: la combinación de log-mel, convolución stride 2, GRU bidireccionales y CTC por caracteres, con un piloto de 527.901 parámetros y su curva de pérdida, sirve como ejemplo didáctico completo de un pipeline ASR mínimo.
- Prototipado de verificación de artefactos: el verificador independiente y el protocolo de release permiten practicar la validación de checkpoints (hash, tamaño, tensores finitos, recarga estricta) antes de publicar pesos.
- Clasificación de comandos cortos en inglés: el estudio de palabras clave con 38.088 parámetros y 1,61 ms de mediana en GPU de forma de onda a logits es adecuado como línea base ligera para detectar etiquetas como stop/no en entornos controlados.
- Estudio de límites de escala: comparar el piloto de 527.901 parámetros (WER 100% en 144 enunciados de test) con el v2 de 1.309.853 parámetros (WER 77,20% en 192 enunciados) permite analizar cuánto mejora el rendimiento al duplicar parámetros en un régimen de datos reducido.
- Referencia negativa para evaluación: sirve para ilustrar por qué una mejora de CER (de 91,10% a 32,96%) no implica palabras fiables cuando el WER sigue en el 77,20%, útil en guías de evaluación de ASR.

## Benchmarks y rendimiento

| Experimento | Resultado observado | Límite |
|---|---|---|
| Timbre v2, CTC sobre LibriSpeech (3.072/192/192 enunciados, 216/11/11 hablantes) | WER greedy: 100,00% (2.601/2.601) → 77,20% (2.008/2.601); CER: 91,10% (12.436/13.651) → 32,96% (4.500/13.651); pérdida CTC mantenida: 9,5586 → 1,1351; 192 salidas no vacías | Subconjunto mantenido de 192 enunciados, no LibriSpeech-test-clean completo |
| Piloto CTC de 527.901 parámetros (1.152/144/144 enunciados, 720 actualizaciones, Tesla T4) | CER con espacios: 105,87% → 78,00%; WER: 100% → 100%; ediciones de palabra 1.543/1.543 en ambos checkpoints; ediciones de carácter 8.480 → 6.248 sobre 8.010 caracteres de referencia | Mismos 144 enunciados de test y 9 hablantes mantenidos; no utilizable como ASR |
| Control CTC sintético | Pérdida de entrenamiento 24,0012 → 0,03065; mantenida 1,2036 | Dos indicaciones mantenidas procedurales, ambas predichas incorrectamente |
| Síntesis espectral sintética | Pérdida de entrenamiento 0,44966 → 0,02040; mantenida 0,11037; 1.760 muestras generadas | Tono inventado, no narración inteligible |
| Reconocimiento de palabras clave (CNN de 38.088 parámetros, 1.800 actualizaciones en T4, 7.973 clips CC BY 4.0) | Precisión 90,55% en 1.238 clips mantenidos (274 hablantes) frente a 54,20% del control lineal; macro-F1 0,9050; recall stop/no 92,22%; 1,61 ms de mediana en GPU de forma de onda a logits | Ocho etiquetas cortas de comandos en inglés |

No se han publicado resultados comparativos frente a modelos de referencia como wav2vec 2.0 o Whisper en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: con 1,3 millones de parámetros, el peso del checkpoint son 5.241.396 bytes (unos 5,2 MB) en precisión de 32 bits; el pico de memoria GPU asignada durante entrenamiento y evaluación fue de 410.905.600 bytes (unos 411 MB) en una Tesla T4.
- GPU recomendadas: el autor documenta una Tesla T4, tanto para v2 como para el piloto y para el estudio de palabras clave; el tamaño del modelo permite ejecutarlo en cualquier GPU consumer.
- Cabe en GPU consumer: sí, por tamaño (unos 5,2 MB de pesos); no se han publicado mediciones en RTX 4090, RTX 3090 u otras tarjetas.
- Opciones de despliegue: scripts de PyTorch en el repositorio (`audio_inference.py`, `train_audio.py`) y cuadernos de Kaggle/Colab; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de ASR de este tipo.
- Latencia y throughput: entrenamiento de 2.400 actualizaciones en 130,61 segundos en una T4; el estudio de palabras clave reporta 1,61 ms de mediana de forma de onda a logits en GPU. No hay datos de latencia de inferencia para Timbre v2.

## Comparativa con modelos similares
No hay datos de comparación con modelos de ASR de referencia en la información proporcionada. Como referencia de la misma categoría (ASR inglés sobre LibriSpeech) existen wav2vec 2.0 y Whisper, pero no se han publicado en el repositorio métricas comparables frente a ellos, por lo que la comparativa de rendimiento está "no disponible". En cuanto a disponibilidad, los pesos de Timbre v2 permanecen en la salida privada de Kaggle pendiente de mejora de calidad, según indica el autor, mientras que el checkpoint del piloto (`librispeech-pilot.safetensors`) sí está en el repositorio.

| Modelo | Parámetros | Contexto | Rendimiento comparativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Timbre v2 | 1.309.853 | no disponible | WER 77,20% en 192 enunciados mantenidos | no disponible | Pesos v2 no públicos |
| ShamVerse piloto CTC | 527.901 | no disponible | WER 100% en 144 enunciados mantenidos | no disponible | Checkpoint en el repositorio |
| Alternativas de referencia (wav2vec 2.0, Whisper) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Calidad insuficiente para uso real: el propio autor declara que un WER del 77,20% es inadecuado para un ASR fiable y no reclama ningún endpoint ni servicio.
- No hay pesos públicos de la versión v2: el checkpoint está en la salida privada de Kaggle y el repositorio no publica el modelo entrenado de 1.309.853 parámetros.
- Evaluación muy limitada: 192 enunciados de test mantenidos (11 hablantes) no equivalen a LibriSpeech-test-clean; los resultados del piloto corresponden a otra partición y otro modelo y no son directamente comparables.
- Mejora de CER sin palabras fiables: el piloto redujo el CER del 78,00% al 32,96% en v2 pero mantuvo WER del 100% en el piloto, lo que evidencia que la métrica de caracteres no garantiza reconocimiento de palabras.
- Ámbito restringido: solo inglés y solo habla leída de LibriSpeech; no hay datos sobre acento, ruido, habla espontánea ni streaming.
- Sin soporte de producción: no se ha establecido calidad de síntesis de voz, reconocimiento en streaming ni uso en producción; la síntesis espectral descrita es un tono inventado no inteligible.
- Licencia no disponible: al no figurar licencia del repositorio, no puede asumirse permiso para uso comercial sin consultar al autor; LibriSpeech se distribuye bajo CC BY 4.0 y no incluye grabaciones en este repositorio.
- Riesgo de interpretación errónea: las pistas separadas (voz full-duplex, movimiento y sonido, streaming audiovisual) tienen arquitecturas y criterios de publicación propios; no deben atribuírsele sus capacidades.
- Sin datos de sesgos: no se han publicado análisis de sesgo por hablante, edad, género o acento.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-speech
- Pista de voz full-duplex: https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Pista de movimiento y sonido: https://huggingface.co/vamskrish/shamverse-motion-sound-native
- Pista de streaming audiovisual: https://huggingface.co/vamskrish/shamverse-streaming-av-native
- Ejecución en Kaggle, Timbre v1: https://www.kaggle.com/code/vams2krish/shamverse-timbre-counterpoint-native-audio?scriptVersionId=385876172
- Ejecución en Kaggle, version 2 (acceso del propietario): https://www.kaggle.com/code/vams2krish/shamverse-native-asr-librispeech/log?scriptVersionId=385117628
- Conjunto de datos LibriSpeech: https://www.openslr.org/12
- Archivos citados en el repositorio: `train_audio.py`, `audio_inference.py`, `verify_artifacts.py`, `RELEASE-NOTES.md`, `ShamVerse_Native_Audio_Timbre_Counterpoint.ipynb`, `timbre-results.json`, `manifest.json`, `EXPERIMENT-V2.md`, `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `run-reference.ipynb`, `reference-run.json`, `source-map.json`, `restore_source.py`, `run-librispeech-kaggle.ipynb`, `librispeech-benchmarks.json`, `librispeech-checkpoint-verification.json`, `librispeech-config.json`, `librispeech-pilot.safetensors`
