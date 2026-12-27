# Younicorn/opus-mt-es-en-ONNX

## Resumen

`Younicorn/opus-mt-es-en-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-en`, un sistema neuronal de traducción español-inglés entrenado con la arquitectura Marian. El autor, Younicorn, publica en un único repositorio los grafos ONNX del modelo en siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con los pesos externos almacenados junto a cada grafo.

El valor de esta publicación es la portabilidad: los grafos se pueden cargar directamente en cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js), y las variantes cuantizadas permiten ejecutar la traducción en navegador mediante WebGPU o WASM, en CPU y en NPU. El repositorio documenta para cada precisión el tamaño, la fidelidad respecto al grafo en float32 y, cuando se midió, la velocidad y el consumo de memoria.

La licencia es Apache 2.0, heredada del modelo base. Los parámetros totales, la longitud de contexto y los datos de entrenamiento no se incluyen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo en fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | es (origen), en (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); repositorio de 2,4 GB |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-es-en` pertenece a la familia OPUS-MT y utiliza la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica neuronal. Esta publicacion no reentrena el modelo: genera grafos ONNX equivalentes en distintas precisiones con sus pesos externos. Los grafos en float32 sirven de referencia para construir las demás variantes y no se publican.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del corpus (el proyecto OPUS-MT suele apoyarse en datos de OPUS, aunque la ficha no lo detalla) ni sobre etapas de RLHF o DPO. Las caracteristicas tecnicas documentadas se centran en la cuantizacion: `int16` combina activaciones de 16 bits con pesos de 8 bits, `int8` emplea cuantizacion estatica W8A8, `q8` es int8 dinamico, `yd-q4sf16` usa un esquema propio del autor de 4,5 bits de media con computo en float16 y `mxfp4` almacena pesos en floats de 4 bits con bloques de 32 y una escala compartida (OCP Microscaling).

## Capacidades

- Traduccion de texto de espanol a ingles (pipeline `translation`).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformadores.js.
- Ejecucion en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior; el proveedor WebGPU antiguo puede dar salidas incorrectas con algunos grafos `fp16`).
- Ejecucion en CPU, GPU CUDA, TensorRT y NPU segun la precision elegida.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion integrada en una aplicacion web sin backend: la variante `q8` (113 MB, 352 MB de memoria) o `fp16` (223 MB) se pueden cargar con onnxruntime-web en el navegador del usuario, eliminando el coste y la latencia de red de un servicio de traduccion remoto.
- Traduccion de articulos y contenido editorial en un CMS: el modelo recibe el texto en espanol y devuelve la version en ingles, lo que permite generar versiones bilingues automaticas en proceso por lotes.
- Atencion al cliente multilingue en aplicaciones moviles: traducir mensajes de entrada en espanol antes de pasarlos a un sistema en ingles, dentro del propio dispositivo, si se usa una variante int8 o int16 compatible con NPU.
- Localizacion de documentacion tecnica en pipelines de CI/CD: el grafo ONNX puede invocarse desde un script que traduzca archivos Markdown o cadenas de recursos al construir la release, con coste cero por token.
- Procesamiento de chatbots y agentes para usuarios hispanohablantes: traducir las respuestas en ingles de un modelo grande a espanol como capa de salida ligera, manteniendo el coste contenido al delegar solo en este modelo la etapa de traduccion.
- Investigacion y benchmarking en eficiencia: comparar la fidelidad y memoria de cada precision (la tarjeta reporta coseno 0,980-1,000 respecto a float32) sirve para decidir que cuantizacion aplicar en despliegues reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del autor si reporta metricas de fidelidad y velocidad de cada variante, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,2 runs/s (GPU) | 1.493 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 472 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 471 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,985 | 24,1 runs/s (CPU) | 790 MB |
| q8 | 113 MB | CPU, WASM | 0,993 | 17,3 runs/s | 352 MB |
| yd-q4sf16 | 169 MB | GPU, CPU, WASM | 0,989 | 40,4 runs/s (GPU) | 1.115 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0,980 | no disponible | no disponible |

La fidelidad se expresa como similitud coseno de las salidas frente al grafo en float32 sobre entradas reales. Para `mxfp4` la fidelidad se midio decodificando los pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel que compute floats de 4 bits en la maquina de prueba.

## Requisitos de hardware

- VRAM estimada: la memoria de proceso registrada va de 352 MB (`q8`) a 1.493 MB (`fp16`) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la tarjeta unicamente indica como referencia una RTX 4070 Ti (12 GB) para los datos GPU; no se especifican otras GPU concretas.
- GPU de consumo: el modelo cabe en cualquier GPU consumer por su tamano de 113-472 MB por variante; `fp16` y `yd-q4sf16` se midieron a unas 40 runs/s en una RTX 4070 Ti.
- Opciones de despliegue: onnxruntime (Python, C++, C#), onnxruntime-web con WebGPU o WASM (versión 1.30 o posterior), TensorRT para `fp8` y `int8`, WebNN y NPU para `int16` e `int8`.
- Latencia y throughput: aproximadamente 40,2-40,4 runs/s en GPU (`fp16`, `yd-q4sf16`) y de 17,3 a 24,1 runs/s en CPU (`q8`, `int8`), donde un run es una llamada a cada componente sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-es-en-ONNX | no disponible | no disponible | es→en | Apache 2.0 | ONNX en 7 precisiones | Mismo base que Helsinki-NLP/opus-mt-es-en |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | es→en | Apache 2.0 | safetensors/PyTorch en el Hub | Modelo original; requiere transformers, sin variantes ONNX oficiales |
| Otros modelos es→en del proyecto OPUS-MT | no disponible | no disponible | varios pares | Apache 2.0 | safetensors/PyTorch | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo solo traduce espanol como idioma origen y ingles como destino; no sirve para otros pares ni para traduccion inversa.
- No se documentan sesgos conocidos ni evaluaciones de calidad de traduccion; la fidelidad reportada solo mide la similitud con el grafo float32, no la precision frente a traducciones de referencia.
- Riesgo de alucinacion no cuantificado: la model card no incluye evaluaciones de fidelidad de traduccion.
- La cuantizacion `mxfp4` no tiene kernel disponible en ONNX Runtime 1.29 para floats de 4 bits, por lo que no se reportan velocidad ni memoria; esta pensada para GPU que compute FP4.
- En navegador, la importacion antigua `onnxruntime-web` mantiene un proveedor WebGPU anterior que puede producir salidas incorrectas con algunos grafos `fp16`; es necesario onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`.
- La memoria y velocidad publicadas corresponden a carga ligera y a un hardware y version de ONNX Runtime concretos; en produccion pueden variar.
- Restricciones comerciales: la licencia Apache 2.0 permite uso comercial, siempre que se cumplan sus condiciones de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-es-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
