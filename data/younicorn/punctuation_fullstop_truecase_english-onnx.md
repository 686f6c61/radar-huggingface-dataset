# Younicorn/punctuation_fullstop_truecase_english-ONNX

## Resumen

`punctuation_fullstop_truecase_english-ONNX` es una distribucion en formato ONNX del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, un modelo especializado en restauracion de puntuacion (incluido el punto final) y truecasing para texto en ingles. El autor de esta conversion es el usuario de Hugging Face Younicorn, que publica los grafos ONNX en multiples precisiones dentro de un unico repositorio. El modelo base no es un modelo generativo de proposito general, sino un componente de preprocesado de PLN pensado para insertar mayusculas y signos de puntuacion en transcripciones ASR o texto sin normalizar.

El problema que resuelve es concreto: los sistemas de reconocimiento automatico del habla producen texto sin mayusculas ni puntuacion, lo que degrada tareas posteriores como la traduccion automatica, el resumen o la segmentacion de frases. Este modelo restaura esa informacion. La relevancia de esta version ONNX radica en que permite desplegar el modelo en entornos sin PyTorch: ONNX Runtime en Python, C++, C#, WebGPU o incluso wasm, con variantes cuantizadas que van de 53 MB a 152 MB.

El repositorio ocupa 0,6 GB e incluye siete precisiones (fp16, fp8, int16, mxfp4, q4f16, q8 y q8f16). No se dispone de informacion sobre arquitectura interna, numero de parametros ni longitud de contexto en la model card proporcionada; el modelo base es de la familia de modelos de puntuacion de 1-800-BAD-CODE, pero sus detalles tecnicos no se detallan aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de puntuacion y truecasing; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | ingles (por el nombre y el dataset fleurs-en; no se declara lista formal) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. Se trata de un modelo de la familia de puntuacion y truecasing de 1-800-BAD-CODE, orientado a una tarea de etiquetado secuencial (insercion de signos de puntuacion y conversion a mayusculas/minusculas correctas), no a generacion autoregresiva. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; para un modelo de esta categoria lo habitual seria entrenamiento supervisado sobre corpus con puntuacion, pero ese dato no esta confirmado en la informacion disponible.

La innovacion tecnica de esta publicacion es el empaquetado: se ofrecen grafos ONNX por componente y precision en rutas `onnx/{component}_{precision}.onnx`, con pesos externos adyacentes. El grafo float32 se usa como referencia para construir el resto y no se publica. Las variantes que perdian calidad fueron eliminadas del repositorio. Las mediciones de velocidad y VRAM se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo-CPU.

## Capacidades

- Restauracion de puntuacion en texto ingles sin puntuar (incluido el punto final, "fullstop").
- Truecasing: insercion de mayusculas correctas en nombres propios e inicios de frase.
- Ejecucion en ONNX Runtime desde Python, C++, C#, transformers.js, WebGPU y wasm.
- Despliegue en GPU, CPU, NPU y aceleradores TensorRT segun la precision elegida.
- Metricas de calidad medidas con `punct_f1` sobre el dataset fleurs-en (en torno al 80-81 % segun precision).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento: es un modelo de tarea unica.

## Casos de uso

- Postprocesado de transcripciones ASR: insertar mayusculas y puntuacion en la salida de un sistema de reconocimiento del habla antes de enviarla a traduccion automatica o resumen, usando la variante `q8` en CPU si no hay GPU disponible.
- Normalizacion de texto para pipelines de NLP: preparar corpus sin puntuar para modelos de traduccion o analisis sintactico, eligiendo `fp16` o `q8f16` en GPU para maximizar throughput.
- Despliegue en el navegador: usar la variante `q8f16` (compatible con wasm) o `fp16`/`q4f16` (WebGPU) para puntuar texto en aplicaciones web del lado del cliente sin servidor.
- Servicios de subtitulado: restaurar puntuacion en subtitulos generados automaticamente, con la variante `q4f16` (77 MB, 3477 items/s en la RTX 4070 Ti) para minimizar VRAM y latencia.
- Integracion en aplicaciones .NET o C++: cargar los grafos directamente con ONNX Runtime en estos lenguajes sin dependencia de Python ni PyTorch.
- Procesado por lotes de bajo coste: usar `q8` (53 MB, solo CPU) para normalizar grandes volumenes de texto en servidores sin GPU.
- Despliegue en NPU: usar la variante `int16` (A16W8) en hardware con unidad de procesamiento neuronal para inferencia de bajo consumo.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de la propia tarea (`punct_f1` sobre fleurs-en) y las mediciones de velocidad y VRAM en una RTX 4070 Ti. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

| Precision | Tamano | Calidad (punct_f1, fleurs-en) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 105 MB | 80,16 % | 2052,4 items/s | 365 MB |
| fp8 | 53 MB | 80,53 % | no medida | no medida |
| int16 | 152 MB | 80,43 % | no medida | no medida |
| mxfp4 | 77 MB | 81,41 % | no medida | no medida |
| q4f16 | 77 MB | 81,37 % | 3477,1 items/s | 339 MB |
| q8 | 53 MB | 80,09 % | no medida (CPU) | no medida (CPU) |
| q8f16 | 87 MB | 80,34 % | 3530,7 items/s | 347 MB |

## Requisitos de hardware

- VRAM estimada: entre 339 MB (`q4f16`) y 365 MB (`fp16`) en GPU segun las mediciones del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA; para `fp8` se requiere hardware FP8 y TensorRT; para `mxfp4`, GPU con soporte FP4 y TensorRT.
- Cabe en cualquier GPU de consumo: los tamanos (53-152 MB) y la VRAM (menos de 400 MB) lo permiten en tarjetas con 4 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU, TensorRT y compiladores para `mxfp4`; tambien ejecucion en NPU con `int16`.
- Latencia y throughput: medidos solo para `fp16` (2052,4 items/s), `q4f16` (3477,1 items/s) y `q8f16` (3530,7 items/s) en RTX 4070 Ti; el resto no tiene cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa relevante es entre las propias precisiones del repositorio (ver tabla de benchmarks): `q4f16` y `q8f16` ofrecen el mayor throughput medido con VRAM inferior a 350 MB, mientras que `fp16` es la opcion de mayor fidelidad estructural y `q8` la unica verificada para CPU.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado para texto en ingles; su uso con otros idiomas no esta respaldado por la documentacion.
- Tarea unica: no genera texto, no razona ni responde preguntas; solo inserta puntuacion y mayusculas.
- Sin datos de arquitectura ni parametros: no es posible estimar el contexto maximo ni el comportamiento con entradas muy largas.
- Riesgo de errores de puntuacion en texto ambiguo o dominios muy alejados del corpus de entrenamiento (la calidad medida es de en torno al 80 % de F1, no perfecta).
- Las cifras de velocidad y VRAM solo estan verificadas en una RTX 4070 Ti; en otro hardware pueden diferir.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english`.
- El repositorio no incluye el grafo float32 de referencia, por lo que no es posible reproducir la fidelidad declarada sin el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/punctuation_fullstop_truecase_english-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
