# Younicorn/Qwen3-ASR-1.7B-ONNX

## Resumen

Qwen3-ASR-1.7B-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Qwen3-ASR-1.7B, desarrollado originalmente por Alibaba Qwen y republicado por el usuario Younicorn. El modelo base resuelve la transcripcion de audio a texto con un transformer de 1.700 millones de parametros, y esta version empaqueta los grafos ONNX en multiples precisiones dentro de un unico repositorio, con pesos externos en ficheros `*.onnx_data` junto a cada grafo `onnx/{componente}_{precision}.onnx`.

La relevancia de esta publicacion esta en la portabilidad: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, sin depender del stack de PyTorch ni de la libreria transformers. El repositorio incluye precisiones desde fp16 hasta cuantizaciones dinamicas propietarias de 4 y 8 bits (familia "Youni Dynamic"), lo que permite desplegar el mismo modelo en GPU, CPU y WebAssembly con un unico formato de artefacto.

El repositorio ocupa 18,7 GB en total, aunque cada variante individual pesa entre 1.694 MB y 4.700 MB. La licencia es Apache 2.0, heredada del modelo base. No se han publicado resultados de benchmarks propios en la informacion disponible, mas alla de las metricas de fidelidad respecto al grafo float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-ASR); grafos exportados a ONNX |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16, q8f16, yd-q4mf16 (4,85 bits), yd-q4sf16 (4,5 bits), yd-q4xf16 (5,3 bits), yd-q8mf16 (8,4 bits), yd-q8xf16 (9,0 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un transformer de 1.700 millones de parametros orientado a reconocimiento automatico del habla. Esta publicacion no entrena ningun modelo nuevo: exporta el modelo base a grafos ONNX en distintas precisiones y los publica junto con sus pesos externos. La model card no detalla la composicion del dataset de entrenamiento, el numero de horas de audio utilizadas ni si hubo etapas de RLHF o DPO; esos datos corresponderian al modelo original de Qwen y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion "Youni Dynamic", que asigna bits de forma no uniforme entre tensores (promedio de 4,5 a 9,0 bits) manteniendo el computo en float16. La model card reporta la fidelidad de cada variante respecto al grafo float32 como similitud coseno sobre entradas reales: fp16 alcanza 1.000, q8f16 y yd-q8xf16 llegan a 0.998-0.999, yd-q4xf16 a 0.945, yd-q4mf16 a 0.941, yd-q4sf16 a 0.935 y q4f16 a 0.904. Las variantes que perdian calidad se eliminaron del repositorio en lugar de listarse.

## Capacidades

- Reconocimiento automatico del habla: transcripcion de audio a texto, tarea principal del modelo base Qwen3-ASR-1.7B.
- Ejecucion multiplataforma: los grafos ONNX se cargan en Python, C++, C# y transformers.js mediante ONNX Runtime.
- Aceleracion por hardware: variantes fp16 y q4f16 para GPU y WebGPU; q8f16 para GPU y WASM; familia Youni Dynamic para GPU, CPU y WASM.
- Precisiones seleccionables: ocho variantes con distinto equilibrio entre tamano, fidelidad y compatibilidad de backend.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones de escritorio: la variante `yd-q4sf16` (1.694 MB) cabe en equipos sin GPU dedicada y se ejecuta sobre CPU via ONNX Runtime, lo que permite transcribir localmente sin enviar audio a un servicio externo.
- Subtitulado en navegador: la variante `q8f16` (3.079 MB) esta pensada para GPU y WASM, de modo que puede integrarse en una aplicacion web con transformers.js y transcribir audio del usuario en el propio navegador.
- Servicio de transcripcion en servidor con GPU: la variante `fp16` (4.700 MB) ofrece fidelidad 1.000 respecto al grafo float32 y es la opcion de referencia cuando la calidad prima sobre el coste de memoria.
- Pipelines en C++ o C#: al ser grafos ONNX estandar, se integran en aplicaciones nativas de escritorio o en servicios .NET sin necesidad de un entorno Python, algo util en entornos corporativos con stack Microsoft.
- Procesamiento por lotes de archivos de audio: el modelo, con 1.7B de parametros, permite desplegar varias instancias en una sola GPU para paralelizar la transcripcion de grandes volumenes de grabaciones.
- Despliegue en dispositivos con memoria limitada: las variantes Youni Dynamic de 4 bits (1.694-2.215 MB) reducen el espacio en disco y la memoria necesaria, lo que facilita su uso en mini-PC, portatiles y entornos embebidos con ONNX Runtime.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar de ASR (WER sobre LibriSpeech, Common Voice u otros). Solo reporta fidelidad respecto al grafo float32 y no incluye cifras de velocidad ni de VRAM en las filas de la tabla de precisiones.

| Precision | Tamano | Backends | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 4.700 MB | GPU, WebGPU | 1.000 |
| q4f16 | 2.215 MB | GPU, WebGPU | 0.904 |
| q8f16 | 3.079 MB | GPU, WASM | 0.998 |
| yd-q4mf16 | 1.770 MB | GPU, CPU, WASM | 0.941 |
| yd-q4sf16 | 1.694 MB | GPU, CPU, WASM | 0.935 |
| yd-q4xf16 | 1.867 MB | GPU, CPU, WASM | 0.945 |
| yd-q8mf16 | 2.534 MB | GPU, CPU, WASM | 0.999 |
| yd-q8xf16 | 2.653 MB | GPU, CPU, WASM | 0.999 |

No se han publicado resultados de benchmarks estandar (WER, MASE u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,7 GB y 4,7 GB segun la precision elegida; las variantes de 4 bits rondan 1,7-2,2 GB y la fp16 requiere 4,7 GB.
- GPU recomendadas: la model card cita mediciones en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA; cualquier GPU con al menos 6 GB de VRAM deberia poder ejecutar la variante fp16.
- GPU de consumo: si, cabe en tarjetas consumer modernas; las variantes Youni Dynamic de 4 bits permiten incluso ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# o transformers.js; backends CUDA, WebGPU, WASM y CPU.
- Latencia y throughput: no disponibles; la model card indica que las cifras de velocidad y VRAM solo se incluiran cuando se midan en las condiciones propias de cada precision, y no las incluye en la version actual.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Younicorn/Qwen3-ASR-1.7B-ONNX | 1,7B | ONNX (multiples precisiones) | Apache 2.0 | Esta ficha; exportacion comunitaria |
| Qwen/Qwen3-ASR-1.7B-hf | 1,7B | safetensors (transformers) | Apache 2.0 | Modelo base original; requiere PyTorch |
| Whisper large-v3 (referencia) | 1,55B | safetensors, GGUF, ONNX | MIT | Alternativa ASR ampliamente adoptada; datos de esta comparativa no verificados en la informacion disponible |

La comparacion con Whisper se incluye como referencia de categoria, pero no se dispone de datos de benchmarks que permitan contrastar calidad de transcripcion entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de WER ni de otros benchmarks de ASR; la calidad real de transcripcion no puede evaluarse con los datos disponibles.
- La fidelidad reportada es similitud coseno respecto al grafo float32, no una metrica de calidad de transcripcion; una fidelidad de 0.904 (q4f16) no implica necesariamente un WER aceptable en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y procede de un autor comunitario, no del equipo oficial de Qwen; conviene validar los grafos antes de usarlos en produccion.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad de forma independiente.
- No se documentan los idiomas soportados; el modelo base Qwen3-ASR podria tener cobertura multilingue, pero este dato no se confirma en la informacion disponible.
- No se detalla la longitud de contexto ni la duracion maxima de audio procesable por segmento.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base de Qwen conviene revisar los terminos del repositorio original.
- El repositorio completo ocupa 18,7 GB; descargar solo la variante necesaria requiere usar el filtrado por ficheros de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-ASR-1.7B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
