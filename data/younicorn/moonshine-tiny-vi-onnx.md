# Younicorn/moonshine-tiny-vi-ONNX

## Resumen

`Younicorn/moonshine-tiny-vi-ONNX` es un paquete de grafos ONNX derivados de `UsefulSensors/moonshine-tiny-vi`, un modelo de reconocimiento automatico del habla (ASR) en vietnamita de la familia Moonshine, en su variante "tiny". El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`fp16`, `fp32`, `int16`, `q4` y `q8`) con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo resuelve la necesidad de ejecutar transcripcion de voz en vietnamita en entornos muy restringidos: desde GPU de consumo hasta CPU, WebGPU, WASM, WebNN o NPU, con tamanos de 38 MB a 147 MB por programa cargado. Es relevante porque ofrece una via portable y cuantizada de un modelo ASR pequeno, con medidas de fidelidad frente al grafo float32 y de velocidad y memoria tomadas sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El repositorio ocupa 1.6 GB, tiene 34 descargas y 0 likes, y la licencia es la del modelo base (`base-model-licence`, enlazada al repositorio de UsefulSensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX derivado de Moonshine tiny; la model card no describe la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp32`, `int16` (activaciones int16, pesos int8, A16W8), `q4` (pesos de 4 bits, computo float32), `q8` (int8 dinamico en pesos y activaciones) |
| Idiomas soportados | vietnamita (segun el sufijo `-vi` del modelo base; la model card no lista idiomas) |
| Licencia | `other` / `base-model-licence` (licencia de `UsefulSensors/moonshine-tiny-vi`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano por precision | `fp16`: 74 MB; `fp32`: 147 MB; `int16`: 72 MB; `q4`: 63 MB; `q8`: 38 MB |
| Libreria | onnx |
| Modelo base | UsefulSensors/moonshine-tiny-vi |
| Tamano del repositorio | 1.6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo indica que se trata de grafos ONNX de `UsefulSensors/moonshine-tiny-vi`, con componentes separados por precision en rutas `onnx/{component}_{precision}.onnx` y pesos externos adyacentes. Se menciona un `decoder_with_past_model` (lo que sugiere un esquema encoder-decoder con cache de decodificacion, coherente con la familia Moonshine), aunque no se detalla la arquitectura.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, etc.). La unica informacion tecnica relevante es el proceso de conversion y cuantizacion: el grafo float32 es la referencia a partir de la cual se construyen las demas precisiones, y se eliminaron las variantes que perdian calidad o no aportaban ganancia. Se advierte que `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en vietnamita, segun el modelo base `moonshine-tiny-vi`.
- Ejecucion portable mediante ONNX Runtime en Python, C++, C#, transformers.js y otros lenguajes con enlace a ONNX Runtime.
- Compatibilidad con multiples backends de ejecucion segun la precision: GPU con CUDA, CPU, WebGPU, WASM, WebNN y NPU.
- Cuantizacion seleccionable por precision, con fidelidad medida frente al grafo float32 (coseno de similitud).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo "thinking". Las etiquetas think no aparecen en la informacion disponible.

## Casos de uso

- Transcripcion de voz en vietnamita en navegador: con las variantes `fp16` o `fp32` ejecutadas sobre WebGPU o WASM, se puede integrar un cuadro de dictado o subtitulado en una aplicacion web sin backend, cargando grafos de 74 MB o 147 MB.
- Procesamiento en dispositivos de borde sin GPU: las variantes `q4` (63 MB) y `q8` (38 MB) estan pensadas para CPU y WASM, con un consumo de memoria medido de 100 MB y 80 MB respectivamente, adecuadas para Raspberry Pi, mini-PC o moviles con runtime ONNX.
- Inferencia acelerada en NPU: la precision `int16` (A16W8, 72 MB) declara compatibilidad con NPU y WebNN, util para portatiles con NPU integrada o aceleradores dedicados.
- Servicio de transcripcion en servidor con GPU de consumo: sobre una RTX 4070 Ti de 12 GB, `fp16` alcanza 38.9 ejecuciones por segundo y `fp32` 40.1, con 411 MB y 473 MB de memoria respectivamente, lo que permite atender varias peticiones concurrentes de audio corto.
- Integracion en aplicaciones .NET o C++ de escritorio: al publicar grafos ONNX estandar con pesos externos, un programa C# o C++ puede cargarlos con ONNX Runtime sin dependencias de Python ni de frameworks de deep learning.
- Pipelines de subtitulado o analitica de llamadas en vietnamita: la variante `q4` con 18.4 ejecuciones por segundo en CPU permite procesar lotes de audio en un i7-8700K sin GPU, con una fidelidad de 0.915 frente a float32.
- Prototipado y validacion de calidad: el grafo `fp32` publicado como referencia permite comparar la salida de las demas precisiones y decidir el compromiso calidad/velocidad/memoria antes de desplegar.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (WER, MMLU, etc.). Si publica medidas de fidelidad, velocidad y memoria de cada precision, tomadas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Una "ejecucion" es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Backends | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 74 MB | GPU, CPU, WebGPU, WASM | 1.000 | 38.9 runs/s (GPU) | 411 MB |
| `fp32` | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 40.1 runs/s (GPU) | 473 MB |
| `int16` | 72 MB | NPU, CPU, WebNN, WASM | 1.000 | no medida | no medida |
| `q4` | 63 MB | CPU, WASM | 0.915 | 18.4 runs/s | 100 MB |
| `q8` | 38 MB | CPU, WASM | 0.940 | 7.6 runs/s | 80 MB |

Notas de la model card: las celdas vacias indican que esa precision no se midio en sus propias condiciones; la memoria es la del proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es el de un programa cargado (un decoder fusionado o su par separado, no ambos).

## Requisitos de hardware

- VRAM estimada: no se publica VRAM por precision; la memoria de proceso medida es de 411 MB (`fp16`) y 473 MB (`fp32`) en GPU, y de 100 MB (`q4`) y 80 MB (`q8`) en CPU.
- GPU recomendadas: la model card solo cita una NVIDIA RTX 4070 Ti (12 GB) como plataforma de medida; no se enumeran otras GPU.
- GPU de consumo: si, cabe en cualquier GPU de consumo con CUDA para `fp16` y `fp32` (menos de 500 MB de proceso), y las variantes `q4`/`q8` no requieren GPU.
- CPU: `q4` y `q8` estan disenadas para CPU y WASM; `int16` para NPU, CPU, WebNN y WASM; `fp16` y `fp32` tambien pueden ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38.9 runs/s (`fp16`, GPU), 40.1 runs/s (`fp32`, GPU), 18.4 runs/s (`q4`, CPU) y 7.6 runs/s (`q8`, CPU). No hay datos de latencia por audio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se publican parametros, contexto ni benchmarks del modelo base ni de alternativas). Como referencia estructural, el propio repositorio deriva de `UsefulSensors/moonshine-tiny-vi`, que seria el modelo float original frente al cual se mide la fidelidad de estas conversiones.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-vi-ONNX | no disponible | no disponible | base-model-licence | ONNX (5 precisiones) | Hugging Face, 34 descargas |
| UsefulSensors/moonshine-tiny-vi | no disponible | no disponible | base-model-licence | no disponible | Hugging Face (modelo base) |
| Alternativas ASR vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al ser un modelo ASR en vietnamita, la calidad dependera del acento, ruido y dominio del audio, pero no hay datos al respecto.
- Riesgo de alucinacion: no se documenta para ASR; en transcripcion, los errores se manifiestan como sustituciones, omisiones o inserciones de texto, no como alucinacion generativa, pero no hay tasas de error publicadas.
- Limitaciones de contexto o idioma: solo se declara vietnamita por el sufijo `-vi`; no hay lista de idiomas ni longitud de audio maxima documentada.
- Precisiones: `q4` y `q8` pierden calidad frente a float32 (fidelidad 0.915 y 0.940); `int16` no incluye `decoder_with_past_model`, por lo que hay que usar el de `fp16`; las variantes que perdian calidad o no aportaban ganancia fueron eliminadas.
- Licencia: `other` / `base-model-licence`, heredada de `UsefulSensors/moonshine-tiny-vi`; no se detallan en la model card las condiciones de uso comercial, por lo que hay que consultar el enlace de la licencia del modelo base antes de desplegar en produccion.
- Caveats de produccion: la memoria medida es en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas de velocidad y memoria vacias para `int16` indican que no se midieron en sus propias condiciones.
- Repositorio de 1.6 GB: incluye todas las precisiones y pesos externos, por lo que conviene descargar solo los ficheros de la precision elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-vi-ONNX
- Modelo base (UsefulSensors/moonshine-tiny-vi): https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-tiny-vi
