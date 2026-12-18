# Younicorn/opus-mt-tc-big-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-fr`, un sistema Marian transformer de la familia OPUS-MT entrenado para traducir de inglés a francés. El repositorio empaqueta en un único conjunto de artefactos múltiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16, q4f16 y mxfp4) con el objetivo de cubrir tanto servidores con GPU como entornos de CPU, NPU y navegador.

El problema que resuelve es el despliegue portable de un traductor neuronal de calidad: en lugar de depender de PyTorch y de un entorno de ejecución pesado, los grafos ONNX se cargan directamente con ONNX Runtime en Python, C++, C#, WebGPU o WASM. La cuantización reduce el tamaño de 683 MB (fp16) a unos 343-363 MB (q8, mxfp4, q4f16), manteniendo una fidelidad alta respecto al grafo float32 de referencia.

Es relevante porque permite integrar traducción inglés-francés en aplicaciones cliente (navegador, escritorio) y en infraestructura sin GPU, con métricas de calidad publicadas (chrF 63,20-63,93 en el conjunto wmt-en-fr) y velocidades medidas en una RTX 4070 Ti y un Intel i7-8700K. La licencia CC-BY-4.0 del modelo base facilita el uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer (seq2seq, encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), q4f16 (pesos 4 bits, computo fp16), mxfp4 (bloques de 32 con escala compartida) |
| Idiomas soportados | en, fr |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tc-big-en-fr` pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder para traducción automática neuronal). La versión publicada aquí no es un modelo entrenado desde cero, sino una conversión a ONNX del modelo base, con cuantizaciones generadas a partir de los grafos float32 de referencia (que no se publican).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del corpus, ni si se aplicó RLHF o DPO. El autor documenta que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que las métricas de fidelidad se midieron como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). Para `mxfp4`, la calidad se midió decodificando los mismos pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel que compute FP4 en la máquina de pruebas.

Las innovaciones destacables son la disponibilidad de múltiples precisiones en un mismo repositorio y el uso de formatos específicos para hardware variado (WebGPU, WASM, WebNN, NPU, TensorRT, CUDA), además de la variante propietaria `yd-q4sf16` (Youni Dynamic) con 4,5 bits medios y cómputo en float16.

## Capacidades

- Traducción automática de texto de inglés a francés (pipeline `translation`, tarea `text2text-generation`).
- Ejecución en múltiples backends: GPU con CUDA, TensorRT, NPU, CPU, WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Carga directa desde programas ONNX Runtime en Python, C++, C# y transformers.js.
- Variantes optimizadas para distintos presupuestos de memoria: desde 343 MB (q8) hasta 1.041 MB (int16/int8).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al par en-fr.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el grafo ONNX q8 (343 MB) puede ejecutarse en CPU dentro de un contenedor ligero para traducir ficheros Markdown o mensajes de commit de inglés a francés sin dependencias de PyTorch.
- Traducción en el navegador: con `onnxruntime-web/webgpu` (1.30+) y la variante `fp16` o `q4f16`, una aplicación web puede traducir texto introducido por el usuario sin enviar datos a un servidor, con velocidades de ~35-37 runs/s en GPU.
- Atención al cliente multilingüe: integración en un backend que traduzca mensajes entrantes en inglés a francés antes de pasarlos a un sistema de gestión de tickets, aprovechando la baja latencia de `fp8` en TensorRT (37,0 runs/s).
- Localización de contenido editorial: traducción por lotes de artículos o fichas de producto con la variante `fp16` en GPU (chrF 63,93 en wmt-en-fr), manteniendo alta fidelidad.
- Despliegue en dispositivos sin GPU: uso de `int8` o `q8` en NPU/CPU/WebNN/WASM para aplicaciones de escritorio o embedded que necesiten traducción sin conexión.
- Servicios de traducción de bajo coste en edge: la variante `mxfp4` (345 MB) está pensada para GPUs que computan FP4, reduciendo huella de memoria en entornos de inferencia especializados.
- Prototipado e investigación: comparación de precisión y fidelidad entre cuantizaciones usando el mismo repositorio, útil para estudiar el impacto de la cuantización en modelos seq2seq.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | chrF 63,93 (wmt-en-fr) | 36,8 runs/s (GPU) | 959 MB |
| fp8 | 554 MB | TensorRT, CUDA | fidelidad a float32: 0,997 | 37,0 runs/s | 752 MB |
| int16 | 1.041 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32: 0,929 | 9,6 runs/s (CPU) | 1.125 MB |
| q8 | 343 MB | CPU, WASM | chrF 63,61 (wmt-en-fr) | 13,1 runs/s | 363 MB |
| yd-q4sf16 | 363 MB | GPU, CPU, WebGPU, WASM | chrF 63,85 (wmt-en-fr) | 35,6 runs/s (GPU) | 665 MB |
| q4f16 | 352 MB | GPU, CPU, WebGPU, WASM | chrF 63,20 (wmt-en-fr) | 34,9 runs/s (GPU) | 805 MB |
| mxfp4 | 345 MB | TensorRT, CPU | chrF 63,75 (wmt-en-fr) | no disponible | no disponible |

Notas del autor: un run es una llamada de cada componente sobre entradas registradas; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la memoria corresponde a carga ligera y aumenta con lotes mayores o el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: entre ~360 MB (q8 en CPU) y ~1,1 GB (int8) según precisión; en GPU, `fp16` ocupa ~959 MB y `yd-q4sf16` ~665 MB.
- GPU recomendadas: RTX 4070 Ti (medida por el autor) y, en general, cualquier GPU con CUDA o TensorRT para `fp8`/`fp16`; GPUs con soporte FP4 para `mxfp4`.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para todas las variantes; en integradas solo las variantes de menor tamaño.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT, transformers.js, onnxruntime-web 1.30+ para WebGPU.
- Latencia y throughput: ~35-37 runs/s en GPU (fp16, fp8, yd-q4sf16, q4f16), ~13,1 runs/s en CPU con q8, ~9,6 runs/s en CPU con int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-fr-ONNX | no disponible | no disponible | chrF 63,20-63,93 (wmt-en-fr) | cc-by-4.0 | ONNX, 8 precisiones |
| Helsinki-NLP/opus-mt-tc-big-en-fr | no disponible | no disponible | modelo base de referencia | cc-by-4.0 | PyTorch/safetensors |
| Otros modelos OPUS-MT en-fr | no disponible | no disponible | no disponible | cc-by-4.0 | varios formatos |

No se dispone de datos comparativos con modelos de traducción alternativos (por ejemplo, NLLB o M2M-100) en la información proporcionada.

## Limitaciones y advertencias

- Solo traduce de inglés a francés; no cubre otras direcciones ni idiomas adicionales.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con corpus OPUS puede heredar sesgos de los datos de origen.
- Riesgo de alucinación en traducción: como todo modelo seq2seq, puede generar contenido no presente en la fuente, especialmente con entradas fuera de dominio.
- La variante `int8` reduce la fidelidad a float32 a 0,929, lo que puede degradar la calidad en dominios sensibles.
- `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29; su velocidad y memoria no están medidas y requiere GPUs con soporte FP4.
- En navegador, la importación antigua de `onnxruntime-web` no carga las capas de 8 bits (`yd-q4sf16`) y algunas grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia CC-BY-4.0 exige atribución; es compatible con uso comercial.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las métricas de fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
