# wasi-master/omniasr-ctc-300m-waxal-sna-sherpa-onnx

## Resumen

omniasr-ctc-300m-waxal-sna-sherpa-onnx es un modelo de reconocimiento automatico del habla (ASR) de 300 millones de parametros, exportado al formato sherpa-onnx y cuantizado a int8 por el usuario wasi-master a partir del modelo original waxal-benchmarking/omniasr-ctc-300m-waxal-sna. El modelo original forma parte de la familia Omnilingual ASR y fue entrenado por waxal-benchmarking, con un articulo asociado (arXiv:2606.02375) que describe su entrenamiento y sus limitaciones.

La particularidad de esta version es el pipeline de exportacion: acepta forma de onda cruda (raw waveform) como entrada y devuelve logits CTC como salida, siguiendo el esquema de exportacion de sherpa-onnx. Esto lo hace directamente desplegable en el runtime sherpa-onnx, orientado a inferencia local y sin dependencias de frameworks pesados.

El modelo esta pensado para reconocimiento de voz offline en aplicaciones de teclado (WM Keyboard, segun la model card) y contextos donde se necesita un ASR ligero, cuantizado y ejecutable en CPU. El repositorio ocupa 0,4 GB, coherente con un modelo de 300M de parametros en int8. No se dispone de informacion sobre idiomas soportados, benchmarks ni detalles del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (Omnilingual ASR, salida CTC sobre forma de onda cruda) |
| Parametros totales | 300M (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (exportado para sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo base es omniasr-ctc-300m-waxal-sna, un sistema ASR de tipo CTC (Connectionist Temporal Classification) con unos 300 millones de parametros. La exportacion a sherpa-onnx mantiene la interfaz de inferencia de Omnilingual ASR: la entrada es la forma de onda de audio cruda y la salida son los logits CTC, que se decodifican posteriormente para obtener la transcripcion. El modelo exportado se ha cuantizado a int8 para reducir el tamano y acelerar la inferencia en CPU.

Todo el entrenamiento corresponde a waxal-benchmarking, segun indica la model card, y esta documentado en el articulo arXiv:2606.02375. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de audio, la composicion del dataset, el uso de tecnicas de alineacion o regularizacion, ni sobre posibles fases de ajuste fino. La model card original advierte explicitamente sobre los usos para los que el modelo esta y no esta pensado, aunque el contenido de esa advertencia no se detalla en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante decodificacion CTC.
- Entrada de forma de onda cruda, sin necesidad de extraccion externa de caracteristicas acusticas.
- Inferencia local y offline a traves del runtime sherpa-onnx.
- Ejecucion en CPU gracias a la cuantizacion int8.
- Integracion en aplicaciones de teclado y dictado (caso de uso declarado: WM Keyboard).
- No se ha documentado soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Cobertura multilingue: potencialmente amplia por la familia Omnilingual ASR, pero no confirmada para esta version concreta.

## Casos de uso

- Dictado por voz en teclados moviles: el modelo esta disenado explicitamente para WM Keyboard Offline Omnilingual, de modo que puede transcribir voz a texto en el dispositivo sin conexion a internet, con un peso de 0,4 GB y ejecucion en CPU.
- Subtitulado local de reuniones y notas de voz: al funcionar con sherpa-onnx y entrada de waveform cruda, puede integrarse en aplicaciones de escritorio que transcriben grabaciones sin enviar audio a la nube, reduciendo riesgos de privacidad.
- Asistentes de voz embebidos: en dispositivos con recursos limitados (Raspberry Pi, mini-PC, moviles) donde un modelo de 300M en int8 cabe en memoria y se ejecuta en CPU sin GPU dedicada.
- Transcripcion por lotes de archivos de audio: el pipeline ONNX permite procesar colas de grabaciones en servidores sin GPU, con un coste energetico bajo frente a modelos de mayor tamano.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva en aplicaciones de escritorio o moviles que requieran funcionamiento offline.
- Prototipado e investigacion en ASR de bajo coste: sirve como linea base ligera para comparar con modelos mayores o para experimentar con decodificacion CTC y cuantizacion int8 en sherpa-onnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta pensado para CPU; en GPU, el peso int8 ronda los 0,3-0,4 GB, por lo que cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: no se requiere GPU; en caso de usarse, cualquier GPU moderna (RTX 3060 o superior, A100, H100) puede ejecutarlo sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en iGPU con memoria compartida.
- Opciones de despliegue: sherpa-onnx (runtime nativo para el que esta exportado); otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a este formato.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| omniasr-ctc-300m-waxal-sna-sherpa-onnx | 300M | no disponible | cc-by-4.0 | ONNX int8 | Version cuantizada para sherpa-onnx |
| omniasr-ctc-300m-waxal-sna (base) | 300M | no disponible | no disponible | safetensors (probable) | Modelo original de waxal-benchmarking |
| Whisper small | 244M | 30 s de audio | MIT | safetensors, GGUF, ONNX | ASR multilingue de referencia de OpenAI |
| Whisper base | 74M | 30 s de audio | MIT | safetensors, GGUF, ONNX | Version mas ligera de la familia Whisper |

La comparacion con Whisper es orientativa por tamano y categoria (ASR ligero), pero no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card original advierte sobre los usos para los que el modelo esta y no esta pensado; conviene consultarla antes de usarlo en produccion.
- No se han publicado datos de benchmarks, idiomas soportados ni composicion del dataset, lo que impide evaluar su calidad y cobertura real.
- Riesgo de alucinacion en transcripciones: los modelos CTC pueden generar texto incorrecto en audio ruidoso, con acentos no vistos o en idiomas no cubiertos por el entrenamiento.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de dominio, acento o genero.
- La cuantizacion int8 puede degradar ligeramente la precision respecto al modelo original en fp32/bf16.
- Licencia cc-by-4.0: permite uso comercial con atribucion; es necesario citar al autor y el articulo asociado.
- El modelo esta atado al runtime sherpa-onnx; no es directamente utilizable en frameworks como PyTorch o TensorFlow sin conversion adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/omniasr-ctc-300m-waxal-sna-sherpa-onnx
- Modelo base: https://huggingface.co/waxal-benchmarking/omniasr-ctc-300m-waxal-sna
- Articulo: https://arxiv.org/abs/2606.02375
