# Younicorn/barthez-orangesum-abstract-ONNX

## Resumen

`barthez-orangesum-abstract-ONNX` es una exportación a formato ONNX del modelo `moussaKam/barthez-orangesum-abstract`, un modelo BART/mBART preentrenado en francés y afinado para la tarea de resumen abstractivo de artículos científicos (conjunto de datos OrangeSum). Lo publica el usuario Younicorn y su aportación principal no es un modelo nuevo, sino un paquete de grafos ONNX en varias precisiones (fp16, int16, int8, q8 y una cuantización dinámica propietaria `yd-q8mf16`) que permite ejecutar el mismo modelo base con ONNX Runtime en CPU, GPU, NPU, WebGPU y WASM.

La relevancia de esta ficha es práctica: unifica en un solo repositorio todas las precisiones del modelo base con pesos externos `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente, incluido el navegador con onnxruntime-web 1.30 o superior. El repositorio ocupa 6,9 GB, las descargas registradas son 134 y la licencia heredada del modelo base es Apache 2.0.

El modelo está orientado exclusivamente al idioma francés y a la tarea de summarization. No se dispone de información sobre parámetros totales o longitud de contexto del modelo base en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART/mBART (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8,4 bits de media, cómputo fp16), int16 (A16W8), int8 estático (W8A8), q8 dinámico |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones disponibles en el repositorio, según la model card (medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precisión | Tamaño | Ejecuta en | Calidad (ROUGE-L OrangeSum) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 433 MB | GPU, CPU, WebGPU, WASM | 22,83 % | 1,000 | 38,2 ejecuciones/s (GPU) | 783 MB |
| `yd-q8mf16` | 261 MB | GPU, CPU, WebGPU, WASM | 23,06 % | 1,000 | 35,5 ejecuciones/s (GPU) | 703 MB |
| `int16` | 354 MB | NPU, CPU, WebNN, WASM | no disponible | 1,000 | no disponible | no disponible |
| `int8` | 354 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,986 | 25,8 ejecuciones/s (CPU) | 675 MB |
| `q8` | 232 MB | CPU, WASM | 24,59 % | 0,996 | 4,3 ejecuciones/s | 312 MB |

## Arquitectura y entrenamiento

El modelo subyacente es `moussaKam/barthez-orangesum-abstract`, un BART/mBART ajustado para resumen abstractivo en francés sobre el corpus OrangeSum. La model card de esta exportación no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO; esos datos corresponden al modelo base y no están incluidos en la información disponible.

La innovación técnica de este repositorio es el empaquetado ONNX multi-precisión: grafos separados por componente y precisión con pesos externos, más una cuantización dinámica propia llamada Youni Dynamic (`yd-q8mf16`), de 8,4 bits de media con cómputo en fp16, que mantiene fidelidad 1,000 respecto a fp32 y ofrece 35,5 ejecuciones/s en GPU con solo 261 MB. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio. Los grafos fp32 de referencia no se publican.

## Capacidades

- Generación de resumen abstractivo en francés (tarea principal, pipeline `summarization`).
- Resumen de artículos científicos, ámbito original del ajuste OrangeSum.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Ejecución en NPU y WebNN en las precisiones int16 e int8.
- Soporte de cuantización dinámica de 8 bits con fidelidad prácticamente idéntica a fp32.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento ni multilingüismo más allá del francés.

## Casos de uso

- Resumen de artículos científicos en francés: el modelo está ajustado específicamente sobre OrangeSum, por lo que puede condensar abstracts y textos académicos en francés con una calidad medida de ROUGE-L entre 22,83 % y 24,59 % según la precisión elegida.
- Procesamiento por lotes en servidores sin GPU: la variante `q8` (232 MB, 312 MB de memoria, 4,3 ejecuciones/s en CPU) permite resumir documentos en infraestructura CPU-only con un consumo de memoria muy bajo.
- Inferencia en navegador: con onnxruntime-web 1.30 o superior y `executionProviders: ["webgpu"]`, la variante `fp16` o `yd-q8mf16` permite resumir texto en el cliente sin enviar datos a un servidor, útil para aplicaciones web de privacidad.
- Servicio de resumen con baja latencia en GPU: `fp16` alcanza 38,2 ejecuciones/s y `yd-q8mf16` 35,5 ejecuciones/s en una RTX 4070 Ti, adecuado para APIs de resumen en tiempo casi real.
- Despliegue en dispositivos con NPU: las variantes `int16` e `int8` están pensadas para NPU y WebNN, lo que permite integrar el resumen en portátiles y equipos de borde compatibles.
- Integración en pipelines C++ o C#: al ser grafos ONNX estándar con pesos externos, se pueden cargar desde aplicaciones nativas sin dependencias de Python, por ejemplo en herramientas de escritorio de gestión documental.
- Resumen de contenido editorial francófono: para medios o plataformas con contenido en francés, el modelo puede generar resúmenes automáticos de noticias o entradas largas con una huella de memoria inferior a 800 MB.

## Benchmarks y rendimiento

Los únicos datos de calidad publicados en la información disponible son los ROUGE-L sobre OrangeSum para tres precisiones, junto con la fidelidad coseno frente al grafo fp32 y las métricas de velocidad y memoria:

| Precisión | ROUGE-L OrangeSum | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 22,83 % | 1,000 | 38,2 ejecuciones/s (GPU) | 783 MB |
| `yd-q8mf16` | 23,06 % | 1,000 | 35,5 ejecuciones/s (GPU) | 703 MB |
| `q8` | 24,59 % | 0,996 | 4,3 ejecuciones/s (CPU) | 312 MB |
| `int8` | no disponible | 0,986 | 25,8 ejecuciones/s (CPU) | 675 MB |
| `int16` | no disponible | 1,000 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las precisiones (783 MB en `fp16`, 703 MB en `yd-q8mf16`, 675 MB en `int8`, 312 MB en `q8`) según las mediciones del autor con carga ligera.
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti de 12 GB; cualquier GPU consumer moderna con soporte CUDA debería ser suficiente dado el reducido consumo de memoria.
- Cabe en GPU consumer: sí, con holgura; el modelo ocupa menos de 1 GB de memoria en las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior (WebGPU y WASM), TensorRT, WebNN. No se documentan despliegues con vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: 38,2 ejecuciones/s en GPU (`fp16`), 35,5 ejecuciones/s en GPU (`yd-q8mf16`), 25,8 ejecuciones/s en CPU (`int8`) y 4,3 ejecuciones/s en CPU (`q8`). Cada ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas.
- Nota: con lotes mayores o el pool de memoria por defecto de ONNX Runtime, el consumo de memoria aumenta respecto a las cifras indicadas.

## Comparativa con modelos similares

| Modelo | Precisión / tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Younicorn/barthez-orangesum-abstract-ONNX` | 232–433 MB según precisión | francés | Apache 2.0 | ONNX multi-precisión en HF |
| `moussaKam/barthez-orangesum-abstract` | no disponible | francés | Apache 2.0 | Modelo base en HF (pesos PyTorch) |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de resumen en francés; no disponible.

## Limitaciones y advertencias

- El modelo solo está entrenado y validado para francés; no se documenta soporte de otros idiomas.
- Está especializado en resumen abstractivo de textos académicos (OrangeSum); su rendimiento en otros dominios o géneros no está medido.
- No se publican los grafos fp32 de referencia, por lo que la reproducibilidad exacta frente al original no es verificable directamente.
- Riesgo de alucinación inherente a los modelos generativos de resumen abstractivo, no cuantificado en la información disponible.
- En navegador, la importación simple de `onnxruntime-web` usa el proveedor WebGPU antiguo: las capas de 8 bits (`yd-q8mf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. Es obligatorio importar `onnxruntime-web/webgpu` (1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`.
- La cuantización `yd-q8mf16` es una técnica propietaria del autor sin documentación técnica detallada; su portabilidad fuera de ONNX Runtime no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribución correspondientes.
- El repositorio ocupa 6,9 GB por contener todas las precisiones; en despliegue solo se carga una precisión a la vez.
- No hay datos sobre sesgos del modelo base en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-ONNX
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
