# Younicorn/parakeet-realtime-eou-120m-v1-ONNX

## Resumen

`parakeet-realtime-eou-120m-v1-ONNX` es una exportación a ONNX del modelo `nvidia/parakeet_realtime_eou_120m-v1`, una red de reconocimiento automático del habla (ASR) en tiempo real con detección de fin de intervención (*end-of-utterance*, EOU). Lo publica el usuario Younicorn en Hugging Face reempaquetando los pesos originales de NVIDIA en grafos ONNX listos para ejecutarse en cualquier runtime compatible (Python, C++, C#, `onnxruntime-web`), lo que facilita su despliegue tanto en servidor como en navegador.

El modelo resuelve dos tareas acopladas: transcribir audio en *streaming* con baja latencia y predecir cuándo el hablante ha terminado su turno, aspecto crítico en agentes de voz y asistentes conversacionales donde un EOU tardío degrada la experiencia. La arquitectura es FastConformer con aproximadamente 120 millones de parámetros.

El repositorio distribuye dos precisiones (`fp16` y `q8f16`, 8 bits en pesos con cómputo en fp16) y prescinde de los grafos en float32, que se usaron como referencia de calidad. Su interés actual reside en que ofrece un pipeline completo de ASR con EOU ejecutable en WebGPU/WASM, con un peso de tan solo 150 MB en `q8f16`, pensado para agentes de voz embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (exportado a ONNX) |
| Parametros totales | ~120 M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 y q8f16 (pesos 8 bits, cómputo fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | other (base-model-licence, heredada de nvidia/parakeet_realtime_eou_120m-v1) |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` + ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura FastConformer, una variante optimizada del Conformer (bloques de autoatención multi-cabeza y convoluciones profundas) con submuestreo agresivo de la secuencia de entrada para reducir el coste computacional en ASR en streaming. Incorpora una cabeza adicional de detección de fin de turno (EOU) que predice, junto a la transcripción, si el hablante ha finalizado la intervención.

Esta ficha corresponde a la conversión a ONNX: el autor ha exportado los componentes del modelo en dos precisiones (`fp16` y `q8f16`), manteniendo las mismas capacidades que el modelo original de NVIDIA. Los grafos en float32 se emplearon como referencia de fidelidad pero no se publican. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (en ASR, técnicas habituales son fine-tuning supervisado y destilación, pero no se confirma aquí).

Las innovaciones documentadas en esta conversión se centran en compatibilidad: grafos ejecutables con `onnxruntime-web` 1.30 o superior para WebGPU y WASM, y empaquetado de pesos externos (`.onnx_data`) para permitir ejecución directa en cualquier lenguaje con soporte ONNX Runtime.

## Capacidades

- Reconocimiento automático del habla en inglés en modo *streaming* (tiempo real).
- Detección de fin de intervención (*end-of-utterance*), útil para decidir cuándo el agente de voz debe responder.
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa en múltiples lenguajes (Python, C++, C#, `onnxruntime-web`, `transformers.js`).
- Dos precisiones seleccionables: `fp16` (241 MB) y `q8f16` (150 MB, 8 bits de pesos).
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento: es un modelo ASR puro.

## Casos de uso

- **Agentes de voz en tiempo real**: el modelo combina ASR en *streaming* con detección de EOU, de modo que el agente detecta cuándo el usuario ha terminado su turno y responde sin esperas artificiales.
- **Asistentes conversacionales web en el navegador**: los grafos ONNX `fp16` y `q8f16` pueden ejecutarse con `onnxruntime-web` sobre WebGPU o WASM, permitiendo transcripción local sin subir audio a un servidor.
- **Sistemas de atención al cliente telefónica**: el EOU integrado permite gestionar conversaciones multi-turno y turnos de palabra sin recurrir a heurísticas de silencio, mejorando la naturalidad del diálogo.
- **Transcripción en directo de reuniones y subtitulado**: la baja huella (150-241 MB) y la naturaleza *streaming* lo hacen apto para subtitulado en vivo en aplicaciones de escritorio o web.
- **Aplicaciones embebidas y de bajo recurso**: la precisión `q8f16` (150 MB) es adecuada para dispositivos con VRAM o memoria limitada, como portátiles con GPU integrada o macetas que ejecutan ONNX Runtime en CPU.
- **Pipelines de dictado y voz a texto en escritorio**: al poder invocarse desde C++, C# o Python vía ONNX Runtime, se integra con facilidad en editores, IDE y aplicaciones nativas.
- **Procesado de voz en navegador sin backend**: con la fidelidad respecto al float32 indicada (1.000 para `q8f16`), el modelo resulta práctico en aplicaciones de privacidad donde el audio no debe salir del dispositivo.

## Benchmarks y rendimiento

| Precisión | Tamaño | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 241 MB | GPU, CPU, WebGPU, WASM | WER 16,21 % en fleurs-en | 4,6x tiempo real (GPU) | 1.048 MB |
| `q8f16` | 150 MB | GPU, CPU, WASM | Fidelidad al float32: 1,000 (similitud coseno) | no medida | no medida |

Mediciones realizadas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La GPU con CUDA, la CPU para las precisiones diseñadas para ella. Los campos en blanco no se midieron en las condiciones propias de esa precisión. Nota: en WebGPU se recomienda `onnxruntime-web/webgpu` 1.30 o superior; con el import plano antiguo algunos grafos `fp16` dan salidas erróneas, mientras que WASM funciona desde cualquier import.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al ser un modelo ASR puro.

## Requisitos de hardware

- **VRAM/memoria estimada**: ~1.048 MB de memoria del proceso con carga ligera en `fp16` sobre GPU; no se reporta la cifra para `q8f16`.
- **GPU recomendadas**: perfil objetivo validado en NVIDIA RTX 4070 Ti (12 GB) con CUDA; también ejecuta en CPU (Intel i7-8700K) y en cualquier GPU con soporte ONNX Runtime o WebGPU.
- **GPU de consumo**: cabe con holgura en GPU de consumo con 4 GB o más de VRAM en `fp16`; el tamaño de pesos (150-241 MB) deja margen amplio.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU, WASM en navegador, `transformers.js`; no se menciona compatibilidad directa con vLLM, llama.cpp u Ollama (no aplica a un modelo ASR).
- **Latencia y throughput estimados**: 4,6x tiempo real en GPU (`fp16`, RTX 4070 Ti, ONNX Runtime 1.29); el resto de combinaciones precisión/plataforma no se ha medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/parakeet-realtime-eou-120m-v1-ONNX | ~120 M | no disponible | WER 16,21 % en fleurs-en (`fp16`) | other (licencia del base) | Hugging Face (ONNX) |
| nvidia/parakeet_realtime_eou_120m-v1 | ~120 M | no disponible | mismo modelo base, no cuantizado | licencia base-model-licence | Hugging Face |
| Otros modelos ASR en inglés de tamaño similar (p. ej. Whisper small 244 M) | ~244 M | 30 s (Whisper) | no comparable aquí | MIT (Whisper) | Hugging Face |

Los datos concretos de benchmarks comparativos no están disponibles en la información proporcionada; esta tabla se limita a la categoría y a la relación declarada de parentesco con el modelo base.

## Limitaciones y advertencias

- Solo soporta inglés (`language: ["en"]`), por lo que no cubre castellano ni otros idiomas.
- Es un modelo ASR puro: no genera texto libre ni responde preguntas; no dispone de tool calling ni capacidad de agente.
- La licencia es "other" heredada del modelo de NVIDIA: es necesario revisar los términos exactos de `base-model-licence` antes de uso comercial, ya que puede imponer condiciones distintas a una licencia permisiva.
- El grafos float32 no se publica; los grafos `fp16` y `q8f16` tienen fidelidad declarada respecto a él, pero no se detallan evaluaciones de sesgo ni robustez acústica.
- En WebGPU es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior: con el import antiguo algunos grafos `fp16` dan salidas erróneas.
- La detección de EOU puede degradarse en entornos con ruido o turnos ambiguos, aunque no se han publicado tasas de error específicas de la cabeza EOU.
- No hay resultados de benchmarks fuera del WER en fleurs-en, ni mediciones de latencia/throughput más allá de la cifra reportada en GPU.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Younicorn/parakeet-realtime-eou-120m-v1-ONNX
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
