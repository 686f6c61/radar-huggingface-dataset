# VishwaPrerepa/transcript-studio-parakeet

## Resumen
Transcript Studio Parakeet es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por VishwaPrerepa, consistente en un ajuste fino de NVIDIA Parakeet TDT 0.6B v2. Se distribuye en formato ONNX con cuantización int8 para el runtime sherpa-onnx, orientado a la transcripción de charlas TED y reuniones AMI en entornos con recursos limitados. El ajuste se realizó sobre las 8 capas superiores del encoder, el decoder y la red conjunta (211 M de parámetros), partiendo de los pesos originales de NVIDIA.

El modelo emplea una arquitectura transducer TDT (Token-and-Duration Transducer) propia de NeMo, con 0,6 B de parámetros totales y una única modalidad de entrada: audio en inglés. Resulta relevante porque mejora de forma medible la tasa de error de palabras respecto al modelo int8 original de NVIDIA en dos dominios concretos (charlas y reuniones) manteniendo la misma licencia permisiva CC BY 4.0 y un tamaño de repositorio de 0,7 GB apto para ejecución en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo transducer TDT (Token-and-Duration Transducer); encoder + decoder + red conjunta (joiner) |
| Parámetros totales | 0,6 B (base); componentes ajustados: 211 M (8 capas superiores del encoder, decoder y joint) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 |
| Idiomas soportados | inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `encoder.int8.weights`, `decoder.int8.onnx`, `joiner.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento
El modelo es un transducer TDT derivado de `nvidia/parakeet-tdt-0.6b-v2`, compuesto por un encoder, un decoder de predicción y un joiner que combina ambas representaciones para predecir tokens y duraciones. Para el ajuste fino se congelaron el resto de capas y se entrenó únicamente el bloque formado por las 8 capas superiores del encoder, el decoder y la red conjunta, con un total de 211 M de parámetros actualizados sobre CPU de 4 núcleos partiendo de los pesos de NVIDIA.

Los datos de entrenamiento fueron: aproximadamente 5.600 clips de 1–20 s del split `train` de People's Speech (`clean`, licencia CC BY 4.0) y 38 reuniones del split de entrenamiento del corpus AMI en mezcla de auricular y campo lejano (licencia CC BY 4.0). La selección del modelo se hizo con conjuntos de práctica separados y se evaluó una única vez sobre datos no vistos. No se describe uso de RLHF ni DPO: al ser un modelo ASR, el entrenamiento es supervisado con transcripciones.

## Capacidades
- Reconocimiento automático del habla en inglés, con decodificación transducer TDT y predicción de duración de tokens.
- Transcripción de audio de reuniones y charlas de forma completa, incluyendo audio de campo lejano (far-field) y mezclas de auricular.
- Ejecución con el runtime sherpa-onnx mediante el lector de transducers de NeMo (`model_type="nemo_transducer"`).
- Inferencia viabilizada en CPU gracias a la cuantización int8.
- No se documentan capacidades de traducción, diarización, puntuación ni marcas temporales a nivel de palabra; límite de audios de entrenamiento de 1–20 s por clip para los datos de People's Speech.
- No dispone de tool calling ni de modo de razonamiento: el pipeline declarado es exclusivamente `automatic-speech-recognition`.

## Casos de uso
- Transcripción de reuniones corporativas: el modelo se ajustó sobre el corpus AMI con mezcla de auricular y campo lejano, dominios equivalente a las grabaciones de sala que generan plataformas de actas automáticas.
- Actas y resúmenes de charlas TED u online: se obtiene una tasa de error de palabras del 3,00 % sobre 11 charlas completas de TED-LIUM 3, útil para pipelines de subtitulado posteriores.
- Subtitulado y archivado de audio en servidores sin GPU: al distribuirse en ONNX int8 y con 0,7 GB de repositorio, permite correr en CPU de 4 núcleos, como el usado incluso para el entrenamiento.
- Integración en aplicaciones de escritorio o móviles vía sherpa-onnx: el lector `nemo_transducer` de sherpa-onnx permite embeber el modelo en binarios de C++, Python o Swift con bajo consumo de memoria.
- Delegación de ASR en servicios de audio a granel: el formato int8 y la licencia CC BY 4.0 permiten desplegar el modelo en clústeres CPU con vLLM no aplicable (no es un modelo de lenguaje), pero sí con servidores sherpa-onnx.
- Investigación sobre ajuste de modelos ASR pequeños: el historial de congelar todas las capas salvo las 8 superiores del encoder y el decoder/joint supone una referencia reproducible para experimentos con 211 M parámetros entrenables sobre CPU.

## Benchmarks y rendimiento
Métricas de palabras erróneas (WER) con cuantización int8 y sherpa-onnx. Se compara el modelo con la versión int8 original de NVIDIA:

| Conjunto de evaluación | Parakeet TDT 0.6B v2 int8 (NVIDIA) | Transcript Studio Parakeet | Cambio (rango al 95 %) |
|---|---|---|---|
| 11 charlas TED-LIUM 3, completas | 3,39 % | 3,00 % | −0,40 (−0,65 a −0,11) |
| 400 clips de evaluación AMI | 10,37 % | 9,94 % | −0,43 (−0,71 a −0,15) |
| 437 clips de test de People's Speech | 18,68 % | 18,21 % | −0,47 (−1,70 a +0,59) |

TED-LIUM 3 (licencia CC BY-NC-ND) solo se utilizó para evaluación, nunca para entrenamiento. No se publican resultados en MMLU, HumanEval ni GSM8K, por ser un modelo ASR.

## Requisitos de hardware
- VRAM estimada: no aplica en despliegue CPU; para una ejecución en GPU equivalente a 0,6 B en int8 se requerirían del orden de 1 GB de memoria, aunque la tarjeta no documenta requisitos explícitos de GPU.
- GPU recomendadas: no disponible; el autor documenta entrenamiento en CPU de 4 núcleos y el despliegue via sherpa-onnx, sin GPU.
- Compatibilidad con GPU de consumo: no disponible; el modelo está pensado para ejecución en CPU.
- Opciones de despliegue: sherpa-onnx con `model_type="nemo_transducer"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El repositorio ocupa 0,7 GB y los archivos int8 están optimizados para CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | WER AMI (400 clips) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Transcript Studio Parakeet | 0,6 B (211 M ajustados) | no disponible | inglés | CC BY 4.0 | ONNX int8 | 9,94 % | Hugging Face, 0 descargas |
| NVIDIA Parakeet TDT 0.6B v2 | 0,6 B | no disponible | inglés | CC BY 4.0 | safetensors (original); int8 ONNX derivado | 10,37 % | Hugging Face oficial de NVIDIA |
| Whisper small / medium | 244 M / 769 M | 30 s (ventana) | multilingüe | MIT | safetensors, GGUF, ONNX | no disponible en la información proporcionada | amplia disponibilidad |
| AMI / TED-LIUM modelos ASR específicos | no disponible | no disponible | inglés | variable | no disponible | no disponible | no disponible |

Las cifras de WER en AMI de Whisper y otros modelos no se recogen en la información proporcionada, por lo que no se pueden usar para una comparación directa.

## Limitaciones y advertencias
- Idiomas: el modelo hereda el límite de su base y es exclusivamente inglés; no admite entrada en otros idiomas.
- Errores en nombres propios y palabras raras, limitación declarada por el autor al heredar el comportamiento del modelo base.
- Mejora en People's Speech no significativa: el cambio de −0,47 porcentuales tiene un intervalo de confianza al 95 % de −1,70 a +0,59, que incluye el cero.
- No se han publicado tasas de error en *streaming*, audio telefónico de banda estrecha ni en dominio médico o técnico; puede degradarse en condiciones distintas a las de entrenamiento.
- No se documenta soporte de puntuación, capitalización ni timestamps sobre el texto de salida.
- Licencia CC BY 4.0: se permite uso comercial con atribución obligatoria a VishwaPrerepa, NVIDIA, MLCommons (People's Speech) y el corpus AMI.
- Riesgo de transmisión de sesgos lingüísticos del modelo base y de los corpus de entrenamiento; no se detallan evaluaciones de sesgo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que reporte incidencias en producción.
- El corpus AMI de entrenamiento contiene 38 reuniones y People's Speech unos 5.600 clips, lo que reduce la cobertura frente a dominios ajenos a charlas y reuniones.

## Enlaces
- [Hugging Face: VishwaPrerepa/transcript-studio-parakeet](https://huggingface.co/VishwaPrerepa/transcript-studio-parakeet)
- [Modelo base: NVIDIA Parakeet TDT 0.6B v2](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2)
- [Dataset MLCommons/peoples_speech](https://huggingface.co/datasets/MLCommons/peoples_speech)
- [Corpus AMI Meeting Corpus](https://groups.inf.ed.ac.uk/ami/corpus/)
- Runtime sherpa-onnx (lector `nemo_transducer`): no se ha encontrado enlace específico en la información disponible
