# stateofmaryland/parakeet-tdt-0.6b-v2-maryland-bill-hearings

## Resumen

Parakeet TDT 0.6B v2 Maryland Bill Hearings es un modelo de reconocimiento automático del habla (ASR) especializado en las vistas de comités de la Asamblea General de Maryland. Lo publica la organización stateofmaryland como un ajuste fino del modelo abierto nvidia/parakeet-tdt-0.6b-v2 de NVIDIA. El problema que resuelve es concreto: la transcripción fiable de audio legislativo con terminología institucional, nombres de comparecientes y números de proyecto de ley, un dominio donde los sistemas genéricos cometen errores frecuentes por omisiones de palabras.

La arquitectura es un transductor FastConformer con decodificación TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros, una familia optimizada para eficiencia en inferencia. El modelo se distribuye en dos formatos: pesos NeMo completos (2,5 GB) y una versión ONNX cuantizada a int8 (630 MB) pensada para ejecutarse en CPU de portátil sin GPU. Según el autor, transcribe una hora de audio en unos tres minutos en CPU, lo que lo sitúa en un rango de coste muy bajo para despliegues de transcripción masiva.

Su relevancia actual radica en la combinación de especialización de dominio y accesibilidad de hardware: reduce el WER del modelo base del 5,52 % al 3,06 % en el conjunto de evaluación de referencia (una hora de audio, 30 clips de 10 vistas), con licencia CC-BY-4.0 que permite uso comercial con atribución. El modelo solo soporta inglés y está pensado como herramienta de transcripción asistida, no como registro oficial sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con clips de unos 2 minutos; se recomienda trocear audio largo) |
| Tipos de cuantizacion | int8 (ONNX para sherpa-onnx); pesos NeMo en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | .nemo (NeMo completo, 2,5 GB); ONNX int8 (encoder, decoder, joiner, tokens.txt; 630 MB) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/parakeet-tdt-0.6b-v2, un transductor FastConformer de 0,6B parámetros. La decodificación TDT predice conjuntamente tokens y duraciones, lo que reduce el coste computacional frente a transductores clásicos y permite inferencia eficiente en CPU. El ajuste fino conserva la arquitectura del modelo base y solo actualiza los pesos con datos del dominio legislativo.

El entrenamiento utilizó el conjunto de 100 horas del dataset stateofmaryland/maryland-bill-hearings, del cual se emplearon 81,3 horas (2.410 clips de aproximadamente 2 minutos). Para evitar contaminación, se eliminaron de entrenamiento las 10 vistas incluidas en el benchmark y se reservaron otras 3 vistas (4,2 horas) como validación. Se realizaron 6 épocas con tasa de aprendizaje 5e-5, warm-up y decaimiento coseno, batches de 16 clips en precisión mixta bf16, y se conservó el checkpoint de la época 5 por ser el mejor en validación. El coste fue de unos 35 minutos en 8 GPU NVIDIA H100. No se documenta el uso de RLHF ni DPO; se trata de un ajuste fino supervisado sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y mayúsculas añadidas automáticamente.
- Reconocimiento especializado en audio legislativo: vistas de comités, terminología institucional y referencias a proyectos de ley.
- Inferencia en CPU sin GPU mediante el paquete ONNX int8 y sherpa-onnx.
- Inferencia en GPU o CPU mediante NVIDIA NeMo (`nemo_toolkit[asr]`).
- Manejo de audio mono con la frecuencia de muestreo que proporcione el fichero de entrada.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.
- Multilingüismo limitado al inglés; no transcribe otros idiomas.

## Casos de uso

- Transcripción de vistas legislativas: el modelo convierte grabaciones de comités en texto con puntuación, adecuado para actas internas y búsqueda posterior en el archivo legislativo, gracias a su ajuste específico sobre 81,3 horas de audio de la Asamblea de Maryland.
- Archivado y accesibilidad de audio público: permite generar subtítulos y transcripciones de horas de audio en pocos minutos en CPU, lo que abarata la publicación de contenido accesible sin depender de APIs externas.
- Búsqueda y recuperación sobre archivo histórico: al producir transcripciones con menor tasa de omisiones (deletions reducidas de 368 a 91), mejora la cobertura de términos en índices de búsqueda sobre vistas antiguas.
- Despliegue en entornos sin GPU: la versión ONNX int8 de 630 MB cabe en portátiles y servidores modestos, útil para redacciones locales o equipos de investigación con hardware limitado.
- Preprocesado para análisis político y periodístico: transcripción de vistas para extraer temas, comparecientes y números de ley, con revisión humana posterior para nombres y cifras.
- Pipeline de subtitulado en directo diferido: troceando el audio en fragmentos de pocos minutos, se puede procesar la señal de una vista con latencia aceptable para publicación casi inmediata.
- Evaluación comparativa de sistemas ASR: el repositorio de benchmark con 32 modelos permite usar este modelo como referencia especializada de dominio frente a APIs comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación Maryland Bill Hearings (configuración 1h, split test; 30 clips de 10 vistas). Los valores no están verificados de forma independiente.

| Modelo | WER | WER con hablantes solapados |
|---|---:|---:|
| mai-transcribe-2 (API) | 1,02 % | 0,82 % |
| Nemotron 3.5 Transcribe 30B (verbatim) | 2,81 % | 3,64 % |
| **Este modelo (NeMo, GPU)** | **3,06 %** | 5,23 % |
| gemini-3.5-transcribe (API) | 3,26 % | 5,28 % |
| **Este modelo (int8 ONNX, CPU)** | **3,39 %** | 4,76 % |
| YouTube automatic captions | 5,04 % | 6,30 % |
| Modelo base (parakeet-tdt-0.6b-v2) | 5,52 % | 8,71 % |
| Whisper medium.en | 6,25 % | 7,53 % |
| Whisper large-v3 | 10,37 % | 15,16 % |

El ajuste fino redujo los errores un 45 % respecto al modelo base; la mayor parte de la mejora provino de menos palabras omitidas (deletions de 368 a 91).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,6B parámetros, la versión NeMo en GPU requiere del orden de 1,5-2,5 GB en función de la precisión, y la versión ONNX int8 está diseñada para ejecutarse en CPU.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para NeMo; el autor reporta entrenamiento en 8× H100, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: sí, la versión NeMo es apta para tarjetas consumer con suficiente VRAM; la versión ONNX int8 funciona sin GPU.
- Despliegue: sherpa-onnx (CPU, int8), NVIDIA NeMo (`nemo_toolkit[asr]`, GPU o CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR de este tipo).
- Latencia y throughput: en CPU de portátil, aproximadamente 1 hora de audio en 3 minutos (factor de tiempo real cercano a 20×); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / dominio | WER (1h Maryland) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Este modelo (fine-tune) | 0,6B | Inglés, dominio legislativo Maryland | 3,06 % (GPU) / 3,39 % (CPU int8) | CC-BY-4.0 | Hugging Face, ONNX + NeMo |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6B | Inglés, dominio general | 5,52 % | CC-BY-4.0 | Hugging Face |
| Whisper large-v3 | 1,55B | Multilingüe, dominio general | 10,37 % | MIT (según OpenAI) | Hugging Face, múltiples runtimes |
| Whisper medium.en | 0,77B | Inglés, dominio general | 6,25 % | MIT (según OpenAI) | Hugging Face, múltiples runtimes |

La comparación se limita al conjunto de evaluación del autor; los WER de Whisper y del modelo base no son directamente extrapolables a otros dominios.

## Limitaciones y advertencias

- Conjunto de prueba pequeño: solo 10 vistas; los resultados pueden variar en otros comités, salas o hablantes.
- Peor rendimiento con hablantes solapados: el WER sube al 5,23 % en GPU y al 4,76 % en CPU int8 cuando hay solapamiento de voces.
- Nombres y números: puede escribir mal nombres de personas, lugares y números de proyecto de ley; requiere revisión humana antes de usarse como registro oficial.
- Grabaciones largas: entrenado con clips de unos 2 minutos; para vistas completas hay que trocear el audio en fragmentos de pocos minutos.
- Solo inglés: no transcribe otros idiomas.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible donde el audio es ininteligible; la evaluación no cuantifica este fenómeno de forma separada.
- Licencia CC-BY-4.0: permite uso comercial con atribución; hay que citar al autor y conservar el aviso de licencia.
- Sesgos: no se documentan análisis de sesgo por acento, género o procedencia de los hablantes; el dominio de entrenamiento es una única asamblea legislativa estatal.
- No verificado: los resultados de benchmark son declarados por el autor y no han sido validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stateofmaryland/parakeet-tdt-0.6b-v2-maryland-bill-hearings
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/stateofmaryland/maryland-bill-hearings
- Demo en el navegador: https://huggingface.co/spaces/stateofmaryland/maryland-bill-hearings-asr
- Repositorio de benchmark y código de entrenamiento: https://github.com/DoIT-Artificial-Intelligence/asr-maryland-bill-hearings
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
