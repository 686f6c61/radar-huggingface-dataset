# Younicorn/parakeet-tdt-0.6b-v3-ONNX

## Resumen

`Younicorn/parakeet-tdt-0.6b-v3-ONNX` es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario Younicorn. Se trata de un modelo de 600 millones de parámetros basado en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, empaquetado en múltiples precisiones cuantizadas dentro de un mismo repositorio para su ejecución con ONNX Runtime en Python, C++, C#, transformers.js y otros entornos.

El valor principal de esta ficha es la portabilidad y la variedad de cuantizaciones: ofrece desde `fp16` (1.255 MB) hasta `q4f16` (488 MB) con fidelidad medida frente al grafo original en float32 (de 0,950 a 1,000 en similitud coseno). Esto permite desplegar transcripción de voz en GPU de consumo, CPU, NPU, WebGPU y WASM sin depender del stack de PyTorch.

El repositorio ocupa 7,2 GB en total y se publica bajo licencia CC-BY-4.0, heredada del modelo base de NVIDIA. La información disponible procede únicamente de la model card del repositorio y de los metadatos de Hugging Face; no hay datos de benchmarks, idiomas ni pipeline declarados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), modelo base `nvidia/parakeet-tdt-0.6b-v3` |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `int16` (A16W8), `int8` (W8A8), `q4`, `q4f16`, `q8f16` |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`*.onnx` + `*.onnx_data` externos) |
| Libreria | `onnx` (ONNX Runtime) |
| Tamano del repo | 7,2 GB |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v3` |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un modelo ASR de tipo Token-and-Duration Transducer con 0,6 mil millones de parámetros. La arquitectura TDT predice simultáneamente el token emitido y su duración, lo que permite emisiones no autorregresivas y reduce la latencia frente a transductores clásicos. La conversión a ONNX mantiene la estructura del modelo en varios componentes (`onnx/{component}_{precision}.onnx`), con pesos externos en ficheros `*.onnx_data` adyacentes.

La model card no detalla los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones adicionales más allá de la propia arquitectura TDT. La información de entrenamiento del modelo base no está incluida en la documentación proporcionada.

Las precisiones publicadas se midieron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La fidelidad se reporta como similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales. Las variantes que perdían calidad o no aportaban ganancias fueron eliminadas; los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante arquitectura TDT.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WebNN y WASM.
- Seis precisiones cuantizadas con distintos compromisos de tamaño, velocidad, memoria y fidelidad.
- Ejecución en GPU (CUDA), CPU, NPU y entornos web (WebGPU/WASM) según la precisión elegida.
- Soporte de procesamiento por lotes (la model card indica que un batch mayor incrementa el uso de memoria).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de audio en servidores sin PyTorch: la versión `fp16` (1.255 MB, 3,4 runs/s en GPU) permite integrar ASR en servicios C++, C# o Python que solo dispongan de ONNX Runtime, sin necesidad de cargar el stack de NVIDIA.
- Despliegue en navegador: `q4f16` (488 MB) y `fp16` funcionan sobre WebGPU y WASM, lo que habilita transcripción local en aplicaciones web sin enviar audio a un servidor.
- Inferencia en CPU de bajo coste: `q4` (657 MB, 2,2 runs/s, 691 MB de memoria) y `int8` (895 MB) están pensados para CPU y WASM, adecuados para entornos sin GPU dedicada.
- Aceleración en NPU: `int16` (895 MB, A16W8) e `int8` (W8A8) están orientados a NPU, TensorRT y WebNN, lo que permite ejecutar ASR en dispositivos de borde con aceleradores dedicados.
- Procesamiento por lotes en GPU de consumo: sobre una RTX 4070 Ti (12 GB) la versión `fp16` alcanza 3,4 runs/s con 1.681 MB de memoria en carga ligera, suficiente para pipelines de transcripción con varios flujos concurrentes.
- Integración en aplicaciones de escritorio multiplataforma: al distribuir grafos ONNX con pesos externos, el modelo se puede empaquetar en apps C# o C++ sin dependencias de framework de aprendizaje profundo.
- Prototipado rápido con transformers.js: la compatibilidad con transformers.js permite cargar el modelo directamente en entornos JavaScript para demos y validaciones.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de precisión ASR (WER, MMLU, etc.). Los únicos datos de rendimiento son las métricas de ejecución y fidelidad medidas por el autor:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.255 MB | GPU, CPU, WebGPU, WASM | 1,000 | 3,4 runs/s (GPU) | 1.681 MB |
| `int16` | 895 MB | NPU, CPU, WebNN, WASM | 0,998 | no disponible | no disponible |
| `int8` | 895 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,975 | 3,0 runs/s | 936 MB |
| `q4` | 657 MB | CPU, WASM | 0,950 | 2,2 runs/s | 691 MB |
| `q4f16` | 488 MB | GPU, CPU, WebGPU, WASM | 0,964 | 3,5 runs/s (GPU) | 949 MB |
| `q8f16` | 755 MB | GPU, CPU, WASM | 0,999 | 3,4 runs/s (GPU) | 1.203 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas. Los huecos en velocidad y memoria indican que no se midieron en las condiciones propias de esa precisión. No se han publicado resultados de benchmarks de calidad ASR (WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 488 MB (`q4f16`) hasta 1.255 MB (`fp16`) de pesos; el proceso completo ocupa entre 691 MB (`q4`) y 1.681 MB (`fp16`) en carga ligera.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes `fp16`, `q4f16` y `q8f16`. El autor midió sobre una RTX 4070 Ti (12 GB); por tamaño, el modelo cabe en GPU de consumo muy inferiores.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM para `fp16` y menos aún para `q4f16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (para `int8`), WebGPU, WebNN y WASM.
- Latencia y throughput: 3,4 runs/s en GPU para `fp16` y `q8f16`, 3,5 runs/s para `q4f16`, 3,0 runs/s para `int8` y 2,2 runs/s para `q4`. La memoria y velocidad de `int16` no se midieron en sus condiciones propias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/parakeet-tdt-0.6b-v3-ONNX` | 0,6 B | no disponible | CC-BY-4.0 | ONNX cuantizado | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | no disponible | CC-BY-4.0 | PyTorch (modelo base) | Hugging Face |
| Otras alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información disponible es el modelo base `nvidia/parakeet-tdt-0.6b-v3`, del que esta ficha es una conversión a ONNX con cuantizaciones. No se dispone de datos sobre otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos ASR pueden producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no cubiertos.
- La fidelidad de las cuantizaciones se mide como similitud coseno frente al grafo float32 sobre entradas reales, no como WER; una fidelidad de 0,950 (`q4`) no garantiza la misma tasa de error de palabra que el modelo original.
- La longitud de contexto y los idiomas soportados no están documentados en la información proporcionada.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario cumplir los términos de atribución de NVIDIA y del autor de la conversión.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad desde este repositorio.
- La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-tdt-0.6b-v3-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
