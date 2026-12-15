# Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo Audio Spectrogram Transformer (AST) `ast-finetuned-audioset-10-10-0.4593`, publicado por el usuario Younicorn y derivado de la conversión ONNX de la comunidad `onnx-community`. El modelo original es un transformer de visión aplicado a espectrogramas de audio, ajustado fino sobre AudioSet (10.459 clases de eventos sonoros, partición 10-10) para clasificación de eventos acústicos (audio tagging).

El repositorio empaqueta múltiples precisiones en un solo lugar (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversión adicional. La propuesta de valor es el despliegue eficiente en GPU, CPU, WebGPU, WASM, NPU y TensorRT: los grafos van de 60 MB a 173 MB con pérdida de calidad mínima (57,67-58,67 % top-1 en ESC-50 frente al float32 de referencia).

Es relevante ahora porque ofrece variantes cuantizadas listas para producción (fp16, fp8, int16, q8, q8f16 y una cuantización dinámica propia `yd-q4mf16` de 4,85 bits medios) con métricas medidas en hardware concreto, lo que facilita elegir el compromiso tamaño/latencia/calidad sin reentrenar ni reconvertir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer de visión aplicado a espectrogramas |
| Parametros totales | No disponible (el repo ocupa 0,7 GB con todas las precisiones; el grafo fp16 pesa 173 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio por ventanas; el modelo base usa clips de 10 s a 16 kHz) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), q8f16 (pesos int8, cómputo fp16), yd-q4mf16 (4,85 bits medios, cómputo fp16) |
| Idiomas soportados | No aplica / no disponibles (modelo de audio, no de texto) |
| Licencia | other (`base-model-licence`, heredada del modelo base `onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: divide el espectrograma log-Mel de la señal de audio en parches y los procesa con un transformer estándar (encoder) con atención completa, siguiendo el enfoque de ViT adaptado a audio. La cabeza de clasificación produce logits sobre las clases de AudioSet. El checkpoint original (`10-10-0.4593`) está ajustado fino sobre AudioSet con la partición balanceada 10-10 y un umbral de 0,4593.

Este repositorio no entrena ni ajusta el modelo: exporta y cuantiza los grafos ONNX del modelo base. La innovación destacable es la cuantización `yd-q4mf16` ("Youni Dynamic"), que logra 4,85 bits medios por peso con cómputo en float16, y la publicación de todas las precisiones en un único repositorio con medidas de fidelidad (similitud coseno frente al grafo float32), calidad (top-1 en ESC-50) y consumo de memoria. Los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de eventos sonoros (audio tagging) multitag sobre las 10.459 clases de AudioSet.
- Extracción de embeddings de audio mediante la salida del encoder, utilizable para tareas posteriores (búsqueda, clustering, clasificación con cabezas propias).
- Inferencia multi-plataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU y TensorRT.
- Ejecución en CPU, GPU NVIDIA (CUDA) y aceleradores web/NPU según la precisión elegida.
- No soporta generación de texto, tool calling, agentes, visión ni capacidades multilingües: es un modelo discriminativo de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización acústica urbana: clasificar sonidos ambientales (sirenas, tráfico, obras) en flujos de sensores con la variante `q8` (90 MB, 292 MB de memoria) en CPU o dispositivos embebidos.
- Detección de eventos en tiempo real en GPU de consumo: con `fp16` o `q8f16` se alcanzan 90-94 clips/s en una RTX 4070 Ti, suficiente para analizar varios canales de audio simultáneamente.
- Análisis de contenido audiovisual a gran escala: etiquetar automáticamente archivos de vídeo/audio para indexación y búsqueda semántica usando los embeddings del encoder.
- Aplicaciones web en el navegador: la variante `q8f16` o `fp16` con WebGPU/WASM permite clasificación de audio en cliente sin servidor.
- Despliegue en TensorRT: la variante `fp8` (88 MB, 86,3 clips/s) reduce memoria a 440 MB y acelera la inferencia en entornos de producción NVIDIA.
- Sistemas de vigilancia industrial: detección de anomalías sonoras en maquinaria mediante clasificación de eventos o embeddings comparados con una línea base.
- Investigación en audio: punto de partida rápido para fine-tuning o extracción de características sin necesidad de reinstalar PyTorch.

## Benchmarks y rendimiento

Calidad medida como top-1 en ESC-50 (eventos sonoros, %) y fidelidad como similitud coseno frente al grafo float32. Medido en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Calidad (ESC-50 top-1, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 173 MB | 58,67 | 93,7 clips/s (GPU) | 641 MB |
| fp8 | 88 MB | 57,67 | 86,3 clips/s | 440 MB |
| int16 | 91 MB | 58,67 | No disponible | No disponible |
| q8 | 90 MB | 58,67 | 1,6 clips/s (CPU) | 292 MB |
| q8f16 | 94 MB | 58,67 | 90,9 clips/s (GPU) | 535 MB |
| yd-q4mf16 | 60 MB | 58,00 | 89,9 clips/s (GPU) | 461 MB |

La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 292 MB (`q8`) y 641 MB (`fp16`) de memoria de proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para `fp16`, `q8f16` y `yd-q4mf16`; TensorRT para `fp8`. Medido en RTX 4070 Ti (12 GB).
- Cabe holgadamente en GPU de consumo (RTX 3060, 4060, 4070, etc.) y en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C API), transformers.js (WebGPU/WASM), WebNN, TensorRT, ejecución en NPU con `int16`.
- Latencia y throughput: 93,7 clips/s en GPU con `fp16`; 90,9 clips/s con `q8f16`; 89,9 clips/s con `yd-q4mf16`; 86,3 clips/s con `fp8`; 1,6 clips/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Calidad (ESC-50 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ast-finetuned-audioset-10-10-0.4593-ONNX (este) | No disponible | Clips de audio (AST) | 58,67 % (fp16, q8, q8f16) | other (base-model-licence) | Hugging Face, ONNX |
| onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX | No disponible | Clips de audio (AST) | No disponible en la información | other (base-model-licence) | Hugging Face, ONNX |
| Modelo AST original (MIT/ast-finetuned-audioset-10-10-0.4593) | No disponible en la información | Clips de audio de 10 s a 16 kHz | No disponible en la información | No disponible en la información | Hugging Face, PyTorch |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada; la comparativa se limita a los repositorios enlazados.

## Limitaciones y advertencias

- Licencia `base-model-licence` heredada del modelo base: es necesario revisar los términos del repositorio `onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX` antes de uso comercial.
- Modelo discriminativo de audio: no genera texto ni mantiene conversaciones; no debe emplearse para tareas de lenguaje.
- Riesgo de falsos positivos y negativos en la clasificación de eventos sonoros, especialmente en clases poco representadas de AudioSet.
- La cuantización `fp8` reduce la calidad (57,67 % frente a 58,67 % en ESC-50) y solo es compatible con TensorRT/CUDA.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede verificarse contra las métricas declaradas.
- Los datos de velocidad y memoria se midieron en hardware concreto (RTX 4070 Ti, i7-8700K) y con carga ligera; el rendimiento real variará con el lote y la configuración de ONNX Runtime.
- No se especifican idiomas ni sesgos; al ser un modelo de audio, la cobertura lingüística no aplica, pero el sesgo de AudioSet (predominio de sonidos de YouTube) puede afectar a dominios no representados.
- El repositorio tiene 31 descargas y 0 likes: es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX
- Modelo base: https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX
