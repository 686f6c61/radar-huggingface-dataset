# StatsGary/sepformer-voicebank-enhancement

## Resumen

StatsGary/sepformer-voicebank-enhancement es un modelo de mejora de voz (eliminacion de ruido) para audio en ingles a 16 kHz, desarrollado por StatsGary como tutorial practico de la serie hug-and-tune (cuaderno 27). Se construye a partir de speechbrain/sepformer-wham16k-enhancement, un SepFormer preentrenado en WHAM!, que se ajusta finamente sobre el conjunto VoiceBank-DEMAND para adaptar el modelo a ruidos y voces del dominio de VoiceBank.

El modelo emplea la arquitectura SepFormer de SpeechBrain, un transformer de separacion de fuentes basado en atencion con bloques de doble camino (dual-path), y se distribuye a traves de la libreria speechbrain con el pipeline audio-to-audio. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde a un modelo de tamano compacto apto para inferencia en GPU de consumo.

Su relevancia es metodologica y practica: el autor publica una evaluacion rigurosa con intervalos de confianza del 95 % sobre el conjunto de test de VoiceBank-DEMAND (824 grabaciones, 2 hablantes no vistos y 5 tipos de ruido no vistos), comparando el ajuste con el punto de partida y con modelos de referencia del Hub como MetricGAN+ y MTL-MIMIC. Los resultados muestran una mejora sustancial en SI-SDR y PESQ respecto al modelo base, aunque no supera a MetricGAN+ en PESQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SepFormer (transformers de separacion con atencion dual-path, libreria SpeechBrain) |
| Parametros totales | no disponible |
| Longitud de contexto | no disponible (procesa ventanas de audio de 2 segundos durante entrenamiento; la duracion maxima de inferencia no esta indicada) |
| Tipos de cuantizacion | no disponible (el entrenamiento usa bf16; el checkpoint se distribuye en el formato nativo de SpeechBrain) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Checkpoint nativo de SpeechBrain (carga mediante `SepformerSeparation.from_hparams`) |

## Arquitectura y entrenamiento

El modelo es un SepFormer, una arquitectura de separacion de fuentes basada en transformers organizados en bloques de doble camino que procesan el espectrograma de forma alterna a lo largo de la dimension temporal y de la dimension de frecuencias. Parte del checkpoint preentrenado speechbrain/sepformer-wham16k-enhancement (SepFormer entrenado en WHAM!) y se ajusta finamente sobre VoiceBank-DEMAND.

Todos los parametros se entrenaron con perdida de SI-SNR negativa sobre ventanas aleatorias de 2 segundos. El optimizador fue Adam con tasa de aprendizaje 5e-05 y planificador coseno, en precision bf16, con tamano de lote 4 y 6000 pasos. El mejor checkpoint se selecciono por PESQ sobre 200 grabaciones de 2 hablantes retenidos del conjunto de entrenamiento; el checkpoint elegido fue el paso 4000 (tomando el paso 0 como modelo de partida). El conjunto de entrenamiento contiene 10 802 grabaciones y el entrenamiento completo duro 95 minutos en una NVIDIA L4.

## Capacidades

- Mejora de voz en ingles a 16 kHz: entrada mono de 16 kHz, salida mono de 16 kHz con el ruido atenuado.
- Eliminacion de ruido de fondo en grabaciones de voz; no es un sistema de separacion multi-hablante en produccion, sino de enhancement de una unica fuente.
- Inferencia directa con la API de SpeechBrain (`separate_file`).
- Funciona con grabaciones de hablantes y tipos de ruido no vistos durante el ajuste fino (validado sobre 2 hablantes y 5 tipos de ruido no vistos).
- No dispone de soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Limpieza de grabaciones de voz para transcripcion automatica: se aplica el modelo antes de pasar el audio por un ASR como Whisper; en la evaluacion del autor el WER de Whisper-small.en pasa de 2,0 % en audio ruidoso a 3,2 % tras la mejora, por lo que conviene comparar por oido en cada caso real.
- Preprocesado en pipelines de voz de atencion al cliente: normalizacion de audios recibidos con ruido ambiental antes de alimentar un sistema de transcripcion y analisis.
- Mejora de audio para conjuntos de datos de investigacion: limpiar grabaciones ruidosas en ingles a 16 kHz antes de usarlas para entrenar o evaluar modelos de reconocimiento de voz.
- Procesado por lotes de grabaciones de campo: el checkpoint compacto (0,1 GB) permite ejecutar inferencia en GPUs modestas o en lotes sobre CPUs con suficiente tiempo.
- Base reproducible para experimentos de transferencia: sirve como punto de partida documentado (con hiperparametros y datos exactos) para ajustar SepFormer a otros dominios de ruido o idiomas.
- Validacion de calidad de audio en entornos de tutorial o docencia: el modelo incluye una evaluacion completa con PESQ, STOI y SI-SDR con intervalos de confianza, util como referencia metodologica.

## Benchmarks y rendimiento

Resultados en el conjunto de test de VoiceBank-DEMAND (824 grabaciones, 2 hablantes no vistos, 5 tipos de ruido no vistos). PESQ de banda ancha (ITU-T P.862.2) y STOI medidos con el mismo codigo para todos los modelos; intervalos de confianza del 95 % por bootstrap sobre las grabaciones.

| Modelo | PESQ | IC 95 % | STOI | SI-SDR (dB) |
|---|---|---|---|---|
| Entrada ruidosa (sin modelo) | 1,971 | 1,917 a 2,025 | 0,921 | 8,45 |
| SepFormer (DNS4) | 2,470 | 2,432 a 2,510 | 0,935 | 18,26 |
| SepFormer WHAM! (punto de partida) | 2,500 | 2,468 a 2,531 | 0,936 | 13,56 |
| SepFormer ajustado en VoiceBank-DEMAND (este modelo) | 2,744 | 2,710 a 2,779 | 0,947 | 20,45 |
| MTL-MIMIC (VoiceBank) | 3,034 | 2,992 a 3,079 | 0,947 | 18,49 |
| MetricGAN+ (VoiceBank) | 3,132 | 3,094 a 3,171 | 0,932 | 8,52 |

WER de Whisper (openai/whisper-small.en) frente a la transcripcion limpia:

| Audio | WER |
|---|---|
| Entrada ruidosa (sin modelo) | 2,0 % |
| SepFormer WHAM! (punto de partida) | 3,7 % |
| MetricGAN+ (VoiceBank) | 3,5 % |
| SepFormer ajustado en VoiceBank-DEMAND (este modelo) | 3,2 % |

Conclusiones publicadas por el autor: el modelo no supera a MetricGAN+ (VoiceBank) en PESQ (diferencia -0,388; IC 95 % -0,414 a -0,363); frente a su punto de partida mejora PESQ en +0,245 (IC 95 % +0,226 a +0,262) y SI-SDR en +6,885 dB (IC 95 % +6,616 a +7,169).

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que el checkpoint es muy ligero; el autor no publica requisitos de VRAM especificos.
- El entrenamiento se realizo en una NVIDIA L4, lo que indica que la inferencia cabe con holgura en GPUs de consumo actuales (por ejemplo, series RTX 3060/4060 y superiores), aunque no se indica una cifra de VRAM concreta.
- Opciones de despliegue: inferencia con la libreria SpeechBrain (API `SepformerSeparation.from_hparams`), que puede ejecutarse en GPU o CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de audio y no de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | PESQ (VB-DEMAND) | STOI | SI-SDR (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SepFormer ajustado, StatsGary) | 2,744 | 0,947 | 20,45 | CC BY 4.0 | Hugging Face (SpeechBrain) |
| SepFormer WHAM! (punto de partida) | 2,500 | 0,936 | 13,56 | Apache 2.0 | Hugging Face (SpeechBrain) |
| MTL-MIMIC (VoiceBank) | 3,034 | 0,947 | 18,49 | no disponible | Hugging Face |
| MetricGAN+ (VoiceBank) | 3,132 | 0,932 | 8,52 | no disponible | Hugging Face |

Este modelo obtiene el mejor SI-SDR de la comparativa (20,45 dB), superando a MTL-MIMIC y a MetricGAN+, mientras que MetricGAN+ mantiene el mejor PESQ y MTL-MIMIC iguala en STOI. La licencia CC BY 4.0 del modelo base SepFormer en SpeechBrain (Apache 2.0) se combina aqui bajo la licencia declarada del repositorio.

## Limitaciones y advertencias

- El proceso de mejora puede eliminar voz suave junto con el ruido: el autor recomienda escuchar las grabaciones importantes antes de darlas por validas.
- No supera a MetricGAN+ (VoiceBank) en PESQ en el conjunto de test evaluado; para maximizar calidad perceptual puede ser preferible otro modelo.
- Evaluado unicamente en ingles y a 16 kHz; no hay soporte declarado para otros idiomas ni para frecuencias de muestreo distintas.
- La evaluacion se limita a 824 grabaciones de 2 hablantes no vistos y 5 tipos de ruido no vistos; el rendimiento en condiciones muy distintas (ruido de fondo diferente, reverberacion fuerte) no esta documentado.
- El entrenamiento se hizo con 6000 pasos y ventanas de 2 segundos; el comportamiento con audio muy largo y con SLI es una ampliacion no validada de forma explicita por el autor.
- Licencia CC BY 4.0: permite uso comercial con atribucion; hay que respetar las condiciones de la licencia tanto del modelo como del dataset VoiceBank-DEMAND (tambien CC BY 4.0) y del modelo base (Apache 2.0).
- Riesgo de alucinacion en sentido amplio: al ser un modelo de enhancement no genera texto, pero puede distorsionar componentes de la voz que conviene verificar por oido en aplicaciones forenses o medicas.

## Enlaces

- https://huggingface.co/StatsGary/sepformer-voicebank-enhancement
- https://github.com/StatsGary/hug-and-tune (repositorio de la serie de tutoriales, cuaderno 27)
- https://huggingface.co/speechbrain/sepformer-wham16k-enhancement (modelo base)
- https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k (dataset de ajuste fino)
- Referencia del dataset: Valentini-Botinhao et al., 2016 (VoiceBank-DEMAND, CC BY 4.0)
- Referencia de la arquitectura: Subakan et al., 2021 (SepFormer, SpeechBrain, Apache 2.0)
