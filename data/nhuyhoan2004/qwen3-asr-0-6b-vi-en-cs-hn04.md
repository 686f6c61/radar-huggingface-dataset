# nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-hn04

## Resumen

Qwen3-ASR-0.6B-vi-en-cs-hn04 es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, desarrollado por el usuario nhuyhoan2004. El modelo esta especializado en transcripcion de voz en vietnamita con insercion de terminos tecnicos en ingles dentro de frases vietnamitas (code-switching), un fenomeno muy comun en entornos profesionales y academicos de Vietnam. El ajuste se centra en habla de reuniones multipartitas y en vocabulario tecnico como *GPU*, *deadline* o *fine-tuning*.

El modelo parte de la arquitectura Qwen3-ASR de 0,6B (782.426.112 parametros reales en safetensors) y se entrena manteniendo congelado el codificador de audio, ajustando unicamente el modelo de lenguaje. La version 3 del fine-tune (hn04) prioriza el rendimiento en habla general vietnamita frente a la version 1, que estaba optimizada solo para reuniones. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante porque aborda un problema poco cubierto: la transcripcion de habla vietnamita con mezcla de ingles tecnico. Los resultados publicados muestran una mejora sustancial en la tasa de error sobre palabras inglesas (CS-WER) respecto al modelo base, pasando de 46,13 % a 33,97 % en el conjunto ViEn-CS, y de 49,31 % a 23,34 % en habla de reunion en dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (codificador de audio congelado + modelo de lenguaje ajustado) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-ASR, que combina un codificador de audio con un modelo de lenguaje para la decodificacion de transcripciones. En este fine-tune el codificador de audio se mantiene congelado y solo se entrena la parte del modelo de lenguaje, lo que reduce el coste computacional del ajuste y preserva las representaciones acusticas aprendidas por el modelo base.

El entrenamiento de la version 3 se realizo durante 3 epocas con una tasa de aprendizaje de 1e-5, muestreando aproximadamente 45 horas por epoca de las siguientes fuentes: habla sintetica de reuniones multipartitas en vietnamita con terminos tecnicos en ingles generada por clonacion de voz TTS (42 h de pool, 450 hablantes; 14 h de turnos simples y 3 h de segmentos multiturno de 12-28 s), VIVOS train (7 h), Common Voice 17 vi train (2 h), FLEURS vi_vn train (7 h), ViEn-CS-Speech train solo la parte grabada (6,5 h), FLEURS en_us train (5 h) y clips no hablados etiquetados como vacio (0,6 h). Se descarto VLSP 2020 porque sus transcripciones deletreaban foneticamente las palabras inglesas en vietnamita, lo que ensenaba al modelo a escribir *google* como *gô*. Se aplico aumento de datos con silencio inicial y final, ruido coloreado y babble (5-30 dB SNR), reverberacion sintetica, velocidades 0,9 y 1,1, banda telefonica y ganancia. El checkpoint se selecciono por WER medio en los conjuntos de desarrollo (reunion, CV dev, FLEURS vi/en dev).

## Capacidades

- Reconocimiento automatico del habla en vietnamita con insercion de terminos tecnicos en ingles (code-switching vi-en).
- Transcripcion de habla de reunion multipartita, incluyendo segmentos multiturno de 12-28 s.
- Transcripcion de habla leida en vietnamita (VIVOS, Common Voice, FLEURS) y en ingles (LibriSpeech, FLEURS en).
- Deteccion y etiquetado de clips no hablados (ruido o silencio) como transcripcion vacia.
- Entrada de audio a 16 kHz mono; otras frecuencias se remuestrean automaticamente mediante la libreria qwen_asr.
- Seleccion de idioma forzada mediante el parametro `language` (por ejemplo, "Vietnamese" o "English").
- No se documentan capacidades de traduccion, diarizacion de hablantes ni timestamps por palabra en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones tecnicas en vietnamita: el modelo esta entrenado especificamente con habla de reunion multipartita y terminos tecnicos en ingles, por lo que es adecuado para actas de reuniones de equipos de ingenieria en Vietnam donde se mezclan palabras como *GPU*, *deadline* o *fine-tuning*.
- Subtitulado de contenido web en vietnamita con prestamos del ingles: el conjunto ViEn-CS proviene de grabaciones web con nombres de productos y terminos tecnicos, escenario representativo de videos y podcasts tecnologicos.
- Atencion al cliente en vietnamita: transcripcion de llamadas donde el cliente intercala terminos tecnicos en ingles, con la posibilidad de forzar el idioma vietnamita para estabilizar la salida.
- Generacion de notas y resumenes a partir de audio de clases o seminarios: el modelo transcribe habla leida y espontanea en vietnamita, sirviendo de entrada a pipelines de resumen posteriores.
- Archivado y busqueda de audio corporativo: transcripcion de grabaciones para indexacion y busqueda textual, incluyendo la deteccion de clips vacios o ruidosos para filtrar.
- Evaluacion de calidad de pipelines ASR: al estar disponible el codigo y los conjuntos de evaluacion publicos, sirve como referencia para comparar sistemas ASR en vietnamita con code-switching.
- Procesamiento de audio en ingles: aunque no es su especialidad, mantiene un WER de 2,52 en LibriSpeech clean y 4,30 en FLEURS en, por lo que puede usarse en escenarios bilingues vi-en.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER %, mas bajo es mejor; texto en minusculas, sin puntuacion y numeros deletreados; idioma forzado a vietnamita salvo indicacion):

| Modelo | VIVOS (760) | CV17 vi (1.274) | FLEURS vi (857) | ViEn-CS (610) | LibriSpeech clean (2.620) | FLEURS en (647) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 10,35 | 16,06 | 8,45 | 12,07 | 2,30 | 4,49 |
| fine-tune previo (v1) | 18,19 | 23,86 | 23,12 | 17,40 | 2,87 | 5,88 |
| hn04 (este modelo) | 9,98 | 15,77 | 9,49 | 12,83 | 2,52 | 4,30 |

Desglose en ViEn-CS (WER / VI-WER / CS-WER, 2.302 palabras inglesas):

| Modelo | WER | VI-WER | CS-WER |
|---|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 12,07 | 10,23 | 46,13 |
| fine-tune previo (v1) | 17,40 | 15,81 | 46,87 |
| hn04 (este modelo) | 12,83 | 11,69 | 33,97 |

Habla de reunion en dominio (2.000 enunciados de 100 hablantes no vistos en entrenamiento):

| Modelo | WER | VI-WER | CS-WER (947 palabras inglesas) | CER |
|---|---:|---:|---:|---:|
| Qwen/Qwen3-ASR-0.6B | 10,68 | 9,45 | 49,31 | 6,55 |
| fine-tune previo (v1) | 4,17 | 3,94 | 11,51 | 3,00 |
| hn04 (este modelo) | 6,56 | 6,03 | 23,34 | 4,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 782 millones de parametros, en bfloat16 el modelo ocupa aproximadamente 1,6 GB de pesos; con overhead de activaciones y audio, se estima un consumo de 2-4 GB de VRAM, aunque este dato no se especifica en la informacion disponible.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: si, dado su tamano reducido.
- Opciones de despliegue: la model card documenta el uso mediante la libreria `qwen_asr` (`pip install -U qwen-asr`) con `Qwen3ASRModel.from_pretrained`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| hn04 (este modelo) | 782 M | no disponible | Apache 2.0 | ASR vi-en code-switching | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | ~0,6 B | no disponible | no disponible | ASR multilingue general | Hugging Face |
| fine-tune previo (v1) | 782 M | no disponible | Apache 2.0 | ASR vi-en centrado en reuniones | Historial del repo |

La comparativa con otros modelos ASR vietnamitas (por ejemplo, wav2vec2 o Whisper ajustados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita con insercion de ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- El fine-tune v3 empeora respecto al modelo base en FLEURS vi (9,49 frente a 8,45) y en ViEn-CS global (12,83 frente a 12,07), aunque mejora claramente en CS-WER.
- Respecto a la version 1 del fine-tune, el rendimiento en habla de reunion en dominio es peor (WER 6,56 frente a 4,17), lo que refleja el compromiso por mejorar el habla general.
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no representados o terminologia muy especifica no vista en entrenamiento.
- El entrenamiento usa habla sintetica generada por TTS, lo que puede introducir sesgos acusticos respecto al habla real.
- No se documentan sesgos demograficos especificos ni evaluaciones de equidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo tiene solo 22 descargas y 0 likes, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/nhuyhoan2004/Qwen3-ASR-0.6B-vi-en-cs-hn04
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset VIVOS: https://huggingface.co/datasets/AILAB-VNUHCM/vivos
- Common Voice: https://commonvoice.mozilla.org
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset ViEn-CS-Speech: https://huggingface.co/datasets/TuanPhat/ViEn-CS-Speech
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Libreria qwen_asr: instalable mediante `pip install -U qwen-asr` (no se proporciona URL de repositorio en la informacion disponible)
