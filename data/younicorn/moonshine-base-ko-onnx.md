# Younicorn/moonshine-base-ko-ONNX

## Resumen

`Younicorn/moonshine-base-ko-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-base-ko`, del que hereda la arquitectura y los pesos. El repositorio agrupa en un único lugar múltiples precisiones (fp32, fp16, int16, q4, q4f16 y una variante propietaria `yd-q4sf16`) con grafos ONNX y pesos externos (`*.onnx_data`), de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base es un ASR de la familia Moonshine, orientado a transcripción de voz en coreano, y esta conversión está pensada para despliegue en entornos heterogéneos: GPU con CUDA, CPU, WebGPU, WASM, WebNN o NPU. El repositorio pesa 2,2 GB e incluye todas las precisiones, aunque cada programa carga solo la que necesita (entre 60 MB y 247 MB por precisión).

Es relevante porque demuestra una estrategia práctica de cuantización con métricas de fidelidad publicadas frente al grafo fp32 de referencia, algo poco habitual en conversiones ONNX de modelos ASR. La licencia es la del modelo base (`base-model-licence`), no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Moonshine (encoder-decoder transformer, según el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q4, q4f16, yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | coreano (modelo base `moonshine-base-ko`); no se detallan más |
| Licencia | other (`base-model-licence`), heredada de `UsefulSensors/moonshine-base-ko` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños por precisión según la model card:

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 124 MB | GPU, CPU, WebGPU, WASM | 1.000 | 33,1 runs/s (GPU) | 429 MB |
| `fp32` | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 36,1 runs/s (GPU) | 613 MB |
| `int16` | 115 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `q4` | 98 MB | CPU, WASM | 0.919 | 9,9 runs/s | 153 MB |
| `q4f16` | 60 MB | GPU, CPU, WebGPU, WASM | 0.954 | 34,0 runs/s (GPU) | 365 MB |
| `yd-q4sf16` | 85 MB | GPU, CPU, WASM | 0.979 | 32,9 runs/s (GPU) | 351 MB |

## Arquitectura y entrenamiento

La conversión no aporta información propia sobre entrenamiento: los datos de arquitectura, tokens de entrenamiento, composición del dataset o etapas de RLHF/DPO corresponden al modelo base `UsefulSensors/moonshine-base-ko` y no se detallan en la model card de esta conversión. La familia Moonshine, de la que deriva, está orientada a ASR con encoder y decoder separados; el repositorio ONNX publica los grafos por componente (`onnx/{component}_{precision}.onnx`), incluyendo un decoder fusionado o su par separado con `decoder_with_past_model`.

La innovación destacable de esta conversión es la metodología de cuantización con fidelidad medida: cada precisión se compara con el grafo fp32 mediante similitud coseno sobre entradas reales (1 = idéntico). Se descartaron las variantes que perdían calidad o no aportaban nada. La variante `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con cómputo en float16. Nota técnica: no existe `decoder_with_past_model` en `int16`; debe usarse el de `fp16`.

## Capacidades

- Reconocimiento automático de voz (ASR) en coreano, con grafos ONNX ejecutables en ONNX Runtime.
- Ejecución multiplataforma: GPU con CUDA, CPU, WebGPU, WASM, WebNN y NPU según la precisión elegida.
- Selección de precisión según el compromiso calidad/velocidad/memoria: fp32 y fp16 como referencia de calidad, `q4f16` y `yd-q4sf16` para GPU con fidelidad alta (0.954 y 0.979), `q4` para CPU con menor fidelidad (0.919).
- Compatibilidad con bindings de ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento; es un modelo ASR.

## Casos de uso

- Transcripción de audio en tiempo casi real en GPU: con fp16 o `q4f16` se alcanzan 33-34 runs/s en una RTX 4070 Ti, lo que permite procesar flujos de audio de forma continua en aplicaciones de subtitulado.
- Despliegue en navegador con WebGPU o WASM: las variantes fp16, q4 y q4f16 están soportadas en WebGPU/WASM, lo que habilita transcripción local en cliente sin enviar audio a servidor.
- Inferencia en CPU para servicios de bajo coste: `q4` ocupa 98 MB y 153 MB de memoria con 9,9 runs/s, adecuado para transcripción por lotes en servidores sin GPU.
- Integración en aplicaciones .NET o C++: los grafos ONNX se cargan directamente desde ONNX Runtime en C# o C++, sin dependencias de frameworks de Python.
- Procesamiento en dispositivos con NPU o WebNN: la precisión `int16` (A16W8) está orientada a NPU y WebNN, útil en hardware de borde.
- Pipeline de ASR en producción con requisitos de memoria ajustados: `q4f16` (60 MB, 365 MB de memoria) o `yd-q4sf16` (85 MB, 351 MB) reducen huella manteniendo fidelidad superior a 0,95 respecto a fp32.
- Evaluación comparativa de cuantizaciones: el repositorio publica fp32 como referencia junto a todas las variantes, lo que facilita medir el impacto de cada cuantización en el propio caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER/CER) en la información disponible. La model card solo publica métricas de fidelidad (similitud coseno frente al grafo fp32), velocidad y memoria, recogidas en la tabla de especificaciones técnicas. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; "una ejecución" corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM/memoria estimada: entre 153 MB (`q4`) y 613 MB (`fp32`) por proceso en carga ligera, según la tabla de la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para las variantes GPU; las mediciones publicadas usan una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con amplio margen; incluso `fp32` requiere 613 MB de memoria de proceso.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; soporte de WebGPU, WASM, WebNN y NPU según precisión.
- Latencia y throughput: 33,1 runs/s (fp16, GPU), 36,1 runs/s (fp32, GPU), 34,0 runs/s (`q4f16`, GPU), 32,9 runs/s (`yd-q4sf16`, GPU), 9,9 runs/s (`q4`, CPU). No se midieron velocidad ni memoria para `int16`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/moonshine-base-ko-ONNX` | ASR coreano, ONNX cuantizado | 60-247 MB por precisión (repo 2,2 GB) | no disponible | other (`base-model-licence`) | Hugging Face, 31 descargas |
| `UsefulSensors/moonshine-base-ko` | ASR coreano, modelo base | no disponible | no disponible | other (`base-model-licence`) | Hugging Face |
| `moonshine-ai/moonshine-base-ko` | ASR coreano, referencia original | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento (WER/CER) de ninguno de los tres en la información proporcionada, por lo que no es posible comparar calidad de transcripción.

## Limitaciones y advertencias

- Licencia `other` (`base-model-licence`): es necesario revisar los términos del modelo base antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Solo se documenta coreano como idioma; no hay información sobre otros idiomas.
- No se publican métricas de calidad ASR (WER/CER), solo fidelidad frente a fp32; la fidelidad alta no garantiza por sí sola una transcripción correcta.
- La variante `q4` pierde calidad de forma apreciable (fidelidad 0.919) y además es la más lenta en CPU (9,9 runs/s).
- `int16` no incluye `decoder_with_past_model`; hay que usar el de `fp16`, lo que implica mezclar precisiones.
- Las cifras de velocidad y memoria se midieron con carga ligera y un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); en otros entornos pueden variar.
- El repositorio pesa 2,2 GB porque incluye todas las precisiones; en despliegue conviene descargar solo los ficheros de la precisión elegida.
- Riesgo de alucinación en ASR: no se documenta comportamiento ante audio ruidoso, silencios o idiomas distintos del coreano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Modelo de referencia original: https://huggingface.co/moonshine-ai/moonshine-base-ko
- Licencia: https://huggingface.co/UsefulSensors/moonshine-base-ko
