# Younicorn/opus-mt-en-ar-ONNX

## Resumen

`Younicorn/opus-mt-en-ar-ONNX` es una redistribucion en formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-ar`, un sistema Marian NMT entrenado para traducir de ingles a arabe. El autor, Younicorn, no entrena un modelo nuevo: parte de los pesos originales de Helsinki-NLP y publica los grafos ONNX en siete precisiones distintas dentro de un unico repositorio, con los pesos externos en ficheros `*.onnx_data` junto a cada grafo.

La relevancia practica esta en la portabilidad: al estar en ONNX, el modelo se carga desde cualquier runtime compatible (Python, C++, C#, `transformers.js`, `onnxruntime-web`), lo que permite desplegar traduccion en navegador, en CPU sin GPU o en hardware con aceleradores especificos. La model card documenta calidad (fidelidad coseno frente al grafo float32), velocidad y memoria para cada variante, medida sobre una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El repositorio ocupa 2,4 GB en total porque agrupa todas las precisiones; en ejecucion solo se carga un componente cada vez. La variante mas ligera, `q8`, pesa 110 MB y la mas grande publicada, `int16`, 458 MB. La model card no indica el numero de parametros del modelo base ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, segun la etiqueta `marian` del repositorio) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (FP8 E4M3 W8A8), `int16` (A16W8), `int8` (W8A8 estatico), `q8` (int8 dinamico), `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo en fp16), `mxfp4` (MXFP4, flotantes de 4 bits en bloques de 32) |
| Idiomas soportados | Ingles (`en`) y arabe (`ar`) |
| Licencia | Apache-2.0 (heredada de `Helsinki-NLP/opus-mt-en-ar`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de variantes publicada en la model card (mediciones del autor):

| Precision | Tamano | Ejecuta en | Calidad (fidelidad a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 219 MB | GPU, CPU, WebGPU, WASM | 1.000 | 41,1 runs/s (GPU) | 1.255 MB |
| `fp8` | 168 MB | TensorRT, CUDA | 0,998 | No disponible | No disponible |
| `int16` | 458 MB | NPU, CPU, WebNN, WASM | 1.000 | No disponible | No disponible |
| `int8` | 457 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,978 | 22,1 runs/s (CPU) | 766 MB |
| `q8` | 110 MB | CPU, WASM | 0,991 | 17,7 runs/s | 339 MB |
| `yd-q4sf16` | 174 MB | GPU, CPU, WASM | 0,985 | 39,3 runs/s (GPU) | 1.109 MB |
| `mxfp4` | 154 MB | TensorRT, CPU | 0,982 | No disponible | No disponible |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-ar`, un sistema de traduccion neuronal de la familia OPUS-MT basado en Marian, con arquitectura transformer encoder-decoder (la etiqueta `marian` aparece explicitamente en los tags del repositorio). El repositorio derivado no modifica la arquitectura: solo exporta el grafo a ONNX y genera variantes cuantizadas a partir de un grafo float32 de referencia que, segun la model card, no se publica.

La model card no aporta datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en el material proporcionado. La innovacion tecnica del repositorio es la propia cadena de cuantizacion: se documentan precisiones W8A8 (`int8`), int8 dinamico (`q8`), A16W8 (`int16`), FP8 E4M3 (`fp8`), MXFP4 con bloques de 32 y una precision propia denominada `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo en float16). Segun el autor, las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan.

## Capacidades

- Traduccion automatica de ingles a arabe en el pipeline `translation`.
- Exportacion a ONNX ejecutable en ONNX Runtime para Python, C++, C# y `transformers.js`.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o superior (proveedor WebGPU o WASM).
- Ejecucion en CPU, GPU CUDA, TensorRT, NPU y WebNN segun la precision elegida.
- Siete niveles de precision que permiten intercambiar tamano, memoria y fidelidad frente al grafo float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento; el modelo es exclusivamente de traduccion.

## Casos de uso

- Traduccion en navegador sin backend: con `onnxruntime-web` 1.30+ y el proveedor WebGPU, la variante `fp16` o `yd-q4sf16` puede traducir texto de ingles a arabe en cliente, sin enviar datos a un servidor.
- Traduccion en el dispositivo sin GPU: la variante `q8` (110 MB y 339 MB de memoria en ejecucion) cabe en un portatil o en un contenedor de CPU modesto con 17,7 runs/s medidos por el autor.
- Servicio de traduccion de bajo coste en CPU: `int8` ofrece 22,1 runs/s en un Intel i7-8700K con 766 MB de memoria, adecuado para volumenes moderados sin GPU.
- Procesamiento por lotes en un pipeline de datos: la variante `fp16` a 41,1 runs/s en GPU permite traducir corpus grandes de ingles a arabe en procesos offline gestionados con ONNX Runtime.
- Integracion en aplicaciones .NET o C++: el formato ONNX con pesos externos permite cargar el modelo desde C# o C++ sin dependencias de ecosistema Python, util en herramientas de escritorio que localizan contenido al arabe.
- Despliegue en hardware con NPU o WebNN: las variantes `int16` e `int8` estan pensadas para aceleradores de inferencia que no tienen soporte completo de CUDA.
- Aceleracion con TensorRT: las variantes `fp8` e `int8` estan etiquetadas para TensorRT, lo que permite servir la traduccion sobre GPUs de centro de datos con kernels optimizados.
- Traduccion en entornos aislados: al ser pesos auto-contenidos en ficheros locales, encaja en despliegues sin acceso a Internet, como sistemas internos de documentacion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad de traduccion (BLEU, chrF o similares). Los unicos datos cuantitativos son las mediciones de rendimiento y fidelidad del propio autor, recogidas en la tabla de especificaciones. Segun sus notas, la fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales; "una ejecucion" es una llamada de todos los componentes del modelo sobre entradas grabadas. Los valores vacios en la model card indican que esa magnitud no se midio en las condiciones propias de esa precision.

## Requisitos de hardware

- Memoria del proceso medida por el autor sobre una RTX 4070 Ti de 12 GB y un i7-8700K: 339 MB con `q8`, 766 MB con `int8`, 1.109 MB con `yd-q4sf16` y 1.255 MB con `fp16`.
- Cabe en cualquier GPU de consumo: la propia medicion se hizo en una RTX 4070 Ti; los grafos van de 110 MB a 458 MB, por lo que tambien caben en GPUs de gama media y en iGPU.
- En CPU funciona con `q8`, `int8`, `int16`, `yd-q4sf16` y `mxfp4`; la model card indica 17,7 runs/s con `q8` y 22,1 runs/s con `int8` en un i7-8700K.
- `fp8` y `mxfp4` apuntan a kernels especificos: `fp8` requiere TensorRT o CUDA y `mxfp4` esta pensado para GPUs que computan FP4; segun el autor, ONNX Runtime 1.29 no tiene kernel para MXFP4 en su maquina de pruebas y la calidad de `mxfp4` se midio decodificando los pesos a float16, sin datos de velocidad ni memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `transformers.js` y `onnxruntime-web` 1.30+ para navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Aviso del autor sobre navegador: hay que importar `onnxruntime-web/webgpu` 1.30 o superior y crear la sesion con `executionProviders: ["webgpu"]`; con el import plano `onnxruntime-web`, algunos grafos `fp16` producen salidas incorrectas. WASM funciona desde cualquiera de los dos imports.
- Latencia: no publicada de forma desagregada; solo se ofrecen tasas de ejecuciones por segundo para `fp16`, `int8`, `q8` y `yd-q4sf16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-ar-ONNX` | No disponible | No disponible | 41,1 runs/s (`fp16`, GPU); 22,1 runs/s (`int8`, CPU); fidelidad 0,978-1,000 a fp32 | Apache-2.0 | Hugging Face, formato ONNX |
| `Helsinki-NLP/opus-mt-en-ar` | No disponible | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (modelo base, sin cuantizar a ONNX) |
| Otras variantes ONNX de la familia OPUS-MT | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en el material proporcionado, por lo que no es posible establecer una comparativa de calidad de traduccion.

## Limitaciones y advertencias

- Solo cubre la direccion ingles a arabe; no se documenta traduccion inversa.
- No hay datos publicados de calidad de traduccion (BLEU, chrF) ni evaluaciones independientes; la unica metrica de calidad es la fidelidad coseno frente al grafo float32, que mide fidelidad al original, no calidad linguistica.
- La model card no indica el numero de parametros ni la longitud de contexto, datos necesarios para dimensionar licencias de contexto largas.
- `mxfp4` no tiene mediciones de velocidad ni memoria en la maquina de pruebas del autor, y requiere GPUs con soporte de computo FP4.
- Con el import plano `onnxruntime-web`, algunos grafos `fp16` producen salidas erroneas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- El repositorio pesa 2,4 GB porque contiene todas las precisiones; descargarlo completo puede ser innecesario si solo se usa una variante.
- Existen sesgos conocidos de los modelos OPUS-MT en genero, registro y variedades dialectales del arabe, pero no estan documentados en la informacion disponible.
- El modelo base no aplica filtros de salida; en traduccion de contenido sensible conviene validacion adicional en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales del modelo base.

## Enlaces

- [Younicorn/opus-mt-en-ar-ONNX en Hugging Face](https://huggingface.co/Younicorn/opus-mt-en-ar-ONNX)
- [Helsinki-NLP/opus-mt-en-ar (modelo base)](https://huggingface.co/Helsinki-NLP/opus-mt-en-ar)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
