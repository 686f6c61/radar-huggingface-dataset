# Younicorn/parakeet-tdt-0.6b-v3-ONNX

## Resumen

`Younicorn/parakeet-tdt-0.6b-v3-ONNX` es una conversion a formato ONNX del modelo de reconocimiento automatico del habla `nvidia/parakeet-tdt-0.6b-v3`, publicado por el usuario Younicorn. Se trata de un modelo de tipo Transducer TDT (Token-and-Duration Transducer) con encoder FastConformer de aproximadamente 0,6 mil millones de parametros, orientado a transcripcion de audio en 25 idiomas europeos. El repositorio empaqueta el modelo en seis precisiones distintas (fp16, q8f16, int16, int8, q4f16 y q4) para que cualquier runtime de ONNX Runtime pueda cargarlo directamente en Python, C++, C#, navegador (WebGPU/WASM) o aceleradores como NPU y TensorRT.

La relevancia de esta ficha radica en que ofrece una via de despliegue portable y cuantizada de un modelo ASR de NVIDIA que, en su forma original, esta pensado para el ecosistema NeMo. Al publicar grafos ONNX con pesos externos (`*.onnx_data`), el autor facilita su integracion en aplicaciones de escritorio, web y edge sin depender de PyTorch ni de NeMo. El repositorio ocupa 7,2 GB en total, aunque cada variante individual pesa entre 488 MB y 1.255 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT con encoder FastConformer (Transformer/Conformer) |
| Parametros totales | aproximadamente 0,6 mil millones (0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16 (A16W8), int8 (W8A8), q4f16, q4 |
| Idiomas soportados | en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea | automatic-speech-recognition |
| Libreria | onnx |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |

## Arquitectura y entrenamiento

El modelo subyacente es un Transducer TDT (Token-and-Duration Transducer) de NVIDIA, que combina un encoder FastConformer con un decoder de prediccion y una red conjunta que predice simultaneamente tokens y duraciones. Esta variante TDT permite saltos de tiempo variables durante la decodificacion, lo que reduce el numero de pasos frente a un Transducer clasico y acelera la inferencia. El encoder FastConformer es una variante optimizada del Conformer con submuestreo agresivo de la secuencia de audio.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). Tampoco se documentan innovaciones adicionales mas alla de la propia arquitectura TDT/FastConformer. La conversion a ONNX no modifica la arquitectura, solo el formato de serializacion y la precision numerica de los pesos y activaciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos, incluidos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, ruso, ucraniano y varios idiomas balticos y eslavos.
- Transcripcion de audio con arquitectura Transducer TDT, que modela explicitamente duraciones de token.
- Ejecucion portable via ONNX Runtime en Python, C++, C#, navegador (WebGPU y WASM) y aceleradores NPU/TensorRT segun la precision.
- Seis precisiones con distintos compromisos de tamano, velocidad y fidelidad respecto al grafo float32 de referencia.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, tool calling ni agentes; es un modelo especificamente de ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas multilingues: el modelo cubre 25 idiomas europeos y puede integrarse en un pipeline ONNX Runtime para procesar audio en servidor o en cliente, eligiendo `q8f16` o `q4f16` segun el presupuesto de memoria.
- Subtitulado en tiempo casi real en navegador: con la variante `q4f16` (488 MB) y `onnxruntime-web` 1.30 o superior con WebGPU, es posible ejecutar la transcripcion localmente sin enviar audio a la nube.
- Aplicaciones de escritorio con C# o C++: los grafos ONNX se cargan directamente en cualquier programa ONNX Runtime, lo que facilita integrar ASR en herramientas ofimaticas o de accesibilidad.
- Despliegue en edge con NPU: las variantes `int16` e `int8` estan pensadas para NPU, WebNN y TensorRT, utiles en dispositivos con aceleradores de bajo consumo.
- Procesamiento por lotes en servidor con GPU: la variante `fp16` (1.255 MB, fidelidad 1.000 respecto a float32) ofrece la maxima calidad y 3,4 ejecuciones por segundo en una RTX 4070 Ti.
- Archivado y busqueda de audio historico: transcripcion masiva de grabaciones en varios idiomas europeos con la variante `int8` o `q4` en CPU para reducir coste de infraestructura.
- Sistemas de accesibilidad en tiempo real: transcripcion de voz a texto en aplicaciones de asistencia para personas con discapacidad auditiva, aprovechando la portabilidad de ONNX.

## Benchmarks y rendimiento

La model card del repositorio no publica resultados de benchmarks estandar (WER, MMLU, etc.) del modelo base. Si incluye una tabla de fidelidad y rendimiento de las variantes cuantizadas respecto al grafo float32 de referencia:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.255 MB | GPU, CPU, WebGPU, WASM | 1.000 | 3,4 runs/s (GPU) | 1.681 MB |
| q8f16 | 755 MB | GPU, CPU, WASM | 0.999 | 3,4 runs/s (GPU) | 1.203 MB |
| int16 | 895 MB | NPU, CPU, WebNN, WASM | 0.998 | no disponible | no disponible |
| int8 | 895 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.975 | 3,0 runs/s (CPU) | 936 MB |
| q4f16 | 488 MB | GPU, CPU, WebGPU, WASM | 0.964 | 3,5 runs/s (GPU) | 949 MB |
| q4 | 657 MB | CPU, WASM | 0.950 | 2,2 runs/s | 691 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales. Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada: entre 691 MB y 1.681 MB de memoria de proceso segun la precision (q4 a fp16), en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA y al menos 2 GB de VRAM libre puede ejecutar las variantes fp16/q8f16/q4f16.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 2 GB o mas de VRAM; las variantes int8/int16/q4 estan disenadas tambien para CPU y NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, version 1.30 o superior para WebGPU), TensorRT, WebNN y NPU.
- Latencia y throughput: aproximadamente 3,4 ejecuciones por segundo en GPU con fp16/q8f16, 3,5 en GPU con q4f16, 3,0 en CPU con int8 y 2,2 en CPU con q4. Una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/parakeet-tdt-0.6b-v3-ONNX | ~0,6B | no disponible | 25 europeos | cc-by-4.0 | ONNX cuantizado |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | no disponible | 25 europeos | cc-by-4.0 | NeMo/PyTorch |
| Whisper large-v3 | ~1,55B | 30 s de audio | multilingue amplio | MIT | PyTorch/safetensors |
| Whisper small | ~244M | 30 s de audio | multilingue | MIT | PyTorch/safetensors |

La comparativa se limita a modelos conocidos de la misma categoria (ASR multilingue). El modelo base de NVIDIA y esta conversion comparten arquitectura y licencia; la diferencia principal es el formato ONNX cuantizado y la portabilidad. Frente a Whisper, Parakeet TDT ofrece una arquitectura Transducer optimizada para streaming y duraciones variables, aunque no se dispone de datos de WER comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de WER ni evaluaciones de calidad del modelo base en la informacion disponible; la fidelidad reportada es solo respecto al grafo float32, no frente a transcripciones de referencia.
- La cobertura linguistica se limita a 25 idiomas europeos; no soporta otros idiomas fuera de esa lista.
- El grafo float32 de referencia no se publica, solo las variantes cuantizadas; si se necesita maxima fidelidad hay que usar fp16.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` puede dar salidas incorrectas con algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia cc-by-4.0 exige atribucion; es permisiva para uso comercial pero requiere citar al autor y al modelo base.
- El repositorio es una conversion de terceros (Younicorn), no oficial de NVIDIA; conviene validar el comportamiento frente al modelo original antes de usarlo en produccion.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo ASR el riesgo de transcripciones erroneas en audio ruidoso o con acentos no representados en el entrenamiento es inherente.
- El tamano del repositorio (7,2 GB) incluye todas las precisiones; descargar solo la variante necesaria reduce el consumo de disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-tdt-0.6b-v3-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Documentacion de ONNX Runtime Web: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
