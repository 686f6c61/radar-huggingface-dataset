# Younicorn/moonshine-base-ja-ONNX

## Resumen

`Younicorn/moonshine-base-ja-ONNX` es un repositorio de grafos ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-base-ja`, una variante en japonés de la familia Moonshine. Lo publica el usuario Younicorn y no introduce un modelo nuevo: su valor es empaquetar en un único repositorio todas las precisiones de cuantización del modelo base (fp32, fp16, int16, q4, q4f16, q8, q8f16 y una cuantización propia denominada yd-q4mf16) en formato ONNX, con pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

El modelo subyacente es un encoder-decoder para transcripción de audio a texto, entrenado específicamente para japonés. El repositorio ocupa 2,8 GB e incluye, además de las distintas precisiones, el grafo fp32 de referencia a partir del cual se generan las demás variantes. La ficha del autor reporta métricas de fidelidad (similitud coseno frente a fp32), velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

Es relevante porque facilita el despliegue de ASR en japonés en entornos muy heterogéneos: desde GPU de consumo hasta CPU, WebGPU, WASM, WebNN y NPU, con variantes de entre 60 MB y 247 MB por programa cargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (familia Moonshine); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q4, q4f16, q8 (int8 dinámico), q8f16, yd-q4mf16 (Youni Dynamic, 4,85 bits de media) |
| Idiomas soportados | Japonés (variante `moonshine-base-ja`); no se detallan otros idiomas |
| Licencia | `other` — licencia del modelo base `UsefulSensors/moonshine-base-ja` (base-model-licence) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

Tabla de precisiones publicada por el autor (medida en RTX 4070 Ti 12 GB e Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 0,999 | 32,3 runs/s (GPU) | 453 MB |
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35,0 runs/s (GPU) | 627 MB |
| int16 | 115 MB | NPU, CPU, WebNN, WASM | 0,999 | no medida | no medida |
| q4 | 98 MB | CPU, WASM | 0,856 | 10,1 runs/s | 152 MB |
| q4f16 | 60 MB | GPU, CPU, WebGPU, WASM | 0,876 | 31,1 runs/s (GPU) | 373 MB |
| q8 | 63 MB | CPU, WASM | 0,895 | 4,0 runs/s | 122 MB |
| q8f16 | 82 MB | GPU, CPU, WASM | 0,999 | 26,0 runs/s (GPU) | 401 MB |
| yd-q4mf16 | 106 MB | GPU, CPU, WASM | 0,971 | 30,8 runs/s (GPU) | 363 MB |

Notas del autor: un «run» es una llamada de todos los componentes sobre entradas grabadas; la memoria corresponde a carga ligera y puede crecer con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño es lo que carga un programa (decoder fusionado o su par dividido, no ambos). No existe `decoder_with_past_model` en `int16`: debe usarse el de `fp16`.

## Arquitectura y entrenamiento

El modelo base `UsefulSensors/moonshine-base-ja` pertenece a la familia Moonshine, orientada a reconocimiento de voz con una arquitectura encoder-decoder optimizada para audio. La información proporcionada no detalla el número de capas, dimensiones ocultas, número de parámetros ni la composición del dataset de entrenamiento, ni si hubo etapas de ajuste fino con RLHF/DPO (poco habitual en ASR). Tampoco se especifica el número de tokens o horas de audio utilizadas.

La aportación técnica de este repositorio es la conversión a ONNX y la cuantización sistemática: se publican grafos separados por componente y precisión, con pesos externos, y se han eliminado las variantes que perdían calidad o no aportaban ganancia. La variante `yd-q4mf16` («Youni Dynamic») usa 4,85 bits de media con cómputo en float16 y conserva una fidelidad de 0,971 frente a fp32, un compromiso intermedio entre `q4f16` (0,876) y `q8f16` (0,999). El grafo fp32 se publica como referencia.

## Capacidades

- Transcripción de audio a texto en japonés (ASR) mediante el modelo base `moonshine-base-ja`.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU (esta última con `int16`).
- Selección de precisión según el compromiso calidad/velocidad/memoria: desde `fp32` de referencia hasta `q4f16` de 60 MB.
- Componentes separados (encoder, decoder y `decoder_with_past_model`) que permiten decodificación con caché de pasado.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento; es un modelo exclusivamente de transcripción.

## Casos de uso

- Transcripción de audio en japonés en el navegador: con `q4f16` (60 MB) o `q8f16` (82 MB) y WebGPU/WASM, se puede transcribir voz en cliente sin servidor, con fidelidad de 0,876 y 0,999 respectivamente.
- Subtitulado y actas de reuniones en japonés: el modelo convierte audio grabado a texto; la variante `fp16` (0,999 de fidelidad, 32,3 runs/s en GPU) es adecuada para procesamiento por lotes en servidor con una RTX 4070 Ti o superior.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX con pesos externos se cargan directamente desde ONNX Runtime, sin dependencias de Python, útil para software de dictado o atención al cliente en Windows.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8, 115 MB) está pensada para NPU, WebNN y WASM, con fidelidad 0,999, para portátiles y equipos de bajo consumo.
- Servicios de transcripción en CPU: `q4` (98 MB, 10,1 runs/s, 152 MB de memoria) y `q8` (63 MB, 4,0 runs/s, 122 MB) permiten servir transcripción en servidores sin GPU.
- Pipelines de análisis de llamadas o encuestas en japonés: la decodificación con `decoder_with_past_model` reduce el coste por paso; conviene usar `fp16` o `q8f16` para mantener fidelidad alta en producción.
- Prototipado e investigación comparativa: el repositorio incluye todas las precisiones y el grafo fp32 de referencia, lo que permite medir el impacto de la cuantización sobre el mismo modelo y las mismas entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de fidelidad coseno frente a fp32, velocidad (runs/s) y memoria, recogidas en la tabla de especificaciones técnicas.

## Requisitos de hardware

- VRAM/memoria estimada por precisión (según el autor, a carga ligera): `q8` 122 MB, `q4` 152 MB, `yd-q4mf16` 363 MB, `q4f16` 373 MB, `q8f16` 401 MB, `fp16` 453 MB, `fp32` 627 MB. La memoria puede aumentar con lotes mayores o con el pool por defecto de ONNX Runtime.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~1 GB libre debería bastar para las variantes fp16/q8f16. No se han publicado mediciones en A100, H100 ni otras GPU.
- GPU de consumo: sí cabe en GPU de consumo; las variantes `q4f16`, `q8f16`, `fp16` y `yd-q4mf16` usan entre 363 y 453 MB de memoria en el entorno medido.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js; WebGPU, WASM, WebNN y NPU (esta última con `int16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: en RTX 4070 Ti, 35,0 runs/s con `fp32`, 32,3 con `fp16`, 31,1 con `q4f16`, 30,8 con `yd-q4mf16` y 26,0 con `q8f16`; en CPU (i7-8700K), 10,1 runs/s con `q4` y 4,0 con `q8`. Un run es una llamada de todos los componentes sobre entradas grabadas; no equivale directamente a segundos de audio transcritos por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/moonshine-base-ja-ONNX | ASR japonés, ONNX cuantizado | 60–247 MB por precisión (repo 2,8 GB) | no disponible | fidelidad 0,856–0,999 frente a fp32; 4,0–35,0 runs/s | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-base-ja | ASR japonés, modelo base original | no disponible | no disponible | referencia del anterior | other (base-model-licence) | Hugging Face |
| Otras variantes Moonshine (base/en) | ASR, familia Moonshine | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento ASR no está disponible.

## Limitaciones y advertencias

- Es una conversión a ONNX y cuantización de un modelo existente; hereda todas las limitaciones del modelo base `UsefulSensors/moonshine-base-ja`.
- La licencia es `other` (base-model-licence del modelo base): es necesario revisar los términos en el enlace de licencia antes de cualquier uso comercial.
- Las cuantizaciones agresivas degradan la calidad: `q4` tiene fidelidad 0,856 y `q4f16` 0,876 frente a fp32; para producción con requisitos de precisión conviene `fp16`, `q8f16` o `int16` (0,999).
- `q4` y `q8` solo están indicadas para CPU y WASM; `int16` solo para NPU, CPU, WebNN y WASM.
- En `int16` no existe `decoder_with_past_model`; hay que usar el de `fp16`, lo que implica mezclar precisiones.
- Las métricas de velocidad y memoria son del entorno del autor (RTX 4070 Ti e i7-8700K, ONNX Runtime 1.29) y pueden variar en otros equipos; no se han medido en `int16`.
- No se documentan sesgos, tasas de alucinación ni cobertura de acentos o dialectos del japonés.
- El repositorio pesa 2,8 GB por incluir todas las precisiones; en despliegues reales solo se carga la precisión necesaria.
- No se especifican requisitos de formato de audio ni longitud máxima de entrada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ja
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-base-ja
