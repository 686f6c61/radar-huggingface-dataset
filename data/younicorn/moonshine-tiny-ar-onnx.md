# Younicorn/moonshine-tiny-ar-ONNX

## Resumen

`moonshine-tiny-ar-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-tiny-ar`, que a su vez deriva de la familia Moonshine de Moonshine AI. El repositorio, publicado por el usuario Younicorn, reúne en un único paquete todas las precisiones de cuantización del modelo (fp32, fp16, int16, q4 y q8) junto con sus pesos externos, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo está orientado a la transcripción de audio en árabe y su interés práctico radica en que permite ejecutar ASR en entornos muy restringidos: desde GPU de consumo hasta CPU, WebGPU, WASM y NPU, con grafos de entre 28 MB y 109 MB según la precisión. La model card documenta métricas de fidelidad frente al grafo fp32 de referencia, velocidad y memoria medida en una RTX 4070 Ti y un Intel i7-8700K.

No se dispone de información sobre la arquitectura interna, el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Moonshine, orientado a ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q4 (pesos de 4 bits con cómputo fp32), q8 (int8 dinámico) |
| Idiomas soportados | árabe (según el sufijo `ar` del modelo base; no se detalla más) |
| Licencia | other (`base-model-licence`, heredada de `UsefulSensors/moonshine-tiny-ar`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39.9 runs/s (GPU) | 389 MB |
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 43.2 runs/s (GPU) | 443 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q4 | 56 MB | CPU, WASM | 0.978 | 17.9 runs/s | 106 MB |
| q8 | 28 MB | CPU, WASM | 0.955 | 6.6 runs/s | 80 MB |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de parámetros, capas, mecanismo de atención, volumen de datos de entrenamiento ni si hubo ajuste fino con RLHF o DPO. El único dato estructural disponible es que se trata de un modelo de la familia Moonshine especializado en reconocimiento automático de voz y adaptado al árabe (`moonshine-tiny-ar`).

La aportación técnica del repositorio es la exportación a ONNX con múltiples precisiones y la publicación de métricas de fidelidad frente al grafo fp32 de referencia, medida como similitud coseno sobre entradas reales. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Existe una restricción concreta: la precisión `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`. Una ejecución («run») se define como una llamada a todos los componentes del modelo sobre entradas grabadas.

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe, según el modelo base `moonshine-tiny-ar`.
- Inferencia en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Ejecución en GPU (CUDA) y CPU con las mismas grafos, seleccionando la precisión adecuada.
- Cuantización configurable con compromiso calidad/velocidad/memoria documentado (fidelidad coseno de 0.955 a 1.000).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en dispositivos de borde: con la precisión `q8` (28 MB y 80 MB de memoria) el modelo cabe en dispositivos con recursos muy limitados y puede transcribir audio en árabe sin conexión a un servidor.
- Aplicaciones web en el navegador: las variantes `fp16` y `fp32` se ejecutan sobre WebGPU y WASM, lo que permite integrar transcripción de voz en el cliente sin backend propio.
- Procesamiento por lotes en CPU: la variante `q4` (17.9 runs/s, 106 MB) es adecuada para pipelines de transcripción masiva en servidores sin GPU.
- Integración en aplicaciones de escritorio o móviles: al distribuir grafos ONNX con pesos externos, puede embeberse en programas C++, C# o Python sin dependencias de frameworks de deep learning pesados.
- Aceleración en NPU: la variante `int16` (A16W8) está pensada para NPU y WebNN, útil en plataformas con aceleradores dedicados.
- Subtitulado o dictado en árabe en tiempo real: con 39.9 runs/s en GPU (RTX 4070 Ti) y fidelidad 1.000 en `fp16`, es viable para transcripción de baja latencia en un servidor modesto.
- Evaluación y benchmarking de despliegue: al publicar el grafo fp32 de referencia y métricas de fidelidad, el repositorio sirve para comparar backends y precisiones en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas son las de la tabla de precisiones: fidelidad coseno frente a fp32, velocidad en runs/s y memoria del proceso, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM/memoria estimada: entre 80 MB (`q8`) y 443 MB (`fp32`) según la precisión, medidos como memoria del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió con una RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos ~0.5 GB de VRAM libre debería ser suficiente para las variantes fp16/fp32.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna; las variantes q4/q8 están pensadas para CPU.
- CPU: las variantes `q4`, `q8` e `int16` están orientadas a CPU, WASM, WebNN y NPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y WebNN.
- Rendimiento medido: 43.2 runs/s (fp32, GPU), 39.9 runs/s (fp16, GPU), 17.9 runs/s (q4, CPU), 6.6 runs/s (q8, CPU). No se midió velocidad para `int16`.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar este modelo con alternativas concretas (no hay cifras de parámetros, WER ni contexto de los modelos comparables).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-ar-ONNX | no disponible | no disponible | fidelidad coseno 0.955–1.000 frente a fp32; 6.6–43.2 runs/s | other (base-model-licence) | Hugging Face, ONNX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluación de sesgo en la información disponible.
- Riesgo de alucinación: no evaluado; al ser un modelo ASR, el riesgo se traduce en transcripciones incorrectas, especialmente con audio ruidoso o acentos no representados.
- Cobertura de idiomas: solo se indica árabe por el sufijo del modelo base; no se detalla variante dialectal ni calidad por registro.
- Licencia: `other` (`base-model-licence`), heredada de `UsefulSensors/moonshine-tiny-ar`; las condiciones para uso comercial deben consultarse en el enlace de licencia del modelo base, no están detalladas aquí.
- Restricción técnica: `int16` no incluye `decoder_with_past_model`; hay que usar el de `fp16`.
- Las métricas de memoria corresponden a carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene 34 descargas y 0 likes, por lo que no hay validación comunitaria amplia del artefacto.
- No se indica pipeline ni etiquetas de tarea en Hugging Face, lo que dificulta el descubrimiento automático.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ar-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-tiny-ar
