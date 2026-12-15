# Younicorn/whisper-tiny.en-ONNX

## Resumen

Younicorn/whisper-tiny.en-ONNX es un repositorio de grafos ONNX derivados del modelo de reconocimiento automatico del habla openai/whisper-tiny.en, publicado por el usuario Younicorn. El objetivo no es entrenar un modelo nuevo, sino ofrecer el mismo modelo Whisper tiny en formato ONNX con varias precisiones numericas listas para ejecutarse con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM o NPU.

El repositorio empaqueta cada componente del pipeline de Whisper (encoder, decoder y variantes fusionadas o divididas) en archivos `onnx/{component}_{precision}.onnx` con pesos externos en archivos `*.onnx_data`. Se ofrecen tres precisiones: fp16, fp32 e int16 (activaciones int16 y pesos int8, A16W8), descartando las variantes que perdian calidad o no aportaban nada.

Es relevante porque permite desplegar Whisper tiny.en en entornos sin PyTorch, con un peso reducido (76 MB en fp16) y con metricas de calidad y rendimiento medidas sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El modelo base solo transcribe en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper tiny (transformer encoder-decoder) exportado a ONNX |
| Parametros totales | no disponible (heredados de openai/whisper-tiny.en) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16, fp32, int16 (A16W8: activaciones int16, pesos int8) |
| Idiomas soportados | ingles (modelo base `.en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-tiny.en, un transformer encoder-decoder de Whisper en su variante tiny y entrenado exclusivamente para ingles. El repositorio no reentrena el modelo: exporta los grafos a ONNX y genera variantes de precision. Cada componente del pipeline (encoder y decoder, incluyendo la variante fusionada y el par dividido) se publica como un archivo ONNX independiente con su archivo de pesos externo asociado.

Las precisiones disponibles son fp16 (pesos y computo en float16), fp32 (referencia float32) e int16 (activaciones int16 con pesos int8). El autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico), y la calidad de transcripcion se reporta como WER sobre fleurs-en.

## Capacidades

- Transcripcion de voz a texto en ingles (speech-to-text) mediante el pipeline de Whisper.
- Ejecucion con ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y NPU, segun la precision.
- Variante fp16 apta para GPU, CPU, WebGPU y WASM.
- Variante fp32 apta para GPU, CPU, WebGPU y WASM.
- Variante int16 orientada a NPU, CPU, WebNN y WASM.
- No se documentan capacidades de traduccion, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de audio en aplicaciones de escritorio sin dependencia de PyTorch: cargando los grafos ONNX con ONNX Runtime en C++ o C# y ejecutando encoder y decoder sobre audio de hasta 30 segundos.
- Transcripcion en el navegador: la precision fp16 (76 MB) puede ejecutarse con WebGPU o WASM via transformers.js para dictado o subtitulado en cliente sin enviar audio al servidor.
- Servicio de subtitulado en tiempo casi real: con 41.2 runs/s en GPU (RTX 4070 Ti) en fp16, un pipeline puede procesar fragmentos de audio cortos con baja latencia.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8, 191 MB) esta pensada para NPU, CPU, WebNN y WASM, permitiendo inferencia en hardware de bajo consumo.
- Prototipado y evaluacion comparativa de precisiones: al publicar fp32, fp16 e int16 en un mismo repositorio, se puede medir el impacto de la cuantizacion en WER y en memoria (581 MB en fp16 frente a 865 MB en fp32).
- Integracion en pipelines de audio en produccion con requisitos de memoria acotados: fp16 reduce el peso a 76 MB y el uso de memoria del proceso a 581 MB en carga ligera.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 76 MB | transcripcion fleurs-en: WER 12.64 % | 41.2 runs/s (GPU) | 581 MB |
| fp32 | 151 MB | fidelidad al float32: referencia | 39.2 runs/s (GPU) | 865 MB |
| int16 | 191 MB | fidelidad al float32: 1.000 | no disponible | no disponible |

Notas del autor: una "run" es una llamada de cada componente sobre entradas grabadas; la memoria es la que ocupa el proceso en carga ligera y puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). No se publican resultados de benchmarks estandar como MMLU o HumanEval, al tratarse de un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta 581 MB de memoria de proceso en fp16 y 865 MB en fp32 en carga ligera.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, el tamano del grafo fp16 es de 76 MB y la memoria medida es de 581 MB.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 41.2 runs/s en fp16 y 39.2 runs/s en fp32 sobre RTX 4070 Ti; no se reportan cifras para CPU ni para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-tiny.en-ONNX | no disponible (base whisper-tiny.en) | no disponible (audio 30 s) | WER 12.64 % en fleurs-en (fp16) | apache-2.0 | ONNX en HF |
| openai/whisper-tiny.en | no disponible | no disponible (audio 30 s) | no disponible en la informacion | apache-2.0 | PyTorch en HF |
| Otras exportaciones ONNX de Whisper tiny.en | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion es el modelo base openai/whisper-tiny.en, del que este repositorio es una exportacion ONNX cuantizada. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Solo soporta ingles: el modelo base es la variante `.en`, por lo que no transcribe ni traduce otros idiomas.
- Riesgo de alucinacion y errores de transcripcion propios de Whisper tiny, agravado por la cuantizacion (WER 12.64 % en fleurs-en en fp16).
- La calidad de int16 solo se reporta como fidelidad coseno (1.000) frente al grafo float32, sin WER medido.
- Las metricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; pueden variar en otros entornos.
- La memoria reportada es en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia apache-2.0 heredada de openai/whisper-tiny.en, permisiva para uso comercial.
- Repositorio con pocas descargas (37) y sin likes; no hay evidencia de validacion por parte de la comunidad.
- El pipeline no esta declarado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-tiny.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
