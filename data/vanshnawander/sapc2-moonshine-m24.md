# vanshnawander/sapc2-moonshine-m24

## Resumen

Moonshine student m24 es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por el usuario vanshnawander y afinado específicamente para el Speech Accessibility Project Challenge 2 (SAPC2). Su propósito es transcribir habla de personas con condiciones que afectan a la producción vocal, como esclerosis lateral amiotrófica (ALS), parálisis cerebral, síndrome de Down, enfermedad de Parkinson y accidentes cerebrovasculares. El modelo parte de la arquitectura Moonshine, una familia de modelos ASR optimizada para eficiencia en inferencia, y se distribuye en formato compatible con `transformers`.

El checkpoint presentado corresponde a la segunda época de una escalera de compresión (compression ladder) del proyecto, con destilación de conocimiento desde un modelo Tiny entrenado con RL, seguida de una fase de optimización con RLOO (REINFORCE leave-one-out). Cuenta con 23.768.064 parámetros totales y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la gama de modelos ASR ligeros desplegables en CPU.

Su relevancia radica en el dominio de aplicación: el habla disártrica es un caso históricamente mal cubierto por los sistemas ASR comerciales, y este modelo ofrece métricas de WER publicadas por etiología y por duración de audio, además de un paquete ONNX orientado a streaming con latencias medidas. La licencia MIT facilita su uso comercial y su integración en productos de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para ASR; clase `MoonshineForConditionalGeneration` / `CohereAsrForConditionalGeneration`) |
| Parametros totales | 23.768.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de decodificación de 200 s en evaluación whole-recording) |
| Tipos de cuantizacion | no disponible en la model card; se distribuye un paquete ONNX para streaming en CPU |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face); paquete ONNX adicional para streaming |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, un diseño encoder-decoder para reconocimiento del habla pensado para reducir el coste computacional frente a los transformers ASR convencionales, especialmente en secuencias de audio de duración variable. El checkpoint se inicializa desde una época previa (`m24_e2/best`) y se entrena con un objetivo de aprendizaje por refuerzo (RLOO) durante una época adicional, con un peso de destilación de conocimiento de 0,0 en esta fase, un `peak_lr` de 2e-06, muestreo balanceado con un máximo de 2 repeticiones por grabación y 4 muestras por grabación en la fase RL. Los hiperparámetros RL incluyen `kl_weight` de 0,02, `ce_anchor` de 0,1 y reducción de log-probabilidades por suma.

El optimizador empleado es SOAP por bloques (Adam dentro de una eigenbase de Shampoo), con pesos en FP32 y autocast en BF16, semilla 20261027. La política de entrenamiento fija `max_items` de 96, `padded_seconds` de 576, `attention_cost` de 60000 y `decoder_tokens` de 12288, con acumulación de gradiente de 2. El código de entrenamiento, destilación, RL y evaluación se distribuye en el paquete `moonshine` del repositorio del proyecto, con checkpoints reanudables. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni el número total de tokens de audio utilizados.

## Capacidades

- Transcripción de voz a texto en inglés para habla disártrica y habla típica, con especial énfasis en hablantes con ALS, parálisis cerebral, síndrome de Down, Parkinson y secuelas de ictus.
- Decodificación greedy y beam search (beam 4 evaluado), con métricas WER y CER publicadas para ambas configuraciones.
- Procesamiento de grabaciones completas con ventanas de decodificación de hasta 200 s.
- Modo streaming mediante el paquete ONNX, con envío de audio en fragmentos de 100 ms y transcripciones parciales greedy, además de una transcripción final tras el último fragmento.
- Métricas de latencia publicadas: TTFT mediano de 419 ms y TTLT mediano de 141 ms (beam 1) y 171 ms (beam 4) en CPU.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión ni audio más allá de la transcripción ASR.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Subtitulación en tiempo real para personas con habla disártrica: el paquete ONNX en streaming, con TTFT mediano de 419 ms y TTLT mediano de 141-171 ms en CPU, permite generar subtítulos con latencia de fracciones de segundo en videollamadas y herramientas de comunicación aumentativa.
- Herramientas de comunicación asistida (AAC): la transcripción de habla de usuarios con parálisis cerebral o ALS permite convertir voz en texto para sintetizadores de voz o interfaces de control, con la ventaja de que el modelo está afinado sobre esas etiologías concretas.
- Documentación clínica y de investigación: transcripción de entrevistas y grabaciones de pacientes con enfermedades neurodegenerativas, donde el WER por etiología (17,23 % en Parkinson, 18,12 % en ALS) orienta la viabilidad del uso según la condición del hablante.
- Accesibilidad en atención al cliente: integración en sistemas de soporte telefónico para transcribir llamadas de usuarios con habla atípica, con decodificación beam 4 para reducir el WER al 19,74 % a costa de un mayor coste computacional (356 s por hora de audio en CPU frente a 298 s con greedy).
- Despliegue en dispositivos de borde: con 23,7 M de parámetros y un paquete ONNX de bajo coste, el modelo puede ejecutarse en portátiles y hardware sin GPU, lo que habilita aplicaciones de accesibilidad offline y con requisitos de privacidad estrictos.
- Evaluación y benchmarking de ASR inclusivo: sirve como referencia para medir la brecha de rendimiento entre habla típica y disártrica, con desgloses publicados por duración (WER del 13,93 % en 3-5 s frente al 27,55 % en audios de más de 35 s) y por etiología.
- Investigación en aprendizaje por refuerzo aplicado a ASR: la receta de entrenamiento con RLOO, SOAP y destilación desde un modelo Tiny es reproducible a partir del código publicado, útil para estudiar optimización de políticas en tareas de secuencia a secuencia.

## Benchmarks y rendimiento

Resultados sobre el conjunto Dev completo (47.929 grabaciones), con normalizador de la competición y la mejor de las dos referencias:

| Decodificacion | WER | CER | WER oficial SCTK | CER oficial SCTK | Transcripciones vacias | Capped |
|---|---:|---:|---:|---:|---:|---:|
| greedy | 21,87 % | 15,11 % | 21,82 % | 15,07 % | 0 | 76 |
| beam 4 | 19,74 % | 13,66 % | 19,69 % | 13,62 % | 0 | 125 |

Transcripciones exactas: 56,79 %; sustituciones 14,93 %, deleciones 4,17 %, inserciones 5,18 % de las palabras de referencia (WER sin cap de 24,28 %).

Coste del paquete ONNX en CPU (subconjunto de 300 grabaciones, 0,64 h de audio, dos procesos, un hilo de ONNX Runtime cada uno, portátil):

| Decodificacion final | Computo por hora de audio | WER | CER |
|---|---:|---:|---:|
| greedy | 298 s | 23,35 % | 15,60 % |
| beam 4 | 356 s | 20,93 % | 13,60 % |

WER por duración (extracto): 1-2 s: 28,12 %; 3-5 s: 13,93 %; 8-12 s: 23,07 %; 20-35 s: 26,27 %; >35 s: 27,55 %.

WER por etiología: ALS 18,12 % (10.232 grabaciones); parálisis cerebral 33,39 % (11.472); síndrome de Down 27,86 % (7.719); Parkinson 17,23 % (14.543); ictus 21,17 % (3.963).

Latencia en streaming (subconjunto de 100 grabaciones, 12,5 min de audio, audio en tiempo real en fragmentos de 100 ms, un hilo de ONNX Runtime, CPU de portátil):

| Beams finales | TTFT mediana | TTLT mediana | TTLT p90 | TTLT p95 | TTLT max | WER / CER Dev completo |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 419 ms | 141 ms | 273 ms | 329 ms | 1806 ms | 21,87 % / 15,11 % |
| 4 | 419 ms | 171 ms | 378 ms | 475 ms | 3648 ms | 19,74 % / 13,66 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,7 M de parámetros en FP32 el peso de los pesos ronda los 95 MB, y en BF16 unos 48 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requiere A100 ni H100. El modelo está claramente orientado a CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650 o inferiores) y en portátiles sin GPU dedicada.
- Opciones de despliegue: `transformers` con `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`; paquete ONNX del proyecto para streaming en CPU con ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en CPU: TTFT mediano de 419 ms, TTLT mediano de 141 ms (beam 1) y 171 ms (beam 4); coste de cómputo de 298 s por hora de audio con greedy y 356 s con beam 4. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, el modelo se sitúa en la categoría de ASR ligero (23,7 M de parámetros) especializado en habla disártrica, frente a modelos ASR generalistas de mayor tamaño; no obstante, no se aportan cifras de esos modelos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | WER (Dev SAPC2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sapc2-moonshine-m24 | 23,7 M | no disponible | 21,87 % greedy / 19,74 % beam 4 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- El rendimiento es muy variable según la etiología: el WER en parálisis cerebral alcanza el 33,39 %, más del doble que en Parkinson (17,23 %), lo que debe tenerse en cuenta al desplegarlo en poblaciones concretas.
- El WER empeora con la duración del audio: 13,93 % en grabaciones de 3-5 s frente a 27,55 % en las de más de 35 s.
- Se observan transcripciones desbocadas (hipótesis de más de 1,5 veces la longitud de referencia) en 339 casos, el 12,00 % de todos los errores, y 296 transcripciones truncadas; en producción conviene aplicar heurísticas de longitud máxima y validación.
- Riesgo de alucinación y de transcripciones vacías: en la evaluación con el decodificador de la competición no hubo transcripciones vacías, pero el fenómeno de desbordamiento indica que la generación puede desviarse en audios difíciles.
- El modelo está entrenado sobre un dominio muy específico (habla disártrica en inglés); su rendimiento en habla típica o en otros acentos no se documenta.
- No se documentan sesgos demográficos más allá del desglose por etiología; la muestra del challenge puede no ser representativa de todas las poblaciones.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al evaluado.
- Las cifras de latencia se midieron en un portátil concreto con un solo hilo de ONNX Runtime; el rendimiento real dependerá del hardware y de la carga del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-moonshine-m24
- Repositorio del proyecto con el paquete `moonshine` (entrenamiento, destilación, RL y evaluación): no disponible en la información proporcionada
- Speech Accessibility Project Challenge 2 (SAPC2): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
