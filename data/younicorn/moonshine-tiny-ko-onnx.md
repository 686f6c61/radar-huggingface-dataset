# Younicorn/moonshine-tiny-ko-ONNX

## Resumen

`Younicorn/moonshine-tiny-ko-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla (ASR) `UsefulSensors/moonshine-tiny-ko`, una variante en coreano de la familia Moonshine de Moonshine AI. El repositorio no entrena un modelo nuevo: convierte el modelo base a multiples precisiones ONNX para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda ejecutarlo directamente sin depender de PyTorch.

La relevancia practica esta en la portabilidad y el coste: ofrece cinco precisiones (fp32, fp16, int16, q4 y q8) en un unico repositorio, con tamanos que van de 28 MB a 109 MB por programa cargado, lo que permite desplegar transcripcion de voz en GPU, CPU, WebGPU, WASM, WebNN y NPU. El modelo base es de tipo "tiny", pensado para inferencia en tiempo real en dispositivos con recursos limitados.

El autor de la conversion es Younicorn y el modelo base es `UsefulSensors/moonshine-tiny-ko`. La licencia es la del modelo base (`base-model-licence`, categorizada como "other").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador tipo transformer para ASR (familia Moonshine); grafo ONNX con componentes separados (encoder, decoder, decoder_with_past) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), q4 (pesos 4 bits, computo fp32), q8 (int8 dinamico en pesos y activaciones) |
| Idiomas soportados | coreano (variante `-ko` del modelo base); no se detallan otros idiomas |
| Licencia | other / base-model-licence (la de `UsefulSensors/moonshine-tiny-ko`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nombres `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Moonshine, un diseno de ASR encoder-decoder orientado a eficiencia en dispositivos. El repositorio ONNX expone los componentes por separado: encoder, decoder y decoder_with_past (este ultimo para decodificacion autoregresiva con cache KV). El autor indica que no existe `decoder_with_past_model` en la precision `int16` y recomienda usar el de `fp16` en su lugar.

No hay informacion sobre el entrenamiento del modelo base en la documentacion proporcionada: no se detallan numero de tokens, composicion del dataset, ni si hubo RLHF/DPO. La conversion a ONNX no implica reentrenamiento; las precisiones se obtienen por cuantizacion del grafo float32 de referencia. El autor midio la fidelidad de cada precision como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico): fp16 e int16 obtienen 1.000, mientras que q4 y q8 obtienen 0.879. Las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano: transcripcion de audio a texto mediante el codificador-decodificador Moonshine.
- Decodificacion autoregresiva con cache KV (`decoder_with_past`) para reducir coste en secuencias largas.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de multiples backends de ejecucion: GPU (CUDA), CPU, WebGPU, WASM, WebNN y NPU segun la precision.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, vision, tool calling ni agentes; es un modelo especifico de ASR.
- No se documenta soporte multilingue mas alla de la variante coreana.

## Casos de uso

- Transcripcion de voz en tiempo real en aplicaciones de escritorio: con fp16 (55 MB) o fp32 (109 MB) sobre GPU se alcanzan 39,0 y 44,1 ejecuciones por segundo respectivamente en una RTX 4070 Ti, suficiente para streaming de audio con baja latencia.
- Subtitulado y notas de reunion en coreano: el modelo convierte audio a texto en local, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistentes de voz embebidos en navegador: las precisiones fp16 y fp32 corren sobre WebGPU y WASM, y q4/q8 sobre WASM, permitiendo transcripcion en cliente sin backend.
- Procesamiento por lotes en servidores sin GPU: q4 (56 MB, 19,3 ejecuciones/s, 104 MB de memoria) y q8 (28 MB, 7,5 ejecuciones/s, 79 MB) estan pensados para CPU y WASM, con huella de memoria reducida.
- Despliegue en dispositivos con NPU o aceleradores web: la precision int16 (62 MB, fidelidad 1.000) esta orientada a NPU, CPU, WebNN y WASM.
- Integracion en pipelines C++/C# existentes: al ser grafos ONNX con pesos externos, cualquier programa con ONNX Runtime puede cargarlos directamente sin dependencias de Python.
- Prototipado de ASR en coreano con bajo coste de infraestructura: el modelo tiny y las cuantizaciones q4/q8 permiten pruebas en equipos de gama baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, CER) en la informacion disponible. El autor solo publica metricas de fidelidad frente al grafo float32 y de velocidad/memoria en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,0 runs/s (GPU) | 389 MB |
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 44,1 runs/s (GPU) | 443 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no medido | no medido |
| q4 | 56 MB | CPU, WASM | 0.879 | 19,3 runs/s | 104 MB |
| q8 | 28 MB | CPU, WASM | 0.879 | 7,5 runs/s | 79 MB |

Notas del autor: una ejecucion equivale a una llamada de cada componente sobre entradas grabadas; la memoria es la del proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano corresponde a un programa cargado (decoder fusionado o su par separado, no ambos).

## Requisitos de hardware

- VRAM estimada: no se publica VRAM especifica; la memoria de proceso medida en carga ligera es de 389 MB (fp16) y 443 MB (fp32) en GPU, y de 104 MB (q4) y 79 MB (q8) en CPU.
- GPU recomendadas: el autor valido sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, con fp16/fp32 sobre una RTX 4070 Ti; el consumo de memoria (<450 MB) sugiere compatibilidad con GPU de gama media y baja, aunque no se aportan medidas en esas tarjetas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; backends CUDA, CPU, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 44,1 runs/s (fp32, GPU), 39,0 runs/s (fp16, GPU), 19,3 runs/s (q4, CPU) y 7,5 runs/s (q8, CPU) en el entorno medido; no se reportan latencias por audio ni throughput en otras GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base `UsefulSensors/moonshine-tiny-ko` es el mismo modelo sin cuantizar; las alternativas de la familia Moonshine (variantes tiny/base en otros idiomas) no se detallan en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-ko-ONNX | no disponible | no disponible | other (base-model-licence) | ONNX (fp32/fp16/int16/q4/q8) | Hugging Face, 32 descargas |
| UsefulSensors/moonshine-tiny-ko | no disponible | no disponible | other (base-model-licence) | no disponible | Hugging Face (modelo base) |
| Otras variantes Moonshine | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especifico de ASR en coreano: no es un modelo de proposito general y no se documentan capacidades fuera de la transcripcion de voz.
- Fidelidad reducida en cuantizacion: q4 y q8 tienen una similitud coseno de 0.879 frente a fp32, lo que puede degradar la calidad de transcripcion; para maxima fidelidad usar fp16, fp32 o int16 (1.000).
- `decoder_with_past_model` ausente en int16: hay que usar el de fp16, lo que implica mezclar precisiones.
- Licencia restrictiva: la licencia es "other" (`base-model-licence`), heredada del modelo base; es necesario revisar los terminos en `UsefulSensors/moonshine-tiny-ko` antes de cualquier uso comercial.
- Riesgo de alucinacion y errores de transcripcion: no se publican metricas WER/CER que permitan acotar el error esperado.
- Memoria dependiente del runtime: las cifras de memoria son de carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Mediciones limitadas a un unico entorno (RTX 4070 Ti + i7-8700K, ONNX Runtime 1.29); el rendimiento en otros hardware no esta verificado.
- Repositorio con muy baja adopcion (32 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-tiny-ko
