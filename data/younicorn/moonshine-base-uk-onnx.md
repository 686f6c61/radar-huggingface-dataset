# Younicorn/moonshine-base-uk-ONNX

## Resumen

`Younicorn/moonshine-base-uk-ONNX` es una conversión a ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-base-uk`, que a su vez deriva del modelo base `moonshine-ai/moonshine-base-uk`. El repositorio agrupa en un único paquete todas las precisiones cuantizadas disponibles (fp16, int16, q4, q4f16, q8 y q8f16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin conversiones adicionales.

El modelo está orientado a transcripción de voz en inglés británico (según el sufijo `uk` del identificador) y su interés principal radica en el despliegue en entornos con recursos limitados: las variantes cuantizadas ocupan entre 69 MB y 152 MB por componente, con fidelidad medida frente al grafo float32 de referencia (coseno entre 0,875 y 1,000). El repositorio pesa 2,4 GB en total y tiene un uso muy reducido (27 descargas, 0 likes).

La información disponible no incluye detalles sobre arquitectura interna, número de parámetros, datos de entrenamiento ni benchmarks de precisión ASR (WER); la model card se centra exclusivamente en las precisiones ONNX, su tamaño, velocidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: moonshine-ai/moonshine-base-uk; grafo ONNX con componentes encoder/decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4 (pesos 4-bit, computo fp32), q4f16 (pesos 4-bit, computo fp16), q8 (int8 dinamico), q8f16 (pesos 8-bit, computo fp16) |
| Idiomas soportados | no disponible (el identificador `uk` sugiere ingles britanico) |
| Licencia | other (`base-model-licence`, heredada de UsefulSensors/moonshine-base-uk) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `moonshine-base-uk` en la documentación proporcionada. El repositorio distribuye grafos ONNX por componente (encoder, decoder y `decoder_with_past_model` para decodificación con caché), lo que es coherente con un modelo encoder-decoder típico de ASR, aunque este extremo no se confirma explícitamente.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste por RLHF/DPO. La model card únicamente describe el proceso de conversión a ONNX y cuantización: los grafos float32 son la referencia a partir de la cual se generan las demás precisiones y no se publican; las variantes que perdían calidad o no aportaban ventaja fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto, según el propósito del modelo base `moonshine-base-uk`.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, WebGPU, WASM y WebNN según la precisión.
- Ejecución en GPU (CUDA), CPU, NPU (int16) y navegador (WebGPU/WASM).
- Decodificación con caché (`decoder_with_past_model`) para acelerar la generación autoregresiva en las precisiones que lo incluyen.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en el navegador: las variantes `q4f16` (69 MB) y `fp16` (152 MB) pueden ejecutarse vía WebGPU o WASM en transformers.js, permitiendo dictado o subtitulado local sin enviar audio a un servidor.
- Procesamiento por lotes en servidor con CPU: `q8` (78 MB, 126 MB de memoria) o `q4` (107 MB, 155 MB de memoria) ofrecen un consumo reducido para transcribir grabaciones en pipelines de datos.
- Despliegue en dispositivos con NPU: la precisión `int16` (A16W8, 129 MB) está pensada para NPU, CPU, WebNN y WASM, útil en portátiles modernos con acelerador neuronal.
- Integración en aplicaciones de escritorio C++/C#: los grafos ONNX se cargan directamente con ONNX Runtime, sin dependencias de frameworks de Python.
- Subtitulado o indexación de contenido audiovisual en local: la variante `fp16` alcanza 32,3 ejecuciones por segundo en GPU (RTX 4070 Ti), adecuada para transcripción casi en tiempo real de clips cortos.
- Prototipado de ASR en inglés británico con recursos muy limitados: el paquete completo permite comparar fidelidad frente a velocidad y memoria (por ejemplo, `q8f16` mantiene fidelidad 1,000 con 30,6 ejecuciones/s y 411 MB, frente a `q8` con fidelidad 0,875 y 4,1 ejecuciones/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión ASR (WER, MMLU, etc.) en la información disponible. La model card sí incluye métricas de fidelidad, velocidad y memoria de las precisiones ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 152 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32,3 runs/s (GPU) | 465 MB |
| int16 | 129 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q4 | 107 MB | CPU, WASM | 0.962 | 9,8 runs/s | 155 MB |
| q4f16 | 69 MB | GPU, CPU, WebGPU, WASM | 0.976 | 29,9 runs/s (GPU) | 383 MB |
| q8 | 78 MB | CPU, WASM | 0.875 | 4,1 runs/s | 126 MB |
| q8f16 | 98 MB | GPU, CPU, WASM | 1.000 | 30,6 runs/s (GPU) | 411 MB |

Notas de la model card: una ejecución equivale a una llamada de todos los componentes sobre entradas grabadas; la memoria corresponde al proceso en carga ligera; el tamaño es el de un programa que carga un decoder fusionado o su par dividido, no ambos. La variante `int16` no incluye `decoder_with_past_model` y debe usar el de `fp16`.

## Requisitos de hardware

- VRAM/memoria estimada: entre 126 MB (`q8`) y 465 MB (`fp16`) por proceso en carga ligera según la model card; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia de las mediciones; cualquier GPU con CUDA y al menos ~0,5 GB de VRAM libre debería bastar para `fp16` o `q4f16`.
- Cabe en GPU de consumo: sí, todas las variantes GPU (`fp16`, `q4f16`, `q8f16`) caben holgadamente en GPUs de consumo actuales.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX de este tipo).
- Latencia y throughput: 32,3 runs/s (`fp16`, GPU), 30,6 runs/s (`q8f16`, GPU), 29,9 runs/s (`q4f16`, GPU), 9,8 runs/s (`q4`, CPU), 4,1 runs/s (`q8`, CPU) en el hardware de referencia.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables. Como referencia estructural, el propio modelo base `UsefulSensors/moonshine-base-uk` (y su origen `moonshine-ai/moonshine-base-uk`) sería el punto de comparación natural, pero no se dispone de sus especificaciones ni métricas en esta documentación.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni limitaciones de idioma o contexto; no hay información sobre el rendimiento real de transcripción (WER) en inglés británico.
- La licencia es `other` (`base-model-licence`, heredada de UsefulSensors/moonshine-base-uk): las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo base, no vienen detalladas aquí.
- La variante `q8` pierde calidad notablemente (fidelidad 0,875 frente a float32) y es la más lenta en CPU (4,1 runs/s); conviene preferir `q4` o `q8f16` según el caso.
- `int16` no incluye `decoder_with_past_model`; hay que usar el de `fp16`, lo que implica mezclar precisiones.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) con ONNX Runtime 1.29 y carga ligera; en producción con lotes mayores el consumo crece.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad desde este repositorio.
- Repositorio con muy poca adopción (27 descargas, 0 likes) y sin pipeline declarado; no hay evidencia de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk
- Modelo original: https://huggingface.co/moonshine-ai/moonshine-base-uk
- Licencia: https://huggingface.co/UsefulSensors/moonshine-base-uk
