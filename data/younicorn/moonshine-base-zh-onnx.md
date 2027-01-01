# Younicorn/moonshine-base-zh-ONNX

## Resumen

`moonshine-base-zh-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automático del habla `UsefulSensors/moonshine-base-zh`, derivado a su vez de la familia Moonshine de Moonshine AI. La publicación la mantiene el usuario Younicorn y reúne en un único repositorio todas las precisiones disponibles del modelo base: `fp32`, `fp16`, `q8f16`, `int16`, `q4f16` y `q4`, cada una como fichero `onnx/{componente}_{precision}.onnx` con pesos externos adyacentes (`*.onnx_data`).

El modelo resuelve transcripción de voz a texto (ASR) y está orientado al despliegue portátil: cualquier programa con ONNX Runtime (Python, C++, C#, `transformers.js`) puede cargar los grafos directamente, y en navegador funcionan tanto WebAssembly como WebGPU mediante `onnxruntime-web` 1.30 o superior. Su relevancia práctica está en que reduce el modelo a entre 60 MB (`q4f16`) y 247 MB (`fp32`) por programa cargado, con fidelidad respecto a `float32` medida por similitud coseno de hasta 1.000 en `fp16` y `q8f16`, y de 0.979 en `q4f16`, lo que permite ejecutar ASR en CPU, GPU de consumo, NPU y navegador.

El repositorio ocupa 2.6 GB porque incluye todas las variantes de precisión y los componentes separados del pipeline. No se publican especificaciones del modelo base (arquitectura, parámetros, contexto) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine; detalles no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp32`, `fp16`, `q8f16` (pesos 8 bits, computo float16), `int16` (activaciones int16, pesos int8, A16W8), `q4f16` (pesos 4 bits, computo float16), `q4` (pesos 4 bits, computo float32) |
| Idiomas soportados | no disponible (el sufijo `-zh` indica modelo orientado a chino en el modelo base) |
| Licencia | `other` / `base-model-licence`, heredada de `UsefulSensors/moonshine-base-zh` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de variantes publicada por el autor (medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad (a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35.0 ejecuciones/s (GPU) | 623 MB |
| `fp16` | 124 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32.7 ejecuciones/s (GPU) | 449 MB |
| `q8f16` | 82 MB | GPU, CPU, WebGPU, WASM | 1.000 | 30.8 ejecuciones/s (GPU) | 399 MB |
| `int16` | 115 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `q4f16` | 60 MB | GPU, CPU, WebGPU, WASM | 0.979 | 30.8 ejecuciones/s (GPU) | 371 MB |
| `q4` | 98 MB | CPU, WASM | 0.967 | 10.3 ejecuciones/s | 148 MB |

Nota del autor: no existe `decoder_with_past_model` en `int16`; debe usarse el de `fp16`. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo base en la información proporcionada. La model card describe únicamente la conversión a ONNX y las precisiones resultantes, no la estructura de la red (transformer, encoder-decoder u otra), el número de capas, los parámetros, los tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica documentada es la del propio paquete ONNX: exportación del pipeline (incluido el decodificador y su variante con caché, `decoder_with_past_model`, salvo en `int16`) a grafos separados por componente y precisión, con soporte de proveedores de ejecución CUDA, CPU, WebNN, WASM y WebGPU. La fidelidad respecto al grafo `float32` se mide con similitud coseno sobre entradas reales, con valores de 1.000 en `fp16`, `q8f16` e `int16`, 0.979 en `q4f16` y 0.967 en `q4`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), tarea declarada en `pipeline_tag: automatic-speech-recognition`.
- Ejecución multiplataforma mediante ONNX Runtime en Python, C++ y C#.
- Ejecución en navegador con WebAssembly y WebGPU (requiere `onnxruntime-web` 1.30 o posterior para los grafos de 8 bits y para evitar salidas erróneas en algunos grafos `fp16`).
- Ejecución en NPU y WebNN con la variante `int16`.
- Decodificación con caché (`decoder_with_past_model`) para acelerar la generación en modo autoregresivo, disponible en todas las precisiones salvo `int16`.
- Idiomas exactos soportados: no disponible.
- Soporte de tool calling, agentes, visión, audio de salida o modo de razonamiento: no disponible.

## Casos de uso

- Transcripción en el navegador: cargar `onnx/q4f16` o `q8f16` con `onnxruntime-web/webgpu` (1.30 o superior) para transcribir audio del micrófono sin enviar datos al servidor; el grafo más pequeño ocupa 60 MB y consume 371 MB de memoria en la medición del autor.
- Subtitulado en cliente de escritorio: distribuir el modelo `q4f16` (60 MB) dentro de una aplicación C# o C++ con ONNX Runtime y generar subtítulos localmente sin GPU dedicada, con 30.8 ejecuciones/s en una RTX 4070 Ti como referencia.
- Procesamiento por lotes en servidor con CPU: usar `q4`, que ocupa 148 MB de memoria de proceso y rinde 10.3 ejecuciones/s en un i7-8700K, adecuado para colas de transcripción donde prioriza el coste sobre la latencia.
- Inferencia en NPU: emplear `int16` (A16W8) para descargar la transcripción a la NPU del dispositivo y liberar CPU y GPU, con el `decoder_with_past_model` de `fp16` como complemento.
- Aplicaciones PWA o extensiones sin backend: el par `fp16`/`q8f16` mantiene fidelidad 1.000 respecto a `float32` y permite transcripción con calidad equivalente en WebGPU, evitando la pérdida del 2.1 % del `q4f16`.
- Pipeline de evaluación y calibración de cuantizaciones: usar el grafo `fp32` (247 MB) como referencia y comparar la similitud coseno de variantes cuantizadas sobre audios propios antes de elegir la precisión de producción.
- Transcripción multilingüe en chino: el sufijo `-zh` del modelo base indica orientación al chino, por lo que el caso de uso razonable es ASR en chino, aunque la lista exacta de idiomas no está publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son las mediciones de velocidad, memoria y fidelidad de la tabla de precisiones del autor, obtenidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No hay cifras de WER, MMLU ni HumanEval.

| Metrica | fp32 | fp16 | q8f16 | q4f16 | q4 | int16 |
|---|---|---|---|---|---|---|
| Tamano | 247 MB | 124 MB | 82 MB | 60 MB | 98 MB | 115 MB |
| Velocidad (ejecuciones/s) | 35.0 (GPU) | 32.7 (GPU) | 30.8 (GPU) | 30.8 (GPU) | 10.3 (CPU) | no disponible |
| Memoria de proceso | 623 MB | 449 MB | 399 MB | 371 MB | 148 MB | no disponible |
| Fidelidad (coseno vs fp32) | 1.000 (ref.) | 1.000 | 1.000 | 0.979 | 0.967 | 1.000 |
| WER | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Memoria de proceso medida por el autor en carga ligera: 148 MB (`q4`), 371 MB (`q4f16`), 399 MB (`q8f16`), 449 MB (`fp16`), 623 MB (`fp32`). Con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU de referencia: NVIDIA RTX 4070 Ti de 12 GB, con CUDA y ONNX Runtime 1.29. No se publican mediciones en A100, H100 u otras GPU.
- CPU de referencia: Intel i7-8700K; `q4` es la única precisión con velocidad medida en CPU (10.3 ejecuciones/s).
- Cabe en GPU de consumo sin dificultad por tamaño (entre 60 y 247 MB de pesos por programa cargado), aunque no se especifican requisitos mínimos de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; `onnxruntime-web` (WASM y WebGPU) en navegador; WebNN y NPU en el caso de `int16`.
- Requisito de versión en navegador: WebGPU debe importarse como `onnxruntime-web/webgpu` con versión 1.30 o superior; la importación `onnxruntime-web` clásica mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas erróneas.
- Latencia y throughput: 35.0 ejecuciones/s en `fp32` sobre GPU y 30.8 en `q8f16` y `q4f16`; una ejecución se define como una llamada a cada componente con entradas grabadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/moonshine-base-zh-ONNX` | ASR en ONNX cuantizado | 60-247 MB por precision | no disponible | 35.0 ejecuciones/s (fp32 GPU); fidelidad 0.967-1.000 | `other` (base-model-licence) | ONNX Runtime (Python, C++, C#, navegador) |
| `UsefulSensors/moonshine-base-zh` | ASR, modelo base | no disponible | no disponible | no disponible | no disponible (licencia enlazada por el autor) | Hugging Face |
| `moonshine-ai/moonshine-base-zh` | ASR, modelo origen | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR cuantizados en ONNX | ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de cifras de WER ni de especificaciones del modelo base para una comparación cuantitativa; la única comparación posible con la información disponible es entre las propias precisiones del paquete.

## Limitaciones y advertencias

- No hay datos publicados de WER ni de calidad de transcripción; la fidelidad coseno frente a `float32` no garantiza la calidad absoluta del ASR.
- Los idiomas soportados no están listados; el sufijo `-zh` sugiere chino, pero no se confirma oficialmente.
- La cuantización `q4` (0.967) y `q4f16` (0.979) introduce degradación medible frente a `float32`; si la precisión es crítica, usar `fp16`, `q8f16` o `int16`, que alcanzan 1.000.
- No existe `decoder_with_past_model` en `int16`; usar el de `fp16` es un requisito del autor y mezclar precisiones debe validarse.
- En navegador, usar la importación `onnxruntime-web` antigua provoca fallos con `q8f16` y salidas erróneas en algunos grafos `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia es `other` (`base-model-licence`), heredada de `UsefulSensors/moonshine-base-zh`; las condiciones exactas para uso comercial no se detallan en la información disponible y deben consultarse en el enlace de licencia antes de producción.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti de 12 GB, i7-8700K) y a ONNX Runtime 1.29; no son extrapolables sin medir.
- El repositorio (2.6 GB) incluye componentes duplicados y todas las precisiones; al desplegar debe seleccionarse un único programa (decodificador fusionado o su par separado, no ambos) para no cargar memoria innecesaria.
- No hay información sobre sesgos, toxicidad ni comportamiento en audios ruidosos o con acentos.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/moonshine-base-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Modelo de origen citado en las etiquetas: https://huggingface.co/moonshine-ai/moonshine-base-zh
- Enlace de licencia: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Documentación de ONNX Runtime: no disponible en la información proporcionada.
- Paper, blog o demo: no disponible en la información proporcionada.
