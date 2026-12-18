# Younicorn/moonshine-tiny-zh-ONNX

## Resumen

`Younicorn/moonshine-tiny-zh-ONNX` es una exportación a ONNX del modelo de reconocimiento automático de voz `UsefulSensors/moonshine-tiny-zh`, un modelo Moonshine de tamano "tiny" especializado en transcripcion de audio en chino (`zh`). Lo publica el usuario Younicorn como un repositorio que reune, en un unico lugar, todas las precisiones disponibles del modelo base en formato ONNX (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

La relevancia de esta ficha radica en que el modelo base esta disenado para ASR de bajo coste computacional (familia Moonshine, orientada a dispositivos y navegador), y esta exportacion anade variantes cuantizadas (fp32, fp16, int16, q8, q4) con metricas de fidelidad frente al grafo fp32 y de velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Con un peso por programa de entre 37 MB y 109 MB, el modelo cabe en entornos muy limitados, incluidos navegadores via WebGPU o WASM.

El repositorio ocupa 0,6 GB en total, tiene 69 descargas y 0 likes en el momento de la consulta, y se publico en diciembre de 2026. La licencia es "other", heredada del modelo base (`UsefulSensors/moonshine-tiny-zh`), por lo que las condiciones de uso comercial dependen de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo Moonshine (ASR encoder-decoder) exportado a grafos ONNX; componentes separados (`{componente}_{precision}.onnx`) con pesos externos `.onnx_data` |
| Parametros totales | No disponible (el modelo base es de tamano "tiny"; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), q8 (int8 dinamico en pesos y activaciones), q4 (pesos de 4 bits con computo float32) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | other (`base-model-licence`), heredada de `UsefulSensors/moonshine-tiny-zh` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx (ONNX Runtime) |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 0,6 GB |
| Modelo base | UsefulSensors/moonshine-tiny-zh |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Moonshine, una arquitectura de reconocimiento automatico de voz encoder-decoder pensada para inferencia eficiente en dispositivos. Esta ficha cubre unicamente la conversion a ONNX: los grafos se organizan por componente y precision (`onnx/{componente}_{precision}.onnx`), con los pesos almacenados en archivos externos `*.onnx_data` adyacentes. Se publican tanto el decodificador fusionado como su par dividido, y el programa carga uno u otro, no ambos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF/DPO en el modelo base. La model card de esta exportacion no documenta innovaciones de entrenamiento; su aportacion tecnica es la cuantizacion y empaquetado en ONNX con mediciones de fidelidad y rendimiento. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan; el grafo fp32, referencia a partir del cual se construyen las demas, tambien se publica.

## Capacidades

- Reconocimiento automatico de voz (transcripcion de audio a texto) en chino (`zh`).
- Inferencia en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o posterior (WebGPU y WASM).
- Ejecucion en CPU con las precisiones disenadas para ello (q8, q4, int16) y en GPU con fp32/fp16.
- Variantes cuantizadas con fidelidad medida frente al grafo fp32 (q4: 0,957; q8: 0,866; fp16 e int16: 1,000).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; el pipeline es exclusivamente ASR.

## Casos de uso

- Transcripcion de audio en chino en aplicaciones de escritorio: cargando el grafo q4 (62 MB, 20,7 runs/s en CPU segun la medicion del autor) se puede transcribir voz en un equipo sin GPU dedicada con un consumo de memoria de proceso de ~90 MB.
- Subtitulado o dictado en navegador: con `onnxruntime-web` 1.30+ y el proveedor WebGPU (o WASM) se puede ejecutar el modelo fp16 (55 MB) o fp32 (109 MB) directamente en el cliente, sin enviar audio a un servidor.
- Integracion en pipelines C++/C# de bajo nivel: al ser grafos ONNX con pesos externos, cualquier aplicacion nativa con ONNX Runtime puede cargarlos sin dependencias de Python.
- Despliegue en dispositivos con NPU o aceleradores WebNN: la variante int16 (A16W8, 62 MB) esta orientada a NPU, CPU, WebNN y WASM, con fidelidad 1,000 respecto a fp32.
- Prototipado rapido de ASR en chino: el grafo fp32 de referencia (109 MB, 46,8 runs/s en GPU) permite validar resultados antes de elegir una variante cuantizada.
- Servicios de transcripcion de voz en tiempo casi real en GPU consumer: con fp16 en una RTX 4070 Ti se miden 42,7 runs/s, suficiente para procesar flujos de audio por lotes pequenos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye fidelidad, velocidad y memoria por precision, lo que facilita elegir el compromiso calidad/recursos para un caso concreto.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad (similitud coseno de las salidas frente al grafo fp32 sobre entradas reales, 1 = identico), velocidad y memoria por precision, medidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 46,8 runs/s (GPU) | 441 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1,000 | 42,7 runs/s (GPU) | 377 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| q8 | 37 MB | CPU, WASM | 0,866 | 7,7 runs/s | 66 MB |
| q4 | 62 MB | CPU, WASM | 0,957 | 20,7 runs/s | 90 MB |

Notas de la medicion: una "run" es una llamada de todos los componentes sobre entradas grabadas; la memoria es la del proceso en carga ligera (un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas); el tamano es lo que carga un programa (decodificador fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision. No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica VRAM de GPU; la memoria de proceso medida es de 441 MB (fp32), 377 MB (fp16), 66 MB (q8) y 90 MB (q4).
- GPU recomendadas: la medicion se realizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; fp32 y fp16 admiten GPU, CPU, WebGPU y WASM.
- Cabe en GPU consumer: si, el modelo es de tamano reducido (37-109 MB por programa) y la memoria de proceso es inferior a 0,5 GB en las variantes medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), `onnxruntime-web` 1.30+ para navegador, WebNN para int16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato/pipeline).
- Latencia y throughput: 46,8 runs/s en GPU con fp32, 42,7 runs/s en GPU con fp16, 20,7 runs/s en CPU con q4 y 7,7 runs/s en CPU con q8 (medidas en i7-8700K con ONNX Runtime 1.29).
- Advertencia de navegador: la WebGPU de la tabla es el proveedor WebGPU propio de ONNX Runtime; hay que importar `onnxruntime-web/webgpu` (1.30+) y crear la sesion con `executionProviders: ["webgpu"]`. El import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos fp16 dan salidas incorrectas; WASM funciona desde cualquiera de los dos imports.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-zh-ONNX | no disponible (tiny) | no disponible | zh | other (base-model-licence) | ONNX, 5 precisiones |
| UsefulSensors/moonshine-tiny-zh (base) | no disponible (tiny) | no disponible | zh | other (base-model-licence) | modelo base original |
| Otras variantes Moonshine tiny (no zh) | no disponible | no disponible | en (segun familia) | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos frente a otros modelos ASR en la informacion proporcionada; la comparativa se limita a la relacion con su modelo base y a la disponibilidad de formatos y precisiones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: propio de modelos ASR; no se aportan tasas de error (WER) ni evaluaciones de robustez.
- Limitaciones de idioma: el modelo esta especializado unicamente en chino (`zh`); no se garantiza soporte de otros idiomas.
- Limitaciones de contexto: no se documenta la duracion maxima de audio ni la longitud de contexto.
- Restricciones de licencia: licencia "other" (`base-model-licence`) heredada de `UsefulSensors/moonshine-tiny-zh`; es necesario consultar dicha licencia antes de cualquier uso comercial.
- Caveat de cuantizacion: q8 pierde calidad de forma notable (fidelidad 0,866 frente a fp32) y es mas lento en CPU que q4 (7,7 frente a 20,7 runs/s); q4 mantiene mejor fidelidad (0,957) con mayor velocidad en CPU.
- Caveat de navegador: algunos grafos fp16 dan salidas incorrectas con el proveedor WebGPU antiguo de `onnxruntime-web`; usar `onnxruntime-web/webgpu` 1.30+.
- Caveat de memoria: las cifras de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Repositorio con muy baja adopcion (69 descargas, 0 likes) y sin validacion externa documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-tiny-zh
