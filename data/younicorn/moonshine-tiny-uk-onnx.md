# Younicorn/moonshine-tiny-uk-ONNX

## Resumen

`Younicorn/moonshine-tiny-uk-ONNX` es una conversion a formato ONNX del modelo de reconocimiento automatico del habla (ASR) `UsefulSensors/moonshine-tiny-uk`, que a su vez deriva del modelo Moonshine Tiny de Moonshine AI especializado en ucraniano. El repositorio publica los grafos ONNX en varias precisiones (fp32, fp16, int16, q8 y q4) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, WebGPU o WASM) puede cargarlos directamente sin depender de PyTorch.

El modelo resuelve transcripcion de voz a texto en ucraniano con un tamano muy reducido: el grafo fp32 ocupa 147 MB y las variantes cuantizadas bajan hasta 38 MB (q8) o 63 MB (q4), lo que permite ejecucion en CPU, navegador o dispositivos embebidos. La relevancia actual radica en que facilita el despliegue de ASR en ucraniano fuera de infraestructura GPU, algo poco comun en modelos de reconocimiento de voz para idiomas con menos recursos.

El repositorio tiene 1,6 GB en total porque agrupa todas las precisiones y los pesos externos (`*.onnx_data`). El autor no publica datos de arquitectura ni de entrenamiento mas alla de la model card de cuantizacion; la informacion disponible se centra en fidelidad, velocidad y memoria de cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine Tiny; grafo ONNX con componentes encoder/decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos 4 bits, computo fp32) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | other (base-model-licence, heredada de `UsefulSensors/moonshine-tiny-uk`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens o si hubo fases de RLHF/DPO. La model card del repositorio solo documenta el proceso de exportacion a ONNX: cada componente del modelo base se convierte a un grafo `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes, y se publican cinco precisiones mas el grafo fp32 de referencia.

Las precisiones disponibles son: `fp32` (pesos y computo float32), `fp16` (pesos y computo float16), `int16` (activaciones int16 con pesos int8, tambien llamado A16W8), `q8` (int8 dinamico en pesos y activaciones) y `q4` (pesos de 4 bits con computo float32). El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Una advertencia tecnica concreta: la variante `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`. En navegador, WebGPU requiere `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]`; la importacion clasica de `onnxruntime-web` mantiene un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ucraniano.
- Ejecucion en multiples backends: GPU con CUDA, CPU, WebGPU, WASM y WebNN (segun la precision).
- Despliegue en navegador mediante `onnxruntime-web` (WebGPU y WASM).
- Integracion directa en programas Python, C++ y C# a traves de ONNX Runtime.
- Inferencia con pesos externos y grafos separados por componente (encoder, decoder, decoder_with_past).
- No se documentan capacidades de traduccion, diarizacion, puntuacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de audio en ucraniano en el navegador: cargando el grafo `q8` (38 MB) o `q4` (63 MB) con `onnxruntime-web` y WASM, se puede transcribir voz en tiempo real sin enviar audio a un servidor, util para aplicaciones de accesibilidad o dictado.
- Subtitulado offline de contenido en ucraniano: el grafo `fp16` (74 MB) en GPU o CPU permite procesar ficheros de audio en lote con buena fidelidad respecto a fp32 (1.000) y 39,3 ejecuciones por segundo en una RTX 4070 Ti.
- Asistentes de voz embebidos en dispositivos de baja potencia: la variante `int16` (72 MB) esta pensada para NPU, CPU, WebNN y WASM, adecuada para Raspberry Pi o moviles donde no hay GPU dedicada.
- Pipelines de atencion al cliente en ucraniano: transcripcion de llamadas o mensajes de voz en un backend C# o Python con ONNX Runtime, aprovechando que el modelo es ligero (78 MB de memoria en q8) y no requiere infraestructura GPU.
- Transcripcion en entornos con restricciones de red o privacidad: al ejecutarse localmente con pesos de decenas de megabytes, encaja en aplicaciones de salud, legal o administracion publica que no pueden subir audio a la nube.
- Prototipado rapido de ASR ucraniano en investigacion: el repositorio incluye todas las precisiones en un solo lugar, lo que permite comparar fidelidad, velocidad y memoria en un mismo entorno sin reexportar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (WER, MMLU, etc.) en la informacion disponible. La model card si incluye metricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 43,4 runs/s (GPU) | 479 MB |
| fp16 | 74 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,3 runs/s (GPU) | 409 MB |
| int16 | 72 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 38 MB | CPU, WASM | 0.867 | 7,5 runs/s | 78 MB |
| q4 | 63 MB | CPU, WASM | 0.953 | 18,8 runs/s | 100 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico). Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica cifra de VRAM; la memoria de proceso medida es de 479 MB en fp32, 409 MB en fp16, 78 MB en q8 y 100 MB en q4.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA y al menos 1 GB libre deberia bastar para fp32/fp16.
- Cabe en GPU de consumo: si, en tarjetas consumer con CUDA (RTX 4070 Ti o inferior) y tambien en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; `onnxruntime-web` 1.30+ para WebGPU y WASM; WebNN para la variante int16; transformers.js.
- Latencia y throughput: 43,4 ejecuciones/s en fp32 y 39,3 en fp16 sobre GPU; 18,8 ejecuciones/s en q4 y 7,5 en q8 sobre CPU (i7-8700K). No hay datos de latencia por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-uk-ONNX | no disponible | no disponible | fidelidad 0.867-1.000 frente a fp32; 7,5-43,4 runs/s | other (base-model-licence) | ONNX en HF |
| UsefulSensors/moonshine-tiny-uk | no disponible | no disponible | no disponible | base-model-licence | modelo base en HF |
| Moonshine Tiny (original, ingles) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos suficientes para comparar con alternativas como Whisper Tiny en ucraniano; la informacion proporcionada no incluye parametros, contexto ni WER de esos modelos.

## Limitaciones y advertencias

- Solo soporta ucraniano; no hay datos de otros idiomas.
- No se publican metricas de calidad ASR (WER) ni de sesgos; la fidelidad coseno mide solo la cercania al grafo fp32, no la precision de la transcripcion.
- La variante `q8` pierde bastante fidelidad (0.867) y es mas lenta en CPU (7,5 runs/s) que `q4` (18,8 runs/s), por lo que `q4` puede ser preferible en CPU.
- La variante `int16` no incluye `decoder_with_past_model`; hay que usar el de `fp16`, lo que complica el despliegue.
- En navegador, la importacion clasica de `onnxruntime-web` puede dar salidas incorrectas con grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30+ para WebGPU.
- La licencia es `other` (base-model-licence): es necesario revisar los terminos del modelo base `UsefulSensors/moonshine-tiny-uk` antes de uso comercial.
- El repositorio pesa 1,6 GB por incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.
- No hay informacion sobre datos de entrenamiento, por lo que no se pueden evaluar sesgos de dominio ni cobertura de acentos o ruido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Licencia: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
