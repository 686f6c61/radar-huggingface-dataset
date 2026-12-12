# Younicorn/PII-Tracer-ONNX

## Resumen

PII-Tracer-ONNX es una distribucion en formato ONNX del modelo perplexity-ai/PII-Tracer, publicada por el usuario Younicorn. Se trata de una conversion del modelo original de Perplexity AI a grafos ONNX en multiples precisiones (fp16, int16, int8, q8 y variantes propias "Youni Dynamic"), pensada para ejecutar la deteccion y enmascaramiento de informacion personal identificable (PII) en cualquier runtime compatible con ONNX Runtime: Python, C++, C#, transformers.js o WebGPU.

El modelo hereda la funcion del PII-Tracer original: identificar y enmascarar datos personales en texto. La contribucion de este repositorio no es el modelo en si, sino el empaquetado: ofrece todos los grafos ONNX con pesos externos en un unico repositorio, con tamanos que van desde 489 MB (yd-q4mf16) hasta 1.547 MB (fp16), lo que permite desplegarlo tanto en GPU de consumo como en CPU, NPU o navegador.

El repositorio tiene un tamano total de 6,4 GB y licencia MIT, la misma que el modelo base. Es relevante para equipos que necesitan ejecutar deteccion de PII en local, sin dependencia de frameworks de deep learning pesados y con opciones de cuantizacion adaptadas a distintos hardware. No se dispone de informacion sobre arquitectura, parametros ni contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (dinamica), q8f16, yd-q4mf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base perplexity-ai/PII-Tracer en la documentacion proporcionada. El repositorio unicamente describe el proceso de conversion a ONNX y las precisiones disponibles, sin detallar si se trata de un transformer, un modelo encoder, una arquitectura especifica para clasificacion de tokens u otra. Tampoco se indica el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el esquema de cuantizacion "Youni Dynamic", que selecciona el numero de bits por grafo (entre 4,85 y 9,0 bits de media segun la variante) manteniendo el computo en float16. La model card indica que las variantes que perdian calidad fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican; el resto se construye a partir de ellos y la calidad se mide como fidelidad al float32 mediante similitud coseno sobre entradas reales.

## Capacidades

- Deteccion y enmascaramiento de informacion personal identificable (PII) en texto, segun la funcion del modelo base.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU, CPU, NPU, TensorRT y WebAssembly segun la precision elegida.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enmascaramiento de PII en pipelines de datos: integrar el grafo ONNX en un proceso ETL que anonimice nombres, correos, telefonos y documentos antes de almacenarlos, ejecutandolo en CPU con la variante q8 (598 MB).
- Cumplimiento normativo en local: desplegar el modelo en infraestructura propia sin enviar datos a servicios externos, usando fp16 en GPU o int8 en NPU para entornos con requisitos de RGPD.
- Anonimizacion en el navegador: emplear las variantes wasm o WebGPU (por ejemplo yd-q8mf16, 674 MB) para procesar texto en el cliente con transformers.js, sin que los datos salgan del dispositivo.
- Filtrado de logs y trazas: ejecutar el modelo sobre registros de aplicacion para detectar y redactar datos personales antes de enviarlos a sistemas de observabilidad, aprovechando la baja huella de las variantes q4.
- Preprocesado para entrenamiento de modelos: limpiar corpus de texto de PII antes de usarlos en fine-tuning, con la variante int8 sobre TensorRT para alto throughput en servidor.
- Integracion en aplicaciones .NET o C++: cargar los grafos mediante ONNX Runtime nativo en servicios backend escritos en C# o C++, sin dependencias de Python.
- Despliegue en dispositivos edge o NPU: usar int16 o int8 (1.067 MB) en hardware con aceleradores de inferencia para procesamiento continuo de documentos.

## Benchmarks y rendimiento

La model card no publica metricas de tarea (WER, MASE u otras) con valores numericos; unicamente define como se medirian. La tabla de precisiones incluye la fidelidad al float32 medida por similitud coseno:

| Precision | Tamano | Fidelidad a float32 | Hardware |
|---|---|---|---|
| fp16 | 1.547 MB | 1.000 | GPU, WebGPU |
| int16 | 1.067 MB | 1.000 | NPU |
| int8 | 1.067 MB | 0.924 | NPU, TensorRT, CPU |
| q8 | 598 MB | 0.944 | CPU |
| q8f16 | 793 MB | 1.000 | GPU, wasm |
| yd-q4mf16 | 489 MB | 0.913 | GPU, CPU, wasm |
| yd-q4xf16 | 523 MB | 0.955 | GPU, CPU, wasm |
| yd-q8mf16 | 674 MB | 1.000 | GPU, CPU, wasm |
| yd-q8xf16 | 716 MB | 1.000 | GPU, CPU, wasm |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las columnas de velocidad y VRAM aparecen vacias en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de cada grafo oscila entre 489 MB y 1.547 MB, por lo que la VRAM necesaria sera del orden del tamano del grafo mas los buffers de activaciones.
- GPU recomendadas: la model card cita mediciones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; tambien se mencionan TensorRT y WebGPU.
- Cabe en GPU de consumo: si, todas las variantes caben en GPUs de consumo; las variantes q4 y q8 (489-716 MB) son adecuadas incluso para GPUs con poca memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU y WebAssembly. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no incluye cifras de velocidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La calidad de las variantes cuantizadas es inferior a la del float32 de referencia: int8 tiene fidelidad 0.924 y yd-q4mf16 0.913, lo que puede degradar la deteccion de PII en casos limite.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar directamente la fidelidad maxima.
- Las variantes yd-q4 no funcionan en WebGPU cuando algun MatMul queda a 8 bits, segun la model card.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- El repositorio tiene un unico descargador y cero likes en el momento de la consulta; es una publicacion de terceros, no oficial de Perplexity AI.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base perplexity-ai/PII-Tracer, ya que este repositorio solo replica su licencia.
- No se han publicado metricas de tarea ni de latencia, lo que dificulta estimar el rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/PII-Tracer-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/PII-Tracer
