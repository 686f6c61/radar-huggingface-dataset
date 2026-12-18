# Younicorn/wav2vec2-large-xlsr-53-french-ONNX

## Resumen

`Younicorn/wav2vec2-large-xlsr-53-french-ONNX` es una conversion a ONNX del modelo de reconocimiento automatico del habla (ASR) `jonatasgrosman/wav2vec2-large-xlsr-53-french`, afinado para transcribir audio en frances. El autor original del modelo base es jonatasgrosman, mientras que esta version ha sido empaquetada y cuantizada por el usuario Younicorn para su uso en entornos de inferencia ligeros.

El modelo se distribuye en tres precisiones dentro del mismo repositorio (`fp16`, `q8f16` e `int16`), lo que permite ejecutarlo tanto en GPU como en CPU, WebGPU, WASM, WebNN o NPU segun la variante elegida. Esta orientado a desarrolladores que necesitan integrar transcripcion de voz en frances en aplicaciones web, moviles o de escritorio sin depender de frameworks de Python pesados.

Su relevancia actual radica en que facilita el despliegue de un modelo wav2vec2 grande (aproximadamente 300 millones de parametros) en navegador y dispositivos con recursos limitados, manteniendo una fidelidad muy alta respecto al grafo original en float32 (99,70 % en `q8f16` y 99,75 % en `fp16` segun la similitud coseno reportada por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio) |
| Parametros totales | no disponible (el modelo base wav2vec2-large tiene del orden de 300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la duracion de la entrada) |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, computo fp16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | frances (fr) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una adaptacion a ONNX del checkpoint `jonatasgrosman/wav2vec2-large-xlsr-53-french`, que a su vez deriva de wav2vec2-large-xlsr-53, un modelo preentrenado de forma auto-supervisada sobre audio multilingue (53 idiomas) y posteriormente afinado para transcripcion en frances. La arquitectura combina un extractor convolucional de caracteristicas acusticas con un encoder transformer que produce las representaciones utilizadas para la decodificacion CTC.

El trabajo de esta ficha no ha vuelto a entrenar el modelo, sino que ha generado grafos ONNX en distintas precisiones a partir del modelo base. Segun la model card, las variantes que perdian calidad o no aportaban ventaja fueron descartadas, y los grafos en float32 se usan como referencia pero no se publican. No se detallan en la informacion disponible los datos exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), aunque las etiquetas del repositorio mencionan `mozilla-foundation/common_voice_6_0` y `robust-speech-event` como conjuntos de evaluacion o afinado asociados al modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en frances: transcripcion de audio a texto.
- Ejecucion en multiples backends mediante ONNX Runtime: CPU, GPU con CUDA, WebGPU, WASM y WebNN.
- Variantes optimizadas para distintos hardware: `fp16` para GPU/WebGPU, `q8f16` para GPU con menor huella de memoria, `int16` para NPU/CPU/WebNN/WASM.
- Integracion en navegador mediante `onnxruntime-web` (version 1.30 o superior para WebGPU con capas de 8 bits).
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de audio en aplicaciones web: el modelo puede cargarse con `onnxruntime-web` en WebGPU o WASM para transcribir grabaciones de voz en frances directamente en el navegador, sin enviar el audio a un servidor, gracias a las variantes `fp16` y `q8f16`.
- Subtitulado automatico de videos en frances: la variante `fp16` (632 MB) ofrece 6,7 clips por segundo en una RTX 4070 Ti, adecuada para procesar lotes de clips en pipelines de postproduccion.
- Asistentes de voz en dispositivos con NPU: la variante `int16` esta pensada para ejecutarse en NPU, CPU, WebNN y WASM, lo que permite integrar transcripcion en dispositivos de borde con aceleradores de bajo consumo.
- Aplicaciones de escritorio en C++ o C#: al distribuirse como grafos ONNX con pesos externos, cualquier programa con ONNX Runtime puede cargarlos sin necesidad de un entorno Python.
- Accesibilidad y dictado: integracion en herramientas de dictado por voz para usuarios francoparlantes, aprovechando la baja huella de memoria de `q8f16` (795 MB en carga ligera).
- Analisis de llamadas y atencion al cliente: transcripcion por lotes de grabaciones en frances en servidores con GPU consumer (por ejemplo, RTX 4070 Ti) usando ONNX Runtime con CUDA.
- Prototipado rapido en navegador: la variante WASM permite probar el modelo en entornos sin GPU dedicada, aunque con menor rendimiento que las variantes GPU.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad y rendimiento medidas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (similitud coseno, alineacion fleurs-fr_fr, %) | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 632 MB | 99,75 | 6,7 clips/s (GPU) | 1.065 MB |
| `q8f16` | 348 MB | 99,70 | 6,6 clips/s (GPU) | 795 MB |
| `int16` | 356 MB | 98,97 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (WER en Common Voice, MMLU, etc.) en la informacion disponible para esta version ONNX. Las metricas de calidad mostradas corresponden a similitud coseno frente al grafo float32, no a tasa de error de palabra.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.065 MB en carga ligera para `fp16` y 795 MB para `q8f16`, segun las mediciones del autor; el uso real crece con el tamano de lote y el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: cualquier GPU con soporte CUDA (el autor midio en una RTX 4070 Ti de 12 GB); para WebGPU, GPUs integradas o dedicadas compatibles con navegadores modernos.
- Cabe en GPU consumer: si, las tres variantes caben en GPUs consumer de gama media y alta; `q8f16` reduce la huella a menos de 800 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web), `onnxruntime-web` 1.30 o superior para WebGPU con `q8f16`, WASM para entornos sin GPU, WebNN y NPU para la variante `int16`.
- Latencia y throughput: 6,7 clips/s (GPU) para `fp16` y 6,6 clips/s (GPU) para `q8f16` en la RTX 4070 Ti; no se reportan datos para `int16` ni para CPU o WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-french-ONNX | no disponible (base wav2vec2-large, ~300 M) | no disponible | 6,7 clips/s (fp16, RTX 4070 Ti); fidelidad 99,75 % vs float32 | apache-2.0 | ONNX en HF |
| jonatasgrosman/wav2vec2-large-xlsr-53-french | ~300 M (wav2vec2-large) | no disponible | no disponible en esta ficha | apache-2.0 | PyTorch en HF |
| Otros modelos ASR en frances (p. ej. whisper-small) | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita al modelo base y a la version ONNX, ya que no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta frances; no se documenta comportamiento multilingue en esta version.
- La calidad reportada (similitud coseno frente a float32) no equivale a una medida de WER; no hay datos de tasa de error en Common Voice u otros corpus en la informacion disponible.
- La variante `int16` pierde mas fidelidad (98,97 %) y no tiene mediciones de velocidad ni memoria publicadas.
- En navegador, la variante `q8f16` requiere `onnxruntime-web` 1.30 o superior; con la importacion `onnxruntime-web` clasica, las capas de 8 bits no cargan y algunos grafos `fp16` producen salidas incorrectas.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- El uso de memoria real puede superar las cifras reportadas si se aumenta el tamano de lote o se usa el pool de memoria por defecto de ONNX Runtime.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets asociados (Common Voice, robust-speech-event).
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; como todo modelo ASR, puede producir transcripciones erroneas con audio ruidoso o acentos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-french-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french
- Repositorio de ONNX Runtime: no disponible en la informacion proporcionada
- Paper de wav2vec2: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
