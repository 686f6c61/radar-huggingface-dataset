# Younicorn/spelling-correction-english-base-ONNX

## Resumen

`Younicorn/spelling-correction-english-base-ONNX` es una conversión a ONNX del modelo `oliverguhr/spelling-correction-english-base`, un modelo BART-base ajustado para corrección ortográfica y gramatical en inglés. El repositorio lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino empaquetar varias precisiones (fp16, fp8, int16, mxfp4 y q8) en un único repositorio con grafos ONNX y pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo base es un BART de tipo encoder-decoder de ~140 millones de parámetros (BART-base), por lo que no es un modelo generativo de propósito general sino una herramienta especializada de reescritura: recibe una frase con errores y devuelve la versión corregida. Su relevancia práctica está en que permite desplegar corrección ortográfica en entornos sin PyTorch, desde un navegador con WebGPU/WASM hasta una NPU o una CPU de bajo consumo, con tamaños que van de 218 MB (q8) a 703 MB (int16).

El repositorio ocupa 3,3 GB e incluye los grafos en todas las precisiones disponibles. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder), modelo base `oliverguhr/spelling-correction-english-base` |
| Parametros totales | no disponible (el modelo base es BART-base, ~140 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q8 (int8 dinamico) |
| Idiomas soportados | ingles (el modelo base es de correccion en ingles; no se listan otros idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no se publican los grafos float32 de referencia |

## Arquitectura y entrenamiento

El modelo es una adaptacion de BART-base para correccion ortografica y gramatical en ingles. BART es un transformer encoder-decoder con atencion completa bidireccional en el encoder y autorregresiva en el decoder, preentrenado con objetivos de denoising (corrupcion y reconstruccion de texto). El ajuste especifico para correccion convierte la tarea en una traduccion secuencia-a-secuencia: texto con errores como entrada, texto corregido como salida.

El repositorio de Younicorn no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.); esa informacion corresponderia a la model card de `oliverguhr/spelling-correction-english-base`, que no se ha proporcionado. Lo que si documenta el repositorio es el proceso de conversion y cuantizacion: los grafos float32 de referencia se generaron y a partir de ellos se derivaron las cinco precisiones publicadas, descartando aquellas variantes que perdian calidad o no aportaban ganancia. Se mide la fidelidad de cada precision como similitud coseno frente a la salida del grafo float32 en entradas reales.

## Capacidades

- Correccion ortografica y gramatical en ingles: reescritura de frases con errores tipograficos, de puntuacion o de concordancia.
- Generacion de texto secuencia-a-secuencia (encoder-decoder), no de chat ni de razonamiento abierto.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, CUDA y TensorRT.
- Soporte de cuantizacion para CPU (q8, int16, mxfp4), GPU (fp16, fp8) y NPU (int16).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; el modelo base esta orientado al ingles.

## Casos de uso

- Correccion en navegador sin servidor: con la precision q8 (218 MB) o fp16 (434 MB) y transformers.js sobre WebGPU o WASM, se puede integrar un corrector ortografico en un editor web o formulario sin enviar el texto a un backend.
- Preprocesado de datos en pipelines de NLP: limpiar corpus de texto en ingles (reseñas, tickets, transcripciones) antes de alimentar un modelo mayor, ejecutando la inferencia en CPU con q8 a 3,6 frases/s o en GPU con fp16 a 84,4 frases/s.
- Correccion de subtitulos y transcripciones: el modelo reescribe frases con errores de ASR o de tecleo rapido; su tamano reducido permite procesar lotes en una estacion de trabajo con una RTX 4070 Ti.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime: al no requerir PyTorch, se puede embeber en apps C#/C++ o en entornos con NPU usando la variante int16 (703 MB).
- Servicio de correccion de bajo coste en produccion: desplegar el grafo fp8 (353 MB) con TensorRT en una GPU pequena para atender peticiones de correccion con ~90 frases/s y ~653 MB de memoria.
- Normalizacion de texto para busqueda o indexacion: corregir consultas de usuario antes de pasarlas a un motor de busqueda, mejorando el recall de coincidencias exactas.
- Evaluacion de calidad de traduccion o generacion: usar el modelo como referencia para detectar errores gramaticales en salidas de otros sistemas.

## Benchmarks y rendimiento

Los datos publicados en la model card son de calidad gramatical (metricas chrF sobre el conjunto jfleg-en) y de rendimiento de inferencia, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 434 MB | GPU, CPU, WebGPU, WASM | grammar jfleg-en: chrF 89,04 % | 84,4 frases/s (GPU) | 803 MB |
| fp8 | 353 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 90,3 frases/s | 653 MB |
| int16 | 703 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| mxfp4 | 232 MB | TensorRT, CPU | grammar jfleg-en: chrF 89,04 % | no disponible | no disponible |
| q8 | 218 MB | CPU, WASM | grammar jfleg-en: chrF 89,04 % | 3,6 frases/s | 299 MB |

Notas: la velocidad y memoria de fp8 son la ganancia medida sobre fp16 en TensorRT aplicada a la fila de fp16; la fidelidad es la similitud coseno frente al grafo float32 en entradas reales (1 = identico); la memoria es la del proceso en carga ligera. Las celdas vacias no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: entre ~300 MB (q8 en CPU, sin VRAM) y ~800 MB (fp16 en GPU) segun la precision y el runtime; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo crece.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp8 (fp8 requiere TensorRT o CUDA con soporte FP8); el autor midio en una RTX 4070 Ti de 12 GB. Para int16, NPU o CPU.
- Cabe en GPU de consumo: si, con holgura; incluso una GPU de 4-6 GB puede ejecutar fp16 (434 MB de pesos, ~803 MB de proceso).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (fp8, mxfp4), WebGPU/WASM/WebNN en navegador.
- Latencia y throughput: 84,4 frases/s en fp16 con GPU, 90,3 frases/s en fp8 con TensorRT, 3,6 frases/s en q8 con CPU (i7-8700K). No hay datos para int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (jfleg-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/spelling-correction-english-base-ONNX | BART-base (~140 M, no confirmado) | no disponible | chrF 89,04 % (fp16, mxfp4, q8) | MIT | ONNX (5 precisiones) |
| oliverguhr/spelling-correction-english-base | BART-base (~140 M, no confirmado) | no disponible | no disponible en la informacion proporcionada | MIT | PyTorch/safetensors (no confirmado) |
| Alternativas de correccion gramatical (p. ej. modelos tipo GECToR o T5-small ajustados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa cuantitativa con otros correctores.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente al ingles; no se documenta soporte de otros idiomas.
- Es un modelo de reescritura secuencia-a-secuencia: puede introducir cambios no deseados en frases ya correctas o alterar nombres propios y terminologia tecnica.
- Riesgo de alucinacion: como todo modelo generativo, puede producir correcciones plausibles pero incorrectas; conviene validar en dominios sensibles.
- La longitud de contexto no esta documentada en la informacion disponible; frases muy largas pueden truncarse o degradar la calidad.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente la fidelidad declarada sin partir de las precisiones publicadas.
- Las metricas de calidad solo cubren jfleg-en (correccion gramatical); no hay evaluacion publicada de ortografia pura, puntuacion u otros dominios.
- La licencia MIT permite uso comercial, pero se hereda del modelo base; conviene revisar la model card de `oliverguhr/spelling-correction-english-base` para condiciones adicionales.
- El repositorio tiene pocas descargas (34) y ninguna valoracion, por lo que no hay evidencia comunitaria de robustez en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/spelling-correction-english-base-ONNX
- Modelo base: https://huggingface.co/oliverguhr/spelling-correction-english-base
- ONNX Runtime: https://onnxruntime.ai/
- TensorRT: https://developer.nvidia.com/tensorrt
- transformers.js: https://github.com/huggingface/transformers.js
