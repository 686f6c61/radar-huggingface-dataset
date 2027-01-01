# Younicorn/parakeet-realtime-eou-120m-v1-ONNX

## Resumen
Repositorio de grafos ONNX del modelo de reconocimiento de voz NVIDIA parakeet_realtime_eou_120m_v1, publicado por Younicorn. El modelo original está orientado a transcripción en tiempo real y detección de fin de turno (end-of-utterance, EOU) para agentes de voz, con arquitectura FastConformer y unos 120 millones de parámetros. Esta versión empaqueta el modelo en distintas precisiones (`fp16` y `q8f16`) con pesos externos (`*.onnx_data`), de forma que cualquier runtime de ONNX pueda cargarlo directamente (Python, C++, C#, transformers.js).

La propuesta de valor es la portabilidad: a diferencia del modelo original (que se distribuye para ejecutarse en el stack de NVIDIA), estos grafos ONNX permiten ejecución en CPU, GPU con CUDA, o incluso en navegador mediante WebGPU o WASM con onnxruntime-web 1.30 o superior. La versión `q8f16` reduce el tamaño a 150 MB con pesos de 8 bits y cómputo en float16, según la model card sin pérdida de fidelidad respecto al grafo float32 de referencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder convolutional aumentado, familia Parakeet) |
| Parametros totales | ~120 millones (según el nombre del modelo base `120m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos y cómputo float16), q8f16 (pesos 8 bits, cómputo float16) |
| Idiomas soportados | inglés (tag `language: ["en"]`) |
| Licencia | other — licence_name: base-model-licence, enlazada a nvidia/parakeet_realtime_eou_120m-v1 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), nombres `onnx/{component}_{precision}.onnx` |

Otros datos del repositorio: tamaño del repo 1.3 GB, librería `onnx`, pipeline `automatic-speech-recognition`, 127 descargas, 0 likes, creado el 2026-12-12 y actualizado el 2026-12-31.

## Arquitectura y entrenamiento
El modelo base es `nvidia/parakeet_realtime_eou_120m-v1`, un sistema ASR FastConformer de unos 120 M de parámetros especializado en transcripción en streaming y detección de end-of-utterance para pipelines de agentes de voz. No se publican en el repositorio detalles sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card del modelo original, no incluida aquí.

La contribución de este repositorio es la exportación a ONNX en dos precisiones. La conversión elimina variantes que perdían calidad o no aportaban nada; los grafos float32 de referencia no se publican. Los grafos ONNX dividen el modelo en componentes (`{component}_{precision}.onnx`), con los pesos en archivos `*.onnx_data` adyacentes.

## Capacidades
- Reconocimiento automático del habla (ASR) sobre audio en inglés.
- Detección de fin de turno (end-of-utterance, EOU), pensada para sistemas de agentes de voz que necesitan decidir cuándo el usuario ha terminado de hablar.
- Descarga directa de grafos ONNX por cualquiera de los dos runtimes soportados en Python, C++, C# o instancias en navegador (WebGPU/WASM con onnxruntime-web ≥ 1.30).
- función de componentes con pesos externos, que permite cargar por partes (decodificador fusionado o par separado).
- No aparece en la información disponible soporte de tool calling, agentes multistep, visión ni audio más allá de transcripción.
- Idiomas: solo inglés (`en`).

## Casos de uso
- Transcripción en tiempo real en agentes de voz: el modelo está diseñado para retomar streaming y emitir la señal EOU, por lo que encaja en pipelines de respuesta por turnos conversacionales.
- Integración en aplicaciones C++ o C# sin stack Python: los grafos ONNX se cargan con ONNX Runtime nativo en servicios backend o aplicaciones de escritorio.
- Ejecución en navegador: con onnxruntime-web 1.30 o superior y el provider WebGPU (importando `onnxruntime-web/webgpu`), se puede ofrecer transcripción en cliente sin servidor; los grafos `fp16` y `q8f16` están pensados para WebGPU/WASM.
- Despliegue en equipos sin GPU: la precisión `q8f16` (150 MB) está validada para ejecutarse en CPU y WASM con ONNX Runtime.
- Sistemas embebidos y dispositivos con restricciones de memoria: el grafo `q8f16` consume 150 MB de almacenamiento y es la opción más ligera del repositorio.
- Pipelines de ASR en el navegador para subtítulos o accesibilidad, donde el audio del usuario no debe salir del cliente.
- Comparación y validación de cuantizaciones: el repositorio ofrece fidelidad frente al grafo float32 (1.000 para `fp16` y `q8f16` en las pruebas del autor), útil para evaluar el impacto de la cuantización.

## Benchmarks y rendimiento
Los únicos datos proporcionados son los de la propia model card del exportador, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| precision | tamano | ejecucion | calidad | fidelidad a fp32 | velocidad | memoria |
|---|---|---|---|---|---|---|
| fp16 | 241 MB | GPU, CPU, WebGPU, WASM | WER 16.21 % en fleurs-en | 1.000 | 4.6x tiempo real (GPU) | 1.048 MB |
| q8f16 | 150 MB | GPU, CPU, WASM | no disponible | 1.000 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 1.048 MB de memoria de proceso medida para `fp16` en GPU RTX 4070 Ti (12 GB) con carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime, el consumo aumenta.
- GPU recomendadas: no se especifican modelos oficiales; en las pruebas del autor se usa una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Debe de funcionar en cualquier GPU con soporte CUDA de ONNX Runtime.
- Caber en GPU de consumo: sí; con 1 GB de memoria de proceso en `fp16`, cabe en GPUs de gama media y alta (por ejemplo RTX 4070 Ti, y por extensión debería caber en RTX 4090 o portátiles con 8 GB o más, aunque no hay mediciones oficiales en esos modelos).
- Otros backends: CPU (Intel i7-8700K para las precisiones preparadas para CPU), navegador con WebGPU o WASM (onnxruntime-web ≥ 1.30), y en general cualquier runtime ONNX (Python, C++, C#, transformers.js).
- Latencia y throughput: 4.6 veces tiempo real en GPU con `fp16`. Para `q8f16` no hay medición de velocidad publicada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/parakeet-realtime-eou-120m-v1-ONNX | ~120 M | no disponible | WER 16.21 % en fleurs-en (fp16) | other (base-model-licence) | ONNX en Hugging Face |
| nvidia/parakeet_realtime_eou_120m-v1 | ~120 M | no disponible | referencia original | other | Hugging Face (original) |
| Otros modelos ASR de ~100-120 M | no disponible | no disponible | no disponible | no disponible | no disponible |

Los únicos datos comparables son los del propio modelo original de NVIDIA, que es la referencia sobre la que se construye este export. No se han encontrado en la información proporcionada otros modelos de la misma categoría para comparar.

## Limitaciones y advertencias
- Licencia restringida: hereda la licencia `other` del modelo base `nvidia/parakeet_realtime_eou_120m-v1` (`base-model-licence`), por lo que el uso comercial puede requerir revisar los términos del modelo de NVIDIA antes de desplegar.
- Solo inglés: el tag de idioma es `en`, no se ha validado transcripción en otros idiomas ni se puede esperar el mismo rendimiento fuera del inglés.
- Es un export, no un modelo nuevo: los autores no publican los grafos de referencia en float32 y cualquier problema de calidad arrastra el del modelo original.
- Riesgo de alucinación en ASR: no hay documentación sobre manejo de segmentos sin voz o ruido, campo donde los modelos ASR suelen generar texto espurio; no se proporcionan métricas de rendimiento en silencio o ruido.
- WebGPU y fp16: la model card advierte que la importación simple de `onnxruntime-web` mantiene un provider WebGPU antiguo que puede dar salidas incorrectas con algunos grafos `fp16`. Hay que importar `onnxruntime-web/webgpu` (versión 1.30 o superior).
- Memoria: las mediciones corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumirán más.
- Sin métricas para `q8f16`: la velocidad y la memoria no están medidas en las condiciones de esa precisión; solo se confirma la fidelidad de 1.000 respecto a float32.
- Sesgos: no hay información sobre sesgos del modelo ni sobre sesgos por género, acento o variante dialectal del inglés.

## Enlaces
- Repositorio ONNX: https://huggingface.co/Younicorn/parakeet-realtime-eou-120m-v1-ONNX
- Modelo base original: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Licencia: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
