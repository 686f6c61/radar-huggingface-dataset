# Younicorn/spelling-correction-english-base-ONNX

## Resumen

`Younicorn/spelling-correction-english-base-ONNX` es un repositorio de conversión a ONNX del modelo `oliverguhr/spelling-correction-english-base`, un modelo de tipo BART (encoder-decoder transformer) entrenado para la corrección ortográfica y gramatical de texto en inglés. Lo publica el usuario Younicorn y su aportación principal no es un modelo nuevo, sino un paquete de grafos ONNX en múltiples precisiones (fp16, fp8, int16, q8 y mxfp4) listos para ejecutarse en ONNX Runtime desde Python, C++, C#, transformers.js o el navegador.

El valor práctico del repositorio es la portabilidad y el despliegue en entornos con recursos limitados: la versión `q8` ocupa 218 MB y funciona en CPU y WASM, mientras que `fp16` (434 MB) y `fp8` (353 MB) están pensadas para GPU con CUDA o TensorRT. El modelo base se distribuye bajo licencia MIT, lo que facilita su integración en productos comerciales.

La relevancia actual radica en que permite incorporar corrección ortográfica en inglés en pipelines de preprocesado, editores, formularios o aplicaciones web sin depender de APIs externas ni de infraestructura GPU dedicada, manteniendo una fidelidad alta respecto al grafo de referencia en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder, tipo seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`); grafo float32 de referencia no publicado |

## Arquitectura y entrenamiento

El modelo subyacente es `oliverguhr/spelling-correction-english-base`, un BART base adaptado a la tarea de corrección ortográfica y gramatical en inglés. Se trata de un transformer encoder-decoder con atención completa estándar, orientado a generación texto a texto (`text2text-generation`): recibe una frase con errores y devuelve la versión corregida. No es un modelo MoE ni híbrido, y no se han publicado en la información disponible detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de este repositorio concreto es la exportación a ONNX en cinco precisiones distintas, con pesos externos separados del grafo. El autor documenta que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Para `mxfp4` se almacenan pesos en formato 4-bit float con bloques de 32 y una escala compartida (OCP Microscaling), pensado para GPUs con soporte nativo de FP4; en el equipo de pruebas no había kernels para computar 4-bit float, por lo que la calidad se midió decodificando los pesos a float16. El grafo float32 de referencia no se publica.

## Capacidades

- Corrección ortográfica y gramatical de texto en inglés (tarea principal, pipeline `text2text-generation`).
- Generación de texto condicionada a una entrada de texto (seq2seq).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Soporte de precisión mixta y cuantización para despliegue en CPU, GPU, NPU y WebNN según la variante.
- No dispone de tool calling, function calling, modo agente, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Corrección de texto en editores y formularios web: el modelo puede integrarse en el navegador mediante `onnxruntime-web` con la variante `q8` (218 MB) o `fp16` (434 MB) y corregir frases del usuario antes de enviarlas a un backend, sin salida de datos del cliente.
- Preprocesado de datasets en inglés: en pipelines de limpieza de corpus, la variante `q8` en CPU procesa texto a bajo coste (3,6 frases/s en el equipo de referencia) para normalizar ortografía antes de indexar o entrenar otros modelos.
- Atención al cliente y chats: corrección automática de mensajes entrantes para reducir ruido ortográfico antes de pasarlos a un clasificador de intenciones o a un sistema de tickets.
- Herramientas de accesibilidad y educación: asistencia a usuarios con dislexia o estudiantes de inglés que escriben con errores frecuentes, ejecutándose localmente en el dispositivo.
- Generación de contenido y CMS: revisión ortográfica automática en pipelines editoriales antes de publicar artículos, comentarios o descripciones de producto.
- Integración en aplicaciones de escritorio y móviles: mediante ONNX Runtime en C++ o C#, el modelo `int16` (703 MB, fidelidad 1.000 al float32) permite corrección offline en dispositivos sin GPU.
- Servicios de transcripción: limpieza de salidas de ASR (reconocimiento de voz) que suelen contener errores ortográficos antes de almacenar o mostrar el texto.

## Benchmarks y rendimiento

El autor publica métricas de calidad y rendimiento de las variantes ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se evalúa con chrF en el conjunto `jfleg-en` (corrección gramatical) o con similitud coseno frente al grafo float32.

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 434 MB | GPU, CPU, WebGPU, WASM | chrF 89,04 % (jfleg-en) | 84,4 frases/s (GPU) | 803 MB |
| fp8 | 353 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 90,3 frases/s | 653 MB |
| int16 | 703 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| q8 | 218 MB | CPU, WASM | chrF 89,04 % (jfleg-en) | 3,6 frases/s | 299 MB |
| mxfp4 | 232 MB | TensorRT, CPU | chrF 89,04 % (jfleg-en) | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para 4-bit float en el equipo de pruebas. No se han publicado resultados de benchmarks del modelo base original en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 299 MB (`q8`) y 803 MB (`fp16`) en carga ligera según las mediciones del autor; el grafo `int16` ocupa 703 MB en disco pero no se reporta memoria en ejecución.
- GPU recomendadas: NVIDIA RTX 4070 Ti (equipo de referencia); para `fp8` se requiere TensorRT o CUDA; para `mxfp4` se recomienda una GPU con soporte nativo de FP4.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs consumer con 8 GB o más; `q8` (218 MB) y `mxfp4` (232 MB) funcionan incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web con WebGPU (1.30+) o WASM, WebNN y TensorRT.
- Latencia y throughput estimados: 84,4 frases/s en GPU con `fp16`; 90,3 frases/s con `fp8` en TensorRT; 3,6 frases/s en CPU con `q8`. No se reportan latencias por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/spelling-correction-english-base-ONNX | no disponible | no disponible | chrF 89,04 % (jfleg-en, fp16/q8/mxfp4) | MIT | ONNX, 5 precisiones |
| oliverguhr/spelling-correction-english-base | no disponible | no disponible | no disponible en la informacion | MIT | PyTorch/HF |
| Otros correctores ONNX (p. ej. T5-based) | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa directa más relevante es con el modelo base `oliverguhr/spelling-correction-english-base`, del que este repositorio es una conversión ONNX. No se dispone de datos de benchmarks de terceros en la información proporcionada para comparar con otras alternativas de corrección ortográfica.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- No se han publicado detalles sobre sesgos del modelo base ni sobre el dataset de entrenamiento.
- Riesgo de alucinación: al ser un modelo generativo seq2seq, puede reescribir frases más allá de la corrección ortográfica o alterar el significado en entradas ambiguas.
- Restricción de licencia: MIT, permisiva para uso comercial, pero hereda las condiciones del modelo base.
- En navegador, la variante `fp16` con el proveedor WebGPU antiguo (importación `onnxruntime-web` sin `/webgpu`) puede dar salidas incorrectas; se requiere `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]`.
- La variante `mxfp4` no tiene kernel de cómputo 4-bit float en ONNX Runtime 1.29; su velocidad y memoria no están medidas y depende de GPUs con soporte FP4.
- El grafo float32 de referencia no se publica, por lo que la reproducibilidad exacta de las fidelidades reportadas depende de los grafos cuantizados publicados.
- Las métricas de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se han publicado resultados de benchmarks del modelo base original en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/spelling-correction-english-base-ONNX
- Modelo base: https://huggingface.co/oliverguhr/spelling-correction-english-base
