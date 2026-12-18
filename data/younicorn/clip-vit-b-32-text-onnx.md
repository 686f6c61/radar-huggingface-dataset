# Younicorn/clip-ViT-B-32-text-ONNX

## Resumen

`Younicorn/clip-ViT-B-32-text-ONNX` es una exportación a formato ONNX del modelo de texto `Qdrant/clip-ViT-B-32-text`, que forma parte del conocido CLIP ViT-B/32 de OpenAI (arquitectura transformer de visión y texto con 32 patches de 32x32). Este repositorio contiene únicamente la torre de texto del modelo, empaquetada en múltiples precisiones (fp32, fp16, fp8, int16, q4f16, mxfp4 y una cuantización dinámica propia llamada `yd-q4sf16`) dentro de un mismo espacio de nombres `onnx/{component}_{precision}.onnx`.

El objetivo es facilitar el despliegue de embeddings de texto CLIP en entornos muy diversos: desde servidores con GPU (CUDA, TensorRT) hasta navegadores (WebGPU y WASM con `onnxruntime-web` 1.30+) o CPU sin aceleración. Al ofrecer todas las precisiones en un solo repositorio y publicar métricas de fidelidad (similitud coseno respecto al grafo fp32 de referencia) y de rendimiento, permite elegir el compromiso entre tamaño, memoria y calidad sin tener que buscar variantes dispersas.

Es relevante porque CLIP sigue siendo un estándar de facto para búsqueda multimodal y similitud texto-imagen, y esta exportación resuelve el problema práctico de correr la torre de texto en producción con requisitos de memoria muy bajos (desde 40 MB en `yd-q4sf16` hasta 254 MB en fp32) manteniendo una fidelidad superior a 0.97 en todas las variantes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32, torre de texto (transformer) |
| Parametros totales | no disponible (el modelo base CLIP ViT-B/32 tiene ~63M en la torre de texto; no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 (4-bit pesos + fp16 compute), mxfp4 (4-bit float en bloques de 32), yd-q4sf16 (dinámica, ~4.5 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es la torre de texto de CLIP ViT-B/32, un transformer encoder que proyecta texto a un espacio de embeddings compartido con la torre de visión. Este repositorio no reentrena el modelo: parte de `Qdrant/clip-ViT-B-32-text` y genera grafos ONNX en distintas precisiones. La model card no proporciona detalles sobre los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esa información debe consultarse en la ficha del modelo base.

La innovación técnica del repositorio está en el empaquetado y la cuantización: publica todas las precisiones en un único repo con una nomenclatura uniforme (`onnx/{component}_{precision}.onnx`), incluyendo una cuantización dinámica propia (`yd-q4sf16`, 4.5 bits de media con compute en fp16) y una variante `mxfp4` conforme al estándar OCP Microscaling (bloques de 32 con una escala compartida). El autor elimina explícitamente las variantes que perdían calidad o no aportaban ganancia, y documenta la fidelidad de cada precisión frente al grafo fp32 de referencia.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda (pipeline `sentence-similarity`).
- Similitud texto-imagen cuando se empareja con la torre de visión CLIP correspondiente (búsqueda multimodal, zero-shot classification).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, `transformers.js`, navegador (WebGPU y WASM).
- Aceleración en GPU con CUDA y TensorRT (variantes fp8 y mxfp4 orientadas a TensorRT/GPUs con cómputo FP4).
- Despliegue en CPU, NPU y WebNN (variante int16).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específico.

## Casos de uso

- Búsqueda semántica de texto en producción: usar `fp16` o `fp8` en GPU para indexar y consultar grandes corpus de texto con embeddings CLIP, aprovechando la fidelidad de 1.000 y 0.998 respectivamente frente a fp32.
- Búsqueda multimodal texto-imagen: emparejar esta torre de texto con la torre de visión CLIP ViT-B/32 para implementar búsqueda de imágenes por descripción textual o zero-shot classification.
- Aplicaciones en navegador sin backend: desplegar la variante `yd-q4sf16` (40 MB) con `onnxruntime-web` 1.30+ y el proveedor WebGPU para generar embeddings de texto en cliente, reduciendo coste de servidor.
- Sistemas embebidos y edge con CPU: usar `int16` (141 MB) o `q4f16` (73 MB) en dispositivos con NPU/CPU limitada, donde la memoria disponible es el factor crítico.
- Filtrado y deduplicación de contenidos a gran escala: procesar lotes masivos de textos con `yd-q4sf16` a ~140 runs/s en GPU (RTX 4070 Ti) manteniendo fidelidad de 0.990, adecuado para pipelines de moderación o clustering.
- Prototipado rápido en portátiles: la variante `q4f16` (73 MB, 273 MB de memoria en carga ligera) permite ejecutar CLIP en GPUs consumer modestas o incluso CPU para pruebas de concepto.
- Servicios de recomendación basados en similitud textual: integrar el modelo en un microservicio ONNX Runtime con TensorRT y fp8 para obtener ~153 runs/s con 289 MB de memoria, sirviendo consultas de similitud en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 254 MB | GPU, CPU, WebGPU, WASM | referencia | 142.7 runs/s (GPU) | 439 MB |
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | 1.000 | 149.2 runs/s (GPU) | 323 MB |
| fp8 | 64 MB | TensorRT, CUDA | 0.998 | 153.1 runs/s | 289 MB |
| int16 | 141 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| yd-q4sf16 | 40 MB | GPU, CPU, WebGPU, WASM | 0.990 | 140.4 runs/s (GPU) | 243 MB |
| q4f16 | 73 MB | GPU, CPU, WebGPU, WASM | 0.987 | 142.3 runs/s (GPU) | 273 MB |
| mxfp4 | 72 MB | TensorRT, CPU | 0.971 | no disponible | no disponible |

Notas de la model card: una ejecución es una llamada de todos los componentes sobre entradas grabadas; la velocidad y memoria de fp8 son la ganancia sobre fp16 en TensorRT aplicada a la fila fp16; mxfp4 se midió decodificando sus pesos a fp16 porque ONNX Runtime 1.29 no tiene kernel de cómputo FP4 en la máquina de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~243 MB (yd-q4sf16) hasta ~439 MB (fp32) en carga ligera según la model card; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp8/yd-q4sf16/q4f16; TensorRT para fp8 y mxfp4; GPUs con cómputo FP4 nativo para aprovechar mxfp4.
- Cabe en GPU consumer: sí, con amplia holgura; las mediciones se hicieron en una RTX 4070 Ti (12 GB) y el consumo es inferior a 500 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, TensorRT, WebNN, NPU.
- Latencia y throughput estimados: ~140-153 runs/s en GPU (RTX 4070 Ti) según precisión; no se publican cifras para CPU, NPU ni navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/clip-ViT-B-32-text-ONNX | no disponible (base ~63M torre texto) | no disponible | 140-153 runs/s GPU (RTX 4070 Ti) | MIT | Hugging Face, ONNX |
| Qdrant/clip-ViT-B-32-text | no disponible | no disponible | no disponible | MIT | Hugging Face |
| CLIP ViT-B/32 original (OpenAI) | ~63M torre texto | 77 tokens (estándar CLIP) | no disponible en esta ficha | MIT | OpenAI / Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base CLIP, es previsible que arrastre los sesgos del dataset original de OpenAI, pero no se detalla.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo de embeddings), pero la similitud coseno puede producir falsos positivos en búsqueda semántica.
- Limitaciones de contexto o idioma: no disponibles; la model card no especifica longitud máxima de secuencia ni cobertura lingüística.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones significativas; se hereda la licencia del modelo base `Qdrant/clip-ViT-B-32-text`.
- Caveats para producción: la variante `mxfp4` requiere GPUs con cómputo FP4 y no tiene velocidad/memoria medidas; en navegador, la variante `yd-q4sf16` y algunos grafos fp16 fallan con el import antiguo de `onnxruntime-web` (se requiere 1.30+ y el import `onnxruntime-web/webgpu`); el repositorio contiene solo la torre de texto, no la de visión; las métricas de velocidad y memoria se midieron en una única configuración de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/clip-ViT-B-32-text-ONNX
- Modelo base: https://huggingface.co/Qdrant/clip-ViT-B-32-text
- Repositorio ONNX Runtime: https://github.com/microsoft/onnxruntime
- ONNX Runtime Web: https://www.npmjs.com/package/onnxruntime-web
