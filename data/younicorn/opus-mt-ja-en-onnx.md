# Younicorn/opus-mt-ja-en-ONNX

## Resumen

`Younicorn/opus-mt-ja-en-ONNX` es una exportación a ONNX Runtime del modelo de traducción automática `Helsinki-NLP/opus-mt-ja-en`, un modelo Marian Transformer entrenado para traducir de japonés a inglés. El autor, Younicorn, publica en un único repositorio todos los grafos ONNX en múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), lo que permite ejecutar el modelo en Python, C++, C#, transformers.js o navegador (WebGPU/WASM) sin depender de PyTorch.

El interés práctico es que el modelo original, pese a ser compacto y maduro, se distribuye aquí optimizado para entornos con requisitos estrictos de memoria, latencia o despliegue en dispositivos sin GPU dedicada. La ficha incluye métricas de fidelidad frente al grafo float32 de referencia (cosine similarity), tamaño de cada variante y rendimiento medido en una RTX 4070 Ti y un Intel i7-8700K, lo que facilita elegir la precisión adecuada.

La licencia Apache 2.0 heredada del modelo base permite uso comercial. El modelo está orientado exclusivamente a la tarea de traducción japonés→inglés y no incorpora razonamiento, tool calling ni capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible (tamaño de pesos fp16: 214 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), yd-q4sf16 (4,5 bits dinámico con cómputo fp16), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 |
| Tamaño del repositorio | 2,6 GB |
| Librería | onnxruntime (onnxruntime-web ≥1.30 para WebGPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian Transformer, un encoder-decoder estándar de atención completa empleado habitualmente en la familia OPUS-MT de Helsinki-NLP. El modelo base `Helsinki-NLP/opus-mt-ja-en` se entrenó con corpus paralelos del proyecto OPUS sobre el par japonés-inglés; los detalles concretos de tokens de entrenamiento, composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada.

La contribución de esta versión ONNX es precisamente la cadena de exportación y cuantización: se parte de un grafo float32 de referencia (no publicado) y se generan variantes con cuantización estática y dinámica. Se midió la fidelidad de cada precisión frente al float32 mediante cosine similarity sobre entradas reales (1,000 = idéntico). Las variantes con pérdida de calidad o sin ganancia fueron descartadas por el autor. En la variante `mxfp4` el ONNX Runtime 1.29 no dispone de kernel para cómputo en 4-bit float, por lo que su calidad se evaluó decodificando los pesos a float16; está pensada para GPUs con soporte FP4 nativo.

## Capacidades

- Traducción automática japonés → inglés, tarea única del modelo.
- Ejecución en navegador mediante WebGPU (importando `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`) y WASM.
- Inferencia en CPU, GPU CUDA, TensorRT, NPU y WebNN según la precisión elegida.
- No incluye tool calling, function calling ni razonamiento multi-paso.
- No incluye modo de razonamiento explícito (no hay etiquetas think) ni capacidades multimodales.
- Multilingüe limitado estrictamente a la dirección ja→en.

## Casos de uso

- Traducción de documentación técnica japonesa a inglés en pipelines de ingestión: el modelo puede procesar lotes de frases cortas a 37 runs/s en GPU, lo que permite integrarlo en un ETL que normalice contenido japonés antes de indexarlo en un buscador.
- Subtitulado y localización de contenido audiovisual: dada su naturaleza encoder-decoder, se puede segmentar el audio transcrito en japonés y traducir cada segmento, con la variante `q8` (108 MB, 16,8 runs/s en CPU) ejecutándose en servidores sin GPU.
- Traducción en navegador: la variante `fp16` con WebGPU o `q8` con WASM permite ofrecer traducción ja→en directamente en el cliente, sin enviar datos a un servidor, útil por privacidad en foros o formularios.
- Atención al cliente bilingüe en tiendas japonesas: preprocesar mensajes de usuarios japoneses hacia inglés antes de pasarlos a un modelo mayor de razonamiento o a un clasificador, reduciendo el coste del modelo principal.
- Investigación en NMT y cuantización: el repositorio ofrece siete precisiones con fidelidad medida, lo que lo convierte en banco de pruebas reproducible para estudiar el efecto de int8, fp8 o MXFP4 en calidad de traducción.
- Despliegue en dispositivos con NPU: las variantes `int16` e `int8` están pensadas para NPU y WebNN, permitiendo traducir incrustado en sistemas que no exponen CUDA.
- Procesamiento por lotes en CPU para traducción de logs o tickets archivados: `q8` con 338 MB de memoria y 16,8 runs/s sirve para reprocesar históricos en una máquina convencional.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad (cosine similarity frente al grafo float32 sobre entradas reales) y de velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 214 MB | GPU, CPU, WebGPU, WASM | 1,000 | 37,2 runs/s (GPU) | 1.465 MB |
| `fp8` | 165 MB | TensorRT, CUDA | 0,996 | no disponible | no disponible |
| `int16` | 167 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 166 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,990 | 36,0 runs/s (CPU) | 704 MB |
| `q8` | 108 MB | CPU, WASM | 0,993 | 16,8 runs/s | 338 MB |
| `yd-q4sf16` | 163 MB | GPU, CPU, WASM | 0,989 | 36,6 runs/s (GPU) | 989 MB |
| `mxfp4` | 150 MB | TensorRT, CPU | 0,969 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (BLEU, MMLU, HumanEval, GSM8K) en la información disponible. Cada "run" corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM/memoria pragmática: entre 338 MB (`q8`) y 1.465 MB (`fp16`) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU sobre la que se midió. Cualquier GPU CUDA con ≥2 GB para `fp16`/`yd-q4sf16` es suficiente en la práctica para el tamaño del modelo.
- Cabe holgadamente en GPUs de consumo (RTX 3060/4060/4090) y también en CPU de consumo (medido en i7-8700K).
- Despliegue: ONNX Runtime en Python, C++, C#; `onnxruntime-web` ≥1.30 para WebGPU y WASM (transformers.js); TensorRT para `fp8`/`int8`/`mxfp4`; WebNN/NPU para `int16`/`int8`.
- Latencia/throughput medidos: 37,2 runs/s en GPU con `fp16`, 36,6 runs/s con `yd-q4sf16`, 36,0 runs/s en CPU con `int8` y 16,8 runs/s en CPU con `q8`.
- El proveedor WebGPU clásico de `onnxruntime-web` produce salidas erróneas con algunos grafos `fp16`; es necesario el import `onnxruntime-web/webgpu` (1.30+).
- `mxfp4` requiere GPUs con cómputo FP4 nativo; no hay mediciones de velocidad ni memoria en la máquina de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-ja-en-ONNX` | no disponible (214 MB fp16) | no disponible | fidelidad 0,969–1,000 frente a float32; 37,2 runs/s GPU | Apache 2.0 | Hugging Face (ONNX, 33 descargas) |
| `Helsinki-NLP/opus-mt-ja-en` | no disponible | no disponible | referencia float32 no publicada | Apache 2.0 | Hugging Face (modelo base) |
| Otros OPUS-MT ja-en en formato ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de más alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo par de idiomas (ja→en); no traduce en sentido inverso ni a otras lenguas.
- Riesgo de alucinación y deriva semántica típico de NMT de tamaño pequeño, especialmente en frases largas o dominios muy especializados.
- No se publica información sobre sesgos; al ser entrenado sobre corpus OPUS, puede heredar sesgos de los datos fuente.
- El grafo de referencia float32 no está publicado, lo que limita la reproducibilidad de las medidas de fidelidad.
- `mxfp4` y `fp8` tienen soporte restringido: el primero depende de GPU con FP4, el segundo de TensorRT/CUDA.
- El WebGPU clásico de `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`; usar el import `onnxruntime-web/webgpu` ≥1.30.
- No hay resultados BLEU ni evaluación humana publicados en el repositorio.
- Las cifras de velocidad y memoria corresponden a carga ligera en hardware concreto; lotes mayores o pools de memoria por defecto pueden multiplicar el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-ja-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-en
- Documentación de ONNX Runtime WebGPU: no disponible (no se enlaza en la model card)
- Paper de Marian / OPUS-MT: no disponible en la información proporcionada
