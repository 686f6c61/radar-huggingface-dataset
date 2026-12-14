# otemiz/parakeet-tdt-0.6b-v3-int4-sherpa

## Resumen

Parakeet TDT 0.6B v3 int4 para sherpa-onnx es un paquete de inferencia listo para produccion del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, adaptado al runtime sherpa-onnx mediante el reconocedor `nemo_transducer`. Lo publica el usuario otemiz y su aportacion principal es reunir en un unico repositorio un encoder cuantizado a int4 (391 MB) junto con el decoder y el joiner en int8, los tokens y los metadatos que sherpa-onnx exige para cargar encoders NeMo. El resultado es un paquete de 0,4 GB que reduce a la mitad el peso del encoder frente a la version int8 (670 MB) y rebaja el pico de memoria residente de 1675 MB a 984 MB en las pruebas del autor.

El modelo subyacente es un transducer TDT (token-and-duration transducer) de NVIDIA con aproximadamente 0,6 mil millones de parametros, disenado para transcripcion multilingue en 25 idiomas europeos, entre ellos el castellano, el catalan no aparece y el gallego tampoco, pero si el espanol, el portugues, el frances, el aleman, el italiano y la mayoria de lenguas eslavas y nordicas. La relevancia actual reside en que permite ejecutar ASR de calidad en dispositivos con recursos limitados (portatiles, moviles, sistemas embebidos) sin depender de GPU dedicada, usando el operador `MatMulNBits` de ONNX Runtime para la cuantizacion de 4 bits.

La ficha describe un artefacto de despliegue, no un modelo entrenado desde cero: los pesos y el grafo del encoder int4 proceden de efederici, el decoder, joiner y tokens de csukuangfj, y el autor solo anade los metadatos de sherpa-onnx y reempaqueta los ficheros. La licencia es CC-BY-4.0, heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer TDT (token-and-duration transducer), encoder conformer + decoder RNN + joiner |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base Parakeet TDT 0.6B v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio; no se documenta ventana maxima) |
| Tipos de cuantizacion | int4 en el encoder, int8 en decoder y joiner |
| Idiomas soportados | 25: en, de, es, fr, it, pt, pl, nl, uk, sv, cs, da, fi, el, hu, ro, bg, hr, sk, lt, sl, lv, et, ru, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int4.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA, una variante de los modelos RNN-Transducer en la que el predictor emite conjuntamente un token y una duracion, lo que reduce el numero de pasos de decodificacion y acelera la inferencia frente a un transducer clasico. La arquitectura consta de un encoder de tipo conformer que transforma la senal de audio (entrada `audio_signal [N, 128, T]` y `length [N]`) en representaciones de dimension 1024 (`outputs [N, 1024, T']` y `encoded_lengths`), un decoder RNN que modela el historial de tokens y un joiner que combina ambas representaciones para producir la distribucion sobre el vocabulario. El factor de subsampling y los parametros `pred_rnn_layers`, `pred_hidden` y `normalize_type` se declaran en los metadatos que sherpa-onnx necesita para instanciar el reconocedor.

No se dispone en la informacion proporcionada de datos sobre el volumen de tokens de entrenamiento, la composicion del corpus ni las tecnicas de alineacion o ajuste fino empleadas por NVIDIA. La innovacion tecnica de este paquete concreto es la cuantizacion del encoder a 4 bits mediante el operador `com.microsoft::MatMulNBits` de ONNX Runtime, que mantiene la misma interfaz de entrada y salida que el encoder int8 y permite cargarlo en sherpa-onnx una vez anadidos los metadatos. El autor incluye el script `scripts/add_sherpa_metadata.py` para reconstruir el encoder int4 a partir de los ficheros originales, y publica sumas SHA-256 de los cuatro ficheros para verificar la integridad.

## Capacidades

- Transcripcion automatica del habla (ASR) offline por lotes o por segmentos de audio, con decodificacion greedy mediante sherpa-onnx.
- Reconocimiento multilingue en 25 idiomas europeos, incluido el espanol, sin necesidad de cambiar de modelo por idioma.
- Funcionamiento en dispositivo (on-device) con bajo consumo de memoria, adecuado para entornos sin GPU.
- Inferencia con ONNX Runtime, lo que permite ejecucion en CPU, macOS arm64 y otras plataformas soportadas por sherpa-onnx.
- No incluye tool calling, function calling, razonamiento multi-paso, vision ni audio generativo: es exclusivamente un modelo de reconocimiento de voz.
- No dispone de modo thinking ni de capacidades de agente.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones de escritorio: el encoder int4 de 391 MB y un pico de memoria de 984 MB permiten ejecutar la transcripcion en un portatil sin GPU dedicada, procesando segmentos de audio de forma secuencial con sherpa-onnx.
- Subtitulado automatico de videos en multiples idiomas: al cubrir 25 lenguas europeas, el mismo modelo puede generar subtitulos para contenido en espanol, frances, aleman o polaco sin cambiar de artefacto.
- Asistentes de voz embebidos en dispositivos de bajo consumo: la cuantizacion int4 reduce el peso del encoder a la mitad frente a int8, lo que facilita su despliegue en hardware con memoria limitada.
- Dictado por voz en herramientas de productividad: la decodificacion greedy con 4 hilos ofrece una latencia adecuada para dictado interactivo en CPU.
- Indexacion y busqueda de audio en archivos corporativos: transcripcion por lotes de grabaciones para generar transcripciones buscables, con la ventaja de que el modelo es offline y no requiere servicios en la nube.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de conversaciones presenciales o llamadas, ejecutandose localmente para preservar la privacidad del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, HumanEval u otros) en la informacion disponible. El autor indica explicitamente que la comparacion incluida es una prueba de humo (smoke test) y no una medicion de WER. Los unicos datos medidos son de memoria y tamano, con sherpa-onnx 2.0.4 en Python sobre macOS arm64 con 4 hilos:

| Metrica | Encoder int8 | Encoder int4 (este repo) |
|---|---|---|
| Descarga total | 670 MB | 409 MB |
| Pico de RSS | 1675 MB | 984 MB |
| Transcripcion en (ejemplo) | "Ask not what your country can do for you, ask what you can do for your country." | "Ask not what your country can do for you. Ask what you can do for your country." |
| Transcripcion de | identica en de, es, fr | identica en de, es, fr |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso probado, que se ejecuta en CPU; el pico de memoria residente medido es de 984 MB con el encoder int4.
- GPU recomendadas: no se documentan requisitos de GPU; el paquete esta pensado para ejecucion en CPU mediante ONNX Runtime y sherpa-onnx.
- Cabe en GPU de consumo: no se proporcionan datos de VRAM para GPU; en CPU funciona con menos de 1 GB de RAM en el escenario medido.
- Opciones de despliegue: sherpa-onnx (reconocedor `nemo_transducer`), con ONNX Runtime como backend. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles; solo se indica que la prueba se realizo con 4 hilos en macOS arm64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Peso |
|---|---|---|---|---|---|---|
| otemiz/parakeet-tdt-0.6b-v3-int4-sherpa | aproximadamente 0,6 B | no disponible | 25 | CC-BY-4.0 | ONNX (int4 encoder, int8 decoder/joiner) | 409 MB |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 | aproximadamente 0,6 B | no disponible | 25 | CC-BY-4.0 | ONNX int8 | 670 MB |
| efederici/parakeet-tdt-0.6b-v3-onnx-int4 | aproximadamente 0,6 B | no disponible | 25 | CC-BY-4.0 | ONNX int4 | no disponible |
| nvidia/parakeet-tdt-0.6b-v3 (base) | aproximadamente 0,6 B | no disponible | 25 | CC-BY-4.0 | NeMo / safetensors | no disponible |

Los tres primeros son variantes del mismo modelo base con distintos niveles de cuantizacion y empaquetado; la diferencia practica esta en el peso, el pico de memoria y la integracion con sherpa-onnx.

## Limitaciones y advertencias

- La comparacion de calidad incluida por el autor es una prueba de humo, no una medicion de WER; no hay evidencia publicada en esta ficha sobre la perdida de precision por la cuantizacion int4.
- El modelo es exclusivamente ASR: no genera texto libre, no razona, no ejecuta codigo ni soporta tool calling.
- No se documenta la longitud maxima de audio por segmento ni el comportamiento con audios muy largos; sera necesario segmentar manualmente.
- El modelo base puede presentar sesgos derivados de sus datos de entrenamiento, que no se detallan en la informacion disponible.
- Riesgo de alucinacion en transcripciones con ruido, acentos no representados en el corpus o audio de baja calidad; no se aportan tasas de error.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es obligatorio citar a NVIDIA, a efederici y a csukuangfj segun indica el autor.
- El paquete depende de la version de sherpa-onnx y de ONNX Runtime; el operador `MatMulNBits` debe estar soportado por la build utilizada.
- No se garantiza la compatibilidad con otros runtimes distintos de sherpa-onnx sin conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/otemiz/parakeet-tdt-0.6b-v3-int4-sherpa
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Cuantizacion int4 de efederici: https://huggingface.co/efederici/parakeet-tdt-0.6b-v3-onnx-int4
- Paquete int8 de csukuangfj: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
