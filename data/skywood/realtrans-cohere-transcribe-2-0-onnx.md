# skywood/realtrans-cohere-transcribe-2.0-onnx

## Resumen

realtrans-cohere-transcribe-2.0-onnx es una conversion a formato ONNX del modelo CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automatico del habla de 2.000 millones de parametros con soporte para 14 idiomas. La conversion la firma el usuario skywood y esta orientada especificamente a RealTrans, una aplicacion de traduccion de voz en tiempo real para Windows escrita en C++ que utiliza ONNX Runtime como motor de inferencia.

El repositorio ofrece dos variantes de precision: int4 y fp16, con el encoder y el decoder exportados como grafos ONNX independientes. La variante int4 reduce el peso del encoder a 1,5 GB y el decoder a 0,15 GB, mientras que la fp16 ocupa 4,0 GB y 0,3 GB respectivamente. Esta separacion permite cargar solo el componente necesario y reutilizar buffers de GPU fijos gracias a un KV cache de longitud fija en el decoder.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de ASR de calidad en hardware de consumo (RTX 3080) con latencias medidas, algo poco habitual en conversiones ONNX de modelos de reconocimiento de voz. El modelo base es de Cohere y la licencia resultante es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer exportado a ONNX (encoder y decoder separados) |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (MatMulNBits) y fp16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (.onnx + .onnx_data) |

## Arquitectura y entrenamiento

El modelo base CohereLabs/cohere-transcribe-2.0 es un sistema de reconocimiento automatico del habla de tipo encoder-decoder con 2.000 millones de parametros. La conversion realizada por skywood separa el modelo en dos grafos ONNX: un encoder que procesa la representacion log-mel de la senal de audio y un decoder autorregresivo que genera los tokens de transcripcion. El decoder emplea un KV cache de longitud fija, lo que permite al runtime reutilizar los mismos buffers de GPU en cada paso de generacion y evita reasignaciones de memoria.

En la variante int4, los pesos de las operaciones MatMul se cuantizan a 4 bits mediante MatMulNBits, mientras que los pesos de convolucion y las escalas de cuantizacion se almacenan y calculan en fp16. En la variante fp16, todos los pesos estan en fp16, las entradas y salidas del KV cache del decoder tambien, y las capas RMSNorm se delegan al kernel fusionado de ONNX Runtime para evitar desbordamientos en fp16. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Procesamiento de audio mediante front-end log-mel integrado en el pipeline de RealTrans.
- Generacion de transcripciones token a token con decoder autorregresivo y KV cache fijo.
- Inferencia acelerada por GPU mediante ONNX Runtime con el execution provider CUDA.
- Ejecucion en dos precisiones (int4 y fp16) con salidas identicas segun las pruebas del autor sobre 28 clips.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Traduccion de voz en tiempo real en Windows: el modelo se integra en RealTrans como motor ASR, transcribiendo segmentos de audio con latencias de 89 ms por segmento (int4) y alimentando el pipeline de traduccion posterior.
- Subtitulado en directo de reuniones y videollamadas: la variante int4 con 2,4 GB de VRAM permite ejecutar la transcripcion en segundo plano en equipos con GPU de gama media mientras se mantiene el resto del sistema operativo.
- Transcripcion multilingue de contenido audiovisual: los 14 idiomas cubiertos permiten procesar material en arabe, japones o coreano sin cambiar de modelo.
- Asistentes de accesibilidad para personas con discapacidad auditiva: la baja latencia por token (1,8 ms en int4) posibilita la generacion de subtitulos casi instantaneos sobre el audio capturado por microfono.
- Analisis de llamadas de atencion al cliente: el modelo puede transcribir grabaciones por lotes en un servidor con GPU, usando la variante fp16 para mayor fidelidad cuando la latencia no es critica.
- Investigacion en procesamiento del habla: al estar en ONNX, el modelo sirve como referencia reproducible para comparar tecnicas de cuantizacion (int4 frente a fp16) sobre un mismo sistema ASR.
- Integracion en aplicaciones C++ nativas: el formato ONNX Runtime y la separacion encoder/decoder facilitan el enlace con codigo C++ sin dependencias de Python, algo adecuado para herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. El autor proporciona mediciones de latencia y consumo de VRAM en una RTX 3080 con ONNX Runtime 1.32.0 y el execution provider CUDA:

| Precision | VRAM (solo reconocimiento) | Encoder por segmento | Decoder por token |
|---|---|---|---|
| int4 | aprox. 2,4 GB | aprox. 89 ms | aprox. 1,8 ms |
| fp16 | aprox. 4,6 GB | aprox. 75 ms | aprox. 2,2 ms |

El autor indica que, sobre 28 clips de prueba de RealTrans, cada paso de optimizacion produjo los mismos tokens de salida que la version anterior.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB para la variante int4 y 4,6 GB para fp16, solo para el reconocimiento de voz.
- GPU recomendadas: RTX 3080 (medido por el autor); cualquier GPU con al menos 3 GB de VRAM libre para int4 y 5 GB para fp16.
- Cabe en GPU de consumo: si, la variante int4 es apta para tarjetas de gama media con 4 GB o mas; la fp16 requiere al menos 6 GB.
- Opciones de despliegue: ONNX Runtime con execution provider CUDA; el pipeline C++ de RealTrans (front-end log-mel, bucle del decoder y binding de E/S en `src/asr/`).
- No es un reemplazo directo del modelo de `transformers`; requiere el pipeline especifico de RealTrans.
- Latencia medida: 89 ms por segmento de encoder y 1,8 ms por token de decoder en int4 sobre RTX 3080.
- El tokenizer no esta incluido en el repositorio; debe tomarse `tokenizer.json` del repositorio original.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| realtrans-cohere-transcribe-2.0-onnx (este) | 2.000 M | 14 | ONNX int4/fp16 | Apache 2.0 | Conversion para RealTrans, latencias medidas en RTX 3080 |
| CohereLabs/cohere-transcribe-2.0 | 2.000 M | 14 | safetensors (original) | Apache 2.0 | Modelo base; requiere `transformers` |
| Whisper large-v3 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Alternativa ASR ampliamente usada; sin datos comparativos en esta ficha |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (WER) entre este modelo y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el tokenizer; es necesario descargar `tokenizer.json` del modelo original.
- Los archivos estan disenados para el pipeline C++ de RealTrans y no funcionan como sustitucion directa del modelo de `transformers`.
- Cada archivo `.onnx` carga sus pesos desde el `.onnx_data` adyacente; ambos deben mantenerse en la misma carpeta.
- No se han publicado metricas de calidad de transcripcion (WER) en la informacion disponible, por lo que no puede evaluarse la fidelidad frente al modelo original mas alla de la equivalencia de tokens reportada por el autor.
- La cuantizacion int4 puede degradar la precision en audio con ruido o acentos no representados en el conjunto de entrenamiento; no se documenta evaluacion al respecto.
- Riesgo de alucinacion en pasajes de audio ambiguo o silencioso, comun en modelos encoder-decoder de ASR; no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor recuerda que el repositorio contiene versiones modificadas de pesos originales de Cohere.
- El modelo base declara 14 idiomas; no se documenta el rendimiento por idioma ni el soporte de code-switching.
- La fecha de creacion del repositorio (2026-12-11) y la ausencia de descargas y likes sugieren un modelo reciente y sin validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skywood/realtrans-cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio RealTrans: https://github.com/Daniel-Heo/realtrans
- No se han encontrado otros enlaces relevantes (papers, blogs o demos) en la busqueda web proporcionada.
