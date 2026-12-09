# vanshnawander/sapc2-moonshine-m5g

## Resumen

Moonshine student m5g es un modelo de reconocimiento automatico del habla (ASR) en ingles, afinado especificamente para el Speech Accessibility Project Challenge 2 (SAPC2). El modelo parte de la arquitectura Moonshine, un transformer encoder-decoder disenado por Useful Sensors para transcripcion de voz eficiente, y ha sido adaptado por el autor vanshnawander para transcribir habla de personas con condiciones neurologicas y motoras: esclerosis lateral amiotrofica (ALS), paralisis cerebral, sindrome de Down, enfermedad de Parkinson y secuelas de ictus.

El problema que aborda es la accesibilidad: los sistemas ASR comerciales rinden notablemente peor con habla disartrica, lo que excluye a estos hablantes de interfaces por voz, subtitulado automatico y tecnologias de asistencia. Este checkpoint forma parte de una "escalera de compresion" (compression ladder) dentro del proyecto SAPC2, en la que se destilan modelos de distintos tamanos a partir de un profesor mayor.

Con 5,56 millones de parametros, es un modelo muy pequeno, pensado para despliegue en dispositivos con recursos limitados o para servir como componente de bajo coste en pipelines de accesibilidad. La licencia MIT facilita su uso comercial y su integracion en productos de asistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine) |
| Parametros totales | 5.563.776 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de decodificacion de 200 s en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Hugging Face, con config.json y ficheros de tokenizer/processor) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine, un transformer encoder-decoder para ASR disenado para ser mas eficiente que Whisper en audio de duracion variable. El checkpoint se inicializa desde `runs/from_modal/m5g/best` y se entrena mediante destilacion de conocimiento desde un profesor mayor (`runs/from_modal/m15s2/best`) con un peso de destilacion (`kd_weight`) de 0,5.

La receta de entrenamiento publicada incluye: una epoca, learning rate pico de 2e-5, muestreo balanceado con un maximo de 2 repeticiones por item, y una politica de lotes con `max_items` de 192, 1152 segundos de audio con padding, coste de atencion de 12.000 y 24.576 tokens de decoder, con acumulacion de gradientes de 8. El optimizador es SOAP por bloques (Adam en una eigenbase de Shampoo) con pesos en FP32 y autocast BF16. La semilla es 20261026. El codigo de entrenamiento, destilacion, RL y evaluacion esta en el paquete `moonshine` del repositorio del proyecto.

## Capacidades

- Transcripcion de voz a texto en ingles, con soporte nativo para habla disartrica de hablantes con ALS, paralisis cerebral, sindrome de Down, Parkinson e ictus.
- Decodificacion greedy y beam search (beam 4 evaluado).
- Procesamiento de grabaciones largas mediante ventanas de hasta 200 segundos.
- Manejo de audio de duracion variable, desde clips de 1-2 segundos hasta grabaciones de mas de 35 segundos.
- Integracion con la libreria `transformers` mediante `MoonshineForConditionalGeneration` o `CohereAsrForConditionalGeneration`.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Subtitulado automatico para videollamadas y eventos: el modelo puede transcribir audio en tiempo (o casi tiempo) real de hablantes con disartria, permitiendo que personas con Parkinson o ELA participen en reuniones con texto en vivo. Su reducido tamano facilita ejecucion local.
- Tecnologias de asistencia en el hogar: integracion en dispositivos de control por voz para personas con paralisis cerebral o secuelas de ictus, donde el ASR convencional falla con frecuencia. El modelo esta afinado precisamente con ese tipo de habla.
- Transcripcion de notas clinicas y entrevistas medicas: grabaciones de consulta con pacientes con habla afectada pueden transcribirse para documentacion, con la ventaja de que el modelo ha sido evaluado sobre el corpus SAPC2 de habla patologica.
- Accesibilidad en aplicaciones moviles: con 5,56 M de parametros, cabe en telefonos y dispositivos embebidos, permitiendo dictado offline sin enviar audio a la nube, lo que protege la privacidad de datos de salud.
- Investigacion en ASR adaptativo: sirve como base para experimentos de fine-tuning y destilacion en el dominio de habla disartrica, y como punto de partida de la escalera de compresion SAPC2.
- Generacion de datasets etiquetados: puede pre-etiquetar grandes volumenes de audio disartrico para su posterior revision humana, acelerando la creacion de corpus de accesibilidad.

## Benchmarks y rendimiento

Resultados sobre el conjunto Dev completo (47.929 grabaciones), decodificacion de grabacion completa con ventanas de 200 s y scorer rapido de la competicion (mejor de las dos referencias):

| Decodificacion | WER | CER | Transcripciones vacias | Truncadas por limite de tokens |
|---|---:|---:|---:|---:|
| Greedy | 61,22% | 44,73% | 0 | 57 |
| Beam 4 | 54,85% | 39,98% | 0 | 78 |

Transcripciones exactas: 29,92%; sustituciones 46,94%, deleciones 7,39% e inserciones 10,66% de las palabras de referencia (WER sin limite de tokens: 65,00%).

WER por duracion (beam 4):

| Duracion | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| 1-2 s | 670 | 49,96% | 0,31% |
| 2-3 s | 4.354 | 37,57% | 2,21% |
| 3-5 s | 14.700 | 40,36% | 10,37% |
| 5-8 s | 14.739 | 50,34% | 18,24% |
| 8-12 s | 7.023 | 61,99% | 15,37% |
| 12-20 s | 3.867 | 70,70% | 15,67% |
| 20-35 s | 1.657 | 76,50% | 16,34% |
| >35 s | 919 | 80,07% | 21,50% |

WER por etiologia (beam 4):

| Etiologia | Grabaciones | WER | Cuota de errores |
|---|---:|---:|---:|
| ALS | 10.232 | 58,18% | 20,68% |
| Paralisis cerebral | 11.472 | 65,74% | 20,90% |
| Sindrome de Down | 7.719 | 60,35% | 11,80% |
| Parkinson | 14.543 | 62,47% | 42,07% |
| Ictus | 3.963 | 52,05% | 4,56% |

Transcripciones desbocadas (hipotesis de mas de 1,5 veces la longitud de referencia): 1.547, el 7,15% de todos los errores; transcripciones truncadas: 693. No se publican comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,56 M de parametros, unos 22 MB de pesos) mas la memoria del encoder para ventanas de audio largas; en la practica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna; el modelo es tan pequeno que la latencia vendra dominada por el preprocesado de audio y la decodificacion, no por el computo de la red.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU) e incluso en CPU para audio corto.
- Opciones de despliegue: `transformers` (nativo), y exportacion a ONNX o cuantizacion para edge; no se documenta soporte especifico de vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine student m5g (este) | 5,56 M | no disponible | ASR en ingles afinado en habla disartrica | MIT | Hugging Face |
| Whisper small | 244 M | 30 s por ventana | ASR multilingue generalista | MIT | Hugging Face / OpenAI |
| Whisper tiny | 39 M | 30 s por ventana | ASR multilingue generalista | MIT | Hugging Face / OpenAI |
| Wav2Vec2 base | 95 M | audio variable | ASR auto-supervisado | MIT/Apache segun checkpoint | Hugging Face |

No se dispone de resultados comparativos directos sobre el conjunto SAPC2 Dev para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El WER es elevado en terminos absolutos (54,85% con beam 4 en el Dev completo), lo que limita su uso en produccion sin revision humana o sin un modelo de rescoring.
- El rendimiento empeora con la duracion: 80,07% de WER en grabaciones de mas de 35 segundos frente a 37,57% en el rango de 2-3 segundos.
- Existe riesgo de transcripciones desbocadas (7,15% de los errores) y de truncamiento por limite de tokens (693 casos), lo que puede requerir postprocesado.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Afinado sobre un dominio muy especifico (habla disartrica); su rendimiento en habla tipica no esta documentado y podria no ser competitivo frente a modelos generalistas.
- Riesgo de sesgo por etiologia: el WER varia entre 52,05% (ictus) y 65,74% (paralisis cerebral), lo que puede traducirse en una accesibilidad desigual entre grupos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo con muy pocas descargas (25) y sin likes; no hay evidencia de validacion independiente fuera del conjunto Dev de la competicion.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/sapc2-moonshine-m5g
- Speech Accessibility Project: https://speechaccessibilityproject.beckman.illinois.edu/
- Repositorio Moonshine (Useful Sensors): https://github.com/usefulsensors/moonshine
