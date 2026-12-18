# Younicorn/bart-large-xsum-ONNX

## Resumen

`Younicorn/bart-large-xsum-ONNX` es una coleccion de grafos ONNX cuantizados del modelo `facebook/bart-large-xsum`, un transformer encoder-decoder de tipo BART especializado en resumen abstractivo de noticias en ingles. El autor, Younicorn, empaqueta en un unico repositorio cinco precisiones distintas (`fp16`, `q8f16`, `fp8`, `int16` y `q4f16`) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin conversion previa.

La relevancia de esta publicacion radica en que cubre el rango completo de despliegue: desde GPU de escritorio y TensorRT hasta NPU, WebNN y WASM en navegador, con tamanos que van de 411 MB (`q4f16`) a 1.166 MB (`int16`). El autor documenta fidelidad frente al grafo float32 de referencia (similitud coseno) y calidad en el conjunto CNN/DailyMail, lo que permite elegir compromiso entre precision y coste computacional con datos medidos.

El modelo base es BART-large (aproximadamente 400 millones de parametros, 12 capas de encoder y 12 de decoder), con licencia MIT, y esta orientado exclusivamente a resumen en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART), base `facebook/bart-large-xsum` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base BART-large ronda los 400 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16`, `q8f16` (pesos 8 bits, computo fp16), `fp8` (FP8 E4M3, W8A8), `int16` (activaciones int16, pesos int8, A16W8), `q4f16` (pesos 4 bits, computo fp16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un fichero por componente y precision, patron `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es un BART grande en configuracion encoder-decoder, derivado de `facebook/bart-large-xsum` y afinado para el conjunto XSum, lo que produce resumenes de una sola frase y muy abstractivos. Sobre el grafo original en float32, el autor ha generado variantes cuantizadas: `fp16` y `q8f16` mantienen computo en float16, `fp8` usa FP8 E4M3 en pesos y activaciones (W8A8) orientado a TensorRT y CUDA, `int16` combina activaciones int16 con pesos int8 (A16W8) para NPU, CPU, WebNN y WASM, y `q4f16` reduce los pesos a 4 bits con computo float16.

No se documentan en la informacion disponible los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y que no se publican, y que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas en lugar de listarse.

## Capacidades

- Generacion de texto en modalidad text2text, orientada a resumen abstractivo.
- Resumen de articulos de noticias en ingles, con salidas concisas (estilo XSum).
- Ejecucion en multiples backends de ONNX Runtime: GPU con CUDA, CPU, TensorRT, NPU, WebNN, WebGPU y WASM.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o posterior (WebGPU y WASM).
- Integracion directa en programas Python, C++, C# y transformers.js sin conversion adicional.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Resumen automatico de noticias en un servicio backend: el grafo `fp16` o `q8f16` puede cargarse con ONNX Runtime en GPU y procesar articulos a unos 3,3 a 3,6 articulos por segundo en una RTX 4070 Ti, adecuado para un pipeline de agregacion de noticias.
- Resumen en el navegador sin backend: la variante `q4f16` (411 MB) o `q8f16` (587 MB) puede ejecutarse con `onnxruntime-web` sobre WebGPU o WASM, permitiendo resumir articulos localmente en una extension o aplicacion web.
- Despliegue en dispositivos con NPU: la variante `int16` esta pensada para NPU, CPU, WebNN y WASM, lo que facilita inferencia en portatiles con NPU o entornos edge sin GPU dedicada.
- Inferencia acelerada con TensorRT: la variante `fp8` (W8A8) esta orientada a TensorRT y CUDA, con una ganancia de velocidad del 3,3 % frente a `fp16` y fidelidad 0,993 respecto a float32, util en servidores con GPU NVIDIA.
- Sistemas con restricciones de memoria: `q4f16` ocupa 411 MB en disco y unos 903 MB de memoria en carga ligera, lo que permite ejecutar el modelo en contenedores o instancias con poca RAM.
- Aplicaciones de escritorio en Rust, C++ o C#: el repositorio incluye la etiqueta `rust` y grafos ONNX estandar, de modo que una aplicacion nativa puede enlazar ONNX Runtime y resumir texto sin dependencias de Python.
- Prototipado y evaluacion de modelos de resumen: al ofrecer varias precisiones con fidelidad medida frente a float32, sirve para comparar impacto de cuantizacion en calidad (ROUGE-L de 22,96 % en `q4f16` frente a 23,75 % en `fp16`).

## Benchmarks y rendimiento

El autor publica metricas de calidad y rendimiento en una RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 917 MB | GPU, CPU, WebGPU, WASM | CNN/DailyMail ROUGE-L 23,75 % | 3,3 articulos/s (GPU) | 1.399 MB |
| `q8f16` | 587 MB | GPU, CPU, WebGPU, WASM | CNN/DailyMail ROUGE-L 23,81 % | 3,6 articulos/s (GPU) | 1.071 MB |
| `fp8` | 724 MB | TensorRT, CUDA | Fidelidad a float32: 0,993 | 3,3 articulos/s | 1.017 MB |
| `int16` | 1.166 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 0,998 | No disponible | No disponible |
| `q4f16` | 411 MB | GPU, CPU, WebGPU, WASM | CNN/DailyMail ROUGE-L 22,96 % | 3,5 articulos/s (GPU) | 903 MB |

Notas del autor: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; las celdas vacias no se midieron en las condiciones de esa precision. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 903 MB (`q4f16`) y 1.399 MB (`fp16`) en carga ligera, segun las mediciones del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp8` requiere TensorRT o CUDA.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4 GB o superiores, dado que el pico medido es de 1.399 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, `onnxruntime-web` 1.30 o posterior (WebGPU y WASM), TensorRT, NPU, WebNN.
- Latencia y throughput: 3,3 a 3,6 articulos por segundo en GPU (RTX 4070 Ti) segun la precision; no se publican datos de latencia por peticion ni throughput en CPU.
- En navegador: WebGPU requiere importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`; con el import plano `onnxruntime-web` las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas. WASM funciona con cualquiera de los dos imports.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/bart-large-xsum-ONNX` | No disponible (base BART-large) | No disponible | ROUGE-L 22,96-23,81 % en CNN/DailyMail segun precision | MIT | ONNX cuantizado, 5 precisiones |
| `facebook/bart-large-xsum` | No disponible en la informacion | No disponible | No disponible | MIT | PyTorch/safetensors en Hugging Face |
| `facebook/bart-large-cnn` | No disponible en la informacion | No disponible | No disponible | MIT | PyTorch/safetensors en Hugging Face |
| `google/pegasus-xsum` | No disponible en la informacion | No disponible | No disponible | No disponible | PyTorch en Hugging Face |

La comparativa se limita a modelos de la misma familia de resumen abstractivo en ingles; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- El modelo base esta afinado en XSum, cuyas referencias son resumenes de una sola frase muy abstractivos; puede producir resumenes menos fieles al contenido literal que modelos entrenados en CNN/DailyMail.
- Riesgo de alucinacion inherente a los modelos de resumen abstractivo, especialmente en `q4f16`, donde la calidad cae a ROUGE-L 22,96 % frente a 23,75 % en `fp16`.
- La cuantizacion `fp8` solo es utilizable en TensorRT y CUDA; no funciona en CPU, WebGPU ni WASM.
- La variante `int16` no tiene mediciones de velocidad ni memoria publicadas.
- En navegador, el uso de WebGPU exige `onnxruntime-web` 1.30 o posterior y el import especifico `onnxruntime-web/webgpu`; con el import plano hay fallos documentados en `q8f16` y en algunos grafos `fp16`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin reconstruirlos.
- El repositorio ocupa 6,7 GB en total al incluir todas las precisiones; conviene descargar solo la variante necesaria.
- La licencia MIT del modelo base se mantiene, pero el autor no documenta condiciones adicionales de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-ONNX
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
