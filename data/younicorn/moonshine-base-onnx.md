# Younicorn/moonshine-base-ONNX

## Resumen

`Younicorn/moonshine-base-ONNX` es el paquete de grafos ONNX cuantizados del modelo de reconocimiento automático del habla `moonshine-base`, desarrollado originalmente por UsefulSensors y redistribuido por el usuario Younicorn. El modelo resuelve la transcripción de audio a texto en inglés mediante una arquitectura encoder-decoder de tipo transformer optimizada para audio de longitud variable, lo que le permite procesar grabaciones sin necesidad de rellenarlas hasta una ventana fija.

La relevancia de esta versión concreta radica en que agrupa en un único repositorio cuatro precisiones distintas (`fp32`, `fp16`, `int16` y `yd-q4mf16`), todas cargables directamente desde cualquier runtime de ONNX (Python, C++, C#, transformers.js), incluyendo navegador mediante WebGPU y WASM. La variante `yd-q4mf16` ocupa solo 85 MB, mantiene una fidelidad de 0,988 frente al grafo float32 y reduce el WER en fleurs-en de 15,23 % a 8,54 % según las mediciones del autor.

El repositorio pesa 1,4 GB y se publica bajo licencia MIT, lo que facilita su integración en aplicaciones de transcripción en producción, en dispositivos de borde o en el propio navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de tipo transformer para reconocimiento automático del habla (modelo base `moonshine-base`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), yd-q4mf16 (Youni Dynamic, 4,85 bits de media, computo en float16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `moonshine-base`, un sistema encoder-decoder diseñado específicamente para transcripción de voz con audio de duración variable, evitando el relleno a ventanas fijas que emplean otros modelos ASR. El repositorio redistribuido no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO; esa información corresponde al modelo base `UsefulSensors/moonshine-base`, cuyos detalles no están disponibles en la información proporcionada.

La innovación técnica de este repositorio es la cuantización dinámica propia del autor, denominada `yd-q4mf16` (Youni Dynamic), que opera con una media de 4,85 bits por peso y cómputo en float16, y que según las mediciones del autor mejora el WER en fleurs-en respecto al grafo float32 (8,54 % frente a 15,23 %). También se publica la variante `int16` con activaciones entero de 16 bits y pesos de 8 bits (A16W8), orientada a NPU, CPU, WebNN y WASM. Las variantes que perdían calidad o no aportaban mejora fueron eliminadas según la model card. El grafo float32 se incluye como referencia.

## Capacidades

- Reconocimiento automático del habla en inglés: transcripción de audio a texto mediante pipeline `automatic-speech-recognition`.
- Procesamiento de audio de longitud variable gracias al diseño encoder-decoder de Moonshine, sin relleno obligatorio a ventanas fijas.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Ejecución en GPU CUDA, CPU, NPU (en el caso de `int16`), WebGPU y WebNN según la precisión.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Multilingüismo limitado al inglés, único idioma declarado.

## Casos de uso

- Transcripción en el navegador sin servidor: cargando la variante `yd-q4mf16` (85 MB) con onnxruntime-web 1.30 y el proveedor WebGPU, se puede transcribir audio directamente en el cliente sin enviar datos a ningún backend, útil para aplicaciones de notas de voz o dictado con requisitos de privacidad.
- Subtitulado de vídeo en tiempo casi real: con 19,5 veces tiempo real en GPU según las mediciones del autor, es viable generar subtítulos para grabaciones de discursos, entrevistas o clases en pipelines de postproducción.
- Transcripción offline en dispositivos de borde: la variante `int16` (114 MB, A16W8) está pensada para NPU y CPU, adecuada para Raspberry Pi, móviles o dispositivos con NPU que no dispongan de GPU con CUDA.
- Integración en aplicaciones de escritorio en C# o C++: el paquete publica los grafos ONNX directamente, por lo que herramientas de escritorio con ONNX Runtime nativo pueden incrustar transcripción sin dependencias de Python.
- Servicio de transcripción de bajo coste en CPU: las variantes `fp16` (124 MB, 607 MB de memoria según el autor) o `int16` permiten desplegar servicios de transcripción en servidores sin GPU cuando las cargas no requieren baja latencia estricta.
- Procesamiento por lotes de archivos de audio en investigación: la variante `yd-q4mf16` con fidelidad 0,988 respecto a float32 permite generar transcripciones masivas de corpus en inglés con menor huella de memoria (437 MB medidos) y mejor WER que el grafo fp32 según las cifras del autor.
- Evaluación de cuantizaciones en pipelines ASR: al incluir fp32, fp16, int16 y yd-q4mf16 en un mismo repositorio, resulta útil para comparar fidelidad, tamaño y rendimiento en condiciones controladas.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad (WER fleurs-en) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | 15,23 % | referencia | 21,4x tiempo real (GPU) | 871 MB |
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 15,23 % | 1,000 | 19,0x tiempo real (GPU) | 607 MB |
| int16 | 114 MB | NPU, CPU, WebNN, WASM | no disponible | 1,000 | no disponible | no disponible |
| yd-q4mf16 | 85 MB | GPU, CPU, WebGPU, WASM | 8,54 % | 0,988 | 19,5x tiempo real (GPU) | 437 MB |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico). Los campos vacíos en la tabla original corresponden a precisiones no medidas en sus propias condiciones. No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el grafo `fp32` consume 871 MB de memoria de proceso en carga ligera según el autor; `fp16` baja a 607 MB y `yd-q4mf16` a 437 MB. Con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; el autor validó en una RTX 4070 Ti de 12 GB. El tamaño del modelo (entre 85 y 247 MB de pesos) permite ejecutarlo en GPUs de gama media y en GPUs integradas compatibles con WebGPU.
- Cabe en GPU de consumo: sí, con holgura, incluidas RTX 3060, RTX 4090 y GPUs integradas compatibles con WebGPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y C; onnxruntime-web 1.30 o superior para navegador (WebGPU y WASM, con importación `onnxruntime-web/webgpu` para el proveedor WebGPU actualizado); WebNN para la variante `int16` en NPU.
- Latencia y throughput: 21,4x tiempo real (fp32), 19,0x (fp16) y 19,5x (yd-q4mf16) en GPU según el autor. No hay mediciones publicadas de latencia en CPU ni de la variante `int16`.

## Comparativa con modelos similares

| Modelo | Tipo | Precisiones empaquetadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/moonshine-base-ONNX | ONNX cuantizado (fp32, fp16, int16, yd-q4mf16) | 4 variantes en un repo | MIT | Hugging Face, 114 descargas |
| UsefulSensors/moonshine-base | Modelo base original (formato nativo) | No aplica | MIT | Hugging Face |
| Whisper-base / whisper-small | ASR encoder-decoder | Cuantizaciones GGUF y ONNX en múltiples repos | MIT | Amplia, ecosistema muy maduro |
| moonshine-tiny | ONNX publicado por el propio autor upstream | Varias | MIT | Hugging Face |

No se dispone de datos comparativos de benchmarks entre este paquete y Whisper u otros modelos ASR en la información proporcionada. La comparación se limita a características estructurales y de disponibilidad.

## Limitaciones y advertencias

- El modelo reconoce únicamente inglés; no se ha verificado su rendimiento en otros idiomas y las etiquetas de la model card indican que el upstream puede haber evolucionado hacia un modelo base distinto (`UsefulSensors/moonshine-base` frente a `moonshine-ai/moonshine-base` referenciado en los tags), lo que conviene verificar.
- El WER en fleurs-en (15,23 % en fp32, 8,54 % en yd-q4mf16) implica un margen de error considerable en transcripciones reales, especialmente con ruido de fondo o acentos.
- Los valores de calidad y velocidad provienen de mediciones del autor en un único hardware (RTX 4070 Ti e i7-8700K); pueden no extrapolarse a otros entornos.
- La variante `int16` no tiene mediciones publicadas de WER, velocidad ni memoria, por lo que su idoneidad en producción no está validada en la información disponible.
- En el navegador es obligatorio usar onnxruntime-web 1.30 o superior; la importación `onnxruntime-web` antigua no carga `yd-q4mf16` y produce salidas incorrectas con algunos grafos `fp16`.
- Los pesos están repartidos en archivos `*.onnx_data` externos: hay que descargarlos junto al grafo correspondiente.
- La licencia MIT se hereda del modelo base, por lo que conviene revisar los términos del modelo upstream si se usa comercialmente.
- No se han publicado datos de sesgos demográficos, sesgos lingüísticos ni tasas de alucinación específicas para esta redistribución.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ONNX
- Modelo base (moonshine-ai): https://huggingface.co/moonshine-ai/moonshine-base
- Modelo base (UsefulSensors): https://huggingface.co/UsefulSensors/moonshine-base
