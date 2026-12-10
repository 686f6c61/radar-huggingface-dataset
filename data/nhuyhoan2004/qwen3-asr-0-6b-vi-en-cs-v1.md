# nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-v1

## Resumen

Qwen3-ASR-0.6B-vi-en-cs-v1 es un ajuste fino del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario nhuyhoan2004. El objetivo concreto es transcribir habla en vietnamita que incorpora terminos tecnicos en ingles (fenomeno conocido como code-switching), algo frecuente en reuniones de trabajo y contextos profesionales donde palabras como GPU, deadline o fine-tuning aparecen dentro de frases en vietnamita.

El modelo parte de una arquitectura especializada en ASR con unos 782 millones de parametros reales (el nombre comercial indica 0.6B) y se distribuye en formato safetensors con licencia Apache 2.0. El autor ha publicado tres versiones; la version 3 que corresponde a este repositorio entrena solo el decodificador de lenguaje manteniendo congelado el codificador de audio, e incorpora datos sinteticos de reuniones multiparte generados por clonacion de voz, junto con corpus publicos como VIVOS, Common Voice 17, FLEURS y ViEn-CS-Speech.

Su relevancia radica en que ataca un nicho poco cubierto: el reconocimiento de voz bilingue vietnamita-ingles en entornos de reunion, donde los modelos genericos degradan notablemente. Los resultados publicados muestran mejoras sustanciales en la tasa de error sobre palabras inglesas embebidas (CS-WER) respecto al modelo base, aunque con un ligero retroceso en algunos conjuntos de habla leida general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR (codificador de audio congelado + decodificador de lenguaje entrenado) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | vietnamita (vi) e ingles (en); el modelo permite forzar el idioma de salida |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR, un sistema de reconocimiento automatico del habla compuesto por un codificador de audio y un decodificador de lenguaje. En este ajuste fino el codificador de audio se mantiene congelado y solo se entrena el decodificador de lenguaje, lo que reduce el coste de adaptacion y preserva las representaciones acusticas del modelo original. El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 1e-5, muestreando aproximadamente 45 horas por epoca.

La composicion de los datos combina habla sintetica de reuniones multiparte en vietnamita con terminos tecnicos en ingles (42 horas de pool, 450 hablantes, generadas por clonacion de voz TTS, de las cuales se usan 14 horas de turnos simples y 3 horas de segmentos multiturno de 12-28 segundos), corpus publicos de vietnamita (VIVOS 7 h, Common Voice 17 vi 2 h, FLEURS vi_vn 7 h), datos de code-switching vietnamita-ingles de ViEn-CS-Speech (6,5 h de la parte grabada), ingles de FLEURS en_us (5 h) y clips no verbales etiquetados como vacios (0,6 h). Se aplico aumento de datos con silencios, ruido coloreado y babble entre 5 y 30 dB de SNR, reverberacion sintetica, cambios de velocidad 0,9/1,1, banda telefonica y ganancia. El autor descarta VLSP 2020 porque sus transcripciones deletrean foneticamente las palabras inglesas en vietnamita, lo que ensenaba al modelo a escribir "google" como "go". El checkpoint se selecciono por WER medio en conjuntos de desarrollo (reunion, CV dev, FLEURS vi/en dev).

## Capacidades

- Transcripcion de voz a texto en vietnamita e ingles, con soporte para forzar el idioma de salida.
- Reconocimiento de code-switching vietnamita-ingles: maneja terminos tecnicos, nombres de producto y palabras inglesas dentro de frases en vietnamita.
- Procesamiento de audio a 16 kHz mono; otras frecuencias se remuestrean automaticamente mediante la libreria qwen_asr.
- Manejo de segmentos multiturno de 12-28 segundos, orientado a habla de reunion.
- Robustez ante ruido, reverberacion, banda telefonica y variaciones de velocidad gracias al aumento de datos.
- Deteccion de clips no verbales (ruido o silencio) etiquetados como transcripcion vacia.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones de trabajo en vietnamita con terminologia tecnica en ingles: el modelo esta entrenado especificamente con habla multiparte y segmentos multiturno, por lo que transcribe intervenciones de varios hablantes donde aparecen palabras como deadline o fine-tuning sin castellanizarlas ni deletrearlas.
- Generacion de actas y subtitulos para equipos de desarrollo en Vietnam: al reducir el CS-WER del 46,13 % al 33,97 % frente al modelo base, produce subtitulos mas fieles en los tramos con terminos ingleses, lo que facilita la revision posterior.
- Atencion al cliente en centros de soporte bilingues: permite transcribir llamadas donde el agente mezcla vietnamita e ingles tecnico, alimentando sistemas de analitica de conversaciones o busqueda sobre transcripciones.
- Documentacion de clases y formaciones tecnicas: grabaciones de ponencias en vietnamita con vocabulario de ingenieria se pueden convertir en texto para apuntes o subtitulos, gracias al manejo de habla leida y espontanea (VIVOS, FLEURS, Common Voice).
- Pipelines de analisis de calidad en call centers: el modelo puede ejecutarse sobre lotes de audio telefonicos (banda telefonica contemplada en el aumento de datos) para extraer transcripciones y medir cumplimiento.
- Investigacion en code-switching: sirve como punto de partida o baseline para experimentos de ASR bilingue, ya que el autor publica metricas desglosadas VI-WER y CS-WER y libera los pesos con licencia Apache 2.0.
- Prototipado rapido en aplicaciones de dictado para desarrolladores vietnamitas: la integracion via `qwen_asr` con `from_pretrained` permite incorporar el modelo en herramientas internas de dictado con vocabulario tecnico en ingles.

## Benchmarks y rendimiento

Resultados publicados por el autor (WER en %, menor es mejor; texto en minusculas, sin puntuacion y numeros escritos con digitos; idioma forzado a vietnamita salvo indicacion):

| Modelo | VIVOS (760) | CV17 vi (1.274) | FLEURS vi (857) | ViEn-CS (610) | LibriSpeech clean (2.620) | FLEURS en (647) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 10,35 | 16,06 | 8,45 | 12,07 | 2,30 | 4,49 |
| ajuste previo (v1) | 18,19 | 23,86 | 23,12 | 17,40 | 2,87 | 5,88 |
| este modelo (v3) | 9,98 | 15,77 | 9,49 | 12,83 | 2,52 | 4,30 |

Desglose en ViEn-CS (2.302 palabras inglesas):

| Modelo | WER | VI-WER | CS-WER |
|---|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 12,07 | 10,23 | 46,13 |
| ajuste previo (v1) | 17,40 | 15,81 | 46,87 |
| este modelo (v3) | 12,83 | 11,69 | 33,97 |

Habla de reunion en dominio (2.000 enunciados de 100 hablantes no vistos en entrenamiento):

| Modelo | WER | VI-WER | CS-WER (947 palabras inglesas) | CER |
|---|---:|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 10,68 | 9,45 | 49,31 | 6,55 |
| ajuste previo (v1) | 4,17 | 3,94 | 11,51 | 3,00 |
| este modelo (v3) | 6,56 | 6,03 | 23,34 | 4,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 782 millones de parametros en bfloat16 el peso ronda 1,6 GB; sumando activaciones y buffers de audio se puede operar en torno a 2-4 GB de VRAM, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el ejemplo oficial usa `device_map="cuda:0"` con `dtype=torch.bfloat16`, por lo que una RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo; las GPU de gama media y alta (RTX 3090, RTX 4090) lo ejecutan con holgura.
- Opciones de despliegue: la via documentada es la libreria `qwen_asr` (`pip install -U qwen-asr`) con `Qwen3ASRModel.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la dependencia de `qwen_asr` limitan otras vias.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-vi-en-cs-v1 (este) | 782 M | no disponible | ASR vietnamita con code-switching ingles | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (base) | ~0,6 B | no disponible | ASR multilingue generico | Apache 2.0 (heredada) | Hugging Face |
| Ajuste previo v1 (mismo autor) | 782 M | no disponible | ASR de reuniones en vietnamita | Apache 2.0 | Historial del repo |

Frente al modelo base, este ajuste mejora en VIVOS (9,98 vs 10,35), CV17 vi (15,77 vs 16,06), FLEURS en (4,30 vs 4,49) y sobre todo en CS-WER de reuniones (23,34 vs 49,31), pero empeora en FLEURS vi (9,49 vs 8,45), ViEn-CS global (12,83 vs 12,07) y LibriSpeech clean (2,52 vs 2,30). Frente a la v1, la v3 es claramente superior en habla general pero peor en el dominio de reunion (WER 6,56 vs 4,17). No se dispone de comparaciones con otros modelos ASR de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita con inserciones de ingles; su rendimiento en otros idiomas no esta documentado y no deberia asumirse.
- En habla de reunion en dominio rinde peor que la version 1 previa (WER 6,56 vs 4,17), por lo que si el caso de uso es exclusivamente reuniones la v1 puede ser preferible.
- El CS-WER sigue siendo alto (33,97 % en ViEn-CS, 23,34 % en reunion): los terminos ingleses se siguen transcribiendo con errores en una proporcion significativa.
- El modelo base ya mostraba buen rendimiento en ingles (LibriSpeech clean 2,30); este ajuste lo empeora ligeramente (2,52), por lo que no es la mejor opcion para ASR en ingles puro.
- Riesgo de alucinacion y de sesgo: no se documentan evaluaciones de sesgo por acento, genero o dialecto; los datos sinteticos de reunion proceden de clonacion de voz, lo que puede introducir artefactos no representativos del habla real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR puede tener condiciones adicionales que conviene revisar en su repositorio original.
- Dependencia de la libreria `qwen_asr` para la inferencia; no hay pesos GGUF ni soporte documentado en otros runtimes, lo que limita el despliegue en entornos sin Python/CUDA.
- El repositorio tiene muy pocas descargas (7) y ningun "like", por lo que no cuenta con validacion independiente de la comunidad.
- No se documentan la longitud de contexto ni los tipos de cuantizacion soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset VIVOS: https://huggingface.co/datasets/AILAB-VNUHCM/vivos
- Common Voice 17.0: https://commonvoice.mozilla.org
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset ViEn-CS-Speech: https://huggingface.co/datasets/TuanPhat/ViEn-CS-Speech
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
