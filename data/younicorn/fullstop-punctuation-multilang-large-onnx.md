# Younicorn/fullstop-punctuation-multilang-large-ONNX

## Resumen

fullstop-punctuation-multilang-large-ONNX es una redistribucion en formato ONNX del modelo oliverguhr/fullstop-punctuation-multilang-large, un sistema de restauracion de puntuacion y mayusculas para texto sin formato. El autor de esta conversion es Younicorn, que publica en un unico repositorio los grafos ONNX del modelo base en ocho precisiones distintas, desde float16 hasta esquemas de cuantizacion de 4 bits como MXFP4 o el propio formato propietario "yd-q4sf16".

El modelo resuelve un problema concreto de los pipelines de ASR (reconocimiento automatico del habla) y de transcripcion: la salida de los motores de voz suele carecer de puntuacion y de mayusculas, lo que dificulta su lectura y su procesamiento posterior. Este modelo recibe una secuencia de tokens sin puntuar y predice donde insertar comas, puntos y otros signos, ademas de restaurar las mayusculas. La arquitectura subyacente es un transformer encoder de la familia XLM-RoBERTa en su variante large, lo que le confiere capacidad multilingue.

La relevancia de esta publicacion es fundamentalmente practica: al ofrecer todas las precisiones en un solo repositorio con pesos externos (`*.onnx_data`), cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente sin depender de PyTorch. El repositorio ocupa 6,5 GB e incluye variantes que caben en CPU y en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, modelo base oliverguhr/fullstop-punctuation-multilang-large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4a8, q4f16, q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base es multilingue; los benchmarks publicados cubren ingles y frances) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa en variante large, heredado del modelo base oliverguhr/fullstop-punctuation-multilang-large. La tarea es de etiquetado a nivel de token: cada token de entrada recibe una etiqueta de puntuacion y de capitalizacion, de modo que el modelo reconstruye la forma escrita a partir de una transcripcion plana. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden al modelo original y no se detallan en la model card de esta conversion.

La aportacion tecnica de esta publicacion no esta en el entrenamiento sino en la conversion y cuantizacion. El autor genera, a partir de grafos float32 de referencia (no publicados), ocho variantes ONNX con esquemas que abarcan desde float16 hasta MXFP4 con bloques de 32 y un formato propio denominado Youni Dynamic (yd-q4sf16, 4,5 bits de media con computo en float16). Las variantes que perdian calidad fueron descartadas y no se listan. El autor documenta que los pesos externos acompanan a cada grafo, lo que permite cargarlos directamente en cualquier programa basado en ONNX Runtime.

## Capacidades

- Restauracion de puntuacion: inserta comas, puntos y otros signos en texto sin puntuar, con metricas de F1 de puntuacion publicadas para ingles y frances.
- Restauracion de mayusculas: recupera la capitalizacion original a partir de texto en minusculas.
- Procesamiento multilingue: el modelo base es multilingue; los benchmarks publicados cubren fleurs-en y fleurs-fr.
- Ejecucion en multiples backends: los grafos ONNX funcionan en Python, C++, C#, transformers.js, WebGPU, TensorRT y NPU.
- Despliegue en CPU, GPU y wasm segun la precision elegida (q4a8 y q8 para CPU; fp16, q4f16 y yd-q4sf16 para GPU y WebGPU).
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; es un modelo especializado de etiquetado, no un modelo generativo de proposito general.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un motor de voz que devuelve texto plano, el modelo anade puntuacion y mayusculas para producir subtitulos o actas legibles; la variante q4a8 permite ejecutarlo en el mismo servidor de CPU que el motor de voz.
- Generacion de subtitulos para video: se aplica sobre la salida de Whisper u otros motores para obtener subtitulos con puntuacion correcta antes de exportarlos a SRT o VTT.
- Normalizacion de texto para TTS: antes de sintetizar voz, el modelo restaura la puntuacion que guia las pausas y la entonacion del sintetizador.
- Procesamiento por lotes en CPU sin GPU: con q4a8 (11 MB de VRAM y 7,9 items/s en CPU) se puede puntuar grandes volumenes de transcripciones en servidores sin acelerador.
- Inferencia en navegador con transformers.js: la variante yd-q4sf16 (351 MB, WebGPU o wasm) permite puntuar texto en el cliente sin enviar datos a un servidor.
- Preprocesado para busqueda y analitica: restaurar puntuacion y mayusculas mejora la segmentacion en frases y la calidad de indices de busqueda sobre corpus transcritos.
- Integracion en pipelines ONNX Runtime existentes: al ser grafos ONNX con pesos externos, se incorporan a aplicaciones C++, C# o Python que ya usan ONNX Runtime sin anadir una dependencia de PyTorch.

## Benchmarks y rendimiento

Los datos publicados corresponden a la metrica propia de la tarea (punct_f1, mayor es mejor) sobre los conjuntos fleurs-en y fleurs-fr, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU.

| Precision | Tamano | Ejecuta en | punct_f1 fleurs-en | punct_f1 fleurs-fr | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1.118 MB | GPU, WebGPU | 67,43 % | 64,87 % | 1040,7 items/s | 1.381 MB |
| fp8 | 561 MB | CUDA, TensorRT | 67,43 % | 64,87 % | no disponible | no disponible |
| int16 | 1.332 MB | NPU | 67,43 % | 64,87 % | no disponible | no disponible |
| mxfp4 | 675 MB | TensorRT (GPUs FP4), compiladores | 66,43 % | 64,87 % | no disponible | no disponible |
| q4a8 | 1.188 MB | CPU | 67,10 % | 65,11 % | 7,9 items/s (CPU) | 11 MB |
| q4f16 | 684 MB | GPU, WebGPU | 67,88 % | 64,87 % | 976,9 items/s | 1.131 MB |
| q8 | 561 MB | CPU | 67,26 % | 64,87 % | no disponible | no disponible |
| yd-q4sf16 | 351 MB | GPU, CPU, wasm | 67,43 % | 64,87 % | 1134,8 items/s | 599 MB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: 1.381 MB con fp16, 1.131 MB con q4f16, 599 MB con yd-q4sf16 y 11 MB con q4a8 en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, q4f16 y yd-q4sf16; TensorRT para fp8 y mxfp4 (este ultimo requiere GPUs con soporte FP4); NPU para int16.
- GPU de consumo: si, cabe holgadamente en una RTX 4070 Ti (12 GB) y en cualquier GPU consumer con al menos 2 GB de VRAM para las variantes fp16 y q4f16.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU para navegador; TensorRT para las variantes fp8 y mxfp4; wasm para yd-q4sf16.
- Latencia y throughput: 1040,7 items/s con fp16, 976,9 items/s con q4f16 y 1134,8 items/s con yd-q4sf16 en RTX 4070 Ti; 7,9 items/s con q4a8 en CPU. No hay cifras para fp8, int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/fullstop-punctuation-multilang-large-ONNX | no disponible (XLM-R large) | no disponible | ONNX multi-precision | MIT | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large | no disponible (XLM-R large) | no disponible | Pesos originales (PyTorch) | MIT | Hugging Face |
| oliverguhr/fullstop-punctuation-multilang-large (variantes clasicas del mismo autor) | no disponible | no disponible | Pesos originales | MIT | Hugging Face |

La comparativa se limita al modelo base y a sus variantes clasicas porque no se dispone de datos de otros modelos de restauracion de puntuacion en la informacion proporcionada. La diferencia principal de esta publicacion frente al modelo base es el formato (ONNX con pesos externos) y la disponibilidad de ocho precisiones en un unico repositorio.

## Limitaciones y advertencias

- Es un modelo especializado de etiquetado de tokens; no genera texto libre ni razona, por lo que no debe evaluarse con benchmarks de proposito general.
- Los benchmarks publicados solo cubren ingles y frances; el rendimiento en otros idiomas del modelo base no esta documentado en esta model card.
- Las variantes mxfp4, fp8 e int16 no tienen mediciones de velocidad ni de VRAM, y mxfp4 pierde calidad (66,43 % frente a 67,43 % en fleurs-en).
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las conversiones.
- El repositorio ocupa 6,5 GB por incluir las ocho precisiones; conviene descargar solo la variante necesaria.
- Riesgo de alucinacion bajo en sentido generativo, pero puede insertar puntuacion incorrecta en textos con estructura atipica (listas, formulas, codigo).
- La licencia MIT del modelo base se mantiene, por lo que el uso comercial esta permitido; conviene verificar las condiciones del modelo original antes de redistribuir.
- No se documentan sesgos especificos ni limitaciones de contexto en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/fullstop-punctuation-multilang-large-ONNX
- Modelo base: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
