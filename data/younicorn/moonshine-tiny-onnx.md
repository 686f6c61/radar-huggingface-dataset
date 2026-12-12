# Younicorn/moonshine-tiny-ONNX

## Resumen

Moonshine-tiny-ONNX es una distribución en formato ONNX del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-tiny, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del modelo base de Moonshine AI a grafos ONNX en varias precisiones (fp16, fp8, int16 y una cuantización propia denominada yd-q4sf16), pensada para ejecutarse directamente con ONNX Runtime en Python, C++, C#, WebGPU o transformers.js sin depender de frameworks de PyTorch.

El modelo base Moonshine-tiny es un sistema de transcripción de voz a texto de la familia Moonshine, diseñada específicamente para audio de duración variable y con una arquitectura más eficiente que Whisper en secuencias cortas. La conversión a ONNX busca facilitar el despliegue en entornos de producción heterogéneos: servidores con GPU, portátiles, navegadores y aceleradores NPU.

La relevancia de esta ficha radica en que el repositorio prioriza la portabilidad y la cuantización agresiva (hasta 4,5 bits de media en yd-q4sf16) manteniendo una calidad de transcripción medida en WER sobre fleurs-en (13,12 % en fp16, 15,52 % en yd-q4sf16). El repositorio ocupa 0,4 GB e incluye pesos externos junto a cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine-tiny, ASR encoder-decoder; detalles no especificados en la información proporcionada) |
| Parametros totales | no disponible (el modelo base moonshine-tiny es de escala "tiny"; no se indica cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits de media, cómputo fp16) |
| Idiomas soportados | no disponible (la model card solo reporta evaluación en fleurs-en, inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de identificarlo como UsefulSensors/moonshine-tiny, un sistema de reconocimiento del habla. No se especifican el número de capas, la dimensión oculta, el número de tokens de entrenamiento ni la composición del dataset. Tampoco se indica si hubo fases de RLHF, DPO o ajuste fino supervisado.

Lo que sí documenta la model card es el proceso de conversión y cuantización: se generan grafos ONNX por componente y precisión (`onnx/{component}_{precision}.onnx`), con pesos externos adyacentes. La variante `yd-q4sf16` (Youni Dynamic) aplica una cuantización dinámica de 4,5 bits de media manteniendo el cómputo en float16, y la variante `fp8` usa FP8 E4M3 tanto en pesos como en activaciones (W8A8). Las variantes que perdían calidad fueron descartadas y no se listan; los grafos float32 de referencia no se publican.

## Capacidades

- Transcripción de voz a texto (ASR) en inglés, con calidad medida sobre el conjunto fleurs-en.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, WebGPU y transformers.js.
- Despliegue en GPU (CUDA), CPU, WebAssembly y NPU según la precisión elegida.
- Cuantización configurable para equilibar tamaño, velocidad y fidelidad al modelo float32.
- No se documentan capacidades de traducción, diarización, detección de idioma, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción por lotes en servidores: usar la variante fp16 con ONNX Runtime y CUDA para procesar audio a 26,3 veces tiempo real, adecuado para pipelines de subtitulado o archivado de reuniones.
- Subtitulado en tiempo real en el navegador: la variante yd-q4sf16 puede ejecutarse en WebGPU o wasm, permitiendo transcripción local sin enviar audio a un servidor.
- Aplicaciones de escritorio multiplataforma: integrar los grafos ONNX en programas C++ o C# que ya usan ONNX Runtime, evitando dependencias de PyTorch.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) está pensada para aceleradores NPU con fidelidad 1.000 respecto a float32.
- Inferencia en GPU de gama media: con 445 MB de VRAM en fp16 cabe en tarjetas consumer como la RTX 4070 Ti usada en las mediciones, dejando margen para otros procesos.
- Prototipado rápido con transformers.js: cargar los grafos directamente en una aplicación web sin backend, útil para demos y herramientas internas.
- Sistemas embebidos o de bajo consumo: la variante yd-q4sf16 (81 MB) reduce el espacio en disco y la memoria, facilitando su inclusión en imágenes de contenedor pequeñas.

## Benchmarks y rendimiento

| Precisión | Tamaño | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 131 MB | WER fleurs-en 13,12 % | 26,3 x tiempo real | 445 MB |
| fp8 | 47 MB | fidelidad a float32 0,995 | no disponible | no disponible |
| int16 | 109 MB | fidelidad a float32 1,000 | no disponible | no disponible |
| yd-q4sf16 | 81 MB | WER fleurs-en 15,52 % | 27,4 x tiempo real | 369 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU. La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K porque el modelo es de ASR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada: 445 MB en fp16 y 369 MB en yd-q4sf16, según mediciones del autor.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16 y fp8; la RTX 4070 Ti (12 GB) es la referencia medida. Para fp8 se requiere hardware compatible con FP8 (por ejemplo, GPUs Hopper o Ada con soporte TensorRT).
- GPU consumer: sí cabe en tarjetas de gama media y baja con al menos 1 GB de VRAM libre; las cifras medidas confirman que una RTX 4070 Ti es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), WebGPU, WebAssembly, transformers.js y TensorRT para fp8.
- Latencia y throughput: 26,3 x tiempo real en fp16 y 27,4 x tiempo real en yd-q4sf16 sobre la GPU de referencia; no se proporcionan cifras para CPU, NPU ni fp8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| moonshine-tiny-ONNX (este) | no disponible | no disponible | MIT | ONNX | Conversión cuantizada de moonshine-tiny |
| UsefulSensors/moonshine-tiny | no disponible | no disponible | MIT | PyTorch/safetensors (no confirmado) | Modelo base original |
| Whisper tiny | ~39 M | 30 s de audio fijo | MIT | PyTorch, ONNX, GGML | Referencia habitual en ASR de bajo coste; no se dispone de comparación directa en la información proporcionada |

No se dispone de datos de benchmarks comparativos entre moonshine-tiny y Whisper tiny en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo se ha evaluado la transcripción en inglés (fleurs-en); no hay datos de otros idiomas ni de detección de idioma.
- El WER de 15,52 % en yd-q4sf16 es superior al 13,12 % de fp16, por lo que la cuantización agresiva degrada la calidad de transcripción.
- No se documentan sesgos del modelo base ni del proceso de cuantización; al ser un modelo ASR, puede heredar sesgos acústicos y léxicos del corpus de entrenamiento original.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, comportamiento típico de los sistemas ASR; no cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base UsefulSensors/moonshine-tiny por si impone condiciones adicionales.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad exacta de las métricas de fidelidad.
- No hay cifras de latencia ni VRAM para fp8, int16 ni CPU, lo que dificulta planificar despliegues en esos entornos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
