# Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo `Xenova/bert-base-multilingual-cased-ner-hrl`, un BERT base multilingue ajustado para reconocimiento de entidades nombradas (NER) en el marco de tareas HRL. Lo publica el usuario Younicorn y su proposito es ofrecer el mismo modelo de clasificacion de tokens en varias precisiones (fp16, q8f16, fp8, int16 y q4f16) dentro de un unico repositorio, de modo que cualquier programa basado en ONNX Runtime pueda cargarlos directamente en Python, C++, C#, transformers.js o en el navegador.

El modelo subyacente es un transformer encoder de tipo BERT base multilingue con case-sensitive, orientado a etiquetado de secuencias (token-classification). La aportacion de este repositorio no es el entrenamiento, sino la conversion y cuantizacion del modelo original a ONNX, con mediciones de fidelidad, velocidad y memoria sobre una NVIDIA RTX 4070 Ti y un Intel i7-8700K.

Es relevante porque permite desplegar NER multilingue en entornos sin GPU dedicada, en el navegador via WebGPU o WASM, o en dispositivos con NPU, manteniendo una fidelidad medida de entre el 98,7 % y el 100 % respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingue (transformer encoder, case-sensitive) |
| Parametros totales | no disponible (modelo base BERT base, ~110 M en el original; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 |
| Idiomas soportados | no disponible (el modelo base es multilingue; la model card no lista idiomas) |
| Licencia | AFL-3.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `Xenova/bert-base-multilingual-cased-ner-hrl`, un BERT base multilingue con distincion de mayusculas y minúsculas, convertido a ONNX. El repositorio no documenta el proceso de entrenamiento ni los datos del ajuste fino de NER; esa informacion pertenece al modelo original y no se incluye aqui.

La innovacion tecnica del repositorio es la cuantizacion en cinco precisiones con fidelidad medida frente al grafo float32 de referencia. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Se documentan detalles de despliegue en navegador: WebGPU requiere `onnxruntime-web` 1.30 o superior importando `onnxruntime-web/webgpu`; con la importacion plana de `onnxruntime-web` las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde cualquiera de las dos importaciones.

## Capacidades

- Reconocimiento de entidades nombradas (NER) mediante clasificacion de tokens.
- Etiquetado de secuencias multilingue (heredado del modelo base multilingue).
- Ejecucion en GPU, CPU, WebGPU, WASM, NPU y WebNN segun la precision.
- Compatible con cualquier programa ONNX Runtime (Python, C++, C#, transformers.js).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos multilingues: el modelo clasifica tokens en etiquetas de entidad, adecuado para pipelines de extraccion de nombres, organizaciones y lugares en varios idiomas.
- NER en el navegador: con `onnxruntime-web` y WebGPU o WASM, se puede ejecutar la inferencia en cliente sin servidor, usando la precision `q8f16` o `q4f16` para reducir el tamano descargado.
- Procesamiento en CPU sin GPU: las variantes `int16` y `q8f16` permiten ejecutar NER en servidores sin acelerador, con 275 MB para `q8f16` y 455 MB para `int16`.
- Despliegue en dispositivos con NPU: la precision `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM.
- Servicio de alto rendimiento con TensorRT: la variante `fp8` (E4M3, W8A8) alcanza 228,9 textos/s frente a los 184,6 textos/s de `fp16` en la misma GPU, segun la medicion del autor.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencias de Python.

## Benchmarks y rendimiento

Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico); la columna de calidad de la tabla original muestra la puntuacion de clasificacion NER en frances (ner-fr, %).

| Precision | Tamano | Ejecuta en | Calidad (ner-fr, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 55,05 | 184,6 textos/s (GPU) | 623 MB |
| q8f16 | 275 MB | GPU, CPU, WebGPU, WASM | 55,06 | 167,9 textos/s (GPU) | 523 MB |
| fp8 | 178 MB | TensorRT, CUDA | 54,57 | 228,9 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 55,11 | no disponible | no disponible |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 54,31 | 220,3 textos/s (GPU) | 445 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; una celda vacia indica que no se midio en las condiciones de esa precision. La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM/memoria de proceso: entre 445 MB (`q4f16`) y 623 MB (`fp16`) en carga ligera; `q8f16` 523 MB y `fp8` 519 MB.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA.
- Cabe en GPU consumer: si, con las precisiones `fp16`, `q8f16`, `q4f16` y `fp8` (esta ultima con TensorRT/CUDA).
- CPU: `int16` y `q8f16` estan orientadas a CPU; el autor uso un Intel i7-8700K.
- Navegador: WebGPU y WASM con `onnxruntime-web` 1.30 o superior.
- NPU/WebNN: precision `int16`.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web; `fp8` en TensorRT.
- Throughput medido (GPU, RTX 4070 Ti): 184,6 textos/s (`fp16`), 167,9 (`q8f16`), 220,3 (`q4f16`), 228,9 (`fp8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX | no disponible (~110 M en BERT base) | no disponible | AFL-3.0 | ONNX cuantizado (5 precisiones) | Conversion ONNX del modelo de Xenova |
| Xenova/bert-base-multilingual-cased-ner-hrl | no disponible (~110 M en BERT base) | no disponible | AFL-3.0 | transformers / ONNX (modelo base) | Modelo original del que deriva |
| Alternativas NER multilingue | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no documenta sesgos, tasa de alucinacion ni limitaciones de idioma; esa informacion no esta disponible.
- La longitud de contexto no se indica en la model card.
- La licencia AFL-3.0 impone obligaciones de atribucion y reciprocidad; revisar su compatibilidad antes de uso comercial.
- El grafo float32 de referencia no se publica, por lo que la fidelidad solo puede verificarse frente a las metricas reportadas por el autor.
- En navegador, la importacion plana de `onnxruntime-web` presenta fallos con `q8f16` y algunos grafos `fp16`; es necesario importar `onnxruntime-web/webgpu` con version 1.30 o superior.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti, i7-8700K) y a carga ligera; no son extrapolables sin validacion.
- El campo `language` de la model card contiene valores que no son idiomas ("ner", "hrl"); no hay lista fiable de idiomas soportados.
- Repositorio con 84 descargas y 0 likes; no hay evidencia de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bert-base-multilingual-cased-ner-hrl-ONNX
- Modelo base: https://huggingface.co/Xenova/bert-base-multilingual-cased-ner-hrl
