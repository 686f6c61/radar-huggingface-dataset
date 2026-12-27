# Younicorn/opus-mt-tr-en-ONNX

## Resumen

`Younicorn/opus-mt-tr-en-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en` ... perdón, `Helsinki-NLP/opus-mt-tr-en` (turco a inglés), desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo base sigue la arquitectura Marian NMT, un transformer encoder-decoder dentro de la familia de modelos de traducción neuronal de código abierto, y esta versión lo empaqueta en grafos ONNX con múltiples precisiones (fp16, fp8, int16, int8, q8, mxfp4 y una cuantización propia denominada yd-q4sf16) para permitir su ejecución en distintos backends: GPU, CPU, NPU, WebGPU y WASM.

El interés de esta ficha radica en que reúne en un solo repositorio todas las variantes cuantizadas del modelo, cada una acompañada de métricas de fidelidad frente al grafo float32 de referencia y de consumo de memoria, lo que facilita elegir la precisión adecuada según el hardware. Al tratarse de un modelo de traducción turco-inglés de tamaño reducido (218 MB en fp16), resulta relevante para despliegues en navegador, dispositivos con recursos limitados y pipelines de traducción con requisitos de latencia bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4.5 bits de media, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-tr-en` emplea la arquitectura Marian NMT, un transformer secuencia a secuencia con encoder y decoder entrenado para traducción automática neuronal. Los grafos ONNX publicados en este repositorio conservan dicha arquitectura y se organizan como `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos `*.onnx_data` adyacentes. Existen variantes con decoder fusionado y con el par encoder-decoder separado.

La información disponible no detalla el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO; el material de entrenamiento original proviene del proyecto OPUS de la Universidad de Helsinki. La innovación principal de esta conversión es el empaquetado multi-precisión con métricas de fidelidad medidas frente al grafo float32 de referencia (similitud coseno sobre entradas reales), que se detallan en la sección de rendimiento.

## Capacidades

- Traducción automática de turco a inglés, tarea principal del pipeline `translation`.
- Ejecución con múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de WebGPU y WASM en navegador con `onnxruntime-web` 1.30 o superior (con la importación `onnxruntime-web/webgpu`).
- Ejecución en NPU y WebNN mediante las variantes int16 e int8.
- Aceleración por TensorRT para las variantes fp8, int8 y mxfp4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción en navegador sin servidor: con las variantes fp16 o q8 y `onnxruntime-web` 1.30+, el modelo puede traducir texto turco a inglés directamente en el cliente mediante WebGPU o WASM, sin enviar datos a un backend.
- Aplicaciones de escritorio o móviles con ONNX Runtime en C++, C# o Java: las variantes int8 o int16 permiten integrar la traducción en apps nativas con consumo de memoria reducido (766 MB en int8 para el proceso completo).
- Procesamiento por lotes en CPU: la variante q8 (110 MB, 16.4 runs/s y 342 MB de memoria) es adecuada para servidores sin GPU que traducen grandes volúmenes de texto turco.
- Pipelines de localización de contenido: traducción de documentación, fichas de producto o mensajes de interfaz del turco al inglés en procesos automáticos de CI/CD.
- Atención al cliente bilingüe: traducción de mensajes entrantes en turco a inglés para su clasificación o enrutado posterior en sistemas de soporte.
- Investigación en compresión de modelos: el repositorio sirve como referencia para evaluar el impacto de distintas precisiones (fp8, mxfp4, yd-q4sf16) en fidelidad frente al grafo float32.
- Despliegue en dispositivos edge con NPU: las variantes int8 e int16 están orientadas a ejecución en NPU y WebNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí publica métricas de fidelidad frente al grafo float32 y de rendimiento en su hardware de pruebas (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 218 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39.8 runs/s (GPU) | 1.239 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 455 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.988 | 23.7 runs/s (CPU) | 766 MB |
| q8 | 110 MB | CPU, WASM | 0.989 | 16.4 runs/s | 342 MB |
| yd-q4sf16 | 161 MB | GPU, CPU, WASM | 0.986 | 34.8 runs/s (GPU) | 983 MB |
| mxfp4 | 153 MB | TensorRT, CPU | 0.978 | no disponible | no disponible |

Un "run" corresponde a una llamada de todos los componentes sobre entradas registradas. La memoria indicada es la del proceso bajo carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentará.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,4 GB en total por incluir todas las precisiones. Un programa carga una sola precisión; la variante fp16 mide 1.239 MB de memoria del proceso en GPU con carga ligera.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti de 12 GB; las variantes fp8 e int8 requieren CUDA/TensorRT, y mxfp4 está pensada para GPUs capaces de computar FP4.
- Consumer GPU: cabe sobradamente en cualquier GPU de consumo con al menos 2 GB de VRAM en fp16, y en GPU con soporte FP4 para mxfp4.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN, NPU), TensorRT para fp8/int8/mxfp4 y `onnxruntime-web` 1.30+ para navegador.
- Latencia y throughput: 39.8 runs/s en GPU (fp16), 34.8 runs/s en GPU (yd-q4sf16), 23.7 runs/s en CPU (int8) y 16.4 runs/s en CPU (q8) según las mediciones del autor.
- Nota sobre mxfp4: ONNX Runtime 1.29 no dispone de kernel para floats de 4 bits en el equipo de pruebas, por lo que la fidelidad se midió decodificando los pesos a fp16; no hay datos de velocidad ni memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tr-en-ONNX | no disponible | no disponible | tr, en | apache-2.0 | ONNX (multi-precision) |
| Helsinki-NLP/opus-mt-tr-en | no disponible | no disponible | tr, en | apache-2.0 | safetensors/PyTorch |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el modelo base `Helsinki-NLP/opus-mt-tr-en`, del que esta conversión deriva y con el que comparte licencia e idiomas; la diferencia es el formato ONNX y el conjunto de cuantizaciones. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al derivar del corpus OPUS pueden heredarse sesgos de los datos de entrenamiento.
- Riesgo de alucinación: propio de modelos de traducción neuronal; no se publican métricas BLEU/COMET que permitan cuantificarlo.
- Limitaciones de idioma: el modelo solo cubre turco a inglés; no se garantiza calidad en otros pares.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación con las condiciones estándar de atribución.
- Caveats de producción: en navegador hay que importar `onnxruntime-web/webgpu` (1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`; la importación simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16.
- mxfp4 no ofrece datos de velocidad ni memoria en las condiciones de prueba y requiere hardware con soporte FP4.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las métricas de fidelidad sin ellos.
- No se dispone de datos de parámetros totales ni de longitud de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-tr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tr-en
