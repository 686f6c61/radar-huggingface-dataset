# TilLabs/kokoro-tts-kazakh

## Resumen

Kokoro TTS Kazakh (`km_m1`) es un modelo de sintesis de voz (text-to-speech) de un solo hablante en lengua kazaja, desarrollado por TilLabs mediante ajuste fino del modelo Kokoro-82M de hexgrad sobre el corpus ISSAI KazakhTTS2. El checkpoint resultante conserva la arquitectura ligera de 82 millones de parametros de Kokoro, lo que permite sintetizar voz en tiempo real incluso en CPU convencional, sin necesidad de GPU.

El modelo resuelve la falta de voces de calidad en kazajo dentro del ecosistema de TTS open source, un idioma con recursos limitados y escasa cobertura en los sistemas comerciales. Se distribuye con licencia Apache 2.0 y un conjunto de pesos que incluye el checkpoint del decodificador (`kokoro_kazakh.pth`) y el voicepack del hablante masculino `km_m1`.

La relevancia actual reside en su eficiencia: con 82M de parametros, una frecuencia de muestreo de 24 kHz y un factor de tiempo real inferior a 0.5x en CPU, se posiciona como una opcion practica para integrar sintesis en kazajo en aplicaciones de produccion con recursos de computo modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (familia StyleTTS2, pipeline de entrenamiento kikiri-tts) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch con formato legacy `weight_norm`) y `.pt` (voicepack) |

## Arquitectura y entrenamiento

El modelo se basa en Kokoro-82M, una arquitectura de sintesis neuronal del linaje de StyleTTS2 que combina un generador acustico, un discriminador adversarial y un modulo de representacion fonetica basado en PL-BERT. La fonemizacion se realiza mediante `espeak-ng` a traves de la libreria `misaki`, generando transcripciones en IPA para el kazajo. La salida se genera a 24 kHz con 80 bandas mel.

El entrenamiento se realizo con el framework kikiri-tts en dos fases (Stage 1 y Stage 2), cada una de 5 epocas, con batch size 12, optimizador AdamW (betas 0.0/0.99, eps 1e-9, weight decay 1e-4) y tasas de aprendizaje de 1e-4 para el modulo acustico y 1e-5 para PL-BERT. El parametro `joint_epoch` se fijo en 2 para activar la perdida adversarial y evitar el colapso del codificador de estilo. El entrenamiento completo duro aproximadamente 52 horas (13 h en Stage 1 y 38.6 h en Stage 2). Los datos de voz del hablante `km_m1` ascienden a 102.8 horas distribuidas en 48,154 clips extraidos del corpus ISSAI KazakhTTS2, que en total contiene 5 hablantes y 269.9 horas. La seleccion del checkpoint final se realizo evaluando el WER sobre 20 frases de validacion no vistas durante el entrenamiento con un modelo Whisper ajustado para kazajo, descartando checkpoints con colapso del codificador de estilo.

## Capacidades

- Sintesis de voz en kazajo con una unica voz masculina identificada como `km_m1`.
- Generacion de audio a 24 kHz con calidad inteligible, validada con un WER del 16.4% sobre frases de validacion.
- Fonemizacion en IPA para kazajo mediante `espeak-ng` y `misaki[kk]`.
- Control de velocidad de sintesis mediante el parametro `speed` de la API de inferencia.
- Inferencia en CPU sin necesidad de GPU, con factor de tiempo real inferior a 1x en un solo hilo.
- Integracion con la libreria oficial `kokoro` y scripts de inferencia del repositorio kikiri-tts.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente de sintesis).
- No dispone de capacidades de vision, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura automatica de noticias en kazajo: el modelo sintetiza articulos completos en tiempo real en CPU, lo que lo hace adecuado para generar boletines de audio en servidores sin GPU.
- Sistemas de accesibilidad para personas con discapacidad visual: permite convertir texto en castellano-kazajo a voz con latencia baja usando el entorno `kokoro` embebido en aplicaciones de escritorio.
- Asistentes de voz para atencion al ciudadano en kazajo: la sintesis rapida (RTF 0.39x con 6 hilos) habilita respuestas habladas en servicios publicos con infraestructura limitada.
- Generacion de audiolibros y contenidos educativos: el modelo permite procesar lotes de texto por lotes en un servidor multinucleo a 2.6x la velocidad de tiempo real con 1.4 GB de RAM.
- Integracion en pipelines de e-learning para idiomas de baja cobertura: Windows/Linux con CPU convencional puede sintetizar lecciones en kazajo sin depender de servicios en la nube.
- Prototipos de IVR telefonico en kazajo: el bajo requisito de memoria (1.4 GB de pico) permite desplegar el modelo junto a un servidor de telefonia en la misma maquina.
- Generacion de doblaje y subtitulado en produccion audiovisual: el control de velocidad y la salida a 24 kHz facilitan la sincronizacion con pistas de video en tareas de postproduccion.
- Investigacion en TTS para lenguas turquicas: sirve como linea base reproducible para comparar estrategias de ajuste fino sobre Kokoro-82M en idiomas de bajos recursos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER checkpoint final | 16.4% | 20 frases de validacion no vistas, ASR Whisper ajustado a kazajo + `jiwer` |
| WER `epoch4_good` | 131.3% | Checkpoint descartado por bucle repetitivo |
| WER `epoch9_collapsed` | 217.4% | Checkpoint descartado por colapso del codificador de estilo |
| Perdida de validacion Stage 2 | 0.402 a 0.385 | Monotonica en las 5 epocas del run final |

Rendimiento en CPU (AMD Ryzen 5 5500U, 6 nucleos fisicos, 12 hilos, test de 3 frases, 22.45 s de audio):

| Hilos | Tiempo | RTF | Velocidad | RAM pico |
|---|---|---|---|---|
| 1 | 20.9 s | 0.93x | 1.1x | 1.46 GB |
| 2 | 13.1 s | 0.58x | 1.7x | 1.46 GB |
| 4 | 9.5 s | 0.42x | 2.4x | 1.41 GB |
| 6 | 8.7 s | 0.39x | 2.6x | 1.41 GB |
| 8 | 9.7 s | 0.43x | 2.3x | 1.42 GB |
| 12 | 10.1 s | 0.45x | 2.2x | 1.39 GB |

No se han publicado resultados de benchmarks frente a otros modelos TTS en kazajo en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en inferencia estandar; el modelo corre integramente en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con PyTorch disponible puede acelerar la inferencia pero no es necesaria. No hay datos de rendimiento en GPU en la informacion disponible.
- Cabida en consumer GPU: si, aunque el diseno apunta a CPU; cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo.
- Memoria RAM: entorno a 1.4 GB de pico, practicamente constante entre 1 y 12 hilos.
- Opciones de despliegue: libreria `kokoro` con `misaki[kk]`; script de inferencia `inference_kazakh.py` del repositorio kikiri-tts; descarga de archivos con `huggingface_hub.snapshot_download`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: en Ryzen 5 5500U con 6 hilos fisicos, un test de 22.45 s de audio se sintetiza en 8.7 s (RTF 0.39x, 2.6x mas rapido que tiempo real). Incluso a 1 hilo, RTF 0.93x (ya mas rapido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro TTS Kazakh (`km_m1`) | 82M | kazajo | no aplica | Apache 2.0 | Hugging Face |
| Kokoro-82M (hexgrad) | 82M | multiidioma (sin kazajo nativo) | no aplica | Apache 2.0 | Hugging Face |
| Pocket TTS KZ (TilLabs) | no disponible | kazajo | no aplica | no disponible en esta ficha | Hugging Face |

El autor recomienda como alternativa mas reciente a Pocket TTS KZ, tambien de TilLabs, con voces masculina y femenina, seis emociones y ejecucion mas rapida que tiempo real en CPU. Los datos de parametros y licencia de ese modelo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola voz (masculina, `km_m1`), lo que restringe los casos de uso que requieren diversidad de hablantes.
- Solo kazajo: no hay soporte para castellano ni otros idiomas.
- Riesgo de colapso del codificador de estilo durante el ajuste fino de StyleTTS2; el autor documenta checkpoints descartados con WER superior al 100%, por lo que la seleccion manual de pesos sin evaluacion puede producir audio defectuoso.
- El WER del 16.4% sobre el conjunto de validacion indica errores perceptibles en algunos casos; conviene revisar la calidad en dominios especificos antes de produccion.
- Los pesos se almacenan en formato legacy `weight_norm` (`weight_g`/`weight_v`); si se reexporta con otras versiones de PyTorch y no se verifica la nomenclatura de claves, `load_state_dict` puede omitir los pesos del decodificador y el predictor sin lanzar error, generando ruido en lugar de voz.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion derivadas de Kokoro-82M y kikiri-tts.
- Rendimiento dependiente del numero de nucleos fisicos: a partir de 6 hilos en el Ryzen 5 5500U el throughput empeora por sobrecarga SMT.
- No se han publicado datos de rendimiento en GPU ni comparativas con otros sistemas TTS en kazajo.
- No hay informacion sobre sesgos de la voz `km_m1` ni sobre la composicion demografica del corpus ISSAI KazakhTTS2 en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TilLabs/kokoro-tts-kazakh
- Kokoro-82M (modelo base): https://huggingface.co/hexgrad/Kokoro-82M
- ISSAI KazakhTTS2 (corpus): https://github.com/IS2AI/Kazakh_TTS
- kikiri-tts (framework de entrenamiento): https://github.com/semidark/kikiri-tts
- StyleTTS2 (referencia arquitectonica): https://github.com/yl4579/StyleTTS2
- misaki (fonemizacion): https://github.com/hexgrad/misaki
- Pocket TTS KZ (modelo relacionado): https://huggingface.co/TilLabs/pocket-tts-kz
