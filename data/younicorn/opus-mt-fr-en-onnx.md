# Younicorn/opus-mt-fr-en-ONNX

## Resumen

`opus-mt-fr-en-ONNX` es la conversion a ONNX del modelo de traduccion automatica neuronal `Helsinki-NLP/opus-mt-fr-en`, publicado por el usuario Younicorn. El modelo original forma parte del proyecto OPUS-MT de la Universidad de Helsinki y traduce de frances a ingles usando una arquitectura Transformer encoder-decoder estilo Marian. Esta version no entrena un modelo nuevo: reempaqueta los pesos del original en grafos ONNX e incorpora multiples precisiones cuantizadas en un unico repositorio.

El interes de esta ficha radica en la disponibilidad de siete formatos de precision distintos (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`) con requisitos de hardware y tamanos de fichero radicalmente diferentes, desde 107 MB (`q8`) hasta 438 MB (`int16`). Todos los grafos son directamente cargables por cualquier programa de ONNX Runtime en Python, C++, C#, transformers.js, WebGPU o WASM, lo que facilita despliegues ligeros en entornos sin GPU o incluso en navegador.

El repositorio ocupa 3,7 GB en total, dado que incluye todos los ficheros de peso por precision, aunque cada despliegue solo necesita cargar la variante elegida. La licencia apache-2.0 heredada del modelo base permite uso comercial sin restricciones atributivas significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits media, computo fp16), mxfp4 (bloques de 32, 4-bit float) |
| Idiomas soportados | frances (fr) a ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Pipeline | translation |
| Repositorio | 3,7 GB totales (multiples precisiones) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo `Helsinki-NLP/opus-mt-fr-en`, un Transformer encoder-decoder del proyecto OPUS-MT. No se han publicado detalles especificos sobre el numero de capas, dimension de atencion o tokens de entrenamiento en la model card de esta version ONNX. La tarea es traduccion unidireccional frances-ingles.

La aportacion de Younicorn consiste en la conversion y cuantizacion del modelo original a siete precisiones distintas con ONNX Runtime 1.29, midiendo fidelidad frente al grafo float32 de referencia. Segun la tabla proporcionada, `int16` alcanza una similitud coseno de 1,000 frente al original, `fp8` de 0,998, `int8` de 0,982. Las variantes que perdieron calidad o no aportaron mejora fueron eliminadas. La variante `mxfp4` almacena pesos en formato MXFP4 (OCP Microscaling) y esta pensada para GPUs que computen FP4, aunque en el momento de la medicion ONNX Runtime 1.29 no disponia de kernel nativo.

## Capacidades

- Traduccion de texto de frances a ingles, unica direccion soportada.
- Ejecucion en GPU, CPU, WebGPU, WebNN, WASM y NPU (segun la precision).
- Compatible con TensorRT en las variantes `fp8`, `int8` y `mxfp4`.
- Ejecutable en navegador via onnxruntime-web 1.30 o superior (con `executionProviders: ["webgpu"]` para WebGPU).
- Llamable desde Python, C++, C# y transformers.js.
- No se han documentado capacidades de tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica francesa al ingles en un pipeline de preprocesado: cualquier variante `q8` (107 MB) permite desplegar el modelo en CPUs modestas con 16,3 ejecuciones por segundo, integrable en scripts Python con ONNX Runtime.
- Procesado batch de articulos o noticias en servidores sin GPU: la variante `int8` (437 MB) corre a 26 ejecuciones por segundo en CPU y mantiene una fidelidad de 0,982 frente al modelo float32.
- Traduccion en tiempo real en el navegador: las variantes ligeras `q8` o `yd-q4sf16` con onnxruntime-web (WASM o WebGPU) permiten traducir texto de usuario sin enviar datos a un servidor.
- Aplicaciones de escritorio en C# o C++: el formato ONNX unificado con pesos externos se integra en clientes nativos sin dependencias de Python.
- Pipelines de traduccion en produccion con requisitos de latencia baja: la variante `fp16` en GPU RTX 4070 Ti (12 GB) alcanza 37,8 ejecuciones por segundo con 623 MB de memoria, adecuada para traduccion interactiva.
- Servicios de microtraduccion en edge computing o dispositivos con NPU: la variante `int16` se ejecuta en NPU y mantiene fidelidad de 1,000 respecto al float32.
- Evaluacion comparativa de metodos de cuantizacion en investigacion: al incluir todas las precisiones en un mismo repositorio, permite medir el compromiso entre memoria, velocidad y calidad sin cambiar de modelo base.

## Benchmarks y rendimiento

Metricas de calidad y rendimiento reportadas por el autor en RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 212 MB | wmt-fr-en chrf 60,30 | 37,8 runs/s (GPU) | 623 MB |
| fp8 | 163 MB | fidelidad 0,998 | 37,6 runs/s | 523 MB |
| int16 | 438 MB | fidelidad 1,000 | no disponible | no disponible |
| int8 | 437 MB | fidelidad 0,982 | 26,0 runs/s (CPU) | 734 MB |
| q8 | 107 MB | wmt-fr-en chrf 60,39 | 16,3 runs/s | 324 MB |
| yd-q4sf16 | 157 MB | wmt-fr-en chrf 59,69 | 36,9 runs/s (GPU) | 515 MB |
| mxfp4 | 148 MB | wmt-fr-en chrf 59,82 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales, dado que el modelo solo realiza traduccion.

## Requisitos de hardware

- VRAM estimada segun la tabla del autor: entre 324 MB (`q8`) y 734 MB (`int8`) en carga ligera. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midio en RTX 4070 Ti (12 GB), pero por el tamano del modelo cabe en cualquier GPU consumer con 2 GB o mas.
- Cabe en cualquier GPU consumer actual (RTX 3050, GTX 1650, integradas con WebGPU) en todas las precisiones.
- Tambien se ejecuta en CPU en `int8`, `q8`, `int16`, `fp16`, `yd-q4sf16` y `mxfp4`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Web, WebNN), TensorRT (solo `fp8`, `int8` y `mxfp4`), cualquier runtime compatible con ONNX. No se documentan recetas especificas para vLLM, llama.cpp u Ollama porque no son formatos compatibles con estos modelos ONNX de Marian.
- Throughput medido: 37,8 runs/s en GPU (`fp16`), 26,0 runs/s en CPU (`int8`), 16,3 runs/s (`q8`). Latencia por debajo de 100 ms por llamada en GPU segun esas cifras.
- Requisito software para navegador: onnxruntime-web 1.30 o superior; el import `onnxruntime-web/webgpu` es obligatorio para WebGPU correcto y para `yd-q4sf16`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Younicorn/opus-mt-fr-en-ONNX | Marian ONNX cuantizado | fr -> en | apache-2.0 | HF, 7 precisiones | Repositorio multi-precision orientado a despliegue |
| Helsinki-NLP/opus-mt-fr-en | Marian PyTorch | fr -> en | apache-2.0 | HF | Modelo base original, sin variantes cuantizadas |
| Helsinki-NLP/opus-mt-en-fr | Marian PyTorch | en -> fr | apache-2.0 | HF | Direccion inversa del par fr-en |
| M2M100-418M (Facebook) | Transformer multilingue | 100 idiomas | MIT | HF | Mucho mayor y multilingue, mas recursos |

No se dispone de datos comparativos de benchmarks con otros modelos en la informacion proporcionada, salvo la metrica chrf 60,30 en `wmt-fr-en` para `fp16`, que permite comparar contra el original si se ejecutase el mismo corpus.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce frances a ingles. Para ingles a frances hace falta otro modelo.
- Calidad limitada en dominios especializados (medico, legal, tecnico muy especifico) al proceder de un modelo Marian de tamano moderado entrenado sobre datos OPUS.
- Riesgo de alucinacion o de traduccion incorrecta en textos ambiguos, homonimos o con sintaxis compleja, habitual en modelos de traduccion neuronal pequenos.
- No se ha documentado el tratamiento de textos largos; los modelos Marian suelen estar limitados a unos pocos cientos de tokens por oracion.
- La variante `mxfp4` no tiene medicion de velocidad ni memoria en ONNX Runtime 1.29; su uso requiere un runtime con kernel FP4.
- La variante `fp8` solo se ejecuta en TensorRT o CUDA con soporte FP8.
- En WebGPU, el import antiguo `onnxruntime-web` rompe `yd-q4sf16` y algunos grafos `fp16` dan salidas incorrectas; es necesario onnxruntime-web 1.30 o superior.
- Si se usan varias precisiones en el mismo proceso, ONNX Runtime reservara memoria para cada sesion; conviene cargar solo la variante necesaria.
- Aunque la licencia es apache-2.0 y permite uso comercial, el modelo original OPUS-MT se entreno sobre corpus OPUS que pueden tener terminos que conviene revisar en usos comerciales especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Proyecto OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- OCP Microscaling (MXFP4): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
