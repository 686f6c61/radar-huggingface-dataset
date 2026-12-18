# Younicorn/wav2vec2-emotion-recognition-ONNX

## Resumen

`Younicorn/wav2vec2-emotion-recognition-ONNX` es un repositorio de grafos ONNX derivados de `onnx-community/wav2vec2-emotion-recognition-ONNX`, un modelo de clasificacion de emociones en audio basado en la arquitectura Wav2Vec2. Lo publica el usuario Younicorn y su proposito es ofrecer el mismo clasificador en varias precisiones (fp16, fp8, int16 y q4f16) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime pueda cargarlas directamente.

El modelo resuelve la tarea de reconocimiento de emociones a partir de senal de voz: recibe un clip de audio y devuelve una etiqueta de emocion. Su relevancia practica esta en el empaquetado multprecision: permite elegir entre calidad y coste computacional sin cambiar de modelo, con tamanos que van de 67 MB (q4f16) a 189 MB (fp16), lo que facilita el despliegue en GPU, CPU, NPU y en navegador via WebGPU o WASM.

El repositorio ocupa 0,7 GB e incluye los grafos `onnx/{componente}_{precision}.onnx` junto con sus pesos externos (`*.onnx_data`). La licencia es MIT y el pipeline declarado es `audio-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (red neuronal convolucional + transformer para audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la duracion del clip) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | ingles (`en` segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

Tabla de precisiones publicada por el autor (medida en una NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad (emodb-de / jl-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, CPU, WebGPU, WASM | 64,62 % / 71,50 % | 44,7 clips/s (GPU) | 581 MB |
| fp8 | 100 MB | TensorRT, CUDA | 64,10 % / 73,00 % | 54,6 clips/s | 453 MB |
| int16 | 123 MB | NPU, CPU, WebNN, WASM | 64,62 % / 71,50 % | no disponible | no disponible |
| q4f16 | 67 MB | GPU, CPU, WebGPU, WASM | 65,64 % / 70,50 % | 43,3 clips/s (GPU) | 361 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wav2Vec2, un modelo disenado para representaciones auto-supervisadas de voz que combina un extractor convolucional de caracteristicas con un codificador transformer y una cabeza de clasificacion para la tarea de emociones. El repositorio no entrena un modelo nuevo: exporta a ONNX y cuantiza el modelo base `onnx-community/wav2vec2-emotion-recognition-ONNX`.

No se dispone de informacion sobre el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Los grafos en float32 son la referencia a partir de la cual se construyen las precisiones publicadas y, segun la model card, no se distribuyen.

## Capacidades

- Clasificacion de emociones en audio: asigna una etiqueta de emocion a un clip de voz.
- Ejecucion multiruntime: los grafos ONNX se cargan desde Python, C++, C# o transformers.js.
- Despliegue en navegador: soporte de WebGPU (requiere `onnxruntime-web` 1.30 o superior) y WASM.
- Ejecucion en multiples backends de hardware: GPU (CUDA, TensorRT), CPU, NPU y WebNN segun la precision.
- Seleccion de precision por compromiso calidad/rendimiento: cuatro variantes en un mismo repositorio.
- Capacidad multilingue limitada: la model card declara `en` como idioma; no se documentan otros idiomas.

## Casos de uso

- Analisis de satisfaccion en call centers: clasificar llamadas grabadas por emocion para detectar clientes insatisfechos; el modelo procesa clips cortos a velocidades de 43-55 clips/s en GPU, adecuado para lotes grandes.
- Moderacion de contenido en audio: etiquetar clips subidos por usuarios para marcar emociones asociadas a contenido problematico, usando la variante q4f16 (67 MB) en servidores sin GPU dedicada.
- Investigacion en analisis de habla: extraer etiquetas emocionales de corpus de audio en ingles; la precision fp16 ofrece el mejor equilibrio de calidad (64,62 % y 71,50 %) con 189 MB.
- Aplicaciones web en el navegador: clasificar emociones en tiempo real en el cliente con WebGPU o WASM, sin enviar audio a un servidor, usando q4f16 o fp16.
- Sistemas de atencion al cliente en tiempo real: integrar la variante fp8 en TensorRT para obtener 54,6 clips/s con 453 MB de memoria, con calidad comparable a fp16.
- Dispositivos de borde con NPU: desplegar la variante int16 (123 MB) en hardware con aceleracion NPU o WebNN para tareas de clasificacion de voz sin conexion.
- Generacion de datasets etiquetados: procesar grandes volumenes de audio en ingles para construir conjuntos de datos con etiquetas emocionales de forma automatica.

## Benchmarks y rendimiento

El autor publica metricas de calidad por precision (porcentaje de acierto en dos conjuntos de evaluacion) y de rendimiento:

| Precision | emodb-de (acierto) | jl-en (acierto) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| fp16 | 64,62 % | 71,50 % | 44,7 clips/s | 581 MB |
| fp8 | 64,10 % | 73,00 % | 54,6 clips/s | 453 MB |
| int16 | 64,62 % | 71,50 % | no disponible | no disponible |
| q4f16 | 65,64 % | 70,50 % | 43,3 clips/s | 361 MB |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo de audio) en la informacion disponible. No hay comparacion con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada: 361 MB en q4f16, 453 MB en fp8 y 581 MB en fp16 (memoria del proceso en carga ligera, segun el autor).
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); fp8 requiere TensorRT o CUDA; fp16 y q4f16 funcionan en GPU con CUDA, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1 GB de VRAM libre puede ejecutar las variantes publicadas; las cifras medidas corresponden a una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, WebGPU via `onnxruntime-web` 1.30+, WASM y WebNN.
- Latencia y throughput: 44,7 clips/s en fp16, 54,6 clips/s en fp8 y 43,3 clips/s en q4f16, medidos en GPU con ONNX Runtime 1.29; no se publican cifras para CPU ni para int16.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base es `onnx-community/wav2vec2-emotion-recognition-ONNX`, del cual este repositorio es una redistribucion multprecision; no hay otros clasificadores de emociones en audio documentados en la informacion disponible para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la clasificacion puede ser erronea en clips con ruido, solapamiento de hablantes o emociones ambiguas.
- Limitaciones de contexto o idioma: la model card declara solo ingles (`en`); no se especifica la duracion maxima de clip soportada.
- Restricciones de licencia: MIT, permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: los grafos en float32 no se publican, por lo que no hay referencia directa de maxima calidad; la variante fp8 solo funciona en TensorRT/CUDA; en navegador, la importacion simple de `onnxruntime-web` mantiene un proveedor WebGPU antiguo que puede dar salidas incorrectas en algunos grafos fp16, por lo que se requiere `onnxruntime-web/webgpu` 1.30 o superior.
- El repositorio es una exportacion de terceros (Younicorn) del modelo de `onnx-community`; conviene verificar la procedencia y las actualizaciones del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/wav2vec2-emotion-recognition-ONNX
- Modelo base: https://huggingface.co/onnx-community/wav2vec2-emotion-recognition-ONNX
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
