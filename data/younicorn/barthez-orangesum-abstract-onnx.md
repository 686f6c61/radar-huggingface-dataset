# Younicorn/barthez-orangesum-abstract-ONNX

## Resumen

`Younicorn/barthez-orangesum-abstract-ONNX` es la exportación a formato ONNX del modelo `moussaKam/barthez-orangesum-abstract`, un modelo BART/mBART especializado en resumen abstractivo de textos en francés, originalmente entrenado sobre el corpus OrangeSum. El repositorio, publicado por el usuario Younicorn, reúne en un único lugar varias precisiones de cuantización (fp16, int16, int8, q8 y una variante propia denominada `yd-q8mf16`) para su uso directo con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.

Su relevancia práctica radica en que permite ejecutar un modelo de resumen en francés en entornos sin GPU dedicada, en el navegador o en dispositivos con NPU, con tamaños que van de 218 MB (`q8`) a 699 MB (`int16`/`int8`), manteniendo una calidad de resumen medida en ROUGE-L entre el 22,83 % y el 24,59 % sobre el conjunto OrangeSum. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART / mBART (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8,4 bits de media, cómputo fp16), int16 (A16W8), int8 estático (W8A8), q8 dinámico (int8 en pesos y activaciones) |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `moussaKam/barthez-orangesum-abstract`, un BART/mBART ajustado para resumen abstractivo en francés sobre el corpus OrangeSum. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de este repositorio es la exportación a ONNX de todos los componentes del modelo en varias precisiones, con pesos externos adyacentes (`*.onnx_data`). Las variantes incluidas son: `fp16` (pesos y cómputo en float16), `yd-q8mf16` (denominada Youni Dynamic, 8,4 bits de media con cómputo en float16), `int16` (activaciones int16 y pesos int8, A16W8), `int8` (cuantización estática W8A8) y `q8` (cuantización dinámica int8 en pesos y activaciones). Los grafos en float32 se usan como referencia para medir fidelidad, pero no se publican. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Generación de resúmenes abstractivos en francés a partir de textos de entrada.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de ejecución en GPU (CUDA), CPU, NPU y WebNN según la precisión elegida.
- Compatibilidad con navegador mediante `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Resumen de artículos de prensa en francés: el modelo está entrenado específicamente sobre el corpus OrangeSum, por lo que es adecuado para condensar noticias y textos periodísticos en francés con un pipeline de summarization estándar de transformers u ONNX Runtime.
- Procesamiento en el navegador: las variantes `q8` (218 MB) y `yd-q8mf16` (261 MB) permiten resumir textos localmente en el cliente con `onnxruntime-web` y WebGPU o WASM, sin enviar datos a un servidor.
- Despliegue en dispositivos con NPU: las variantes `int16` e `int8` están pensadas para NPU, TensorRT, WebNN y WASM, lo que facilita la inferencia en hardware de borde.
- Servicio de resumen en CPU: la variante `q8` alcanza 21,3 runs/s en CPU (Intel i7-8700K con ONNX Runtime 1.29) con 248 MB de memoria, adecuada para servicios de bajo coste sin GPU.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, pueden cargarse directamente desde programas C# o C++ sin dependencias de Python.
- Resumen por lotes en GPU de consumo: la variante `fp16` (433 MB, 38,2 runs/s en RTX 4070 Ti) permite procesar volúmenes moderados de documentos en francés en una GPU de 12 GB.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card, medidos con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, son los siguientes:

| Precisión | Tamaño | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 433 MB | ROUGE-L 22,83 % (OrangeSum) | 38,2 runs/s (GPU) | 783 MB |
| yd-q8mf16 | 261 MB | ROUGE-L 23,06 % (OrangeSum) | 35,5 runs/s (GPU) | 703 MB |
| int16 | 699 MB | Fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 699 MB | Fidelidad a float32: 0,836 | 15,6 runs/s (CPU) | 745 MB |
| q8 | 218 MB | ROUGE-L 24,59 % (OrangeSum) | 21,3 runs/s | 248 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). Un "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM específica; la memoria de proceso en carga ligera va de 248 MB (`q8`) a 783 MB (`fp16`).
- GPU recomendadas: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; las variantes `fp16` y `yd-q8mf16` son las indicadas para GPU.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo moderna, dado que el mayor consumo medido es de 783 MB.
- CPU: las variantes `q8`, `int8` y `int16` están orientadas a CPU; `q8` alcanza 21,3 runs/s y `int8` 15,6 runs/s en un Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, `onnxruntime-web` (WebGPU y WASM, versión 1.30 o superior), WebNN, NPU y TensorRT.
- Latencia y throughput: 38,2 runs/s (`fp16`, GPU), 35,5 runs/s (`yd-q8mf16`, GPU), 21,3 runs/s (`q8`, CPU) y 15,6 runs/s (`int8`, CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/barthez-orangesum-abstract-ONNX | no disponible | no disponible | ROUGE-L 22,83–24,59 % (OrangeSum) | Apache 2.0 | ONNX, múltiples precisiones |
| moussaKam/barthez-orangesum-abstract | no disponible | no disponible | no disponible en la información | Apache 2.0 | Transformers (modelo original) |
| Otros modelos de resumen en francés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `moussaKam/barthez-orangesum-abstract`, del que este repositorio es una exportación cuantizada a ONNX. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado para francés; no se garantiza su funcionamiento en otros idiomas.
- Es un modelo específico de resumen abstractivo sobre el dominio de OrangeSum; su rendimiento fuera de ese dominio (textos técnicos, legales, conversacionales) no está documentado.
- Riesgo de alucinación inherente a los modelos generativos de resumen: puede introducir información no presente en el texto original.
- La variante `int8` presenta una fidelidad de 0,836 frente a float32, inferior a la de `int16` (1,000), por lo que puede degradar la calidad de las salidas.
- En navegador, la importación estándar de `onnxruntime-web` usa un proveedor WebGPU antiguo en el que las capas de 8 bits (`yd-q8mf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad a partir del repositorio.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/barthez-orangesum-abstract-ONNX
- Modelo base: https://huggingface.co/moussaKam/barthez-orangesum-abstract
