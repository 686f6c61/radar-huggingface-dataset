# redenbacher/multitalker-parakeet-0.6b-litert

## Resumen

Multitalker Parakeet 0.6B LiteRT es una conversión del modelo de reconocimiento automático de voz `nvidia/multitalker-parakeet-streaming-0.6b-v1` a gráficos LiteRT de tamaño fijo, optimizados para ejecutarse en las NPU de teléfonos móviles de gama alta. Lo publica el usuario redenbacher y su objetivo es llevar un modelo ASR multihablante y en streaming a hardware móvil, concretamente a los SoC Qualcomm Snapdragon 8 Elite y Samsung Exynos 2500. El modelo base lo desarrolla NVIDIA y está pensado para transcribir a una persona concreta incluso cuando otros hablan por encima de ella, ejecutándose una vez por hablante con las marcas de un modelo de diarización.

La arquitectura subyacente es un modelo de tipo RNN-T (transductor) con encoder y decoder separados, con 0,6 mil millones de parámetros y una ventana de contexto de streaming de 1,12 segundos por fragmento. La conversión mantiene los pesos originales de NVIDIA pero modifica el manejo de cachés del encoder (guarda claves y valores en lugar de las entradas de cada capa) y reescala las LayerNorm por potencias de dos para evitar desbordamientos en aritmética de 16 bits. El lookahead es de 13 frames.

Su relevancia radica en que demuestra que un modelo ASR multihablante de calidad puede ejecutarse en la NPU de un teléfono con latencias de decodificación de milisegundos, abriendo la puerta a transcripción en tiempo real en el dispositivo sin depender de la nube. La licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transductor) con encoder y decoder separados, convertido a gráficos LiteRT de tamaño fijo |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fragmentos de 1,12 s; lookahead de 13 frames; caché de 70 slots |
| Tipos de cuantizacion | f32 en los gráficos publicados; aritmética interna de 16 bits en la NPU |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | TFLite (LiteRT), compilado ahead-of-time para NPU Qualcomm y Samsung |

## Arquitectura y entrenamiento

El modelo base es un transductor RNN-T con encoder y decoder. La conversión a LiteRT expone dos firmas: `encode`, que procesa un fragmento de 1,12 s de log-mel (121 frames de 128 mels, 16 kHz, pre-énfasis 0.97, ventana Hann simétrica de 400 en FFT de 512, hop 160, 128 mels Slaney, `ln(x + 2^-24)`, sin normalizar) junto con marcas de hablante (`spk`) y de fondo (`bg`) por cada 80 ms, y `decode`, que genera un token a la vez con decodificación greedy RNN-T. Las cachés del encoder almacenan claves y valores (`k`, `v` de forma [24,8,70,128]) y una caché de convolución (`conv` [24,1024,8]).

Los pesos son los originales de NVIDIA; la conversión modifica la gestión de cachés y reescala las LayerNorm por potencias de dos (ajustando también el epsilon) para que la aritmética de 16 bits de la NPU no desborde. El modelo base fue entrenado por NVIDIA e incluye reuniones AMI como datos de entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO. La conversión se apoya en el trabajo de conversión de Nemotron streaming ASR de john-rocky/hf-to-litertlm (Apache 2.0).

## Capacidades

- Reconocimiento automático de voz en streaming con ventana de 1,12 s por fragmento.
- Transcripción multihablante: transcribe a una persona concreta aunque otros hablen por encima, ejecutándose una vez por hablante con marcas de diarización.
- Soporte de marcas de hablante (`spk`) y de actividad de fondo (`bg`) por cada 80 ms.
- Decodificación greedy RNN-T token a token con realimentación.
- Vocabulario de 1.024 piezas (`vocab.txt`).
- Ejecución en NPU de dispositivos móviles (Qualcomm Snapdragon 8 Elite, Samsung Exynos 2500).
- Solo inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en tiempo real en el dispositivo: el modelo procesa fragmentos de 1,12 s con latencias de codificación de ~50 ms en la NPU del Galaxy Z Fold7, lo que permite subtitulado o actas en vivo sin enviar audio a la nube.
- Reuniones con múltiples participantes: ejecutando el modelo una vez por hablante con las marcas de un diarizador, se obtiene la transcripción atribuida a cada persona incluso con solapamientos, adecuado para actas de reuniones AMI-like.
- Asistentes de voz móviles: al residir en la NPU y no requerir conectividad, encaja en asistentes que deben funcionar offline y con bajo consumo.
- Aplicaciones de accesibilidad: subtitulado en directo para personas con discapacidad auditiva en conversaciones presenciales, gracias a la baja latencia de decodificación (1,2 ms por paso en el Fold7).
- Anotación y post-procesado de grabaciones: transcripción por hablante de audio de reuniones o entrevistas en lote sobre dispositivos móviles.
- Integración en pipelines de diarización: el modelo consume las marcas de un diarizador externo y devuelve texto por hablante, por lo que se puede encadenar con herramientas de separación de hablantes.
- Prototipado de ASR móvil: sirve como referencia para evaluar el rendimiento de ASR multihablante en NPU frente a la versión PyTorch.

## Benchmarks y rendimiento

| Metrica | PyTorch | NPU Galaxy Z Fold7 |
|---|---|---|
| WER en 10 min de dos reuniones AMI (IS1009a, TS3003a), errores por persona incluidos | 20,7 % | 20,4 % |
| Tiempo de codificación por fragmento | no disponible | ~50 ms (Fold7), ~54 ms (Galaxy Z Flip7) |
| Tiempo de decodificación por paso | no disponible | 1,2 ms (Fold7), 5,6 ms (Flip7) |

Las dos reuniones AMI usadas para evaluar forman parte del conjunto de test habitual de NVIDIA, y AMI figura como dato de entrenamiento del modelo base.

## Requisitos de hardware

- NPU Qualcomm Snapdragon 8 Elite (SM8750): gráfico `multitalker_parakeet_0.6b_f32_Qualcomm_SM8750.tflite`, compilado con LiteRT 2.4.1 y QAIRT 2.52.
- NPU Samsung Exynos 2500 (E9955): gráfico `multitalker_parakeet_0.6b_f32_Samsung_E9955.tflite`, compilado con LiteRT 2.4.1 y Exynos AI LiteCore 1.3.0.
- No se documenta ejecución en GPU de escritorio, A100, H100 ni RTX 4090; los gráficos están compilados ahead-of-time para NPU concretas.
- No se indica si cabe en GPU de consumo; el formato TFLite está orientado a LiteRT en dispositivos.
- Despliegue mediante runtime LiteRT (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia: ~50 ms de codificación por fragmento y 1,2 ms por paso de decodificación en el Fold7; ~54 ms y 5,6 ms en el Flip7.
- Tamaño del repositorio: 2,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| redenbacher/multitalker-parakeet-0.6b-litert | 0,6B | fragmentos de 1,12 s | en | NVIDIA Open Model License | TFLite (NPU) |
| nvidia/multitalker-parakeet-streaming-0.6b-v1 | 0,6B | streaming | en | NVIDIA Open Model License | PyTorch (safetensors) |
| Nemotron streaming ASR (referencia de conversión) | no disponible | streaming | no disponible | Apache 2.0 (conversión) | LiteRT |

El modelo base en PyTorch obtiene un 20,7 % de WER frente al 20,4 % de la versión LiteRT en las mismas reuniones, por lo que la conversión no degrada la precisión de forma apreciable. No se dispone de datos de benchmarks de otros modelos ASR multihablante en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El WER medido es del 20,4-20,7 % en reuniones AMI con micrófono de mesa, un valor alto que refleja la dificultad del escenario multihablante y los errores de atribución de hablante.
- Requiere las marcas de un modelo de diarización externo; el modelo no realiza diarización por sí mismo.
- Los gráficos están compilados ahead-of-time para NPU concretas (SM8750 y E9955); no son portables a otro hardware sin recompilación.
- La licencia NVIDIA Open Model License condiciona el uso comercial; debe revisarse antes de producción.
- Riesgo de alucinación y errores en segmentos con solapamiento intenso o ruido de fondo.
- No se documentan sesgos específicos, pero al ser un modelo entrenado por NVIDIA con datos como AMI puede heredar sesgos de esos corpus.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación comunitaria es nula.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/multitalker-parakeet-0.6b-litert
- Modelo base: https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1
- Repositorio de conversión de referencia: https://github.com/john-rocky/hf-to-litertlm
- Licencia NVIDIA Open Model License: incluida en el repositorio como `LICENSE`
