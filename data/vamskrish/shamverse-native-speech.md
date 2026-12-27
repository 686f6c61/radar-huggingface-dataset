# vamskrish/shamverse-native-speech

## Resumen

ShamVerse Timbre | Native Speech es un proyecto de investigación de vamskrish publicado en Hugging Face, orientado al reconocimiento automático de voz (ASR) offline y a la síntesis de espectro a partir de símbolos. El modelo principal, Timbre v2, es una arquitectura ASR desde cero con 1.309.853 parámetros que procesa características log-mel de 80 bins mediante una convolución con stride 2, GRUs bidireccionales empaquetadas y CTC a nivel de carácter. El autor lo describe explícitamente como un preprint de investigación, no como un servicio de producción.

En la ejecución registrada en Kaggle sobre LibriSpeech (CC BY 4.0), el modelo completó 2.400 actualizaciones del optimizador sobre 3.072 utterances de entrenamiento, 192 de validación y 192 de test, con 216/11/11 hablantes disjuntos y sin solapamiento entre particiones. Sobre las 192 utterances de test, el WER greedy pasó del 100,00 % al 77,20 % y el CER del 91,10 % al 32,96 %. El propio autor califica ese 77,20 % de WER como insuficiente para ASR fiable.

El repositorio se publica sin pesos v2 y sin endpoint público; el checkpoint de 5.241.396 bytes permanece en salida privada de Kaggle con SHA-256 verificado. La relevancia actual del proyecto es metodológica: documenta un pipeline reproducible de entrenamiento, verificación de artefactos, particiones sin fuga entre hablantes y métricas medidas con límites explícitos. El tamaño del repositorio en Hugging Face es de 0,0 GB y no se han registrado descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con stride 2 sobre features log-mel de 80 bins + GRUs bidireccionales empaquetadas + CTC por carácter |
| Parámetros totales | 1.309.853 (Timbre v2); 527.901 en el piloto CTC v1; 38.088 en el clasificador CNN de palabras clave |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (trabaja sobre utterances fijas de LibriSpeech) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (inglés offline de habla leída en un subconjunto pequeño y fijo); no se declaran otros idiomas |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint `librispeech-pilot.safetensors`, 5.241.396 bytes); implementación en PyTorch |

## Arquitectura y entrenamiento

Timbre v2 utiliza features log-mel de 80 bins, una convolución con stride 2 y GRUs bidireccionales empaquetadas seguidas de CTC por carácter. El entrenamiento incluye enmascarado espectral aplicado solo durante la fase de entrenamiento, carga en streaming acotada de LibriSpeech (CC BY 4.0, revisión `71cacbfb7e2354c4226d01e70d77d5fca3d04ba1`), particiones oficiales con tope de hablantes y sin solapamiento de hablante ni utterance entre particiones, y una evaluación WER/CER en held-out comparada contra la misma arquitectura con inicialización aleatoria.

El run medido en Kaggle T4 realizó 2.400 actualizaciones del optimizador con 3.072/192/192 utterances de train/validación/test y 216/11/11 hablantes disjuntos. El entrenamiento del modelo de 1.309.853 parámetros completó en 130,61 segundos (incluyendo cálculo de features y evaluación) con un pico de memoria GPU asignada de 410.905.600 bytes. La verificación local independiente coincidió con el SHA-256 `a716374177ee9fb8ae04ac7616d94964ee35f65226859ac29601067a0203c057` y confirmó tensores finitos y recarga estricta. Además del ASR, el repositorio incluye dos estudios separados: Timbre keyword recognition, un CNN depthwise-separable de 38.088 parámetros para ocho etiquetas de comando en inglés, entrenado 1.800 pasos con accuracy del 90,55 % frente al 54,20 % de una línea base lineal aprendida sobre 1.238 clips retenidos de 274 hablantes, y un control de síntesis espectral de duración fija tipo símbolo-a-espectro.

## Capacidades

- Reconocimiento automático de voz offline sobre inglés de habla leída en un subconjunto pequeño y fijo de LibriSpeech.
- Decodificación CTC por carácter con salidas no vacías en el 100 % de las 192 utterances de test del run v2.
- Clasificación de 8 etiquetas cortas de comandos en inglés (macro-F1 0,9050, recall combinado stop/no del 92,22 %) mediante el modelo CNN separado de 38.088 parámetros.
- Síntesis de espectro de duración fija a partir de símbolos, en calidad de control de investigación; el autor indica que no produce narración inteligible.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión, audio en streaming ni diálogo full-duplex; el autor remite a repositorios separados para esos estudios.
- Multilingüismo no disponible: solo se documenta inglés.

## Casos de uso

- Evaluación reproducible de pipelines ASR: el repositorio incluye scripts de entrenamiento, notebook de Kaggle/Colab, verificador de artefactos y protocolo de release, de modo que un equipo puede reproducir el run y auditar la diferencia entre inicialización aleatoria y modelo entrenado.
- Investigación sobre decodificación CTC en arquitecturas ligeras: con 1.309.853 parámetros y 130,61 segundos de entrenamiento en T4, sirve como banco de pruebas de bajo coste para comparar variantes de features, convoluciones y GRU sin recurrir a modelos preentrenados.
- Estudio de fuga entre hablantes en benchmarks: el diseño con particiones disjuntas de hablante y tope de hablantes es un material de referencia para diseñar evaluaciones sin contaminación.
- Clasificación de comandos cortos en el borde: el CNN de 38.088 parámetros con 1,61 ms de mediana en GPU para waveform-to-logits permite prototipar wake-word o etiquetas de comando en dispositivos con recursos muy limitados.
- Auditoría de integridad de checkpoints: los ficheros de verificación y el script `verify_artifacts.py` permiten comprobar SHA-256, tamaño y recarga estricta de safetensors en publicaciones de investigación.
- Docencia y formación técnica: el material incluye manuscrito en PDF, proyecto Overleaf editable, mapeo de fuentes y métricas en JSON, adecuado para enseñar evaluación honesta de ASR con WER y CER separados.
- Validación de hardware y memoria: el registro de pico de memoria GPU (410.905.600 bytes) y tiempos de entrenamiento sirve para dimensionar experimentos pequeños con inicialización aleatoria en GPUs de consumo.

## Benchmarks y rendimiento

| Experimento | Métrica | Resultado |
|---|---|---|
| Timbre v2, 192 utterances de test retenidas | WER greedy (init aleatoria → entrenado) | 100,00 % (2.601/2.601) → 77,20 % (2.008/2.601) |
| Timbre v2, 192 utterances de test retenidas | CER (init aleatoria → entrenado) | 91,10 % (12.436/13.651) → 32,96 % (4.500/13.651) |
| Timbre v2 | Pérdida CTC media en held-out | 9,5586 → 1,1351 |
| Timbre v2 | Tiempo de entrenamiento | 130,61 s (incluye features y evaluación) |
| Timbre v2 | Pico de memoria GPU asignada | 410.905.600 bytes |
| Piloto CTC v1 (527.901 parámetros, 720 pasos) | WER / CER | 100 % → 100 % (1.543/1.543 ediciones de palabra) y 105,87 % → 78,00 % de CER sobre 8.010 caracteres |
| Control CTC sintético | Pérdida train → held-out | 24,0012 → 0,03065; held-out 1,2036 (dos prompts predichos incorrectamente) |
| Control de síntesis espectral | Pérdida train → held-out | 0,44966 → 0,02040; held-out 0,11037; 1.760 muestras generadas (tono inventado, no narración inteligible) |
| Timbre keyword recognition (38.088 parámetros) | Accuracy en 1.238 clips retenidos (274 hablantes) | 90,55 % frente a 54,20 % del control lineal; macro-F1 0,9050; recall stop/no 92,22 % |
| Timbre keyword recognition | Latencia waveform-to-logits | Mediana 1,61 ms en GPU |

Los resultados de v1 y v2 provienen de particiones y modelos distintos y no son directamente comparables. No se han publicado cifras de MMLU, HumanEval ni GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- El entrenamiento documentado de Timbre v2 se ejecutó íntegro en una Tesla T4 de Kaggle con 410.905.600 bytes de pico asignado, por lo que cabe en cualquier GPU de consumo con más de 1 GB de VRAM libre.
- La inferencia de un modelo de 1,3 M de parámetros requiere una VRAM mínima no documentada, previsiblemente por debajo de 1 GB; no se especifican GPUs concretas más allá de la T4 usada para entrenar.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI; el repositorio usa PyTorch y scripts propios (`audio_inference.py`, notebook de referencia).
- Latencia conocida: 1,61 ms de mediana en GPU para el CNN de keywords; no se documenta throughput ni latencia del ASR.
- También hay un run archivado en CPU (`reference-run.json`), lo que indica viabilidad de ejecución sin GPU para artefactos pequeños.
- Repositorio de 0,0 GB en Hugging Face y checkpoint de 5,241 MB, apto para entornos con almacenamiento limitado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / datos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Timbre v2 | 1.309.853 | Utterances de LibriSpeech (inglés) | WER 77,20 %, CER 32,96 % en 192 utterances | No disponible | Sin pesos públicos |
| ShamVerse Timbre v1 (piloto) | 527.901 | 1.152/144/144 utterances de LibriSpeech | WER 100 %, CER 78,00 % | No disponible | Checkpoint safetensors en repo |
| ShamVerse Timbre keyword CNN | 38.088 | 7.973 clips de 8 clases | Accuracy 90,55 %, macro-F1 0,9050 | No disponible | Parte del mismo repositorio |

No se han identificado modelos comparables publicados en la información disponible; no hay referencia a alternativas externas de ASR ligero ni cifras de modelos populares en el material.

## Limitaciones y advertencias

- El autor declara explícitamente que es un preprint de investigación y no un servicio de voz de producción: no hay endpoint, ni pesos v2 públicos, ni compromiso de calidad.
- Un WER del 77,20 % es inadecuado para ASR fiable; las cifras se obtuvieron sobre 192 utterances de test de un subconjunto fijo de habla leída, no sobre LibriSpeech-test-clean completo.
- No están establecidas la calidad de síntesis de voz, la decodificación en streaming ni la validez para uso en producción.
- Riesgo alto de alucinación y de transcripciones erróneas: los 192 outputs fueron no vacíos pero mayoritariamente incorrectos a nivel de palabra.
- No se documenta licencia, por lo que no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Solo se cubre inglés y habla leída; no hay datos sobre acentos, ruido, habla espontánea, sesgos de hablante ni rendimiento multilingüe.
- Los resultados de v1 se obtuvieron sobre 144 utterances y 9 hablantes retenidos, con WER del 100 %, y no son comparables con los de v2.
- Las capacidades duplex, audiovisual y streaming pertenecen a repositorios separados con arquitecturas y criterios de release propios; no pueden inferirse de este modelo.
- Los estudios de generación de voz (síntesis espectral) producen tonos inventados no inteligibles y no deben presentarse como narración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-native-speech
- Datos de LibriSpeech (OpenSLR 12): https://www.openslr.org/12
- Run de entrenamiento v1 en Kaggle: https://www.kaggle.com/code/vams2krish/shamverse-timbre-counterpoint-native-audio?scriptVersionId=385876172
- Run de entrenamiento v2 en Kaggle (acceso propietario): https://www.kaggle.com/code/vams2krish/shamverse-native-asr-librispeech/log?scriptVersionId=385117628
- Repositorio relacionado de voz duplex: https://huggingface.co/vamskrish/shamverse-duplex-voice-native
- Repositorio relacionado Motion + Sound: https://huggingface.co/vamskrish/shamverse-motion-sound-native
- Repositorio relacionado Streaming AV: https://huggingface.co/vamskrish/shamverse-streaming-av-native
