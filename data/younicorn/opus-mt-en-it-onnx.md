# Younicorn/opus-mt-en-it-ONNX

## Resumen

`Younicorn/opus-mt-en-it-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-it`, que traduce de inglés a italiano. Lo publica el usuario Younicorn con el objetivo de ofrecer todos los grafos de precisión en un único repositorio (`onnx/{componente}_{precisión}.onnx`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente. El modelo base es un Marian de Helsinki-NLP para la dirección en→it, y esta versión mantiene la licencia Apache 2.0 heredada.

El interés de la publicación radica en la variedad de formatos de cuantización: fp16, fp8, int16, int8, q8 dinámico, mxfp4 y una cuantización propia llamada `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con cómputo fp16). El autor añade medidas de fidelidad (similitud coseno frente al grafo float32), tamaño, velocidad y memoria en una RTX 4070 Ti de 12 GB con ONNX Runtime 1.29, lo que permite elegir la precisión según el hardware objetivo, desde GPU con TensorRT o CUDA hasta CPU, NPU y navegador con WebGPU o WASM.

El repositorio ocupa 3,2 GB y, en el momento de redactar esta ficha, registra 29 descargas y 0 likes. No se aportan datos de entrenamiento propios: el entrenamiento y las características multimedia del modelo son las del Marian original de Helsinki-NLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (FP8 E4M3 W8A8), int16 (A16W8), int8 estático (W8A8), q8 dinámico (int8 en pesos y activaciones), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con cómputo fp16), mxfp4 (pesos MXFP4, bloques de 32) |
| Idiomas soportados | inglés (en) y italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Marian, el framework de traducción neuronal de Helsinki-NLP: un transformer encoder-decoder orientado a traducción automática secuencial. El repositorio distribuye los componentes separados en grafos ONNX por componente y precisión, con pesos externos en archivos `*.onnx_data` anexos. El autor indica que los grafos en float32 son la referencia a partir de la cual se construyen las demás precisiones, pero no los publica.

Respecto al entrenamiento, esta publicación no aporta información sobre los datos, el número de tokens, la composición del dataset ni si hubo ajuste por refuerzo o preferencias: son los del modelo base `Helsinki-NLP/opus-mt-en-it`. En cuanto a innovaciones técnicas de la conversión, el autor descarta las variantes que perdían calidad o no aportaban mejora, y mide la fidelidad como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). El formato `mxfp4` almacena pesos en flotantes de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); como ONNX Runtime 1.29 no dispone de kernels que calculen flotantes de 4 bits en la máquina de pruebas, su calidad se midió decodificando los pesos a float16, y está pensado para GPU que calculen FP4.

Tabla comparativa de precisiones publicada por el autor (RTX 4070 Ti 12 GB, Intel i7-8700K, ONNX Runtime 1.29; memoria medida en carga ligera):

| Precisión | Tamaño | Se ejecuta en | Fidelidad al float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 254 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,0 runs/s (GPU) | 2.167 MB |
| fp8 | 195 MB | TensorRT, CUDA | 0.998 | no medido | no medido |
| int16 | 197 MB | NPU, CPU, WebNN, WASM | 1.000 | no medido | no medido |
| int8 | 196 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.972 | 43,9 runs/s (CPU) | 848 MB |
| q8 | 128 MB | CPU, WASM | 0.989 | 14,4 runs/s | 423 MB |
| yd-q4sf16 | 201 MB | GPU, CPU, WASM | 0.994 | 35,5 runs/s (GPU) | 1.483 MB |
| mxfp4 | 190 MB | TensorRT, CPU | 0.982 | no medido | no medido |

## Capacidades

- Traducción automática de inglés a italiano (pipeline `translation`).
- Ejecución en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o posterior; se recomienda importar `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`, porque la importación `onnxruntime-web` estándar mantiene el proveedor WebGPU antiguo, en el que algunos grafos fp16 producen salidas incorrectas. WASM funciona con cualquiera de las dos importaciones.
- Ejecución en NPU y WebNN con las variantes int16 e int8, y en TensorRT o CUDA con fp8 e int8.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Localización de producto en inglés a italiano: integración en un CMS o pipeline de publicación para traducir fichas y textos de producto de forma local, eligiendo la precisión según el servidor con la que ejecuta (fp16 en GPU, q8 en CPU).
- Traducción en el navegador sin servidor: uso de los grafos fp16 o q8 con onnxruntime-web mediante WebGPU o WASM para traducir contenido del lado del cliente sin enviar los textos a una API externa.
- Servicio de traducción de alto volumen en CPU: el grafo int8 alcanzó 43,9 runs/s en el i7-8700K con 848 MB de memoria y una fidelidad de 0,972, adecuado para procesar lotes en máquinas sin GPU.
- Inferencia con TensorRT en GPU NVIDIA: las variantes fp8 e int8 están destinadas a TensorRT y CUDA, útiles cuando ya existe un servidor de inferencia basado en TensorRT y se quiere añadir traducción sin salir del ecosistema.
- Despliegue en dispositivos de borde con NPU: la variante int16 está indicada para NPU, CPU, WebNN y WASM, pensada para dispositivos de baja potencia con acelerador neuronal.
- Exportación desde el modelo original: si se reutiliza `Helsinki-NLP/opus-mt-en-it` en otra parte del sistema, estos grafos ONNX permiten mantener el mismo modelo en entornos C#, C++ o Node con transformers.js sin escribir conversiones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, BLEU u otros). El único dato de rendimiento publicado es la fidelidad coseno frente al grafo float32 y las velocidades de la tabla de precisiones incluida en la sección de arquitectura, medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. El autor indica que las filas con velocidad o memoria vacías no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM y memoria estimadas según el autor:
  - fp16: 254 MB de tamaño y 2.167 MB de memoria en carga ligera, en GPU, CPU, WebGPU o WASM.
  - int8: 196 MB de tamaño y 848 MB de memoria, 43,9 runs/s en CPU.
  - q8: 128 MB de tamaño y 423 MB de memoria, 14,4 runs/s en CPU.
  - yd-q4sf16: 201 MB de tamaño y 1.483 MB de memoria, 35,5 runs/s en GPU.
  - fp8, int16 y mxfp4: 190-197 MB de tamaño; sin medidas de velocidad ni memoria.
- GPU de referencia: NVIDIA RTX 4070 Ti de 12 GB con CUDA; cabe en cualquier GPU de consumo con más de 1 GB libre para las variantes medidas (fp16 necesita aproximadamente 2,2 GB de memoria del proceso).
- CPU de referencia: Intel i7-8700K para las precisiones int8, q8 e int16.
- Proveedores de ejecución: CUDA y TensorRT (fp8, int8), CPU y WASM (todas las variantes principales), WebGPU (fp16, yd-q4sf16), NPU y WebNN (int16, int8), y mxfp4 para GPU que calculen FP4.
- Opciones de despliegue: ONNX Runtime 1.29 o posterior en Python, C++, C# y transformers.js (onnxruntime-web 1.30 para navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a grafos ONNX de Marian.
- Latencia y throughput: los valores citados son runs/s en las condiciones del autor; no se publican latencias por petición ni de primer token.
- Nota de memoria: la memoria indicada corresponde a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume más.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-it-ONNX | Marian ONNX (múltiples precisiones) | en→it | no disponible | Apache 2.0 | Hugging Face (29 descargas) | Conjunto de precisiones fp16/int8/q8/fp8/int16/yd-q4sf16/mxfp4 con medidas de fidelidad |
| Helsinki-NLP/opus-mt-en-it | Marian (modelo base) | en→it | no disponible | Apache 2.0 | Hugging Face | Modelo original del que se exportan los grafos; pesos en formato nativo de transformers |
| Otras exportaciones ONNX de opus-mt por usuarios | Marian ONNX | en→it | no disponible | Apache 2.0 (heredada) | Hugging Face | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks para comparar el rendimiento de traducción con alternativas de la misma categoría.

## Limitaciones y advertencias

- Traducción únicamente en la dirección inglés a italiano; no hay soporte de otras direcciones ni de otros idiomas.
- Los grafos float32 no se publican, por lo que no es posible reproducir la medida de fidelidad desde el repositorio.
- En el navegador, el proveedor WebGPU antiguo de la importación `onnxruntime-web` estándar da salidas incorrectas en algunos grafos fp16; hay que usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La cuantización int8 estática tiene la menor fidelidad de la tabla (0,972), por debajo de q8 (0,989) y yd-q4sf16 (0,994); conviene evaluarla en el dominio concreto antes de producción.
- mxfp4 no tiene medidas de velocidad ni memoria y requiere hardware que calcule FP4; su fidelidad se midió decodificando a float16, no ejecutando los kernels nativos.
- Los datos de velocidad y memoria provienen de un único entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y en carga ligera, por lo que pueden variar en producción.
- No se documentan datos de entrenamiento, composición del dataset, sesgos ni peligro de alucinación específicos de esta publicación; son los del modelo base Helsinki-NLP/opus-mt-en-it.
- La licencia Apache 2.0 se hereda del modelo base; se debe conservar la atribución correspondiente.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensamiento.
- El repositorio tiene 3,2 GB porque incluye todas las precisiones; hay que descargar solo los archivos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-it-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios de código o demos).
