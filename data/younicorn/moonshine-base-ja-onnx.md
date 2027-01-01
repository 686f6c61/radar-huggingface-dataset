# Younicorn/moonshine-base-ja-ONNX

## Resumen

`Younicorn/moonshine-base-ja-ONNX` es un paquete de grafos ONNX del modelo de reconocimiento automático del habla `UsefulSensors/moonshine-base-ja`, una variante en japonés de la familia Moonshine (arquitectura encoder-decoder de tipo transformer para ASR). Lo publica el usuario Younicorn y reúne en un único repositorio todas las precisiones disponibles del modelo base, una por componente, con el objetivo de facilitar su despliegue en cualquier entorno que use ONNX Runtime: Python, C++, C#, navegador (WASM/WebGPU) o aceleradores como NPU.

El valor diferencial no está en el modelo en sí, sino en la colección de cuantizaciones: incluye desde el grafo `fp32` de referencia (247 MB) hasta variantes de 4 bits (60 MB en `q4f16`), pasando por `fp16`, `q8f16`, `int16`, `q8` y una cuantización dinámica propia denominada `yd-q4mf16` (media de 4,85 bits). El autor reporta métricas de fidelidad (similitud coseno frente a `fp32`), velocidad y memoria medida en una RTX 4070 Ti y un Intel i7-8700K, lo que permite elegir la precisión adecuada según el hardware objetivo.

Es relevante ahora porque el modelo base Moonshine está orientado a ASR eficiente en dispositivos, y este repositorio elimina la fricción de conversión a ONNX, ofreciendo variantes listas para WebGPU (con onnxruntime-web 1.30 o superior) y WASM. El pipeline es `automatic-speech-recognition`, la licencia es `other` (la del modelo base, `base-model-licence`) y el repositorio ocupa 3,3 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para reconocimiento automático del habla (familia Moonshine); grafos ONNX por componente |
| Parametros totales | No disponible (el modelo base es `moonshine-base`; el número exacto de parámetros no se indica en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp32`, `fp16`, `q8f16`, `int16` (A16W8), `q8` (int8 dinámico), `yd-q4mf16` (4,85 bits medios, cómputo fp16), `q4f16`, `q4` |
| Idiomas soportados | No disponible (el sufijo `-ja` indica japonés en el modelo base) |
| Licencia | other (`base-model-licence`, la del modelo base `UsefulSensors/moonshine-base-ja`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base `UsefulSensors/moonshine-base-ja` sigue la arquitectura Moonshine: un encoder-decoder de tipo transformer diseñado específicamente para reconocimiento automático del habla, con el objetivo de reducir el coste computacional frente a encoders de audio pesados. El repositorio ONNX descompone el pipeline en componentes (encoder, decoder y `decoder_with_past_model` para decodificación incremental con caché), cada uno con sus precisiones correspondientes. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de este repositorio es la variedad de esquemas de cuantización y sus métricas de fidelidad medidas por el autor: `fp16` y `q8f16` alcanzan similitud coseno de 1,000 y 0,999; `int16` y `q8` bajan a 0,999 y 0,990; `yd-q4mf16` se sitúa en 0,971; y las cuantizaciones puramente de 4 bits caen a 0,876 (`q4f16`) y 0,856 (`q4`). También se documenta que la variante `int16` no incluye `decoder_with_past_model`, por lo que debe usarse el de `fp16` en su lugar.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Decodificación incremental con caché mediante el componente `decoder_with_past_model`.
- Ejecución multiplataforma a través de ONNX Runtime: Python, C++, C#, transformers.js, WASM y WebGPU.
- Soporte de WebGPU en navegador con `onnxruntime-web` 1.30 o superior (la importación simple de `onnxruntime-web` usa un proveedor WebGPU antiguo donde fallan capas de 8 bits y algunos grafos `fp16`).
- Soporte de WASM en navegador y entornos sin GPU.
- Aceleración en NPU en la variante `int16` (A16W8).
- No se documentan capacidades de visión, audio clasificación, tool calling ni agentes en la información proporcionada.

## Casos de uso

- Transcripción en navegador sin servidor: cargando los grafos `q8f16` o `yd-q4mf16` con `onnxruntime-web` y el proveedor WebGPU, se puede transcribir audio de un usuario directamente en el cliente, con fidelidad de 0,999 y 0,971 respectivamente y tamaños de 82 MB y 106 MB.
- Aplicaciones de escritorio multiplataforma en C# o C++: el formato ONNX permite integrar la transcripción en apps nativas con el runtime ya existente, evitando dependencias de frameworks de Python.
- Despliegue en dispositivos de borde con NPU: la variante `int16` (A16W8, 74 MB, fidelidad 0,999) está pensada para aceleradores NPU y WebNN, adecuada para dispositivos con restricciones de memoria.
- Entornos con CPU limitada y WASM: `q8` (66 MB, 293 MB de memoria, 7,6 runs/s) y `q4` (98 MB, 262 MB de memoria, 7,8 runs/s) permiten ejecución en CPU sin GPU con un consumo de memoria reducido.
- Servicio de transcripción con GPU de gama media: en una RTX 4070 Ti, `fp32` alcanza 35,0 runs/s y `fp16` 32,3 runs/s con 627 MB y 453 MB de memoria respectivamente, suficiente para colas de transcripción por lotes ligeros.
- Integración en pipelines de audio en producción con requisitos de fidelidad estrictos: usando `fp16` o `q8f16` se mantiene una fidelidad de 1,000 y 0,999 frente al grafo de referencia, con la mitad o un tercio del tamaño.
- Prototipado en entornos JS: transformers.js carga los ONNX directamente, lo que permite validar el ASR en aplicaciones web sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor reporta métricas de fidelidad (similitud coseno frente al grafo `fp32`) medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Un "run" es una llamada de todos los componentes con entradas grabadas.

| Precision | Tamano | Plataforma | Fidelidad (vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35,0 runs/s (GPU) | 627 MB |
| `fp16` | 124 MB | GPU, CPU, WebGPU, WASM | 1,000 | 32,3 runs/s (GPU) | 453 MB |
| `q8f16` | 82 MB | GPU, CPU, WebGPU, WASM | 0,999 | 26,0 runs/s (GPU) | 401 MB |
| `int16` | 74 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| `q8` | 66 MB | CPU, WASM | 0,990 | 7,6 runs/s | 293 MB |
| `yd-q4mf16` | 106 MB | GPU, CPU, WebGPU, WASM | 0,971 | 30,8 runs/s (GPU) | 363 MB |
| `q4f16` | 60 MB | GPU, CPU, WebGPU, WASM | 0,876 | 18,9 runs/s (GPU) | 435 MB |
| `q4` | 98 MB | CPU, WASM | 0,856 | 7,8 runs/s | 262 MB |

No se han publicado resultados de benchmarks estándar (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: según la tabla del autor, el consumo de proceso va de 262 MB (`q4`) a 627 MB (`fp32`), medido en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquiera compatible con CUDA para las variantes GPU; las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB).
- Cabe en GPU consumer: sí, todas las variantes ocupan menos de 1 GB de memoria y funcionan en tarjetas de gama media como la RTX 4070 Ti citada.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web con proveedor WebGPU (1.30 o superior), WASM, WebNN y NPU (variante `int16`).
- Latencia y throughput estimados: 35,0 runs/s (`fp32` GPU), 32,3 (`fp16` GPU), 30,8 (`yd-q4mf16` GPU), 26,0 (`q8f16` GPU), 18,9 (`q4f16` GPU), 7,8 (`q4` CPU) y 7,6 (`q8` CPU); no hay datos para `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/moonshine-base-ja-ONNX` | No disponible | No disponible | Fidelidad vs fp32 de 0,856 a 1,000; hasta 35,0 runs/s en GPU | other (`base-model-licence`) | Hugging Face, 88 descargas |
| `UsefulSensors/moonshine-base-ja` | No disponible | No disponible | Modelo base de referencia | other (`base-model-licence`) | Hugging Face (modelo base) |
| Otras variantes ONNX de Moonshine | No disponible | No disponible | No disponible | No disponible | No disponibles en la información |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` con nombre `base-model-licence`: las condiciones de uso comercial dependen de la licencia del modelo base `UsefulSensors/moonshine-base-ja`, que debe revisarse antes de usarlo en producción.
- El sufijo `-ja` indica que el modelo base está orientado al japonés; no se documentan idiomas soportados ni cobertura multilingüe.
- Las cuantizaciones de 4 bits pierden fidelidad de forma notable: `q4f16` (0,876) y `q4` (0,856) pueden degradar la calidad de la transcripción frente a `fp32`.
- La variante `int16` no incluye `decoder_with_past_model`: debe tomarse el de `fp16`, lo que introduce una dependencia entre precisiones.
- En navegador, la importación simple de `onnxruntime-web` usa un proveedor WebGPU antiguo: con él no cargan las capas de 8 bits (`q8f16`, `yd-q4mf16`) y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web` 1.30 o superior.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool por defecto de ONNX Runtime aumentan el consumo.
- No se han publicado métricas de calidad ASR (WER/CER) en la información disponible; la fidelidad coseno mide similitud con el grafo `fp32`, no precisión de transcripción.
- El repositorio ocupa 3,3 GB en total por contener todas las precisiones; conviene descargar solo los componentes y precisión necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja
- Licencia (enlace al modelo base): https://huggingface.co/UsefulSensors/moonshine-base-ja
