# vamskrish/shamverse-native-speech

## Resumen

ShamVerse Timbre | Native Speech es un repositorio de investigacion de vamskrish que aglutina dos tareas offline distintas de procesamiento de audio: reconocimiento de voz a texto (ASR) y sintesis de espectro a partir de simbolos con duracion fija. El componente principal, Timbre v2, es un modelo ASR offline de 1.309.853 parametros entrenado desde cero (random initialization) sobre un subconjunto de LibriSpeech con CTC (Connectionist Temporal Classification) a nivel de caracter. La arquitectura emplea caracteristicas log-mel de 80 bins, una convolucion con stride 2, GRU bidireccionales empaquetadas y la cabeza CTC.

El proyecto se presenta explicitamente como un preprint de investigacion, no como un servicio de voz en produccion. El resultado medido en una Tesla T4 (2.400 actualizaciones de optimizador sobre 3.072 utterances de entrenamiento) muestra una mejora de WER del 100,00 % al 77,20 % y de CER del 91,10 % al 32,96 % en el conjunto de test retenido de 192 utterances; el propio autor califica ese 77,20 % de WER como inadecuado para ASR fiable. El checkpoint v2 permanece en un output privado de Kaggle sin pesos publicos. El repositorio incluye tambien un piloto CTC de 527.901 parametros, un control de sintesis espectral y un estudio separado de reconocimiento de palabras clave con una CNN depthwise-separable de 38.088 parametros.

Su relevancia ahora es metodologica mas que practica: documenta de forma reproducible (scripts, notebooks, manifiestos, verificacion SHA-256 de checkpoints) un proceso completo de entrenamiento y evaluacion de ASR desde cero, con control de solapamiento de hablantes entre particiones y comparacion frente a inicializacion aleatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR offline: log-mel de 80 bins + convolucion stride 2 + GRU bidireccionales empaquetadas + CTC a nivel de caracter (Timbre v2). Piloto previo: CTC de 527.901 parametros. Estudio de palabras clave: CNN depthwise-separable de 38.088 parametros |
| Parametros totales | 1.309.853 (Timbre v2); 527.901 (piloto CTC); 38.088 (reconocimiento de palabras clave) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo offline sobre utterances de duracion fija; no se especifica ventana en segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (reconocimiento offline de habla leida sobre un subconjunto de LibriSpeech; no se declaran otros idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint `librispeech-pilot.safetensors`, 5.241.396 bytes); PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

Timbre v2 es una arquitectura ASR completamente offline inicializada aleatoriamente (sin preentrenamiento). Procesa audio mediante extraccion de caracteristicas log-mel de 80 bins, seguida de una convolucion con stride 2, capas GRU bidireccionales empaquetadas y una cabeza CTC a nivel de caracter para la transcripcion. El entrenamiento se realizo en una Tesla T4 de Kaggle durante 2.400 actualizaciones de optimizador, en 130,61 segundos incluyendo el trabajo de extraccion de caracteristicas y evaluacion, con un pico de memoria GPU asignada de 410.905.600 bytes. Se uso enmascarado espectral solo sobre el conjunto de entrenamiento (train-only) y streaming acotado de LibriSpeech (CC BY 4.0, revision del dataset `71cacbfb7e2354c4226d01e70d77d5fca3d04ba1`), con particiones oficiales limitadas por numero de hablantes y sin solapamiento de hablantes ni utterances entre particiones. La particion fue de 3.072 utterances de entrenamiento, 192 de validacion y 192 de test retenido, con 216 / 11 / 11 hablantes disjuntos.

El piloto previo, de 527.901 parametros, se entreno tambien con CTC en una Tesla T4 durante 720 actualizaciones sobre particiones de 1.152 / 144 / 144 utterances procedentes de conjuntos de hablantes disjuntos. Ambas experimentaciones incluyen evaluacion de WER/CER frente a inicializacion aleatoria del mismo modelo, y verificacion independiente de artefactos descargados (SHA-256 del checkpoint `a716374177ee9fb8ae04ac7616d94964ee35f65226859ac29601067a0203c057`, tensores finitos y recarga estricta). No se emplean RLHF, DPO ni recompensas; tampoco se menciona decodificacion especulativa ni attention linear.

## Capacidades

- Reconocimiento de voz a texto offline en ingles mediante CTC a nivel de caracter, sobre utterances cortas de habla leida (subconjunto de LibriSpeech).
- Caracteristicas de audio: extraccion de log-mel de 80 bins como entrada.
- Sintesis de espectro de duracion fija a partir de simbolos (control de investigacion, no TTS inteligible).
- Reconocimiento de palabras clave para ocho etiquetas cortas de comandos en ingles mediante CNN depthwise-separable (accuracy 90,55 % en 1.238 clips retenidos de 274 hablantes; macro-F1 0,9050; recall combinado de stop/no del 92,22 %; mediana de tiempo wave-a-logits de 1,61 ms en GPU).
- No dispone de soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un asistente de voz full-duplex, ni un modelo de comprension de video, ni un agente de computer use (segun el propio autor).

## Casos de uso

- Investigacion academica en ASR desde cero: sirve como linea base reproducible y documentada (scripts, notebooks de Kaggle/Colab, manifiestos y verificador de checkpoints) para comparar arquitecturas CTC pequenas frente a inicializacion aleatoria.
- Prototipado de pipelines de reconocimiento de comandos: el componente CNN de 38.088 parametros clasifica ocho etiquetas cortas en ingles con inferencia en GPU de 1,61 ms en mediana, adecuado para demostraciones de deteccion de comandos en tiempo real.
- Validacion de metodologia de evaluacion: los manifiestos con particiones por hablante y la verificacion SHA-256 permiten auditar protocolos experimentales de WER/CER en proyectos docentes.
- Aprendizaje y formacion tecnica: los notebooks runnable (run-librispeech-kaggle.ipynb, run-reference.ipynb, ShamVerse_Native_Audio_Timbre_Counterpoint.ipynb) permiten a estudiantes reproducir un entrenamiento ASR completo en una T4.
- Estudio de sintesis espectral controlada: el control de sintesis de waveform de duracion fija sirve para experimentos sobre representaciones simbolo-espectro, aun siendo un tono inventado no inteligible.
- Comparacion de tecnicas de enmascarado y regularizacion: el enmascarado espectral train-only y las particiones por hablante son reutilizables en experimentos de robustez acustica.
- No es apto para transcripcion en produccion ni para atencion al cliente, que el autor descarta explicitamente por el WER de 77,20 %.

## Benchmarks y rendimiento

Resultados medidos reportados por el autor (no directamente comparables entre experimentos por usar particiones y modelos distintos):

| Experimento | Resultado observado | Frontera |
|---|---|---|
| Timbre v2, test retenido (192 utterances) | WER 100,00 % (2.601/2.601) → 77,20 % (2.008/2.601); CER 91,10 % (12.436/13.651) → 32,96 % (4.500/13.651); CTC medio 9,5586 → 1,1351; 192/192 salidas no vacias | Subconjunto pequeno de habla leida, no LibriSpeech-test-clean completo |
| Piloto CTC, 720 actualizaciones (144 utterances) | CER con espacios 105,87 % → 78,00 %; WER 100 % → 100 %; 1.543/1.543 ediciones de palabra; 8.480 → 6.248 ediciones de caracter sobre 8.010 | No utilizable como ASR; 9 hablantes retenidos |
| Control CTC sintetico | Train loss 24,0012 → 0,03065; held-out 1,2036 | Dos prompts procedurales retenidos, ambos predichos incorrectamente |
| Sintesis espectral sintetica | Train loss 0,44966 → 0,02040; held-out 0,11037; 1.760 muestras generadas | Tono inventado; no narracion inteligible |
| Reconocimiento de palabras clave (CNN) | Accuracy 90,55 % frente a 54,20 % del control lineal; macro-F1 0,9050; recall stop/no 92,22 %; 1.238 clips retenidos (274 hablantes) | Ocho etiquetas, ingles, clips deduplicados CC BY 4.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no ser tareas de texto o codigo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el checkpoint v2 (modelo de 1.309.853 parametros en float32; pico de entrenamiento de 410.905.600 bytes en Tesla T4). Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el entrenamiento se ejecuto en una Tesla T4 (Kaggle); cualquier GPU con al menos ~1 GB de VRAM es suficiente para inferencia. Una RTX 4090 o A100 estan sobredimensionadas.
- Cabe en GPU de consumo: si, cualquier GPU consumer reciente, e incluso en CPU para inferencia de utterances cortas.
- Opciones de despliegue: el repositorio solo proporciona scripts PyTorch y notebooks de Kaggle/Colab; no se menciona vLLM, llama.cpp, Ollama ni TGI, que de hecho no aplican a un modelo ASR de este tipo.
- Latencia y throughput: no disponible para ASR v2; la CNN de palabras clave reporta una mediana de 1,61 ms de waveform a logits en GPU; el entrenamiento completo de v2 (2.400 actualizaciones) tomo 130,61 s en T4.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de ASR desde cero de escala similar. Como referencias cualitativas, LibriSpeech (OpenSLR 12, Panayotov et al., 2015, CC BY 4.0) es el corpus estandar frente al que se compara, pero el repositorio avisa de que el resultado de 77,20 % de WER no equivale al rendimiento de LibriSpeech-test-clean. Las otras lineas del autor (ShamVerse Duplex Voice, Motion + Sound y Streaming AV) tienen arquitecturas y criterios de liberacion separados y no constituyen comparativas directas.

## Limitaciones y advertencias

- **WER de 77,20 %**: el propio autor lo califica de inadecuado para ASR fiable; no debe usarse en produccion.
- **Pesos no publicos**: el checkpoint v2 permanece en un output privado de Kaggle; no se reclama ningun endpoint ni publicacion de pesos v2.
- **Licencia no disponible**: la licencia del repositorio no figura en la informacion, lo que impide determinar condiciones de uso comercial.
- **Idioma y dominio**: solo ingles, habla leida y subconjunto pequeno de LibriSpeech; no hay rendimiento establecido en voz conversacional, acentos diversos, ruido real ni streaming.
- **No es full-duplex ni multimodal**: no es asistente de voz, ni modelo de video, ni agente de computer use; el control de sintesis no establece capacidades de TTS.
- **Riesgo de alucinacion**: en los controles sinteticos las dos muestras retenidas se predijeron incorrectamente y el control de sintesis genero un tono inventado no inteligible, lo que indica falta de generalizacion fuera de la distribucion de entrenamiento.
- **No comparable entre experimentos**: el piloto CTC, el control sintetico y Timbre v2 usan particiones y modelos distintos, por lo que sus resultados no deben compararse directamente.
- **Sesgos**: al entrenarse sobre libros leidos en ingles, el modelo refleja el dominio de LibriSpeech; no se han realizado analisis de sesgo.

## Enlaces

- [Hugging Face: vamskrish/shamverse-native-speech](https://huggingface.co/vamskrish/shamverse-native-speech)
- [Linea relacionada: ShamVerse Duplex Voice](https://huggingface.co/vamskrish/shamverse-duplex-voice-native)
- [Linea relacionada: ShamVerse Motion + Sound](https://huggingface.co/vamskrish/shamverse-motion-sound-native)
- [Linea relacionada: ShamVerse Streaming AV](https://huggingface.co/vamskrish/shamverse-streaming-av-native)
- [Ejecucion Kaggle v1](https://www.kaggle.com/code/vams2krish/shamverse-timbre-counterpoint-native-audio?scriptVersionId=385876172)
- [Ejecucion Kaggle version 2 (acceso del propietario)](https://www.kaggle.com/code/vams2krish/shamverse-native-asr-librispeech/log?scriptVersionId=385117628)
- [LibriSpeech, OpenSLR 12](https://www.openslr.org/12)
- Ficheros del repositorio: `train_audio.py`, `audio_inference.py`, `verify_artifacts.py`, `RELEASE-NOTES.md`, `EXPERIMENT-V2.md`, `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `README`, `timbre-results.json`, `manifest.json`, `librispeech-pilot.safetensors`, entre otros citados en la model card.
