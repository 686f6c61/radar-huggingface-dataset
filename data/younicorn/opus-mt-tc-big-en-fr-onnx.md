# Younicorn/opus-mt-tc-big-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-ONNX` es una distribucion en formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-fr`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traduccion de ingles a frances y se publica aqui como una coleccion de grafos ONNX en multiples precisiones (fp16, fp8, int16, int8, mxfp4, q4f16, q8 y una variante propietaria `yd-q4sf16`) con el objetivo de facilitar el despliegue en entornos heterogeneos: GPU, CPU, NPU, WebGPU, WebAssembly y TensorRT.

La relevancia de esta publicacion es practica mas que cientifica: no introduce una arquitectura nueva, sino que empaqueta un modelo Marian ya entrenado en grafos ONNX listos para ejecutarse con ONNX Runtime en Python, C++, C# o transformers.js. El repositorio ocupa 7,0 GB porque contiene todas las precisiones juntas, pero cada grafo individual pesa entre 554 MB y 1.500 MB, lo que permite elegir el compromiso entre calidad, velocidad y memoria.

El autor del empaquetado es el usuario `Younicorn`, que no modifica los pesos originales ni el entrenamiento, sino que exporta y cuantiza el modelo base. La licencia resultante es cc-by-4.0, heredada del modelo de Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (modelo base Helsinki-NLP/opus-mt-tc-big-en-fr) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), mxfp4 (bloques de 32), q4f16, q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16) |
| Idiomas soportados | ingles y frances (par de traduccion en-fr) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por Helsinki-NLP para sus modelos OPUS-MT. La variante `tc-big` corresponde a un tamano mayor dentro de esa familia y esta entrenada especificamente para el par ingles-frances. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO; estos detalles corresponden a la model card original de Helsinki-NLP, no incluida aqui.

La aportacion tecnica de esta publicacion es la exportacion a ONNX en ocho precisiones distintas, cada una pensada para un hardware objetivo: `fp16` para GPU y WebGPU, `fp8` para CUDA y TensorRT, `int16` e `int8` para NPU y CPU, `mxfp4` para GPUs con soporte FP4, `q4f16` para GPU y WebGPU, `q8` para CPU y `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo fp16) para GPU, CPU y wasm. Segun el autor, las variantes que perdian calidad fueron descartadas y no se listan; los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion automatica de texto de ingles a frances.
- Ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js.
- Despliegue en GPU (CUDA, WebGPU), CPU, NPU, WebAssembly y TensorRT segun la precision elegida.
- Inferencia en precisiones de 4, 8 y 16 bits con calidad medida frente al grafo float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion por lotes de documentacion tecnica: el grafo `q8` o `int8` puede ejecutarse en CPU para traducir grandes volumenes de texto ingles a frances sin GPU, con una fidelidad al float32 de 0,929 en el caso de `int8`.
- Traduccion en el navegador: la variante `fp16` o `q4f16` con WebGPU permite ofrecer traduccion en cliente mediante transformers.js, sin enviar el texto a un servidor.
- Servicio de traduccion de baja latencia en GPU: `fp16` alcanza 47,8 items/s en una RTX 4070 Ti con 1.922 MB de VRAM, adecuado para APIs de traduccion en tiempo real.
- Despliegue en dispositivos de borde con NPU: las variantes `int16` e `int8` estan pensadas para NPUs, lo que permite integrar traduccion en hardware de bajo consumo.
- Pipeline de localizacion de software: el modelo puede insertarse en un flujo CI/CD que traduzca cadenas de recursos del ingles al frances antes de empaquetar la aplicacion.
- Prototipado rapido en C# o C++: al ser grafos ONNX estandar, se cargan directamente desde aplicaciones de escritorio sin dependencias de Python.
- Traduccion de contenido editorial con requisitos de calidad: la variante `fp16` obtiene chrf 63,93 en wmt-en-fr, la mas alta de las precisiones publicadas, adecuada cuando prima la calidad sobre el coste.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de calidad y velocidad por precision, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo en las precisiones solo para CPU. La metrica de traduccion es chrf sobre wmt-en-fr (mayor es mejor); la fidelidad es la similitud coseno frente al grafo float32 (1 = identico).

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.500 MB | chrf 63,93 | 47,8 items/s | 1.922 MB |
| fp8 | 554 MB | fidelidad 0,997 | no disponible | no disponible |
| int16 | 1.041 MB | fidelidad 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | fidelidad 0,929 | no disponible | no disponible |
| mxfp4 | 725 MB | chrf 63,75 | no disponible | no disponible |
| q4f16 | 742 MB | chrf 63,20 | 41,1 items/s | 1.592 MB |
| q8 | 753 MB | chrf 63,61 | no disponible | no disponible |
| yd-q4sf16 | 618 MB | chrf 63,85 | 42,0 items/s | 1.471 MB |

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.471 MB (`yd-q4sf16`) y 1.922 MB (`fp16`) en las precisiones medidas en GPU; el resto de variantes no reporta consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para `fp16`; las mediciones se hicieron en una RTX 4070 Ti. `fp8` requiere hardware con soporte FP8 (CUDA o TensorRT) y `mxfp4` requiere GPUs con soporte FP4.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 2 GB o mas de VRAM; las variantes de 4 bits rondan los 1,5 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WebAssembly, TensorRT y NPUs para `int16`/`int8`.
- Latencia y throughput: 47,8 items/s con `fp16`, 42,0 items/s con `yd-q4sf16` y 41,1 items/s con `q4f16` en la RTX 4070 Ti; el resto de precisiones no reporta velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en-fr | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-fr-ONNX | no disponible | no disponible | chrf 63,93 (fp16, wmt-en-fr) | cc-by-4.0 | ONNX multi-precision |
| Helsinki-NLP/opus-mt-tc-big-en-fr | no disponible | no disponible | no disponible en esta ficha | cc-by-4.0 | safetensors / PyTorch |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible en esta ficha | cc-by-4.0 | safetensors / PyTorch |

La comparacion con alternativas de otros proyectos (por ejemplo, NLLB de Meta o M2M-100) no puede completarse con los datos disponibles, ya que no se han proporcionado sus metricas en esta informacion.

## Limitaciones y advertencias

- Solo traduce de ingles a frances; no es un modelo multilingue general.
- No se documentan sesgos especificos, pero al heredar el entrenamiento de OPUS-MT puede reflejar los sesgos presentes en los corpus paralelos utilizados.
- Riesgo de alucinacion y de traducciones infieles en textos muy especializados, dominios poco representados o frases ambiguas.
- La fidelidad de `int8` frente al float32 es 0,929, la mas baja de las precisiones publicadas; para produccion con requisitos estrictos de calidad conviene usar `fp16`, `int16` o `yd-q4sf16`.
- La licencia cc-by-4.0 permite uso comercial con atribucion; es obligatorio citar al autor original.
- El repositorio completo pesa 7,0 GB por incluir todas las precisiones; en produccion conviene descargar solo el grafo necesario.
- No se dispone de informacion sobre la longitud maxima de secuencia soportada ni sobre el rendimiento en textos largos.
- El modelo no soporta tool calling, agentes ni modalidades distintas del texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
