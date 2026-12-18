# Younicorn/distil-medium.en-ONNX

## Resumen

`Younicorn/distil-medium.en-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático de voz `distil-whisper/distil-medium.en`, publicado por el usuario Younicorn. Se trata de una destilación del Whisper medium de OpenAI orientada a inglés, empaquetada con múltiples precisiones (fp16, q8 y q4f16) en un único repositorio de 2,8 GB para que cualquier programa de ONNX Runtime pueda cargarla directamente en Python, C++, C#, o en navegador mediante transformers.js.

El modelo resuelve la transcripción de audio a texto en inglés con un coste computacional reducido frente al Whisper medium original, gracias a la destilación y a las variantes cuantizadas. Su relevancia radica en que agrupa las precisiones listas para producción en un mismo repositorio y documenta métricas de calidad (WER en fleurs-en), velocidad y memoria medidas en una RTX 4070 Ti y un Intel i7-8700K, lo que facilita la elección de la variante adecuada según el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) destilado, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8 (int8 dinamico), q4f16 (pesos 4-bit con computo fp16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `distil-whisper/distil-medium.en` es una destilación del Whisper medium de OpenAI, que emplea la arquitectura encoder-decoder transformer característica de Whisper para transcripción de audio. La destilación reduce el número de capas del decoder respecto al modelo original, manteniendo el encoder, lo que disminuye la latencia y el consumo de memoria a cambio de una ligera pérdida de precisión.

Esta versión concreta no ha sido reentrenada: es una exportación a ONNX del modelo base en tres precisiones. La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. No se dispone de información sobre el dataset de destilación, el número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés: transcripción de audio a texto.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, y en navegador mediante `onnxruntime-web` (WebGPU y WASM).
- Tres precisiones seleccionables según el compromiso calidad/velocidad/memoria: fp16 para GPU, q8 para CPU/WASM, q4f16 para GPU/WebGPU con menor huella.
- Soporte de WebGPU en navegador con `onnxruntime-web` 1.30 o posterior (importando `onnxruntime-web/webgpu`).
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: la variante q8 (590 MB, 892 MB de memoria) permite transcribir en CPU con 3,0x tiempo real, adecuada para portátiles sin GPU dedicada.
- Subtitulado de vídeo en pipelines de producción: la variante fp16 alcanza 70,8x tiempo real en GPU, lo que permite procesar horas de audio en minutos dentro de un servidor con RTX 4070 Ti o superior.
- Transcripción en el navegador sin backend: las variantes q8 y q4f16 corren en WASM y WebGPU respectivamente, habilitando dictado o subtitulado en cliente sin enviar audio a un servidor.
- Integración en aplicaciones C# o C++ de escritorio: al ser grafos ONNX estándar, se cargan con ONNX Runtime sin dependencias de Python, útil para software de accesibilidad o grabación.
- Procesamiento por lotes de archivos de audio en servidores con GPU: q4f16 ofrece 73,9x tiempo real con 1.309 MB de memoria, adecuado para volúmenes altos donde la memoria es limitada.
- Evaluación comparativa de precisiones en un mismo repositorio: al incluir fp16, q8 y q4f16 con métricas medidas, facilita pruebas de calidad frente a coste antes de fijar una variante en producción.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se mide como WER (%) en fleurs-en (menor es mejor); la fidelidad es la similitud coseno frente al grafo float32.

| Precision | Tamano | Ejecuta en | WER fleurs-en (%) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.168 MB | GPU, CPU, WebGPU, WASM | 8,00 | 70,8x tiempo real (GPU) | 1.825 MB |
| q8 | 590 MB | CPU, WASM | 8,40 | 3,0x tiempo real | 892 MB |
| q4f16 | 490 MB | GPU, CPU, WebGPU, WASM | 7,79 | 73,9x tiempo real (GPU) | 1.309 MB |

Nota: la model card indica que la memoria corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM/memoria estimada: 1.825 MB para fp16, 1.309 MB para q4f16 y 892 MB para q8 en carga ligera.
- GPU recomendadas: el autor midió en RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~2 GB de VRAM libre puede ejecutar fp16 o q4f16.
- Cabe en GPU de consumo: sí, en tarjetas con 2 GB o más de VRAM para fp16/q4f16; q8 está pensado para CPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU y WASM, transformers.js en navegador.
- Latencia y throughput: 70,8x tiempo real en GPU con fp16, 73,9x con q4f16, y 3,0x en CPU con q8 (medido en i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER fleurs-en | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distil-medium.en-ONNX (q4f16) | no disponible | no disponible | 7,79 | MIT | ONNX |
| distil-whisper/distil-medium.en (base) | no disponible | no disponible | no disponible | MIT | safetensors |
| Whisper medium (OpenAI) | no disponible | no disponible | no disponible | MIT | safetensors |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a la licencia y al formato de pesos.

## Limitaciones y advertencias

- Solo soporta inglés; no está destinado a otros idiomas.
- Al ser una destilación, puede presentar mayor tasa de errores que Whisper medium original en audio ruidoso o con acentos marcados.
- La variante q8 solo está indicada para CPU y WASM; no se documenta su uso en GPU.
- En navegador, la variante fp16 con el proveedor WebGPU antiguo (importación simple de `onnxruntime-web`) puede dar salidas incorrectas; es necesario `onnxruntime-web` 1.30+ con `onnxruntime-web/webgpu`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno declarada.
- El repositorio tiene pocas descargas (68) y ningún like; no hay validación comunitaria extensa.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-medium.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-medium.en
