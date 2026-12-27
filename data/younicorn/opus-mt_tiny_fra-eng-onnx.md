# Younicorn/opus-mt_tiny_fra-eng-ONNX

## Resumen

`Younicorn/opus-mt_tiny_fra-eng-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt_tiny_fra-eng`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (proyecto OPUS). El modelo realiza traducción francés a inglés y se distribuye en un único repositorio con todas las precisiones (fp32, fp16, int16, int8, q8, q4 y mxfp4), lo que permite ejecutarlo en GPU, CPU, NPU, WebGPU y WASM sin dependencias de PyTorch.

La relevancia de esta conversión reside en la portabilidad y en la reducción de huella: la variante `q8` ocupa 34 MB con un consumo de 54 MB y alcanza 121.0 runs/s en CPU, mientras que `fp16` ocupa 68 MB y logra 81.6 runs/s en GPU sobre una RTX 4070 Ti. Al ser una arquitectura Marian de tamaño pequeño, el modelo está pensado para despliegues en navegador, dispositivos con recursos limitados y pipelines de traducción de baja latencia, no para traducción de altísima calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q4 (4 bits, computo fp32), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt_tiny_fra-eng`, un modelo de traducción neuronal de la familia Marian, que usa una arquitectura transformer encoder-decoder originalmente derivada de OpenNMT y entrenada por el proyecto OPUS sobre corpus paralelos multilingües. La conversión de Younicorn exporta los grafos a ONNX manteniendo separados los componentes (encoder y decoder, o decoder fusionado) junto con sus pesos externos, en las precisiones indicadas.

No se dispone de información en la documentación proporcionada sobre el número exacto de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. La model card únicamente documenta el proceso de cuantización y los datos medidos de fidelidad, tamaño, velocidad y memoria respecto al grafo fp32 de referencia.

## Capacidades

- Traducción de texto de francés a inglés.
- Inferencia en múltiples backends: ONNX Runtime en Python, C++, C#, WebGPU (onnxruntime-web 1.30 o later), WASM, NPU, TensorRT y WebNN según la precisión.
- Fidelidad numérica verificada frente a fp32: 1.000 en fp16 e int16, 0.997 en int8, 0.995 en q8, 0.951 en q4 y 0.946 en mxfp4.
- Ejecución con pesos MXFP4 para GPUs con soporte nativo de FP4.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Traducción en navegador: la variante `fp16` o `q8` puede cargarse con onnxruntime-web (WebGPU o WASM) para traducir texto francés a inglés íntegramente en cliente, sin enviar datos a un servidor, lo que resulta útil para formularios, chats o interfaces con requisitos de privacidad.
- Servicio de traducción de baja latencia en CPU: con `q8` (34 MB, 121.0 runs/s y 54 MB de memoria) se puede desplegar en un contenedor ligero sobre hardware commodity para traducir mensajes cortos en tiempo casi real.
- Preprocesado en pipelines de datos: traducción masiva de corpus franceses a inglés antes de alimentar modelos de búsqueda, clasificación o análisis de texto, aprovechando que el modelo se procesa por lotes en ONNX Runtime.
- Traducción en dispositivos embebidos o NPU: las variantes `int16` e `int8` están diseñadas para NPU y WebNN, lo que permite integrar traducción básica en asistentes de voz, HUD o dispositivos IoT con memoria reducida.
- Normalización multilingüe de contenido: conversión de comentarios, reseñas o titulares franceses a inglés para sistemas de moderación o análisis de sentimiento que operan en un único idioma.
- Prototipado y evaluación de pipelines de traducción: la disponibilidad de varias precisiones en un mismo repositorio permite comparar calidad y rendimiento en el mismo hardware antes de apostar por un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta únicamente métricas de fidelidad y rendimiento del runtime, medidas sobre NVIDIA RTX 4070 Ti (12 GB), Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 78.3 runs/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1.000 | 81.6 runs/s (GPU) | 329 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.997 | 87.8 runs/s (CPU) | 135 MB |
| q8 | 34 MB | CPU, WASM | 0.995 | 121.0 runs/s | 54 MB |
| q4 | 76 MB | CPU, WASM | 0.951 | 73.7 runs/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0.946 | no disponible | no disponible |

Nota: una run corresponde a una llamada de cada componente sobre entradas grabadas; la memoria se mide con carga ligera.

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeño; en `fp16` ocupa 68 MB de pesos y alrededor de 329 MB de memoria de proceso según medición, por lo que cabe en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA), incluidas RTX 4090, RTX 4070 Ti (utilizada en las mediciones), A100, H100 y GPUs de gama media; el modelo no requiere aceleradores de gran capacidad.
- Consumer GPU: sí, cabe holgadamente en cualquier GPU de consumo actual; como referencia, en una RTX 4070 Ti alcanza 78.3 runs/s en fp32 y 81.6 runs/s en fp16.
- CPU: la variante `q8` alcanza 121.0 runs/s en un Intel i7-8700K con 54 MB de memoria, lo que la hace apta para portátiles y mini-pcs.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, versión 1.30 o posterior), TensorRT para `int8` y `mxfp4`, WebNN para `int16` e `int8`, y entornos NPU compatibles. No se documentan paquetes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: únicamente los valores de la tabla anterior; no se publica latencia por token ni throughput en términos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_fra-eng-ONNX | Marian (ONNX, multi-precision) | no disponible | no disponible | fr, en | apache-2.0 | Hugging Face, 89 descargas |
| Helsinki-NLP/opus-mt_tiny_fra-eng | Marian (PyTorch) | no disponible | no disponible | fr, en | apache-2.0 | Hugging Face |
| Otros modelos de traduccion fr-en | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La conversión de Younicorn añade formatos ONNX y cuantizaciones (fp16, int8, q8, q4, mxfp4, int16) que no están presentes en el modelo base, lo que facilita el despliegue fuera de entornos PyTorch.

## Limitaciones y advertencias

- Es un modelo de tipo tiny; la calidad de traducción será inferior a la de modelos Marian más grandes, NLLB o modelos de traducción comerciales.
- Solo soporta el par de idiomas fr-en; no cubre otros idiomas ni dominios especializados sin adaptación.
- No se documentan sesgos, pero al entrenarse sobre corpus OPUS puede heredar sesgos presentes en los datos de origen.
- Riesgo de alucinación: al ser un modelo de traducción, pueden aparecer omisiones, fusiones o alteraciones de contenido en entradas largas o ruidosas; no se especifica la longitud máxima de contexto soportada.
- La variante `mxfp4` requiere hardware con soporte de FP4; en ONNX Runtime 1.29 no hay kernel de cómputo FP4, por lo que su calidad se midió decodificando los pesos a fp16 y no hay datos de velocidad o memoria.
- En navegador, usar `onnxruntime-web/webgpu` (1.30 o posterior) con `executionProviders: ["webgpu"]`; el import básico `onnxruntime-web` usa una implementación WebGPU antigua que produce salidas incorrectas en algunos grafos `fp16`.
- Licencia apache-2.0 heredada del modelo base; permite uso comercial, pero el usuario debe conservar los avisos de licencia correspondientes.
- No hay datos de benchmarks en la documentación para valorar calidad de traducción frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
- onnxruntime-web (repositorio de Microsoft): no disponible en la información proporcionada
