# Younicorn/moonshine-base-ONNX

## Resumen

Moonshine-base-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Moonshine Base, desarrollado originalmente por UsefulSensors (Moonshine AI) y empaquetado por el usuario Younicorn. El repositorio no entrena un modelo nuevo: exporta los grafos del modelo base a ONNX Runtime en varias precisiones, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin depender de PyTorch.

El modelo base Moonshine es un sistema de transcripcion de voz optimizado para eficiencia computacional, pensado para ejecutarse en dispositivos con recursos limitados. Esta version ONNX incluye tres precisiones publicadas (`fp16`, `int16` y `yd-q4mf16`), con tamanos de entre 157 MB y 285 MB, lo que permite desplegarlo desde GPUs consumer hasta CPUs y entornos WebAssembly.

Su relevancia actual radica en la portabilidad: al ofrecer grafos ONNX con pesos externos, facilita la integracion en pipelines de produccion heterogeneos y en aplicaciones de navegador o edge computing, manteniendo la licencia MIT del modelo original. El repositorio ocupa 0,6 GB y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine, ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), yd-q4mf16 (Youni Dynamic, 4,85 bits de media) |
| Idiomas soportados | no disponible (la model card reporta evaluacion en fleurs-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Moonshine, mas alla de que se trata de un sistema de reconocimiento automatico del habla. Este repositorio es una exportacion a ONNX del modelo `UsefulSensors/moonshine-base`, organizada como un grafo por componente y precision con el patron `onnx/{component}_{precision}.onnx`, acompanado de ficheros de pesos externos `*.onnx_data`.

No se especifican en la informacion proporcionada los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica que los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones, pero no se publican. Las variantes que perdian calidad fueron eliminadas y no se listan.

## Capacidades

- Transcripcion de voz a texto (ASR) en ingles, segun la evaluacion reportada en el dataset FLEURS (`fleurs-en`).
- Ejecucion en multiples precisiones: `fp16` para GPU y WebGPU, `int16` para NPU y `yd-q4mf16` para GPU, CPU y wasm.
- Carga directa desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js).
- Despliegue en navegador mediante WebGPU y WebAssembly.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla del ASR ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto en tiempo real (hasta 21,1 veces tiempo real en `yd-q4mf16`) y puede integrarse en aplicaciones de escritorio mediante ONNX Runtime.
- Subtitulado automatico en aplicaciones web: con la variante `yd-q4mf16` ejecutable en wasm y WebGPU, es posible generar subtitulos en el navegador sin enviar audio a un servidor.
- Asistentes de voz en dispositivos edge: la precision `int16` orientada a NPU permite desplegar transcripcion en hardware de bajo consumo.
- Procesamiento por lotes de archivos de audio: la variante `fp16` en GPU (860 MB de VRAM) permite transcribir grandes volumenes de audio con throughput alto.
- Integracion en pipelines de C# o C++: al ser grafos ONNX, se pueden cargar desde aplicaciones nativas sin dependencias de Python ni PyTorch.
- Prototipado rapido de funcionalidades de voz: el reducido tamano (157-285 MB) y la licencia MIT facilitan incorporar ASR en productos comerciales sin coste de licencia.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU.

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| `fp16` | 285 MB | transcripcion fleurs-en: WER 15,23 % | 20,5x tiempo real | 860 MB |
| `int16` | 195 MB | fidelidad a float32: 1,000 (coseno) | no disponible | no disponible |
| `yd-q4mf16` | 157 MB | transcripcion fleurs-en: WER 8,54 % | 21,1x tiempo real | 602 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 860 MB para `fp16`, 602 MB para `yd-q4mf16`; `int16` sin dato de VRAM (orientado a NPU).
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA para `fp16` y `yd-q4mf16`.
- Cabe en GPU consumer: si, con menos de 1 GB de VRAM en las variantes medidas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WebAssembly.
- Latencia y throughput: 20,5x tiempo real (`fp16`) y 21,1x tiempo real (`yd-q4mf16`) en la RTX 4070 Ti; sin datos para `int16`, `mxfp4` ni `fp8`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones con otros modelos ASR en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo base Moonshine de UsefulSensors esta disenado para eficiencia en dispositivos, y esta exportacion ONNX anade portabilidad multiplataforma respecto a la version original en PyTorch.

## Limitaciones y advertencias

- Solo se reporta evaluacion en ingles (`fleurs-en`); el soporte de otros idiomas no esta documentado.
- Calidad variable segun precision: `fp16` presenta un WER de 15,23 % frente al 8,54 % de `yd-q4mf16` en el mismo dataset, lo que sugiere diferencias de calidad entre variantes.
- `int16` esta pensado para NPU y no tiene mediciones de velocidad ni VRAM publicadas.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad exacta de las conversiones.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto para el modelo base.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base
