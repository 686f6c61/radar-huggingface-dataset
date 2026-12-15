# phathat/parakeet-tdt-0.6b-v3-fp16-coreml

## Resumen

`phathat/parakeet-tdt-0.6b-v3-fp16-coreml` es una conversion a Core ML en precision fp16 del encoder del modelo de reconocimiento automatico del habla (ASR) NVIDIA Parakeet TDT 0.6B v3, un sistema multilingue que cubre 25 idiomas europeos. El repositorio no contiene el modelo completo: solo incluye el encoder en dos formatos (un paquete `.mlmodelc` ya compilado y un ONNX fp16), pensado para ejecutarse sobre la Apple Neural Engine en equipos con macOS 15 o superior.

El objetivo de la conversion es permitir inferencia ASR local en hardware Apple con latencias muy bajas: en un M4 Max el encoder procesa 5 s de audio en 12 ms, 15 s en 27 ms y 30 s en 99 ms en regimen estable. Para completar la transcripcion hay que emparejar este encoder con el decoder/joint network int8 y el vocabulario del export ONNX de `istupakov/parakeet-tdt-0.6b-v3-onnx`.

Es relevante porque demuestra que un encoder ASR de 0,6B parametros puede ejecutarse integramente en el Neural Engine con una fidelidad numerica casi identica a la version fp32 original (similitud coseno de 0,9915 a 0,9998), lo que habilita transcripcion en tiempo real en portatiles y dispositivos Apple sin GPU dedicada ni conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con atencion relativa (Parakeet TDT, NeMo); el decoder/joint network TDT se distribuye aparte |
| Parametros totales | 0,6B (modelo base Parakeet TDT 0.6B v3); el encoder fp16 pesa aproximadamente 1,23 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio estatica por funcion: 500 frames (5 s), 1500 frames (15 s) y 3000 frames (30 s); features log-mel de 128 bins a 10 ms por frame |
| Tipos de cuantizacion | fp16 (encoder); el decoder/joint network externo se usa en int8 |
| Idiomas soportados | 25 idiomas europeos (segun la model card del modelo base); lista concreta no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | Core ML `.mlmodelc` compilado (multifuncion) y ONNX fp16 de un solo archivo |

## Arquitectura y entrenamiento

El encoder corresponde al modelo NVIDIA Parakeet TDT 0.6B v3, un sistema ASR basado en Transformer con codificacion posicional relativa y decodificacion TDT (Token-and-Duration Transducer). La conversion parte del checkpoint NeMo `parakeet-tdt-0.6b-v3.nemo` (revision `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`) y se realiza con `nemo_toolkit 3.0.0`, `torch 2.7.0`, `coremltools 9.0` y `coremlcompiler 3600.25.1`. El encoder se traza con `torch.jit.trace` una vez por longitud de entrada y se convierte a un ML Program fp16 con `compute_precision=FLOAT16` y objetivo macOS 15; los tres programas resultantes se fusionan en un unico paquete multifuncion que se compila con `coremlcompiler`.

La unica modificacion al codigo del modelo afecta a la codificacion posicional relativa: NeMo corta su tabla de posiciones con aritmetica de tensores dependiente de la longitud de entrada, algo que coremltools no puede convertir. Como cada trace tiene longitud fija, el script corta con enteros de Python, produciendo el mismo embedding. El plan de computo coloca 1353 de las 1427 operaciones de cada funcion en la Neural Engine (95 % del coste estimado); el resto (convoluciones de subsampling de entrada y aritmetica de longitudes y mascaras) se ejecuta en la GPU. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos (modelo base).
- Entrada de features log-mel de 128 bins a 10 ms por frame, normalizadas por feature.
- Funciones estaticas por longitud de audio: 500, 1500 y 3000 frames (5, 15 y 30 s), con relleno de ceros para entradas mas cortas y paso de la longitud real.
- Ejecucion en Apple Neural Engine con `computeUnits = .all` y seleccion de funcion mediante `MLModelConfiguration.functionName`.
- Salida del encoder de forma `[1, 1024, ceil(frames/8)]` mas `encoded_lengths` para descartar pasos no reales.
- Compatibilidad con ONNX Runtime (Core ML execution provider o CPU execution provider) mediante el archivo ONNX fp16.
- No soporta tool calling, agentes, vision ni audio de entrada directa: es exclusivamente un encoder ASR.

## Casos de uso

- Transcripcion local en macOS: integrar el `.mlmodelc` en una app nativa y emparejarlo con el decoder/joint int8 de `istupakov/parakeet-tdt-0.6b-v3-onnx` para transcribir audio de hasta 30 s por ventana sin salir del dispositivo, con latencias de 12 a 99 ms por encoder en M4 Max.
- Dictado en tiempo real: usar la funcion de 500 frames (5 s) con relleno de ceros para procesar fragmentos cortos de forma continua, aprovechando que el coste por ventana es de 12 ms.
- Subtitulado de video en 25 idiomas europeos: segmentar el audio en ventanas de 15 o 30 s, ejecutar el encoder en el Neural Engine y decodificar con el joint network para generar subtitulos con marcas temporales.
- Asistentes de voz en el borde: ejecutar ASR completamente en el dispositivo en portatiles Apple, evitando enviar audio a la nube por motivos de privacidad o latencia.
- Pipeline de actas y notas de reunion: procesar grabaciones por lotes en ventanas de 30 s, con la ventaja de que el modelo base cubre 25 idiomas europeos sin cambiar de checkpoint.
- Evaluacion y prototipado de ASR en Apple Silicon: comparar la salida del encoder Core ML con la del encoder fp32 NeMo (similitud coseno 0,9915-0,9998 en 29 clips) para validar integraciones antes de pasar a produccion.
- Despliegue hibrido con ONNX Runtime: usar el ONNX fp16 con el Core ML execution provider en aplicaciones multiplataforma que ya dependen de ONNX Runtime, a costa de una primera carga de aproximadamente un minuto por longitud de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER por idioma) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de latencia y fidelidad del encoder:

| Metrica | 500 frames (5 s) | 1500 frames (15 s) | 3000 frames (30 s) |
|---|---|---|---|
| Codificacion en regimen estable (M4 Max) | 12 ms | 27 ms | 99 ms |
| Primera carga (especializacion para Neural Engine) | 11-13 s | 10-14 s | 13-14 s |
| Cargas posteriores (cache de Core ML) | 0,1-0,3 s | 0,2 s | 0,2 s |

| Metrica de fidelidad | Valor |
|---|---|
| Similitud coseno frente al encoder fp32 NeMo (29 clips en ingles) | 0,9915 a 0,9998 (mediana 0,9995) |
| Transcripciones identicas con decoder/joint int8 (decodificacion greedy) | 28 de 29 |
| Similitud coseno del ONNX fp16 con Core ML execution provider | 0,972 a 0,9994 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el encoder fp16 ocupa aproximadamente 1,23 GB de pesos; el decoder/joint int8 y el vocabulario externos anaden una cantidad no especificada.
- Hardware objetivo: Apple Silicon con Neural Engine y macOS 15 o superior; las mediciones se hicieron en un M4 Max con macOS 27.
- No cabe en GPU consumer NVIDIA de forma nativa: el formato `.mlmodelc` es exclusivo de Core ML; la variante ONNX fp16 puede ejecutarse en CPU o via ONNX Runtime Core ML execution provider.
- Opciones de despliegue: Core ML (`.mlmodelc` compilado, recomendado), ONNX Runtime con Core ML execution provider o CPU execution provider.
- Latencia: 12 ms (5 s de audio), 27 ms (15 s) y 99 ms (30 s) en regimen estable en M4 Max; primera carga de 10 a 14 s por longitud de entrada, amortizada por la cache de Core ML.
- Nota de rendimiento: cargar el modelo a QoS de utilidad o superior; a QoS de fondo la primera carga tardo cuatro veces mas.
- Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phathat/parakeet-tdt-0.6b-v3-fp16-coreml | 0,6B (solo encoder) | 5, 15 y 30 s por funcion | Core ML `.mlmodelc`, ONNX fp16 | cc-by-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | NeMo `.nemo` | no disponible | Hugging Face |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6B | no disponible | ONNX (encoder fp32/int8, decoder int8) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene solo el encoder: es imprescindible descargar el decoder/joint network int8 y el vocabulario de `istupakov/parakeet-tdt-0.6b-v3-onnx` para obtener transcripciones.
- Las funciones tienen formas estaticas (500, 1500 y 3000 frames); las entradas mas cortas deben rellenarse con ceros y pasar la longitud real, y las mayores de 30 s deben segmentarse.
- La primera carga de cada funcion tarda entre 10 y 14 s por la especializacion para el Neural Engine; Core ML cachea el modelo por app y ruta, por lo que cada aplicacion paga ese coste una vez.
- Requiere macOS 15 o superior y Apple Silicon con Neural Engine; no es ejecutable en Linux, Windows ni GPU NVIDIA.
- La lista concreta de los 25 idiomas europeos soportados no esta disponible en la informacion proporcionada.
- El modelo base puede presentar sesgos y errores de transcripcion propios de un ASR; no se han publicado evaluaciones de sesgo ni tasas de error por idioma.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base NVIDIA y del export ONNX de terceros antes de produccion.
- El autor no ha publicado datos de entrenamiento, composicion del dataset ni evaluaciones de robustez ante ruido o acentos.

## Enlaces

- Hugging Face: https://huggingface.co/phathat/parakeet-tdt-0.6b-v3-fp16-coreml
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export ONNX con decoder/joint int8: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
