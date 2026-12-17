# openmirlab/lv-chordia-onnx

## Resumen

LV-Chordia ONNX es la exportación a formato ONNX de un ensamble de cinco modelos para transcripción de acordes musicales con vocabulario amplio, desarrollado originalmente por Junyan Jiang, Ke Chen, Wei Li y Gus Xia en ISMIR 2019 y empaquetado por OpenMIRLab. El modelo resuelve el problema de reconocer acordes (tríada, bajo, séptima, novena, undécima y decimotercera) a partir de features CQT híbridas de audio musical, con un diccionario de 301 estados de acordes.

A diferencia de un modelo de lenguaje, este grafo ONNX no implementa un pipeline de Transformers ni acepta audio crudo: recibe directamente un tensor `cqt` de forma `[frames, 288]` en float32 y devuelve seis cabezas de probabilidad por frame. La lógica de sintonía automática, extracción CQT híbrida y decodificación HMM reside en una entrada JavaScript mantenida aparte (`createLVChordia`), lo que lo hace adecuado para análisis de acordes en navegador.

Su relevancia actual reside en que permite ejecutar un ensamble de cinco redes y decodificación HMM íntegramente en cliente, sin backend Python, con licencia MIT y trazabilidad completa de los checkpoints originales mediante hashes SHA-256.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamble de cinco redes neuronales (transcripción de acordes basada en descomposición de estructura de acordes, ISMIR 2019) con seis cabezas de probabilidad |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada dinámica `[frames, 288]` sin dimensión de batch |
| Tipos de cuantización | ninguna (float32 nativo, opset 17) |
| Idiomas soportados | inglés (etiqueta de la model card; el modelo es de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, exportador PyTorch legacy con `dynamo=False`) |

## Arquitectura y entrenamiento

El modelo es un ensamble de cinco checkpoints (`s0` a `s4`) del trabajo "Large-Vocabulary Chord Transcription via Chord Structure Decomposition" (ISMIR 2019). Cada red procesa features CQT híbridas (288 bins, 36 bins por octava, mínimo F#0, hop 512) y produce seis cabezas de clasificación: tríada (73 clases), bajo (13), séptima (4), novena (4), undécima (3) y decimotercera (3). El grafo ONNX recorta internamente los bins `18:270`, ejecuta las cinco redes, aplica softmax a cada cabeza y promedia los cinco vectores de probabilidad.

La exportación incorpora una reescritura de operación para los 50 módulos InstanceNorm2d no afines ni de estadísticas en ejecución: usan momentos centrados en float64, varianza y coeficientes afines redondeados a float32 al estilo nativo, y multiplicación/suma en float64 con un único redondeo a float32. Esto emula el redondeo nativo de CPU (afín/FMA) que ONNX InstanceNormalization no reproduce con suficiente fidelidad en este modelo. La verificación se documenta en `verification.json` con hashes de entrada, SHA-256 de cada checkpoint nativo y comparación por cabeza.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento de acordes musicales por frame con vocabulario amplio: tríada, bajo, séptima, novena, undécima y decimotercera.
- Salida de seis arrays de probabilidad por frame (frame-major) más intervalos `[start, end, chord]` en crudo y en formato `{ start_time, end_time, chord }` redondeado a dos decimales.
- Sintonía automática dependiente del audio y extracción CQT híbrida nativa (288 bins, 36 bins/octava, F#0 mínimo, hop 512) mediante la entrada JavaScript `createLVChordia({ ort })`.
- Decodificación HMM con diccionario de sumisión de 301 estados (`chords.json`).
- Análisis de audio completo (whole-input), sin streaming, sin padding oculto de duración ni chunking arbitrario.
- Entrada mono Float32Array a 22050 Hz, mínimo dos muestras; el host debe encargarse de decodificar archivos, downmix y conversión a PCM canónico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Análisis de acordes en navegador: la entrada JavaScript `createLVChordia` permite procesar un archivo de audio íntegramente en cliente, sin backend, usando el grafo ONNX y la decodificación HMM nativa.
- Herramientas de práctica musical: visualización de progresiones de acordes en tiempo de análisis para estudiantes, con intervalos `{ start_time, end_time, chord }` listos para renderizar.
- Etiquetado de bibliotecas musicales: generación automática de metadatos de acordes para catálogos, aprovechando el vocabulario de 301 estados del diccionario de sumisión.
- Investigación en MIR (Music Information Retrieval): reproducción del ensamble de cinco modelos y comparación con la referencia nativa PyTorch CPU mediante `verification.json`.
- Sistemas de acompañamiento armónico: extracción de secuencias de acordes para alimentar motores de generación o recomendación musical.
- Análisis offline de grabaciones: procesamiento de audio completo sin streaming, adecuado para pipelines batch donde la duración es conocida.
- Educación y demos interactivas: integración en aplicaciones web que requieren análisis de acordes sin infraestructura de servidor.

## Benchmarks y rendimiento

El model-index declara el ensamble "LV-Chordia ONNX five-model ensemble" sin resultados (`results: []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo se ejecuta en CPU en la referencia nativa y en navegador vía ONNX Runtime Web.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en consumer GPU: no disponible; el diseño apunta a ejecución en navegador y CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web en navegador), entrada JavaScript `createLVChordia({ ort })`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La rejilla temporal es `512 / 22050` segundos por frame; el intervalo crudo final puede extenderse ligeramente más allá de la duración de entrada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de transcripción de acordes.

## Limitaciones y advertencias

- El grafo ONNX no acepta audio crudo: requiere features CQT precalculadas por la entrada JavaScript; no implementa pipeline de Transformers.
- Las probabilidades de las cabezas no son una confianza calibrada de acorde final.
- Solo admite el diccionario de sumisión de 301 estados (`chords.json`); no se soportan diccionarios arbitrarios.
- Análisis de audio completo únicamente: sin streaming, sin padding oculto de duración ni chunking arbitrario.
- El intervalo crudo final puede extenderse ligeramente más allá de la duración de entrada; no se aplica recorte extra, ajuste a tiempo ni desplazamiento de media ventana.
- El host debe proporcionar decodificación de archivos, downmix y conversión a PCM canónico a 22050 Hz mono.
- Los datos de entrenamiento originales y posibles sesgos no están documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la procedencia de los checkpoints originales y las dependencias de audio con licencia (la caché de fixtures requiere grabaciones licenciadas).
- El repositorio figura con tamaño 0.0 GB y 0 descargas, lo que sugiere un empaquetado reciente o incompleto; conviene verificar la disponibilidad real de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/openmirlab/lv-chordia-onnx
- Repositorio de inferencia/exportación OpenMIRLab: https://github.com/openmirlab/lv-chordia/tree/dc661f553003db2ca96892cab80356284b4a3020
- Repositorio upstream de investigación (Music X Lab): https://github.com/music-x-lab/ISMIR2019-Large-Vocabulary-Chord-Recognition/tree/481f4ce703f8822b99f4037e9104ba1760e21ea3
