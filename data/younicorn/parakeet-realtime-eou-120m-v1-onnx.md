# Younicorn/parakeet-realtime-eou-120m-v1-ONNX

## Resumen

`Younicorn/parakeet-realtime-eou-120m-v1-ONNX` es una exportación a formato ONNX del modelo `nvidia/parakeet_realtime_eou_120m-v1`, un sistema de reconocimiento automático del habla (ASR) en tiempo real con detección de fin de turno (end-of-utterance, EOU) desarrollado originalmente por NVIDIA. La exportación la mantiene el usuario Younicorn y su objetivo es ofrecer los grafos del modelo en ONNX Runtime para su uso directo desde Python, C++, C#, transformers.js o el navegador (WebGPU y WASM), sin depender del stack de PyTorch ni de NeMo.

El modelo resuelve un problema concreto en agentes de voz: transcribir audio en streaming y, al mismo tiempo, predecir cuándo el usuario ha terminado de hablar, lo que permite a un asistente conversacional responder con baja latencia en lugar de esperar a un silencio fijo. La arquitectura subyacente es FastConformer, con aproximadamente 120 millones de parámetros según el nombre del checkpoint base. El repositorio ocupa 1,2 GB y en la información disponible solo se publica una precisión (`fp16`, 241 MB por programa cargado).

La relevancia actual de esta ficha radica en que facilita el despliegue de un detector de fin de turno en entornos ligeros (navegador, CPU, GPU de consumo), un componente crítico para pipelines de voz conversacional. No obstante, la información publicada es escasa: solo hay una precisión disponible y un único punto de medición de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (según tags del repositorio y modelo base) |
| Parámetros totales | ~120 millones (deducido del nombre del checkpoint base `parakeet_realtime_eou_120m-v1`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `fp16` (float16 en pesos y cómputo); el resto de precisiones no se publican |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` — licencia del modelo base `nvidia/parakeet_realtime_eou_120m-v1` (base-model-licence) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); nomenclatura `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet_realtime_eou_120m-v1`, un sistema ASR basado en FastConformer, una variante del transformer Conformer con downsampling por capas que reduce la secuencia de entrada para acelerar la inferencia en streaming. El checkpoint incorpora una cabeza adicional de detección de fin de turno (EOU), de modo que el modelo emite simultáneamente la transcripción y una señal de que el hablante ha concluido su intervención.

Esta exportación no entrena un modelo nuevo: reproduce los grafos del checkpoint de NVIDIA en ONNX Runtime. Según la model card, los grafos en `float32` son la referencia a partir de la cual se construyen las demás precisiones y no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés, orientado a transcripción en tiempo real (streaming).
- Detección de fin de turno (end-of-utterance) integrada en el propio modelo, pensada para agentes de voz.
- Ejecución en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU (requiere `onnxruntime-web` 1.30 o posterior, importando `onnxruntime-web/webgpu`) y mediante WASM.
- Precisión `fp16` con pesos y cómputo en float16.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Agentes de voz conversacionales: el modelo transcribe en streaming y emite la señal de fin de turno, lo que permite al asistente responder en cuanto el usuario termina de hablar en lugar de esperar un temporizador de silencio fijo.
- Atención al cliente telefónica: integrado en un pipeline de VoIP, transcribe cada intervención del cliente y alimenta un LLM posterior con el texto y el instante exacto de fin de turno.
- Transcripción en el navegador: con `onnxruntime-web` y WebGPU o WASM, se puede transcribir audio del micrófono del usuario sin enviar el audio a un servidor, útil en aplicaciones web con requisitos de privacidad.
- Dictado y entrada de voz en aplicaciones de escritorio: los grafos ONNX se cargan desde C#, C++ o Python con ONNX Runtime, sin necesidad de instalar PyTorch ni NeMo.
- Subtitulado y transcripción de reuniones en tiempo real: el modelo procesa audio en streaming y puede ejecutarse en una GPU de consumo o en CPU para flujos de bajo volumen.
- Evaluación de latencia en sistemas de voz: al ser un modelo de 120 millones de parámetros en `fp16` (241 MB), sirve como componente ligero para prototipar y medir latencias de extremo a extremo en pipelines de voz antes de escalar a modelos mayores.
- Filtrado y segmentación de audio: la señal de fin de turno permite trocear grabaciones largas en intervenciones individuales para su posterior procesamiento.

## Benchmarks y rendimiento

La model card publica un único punto de medición, sobre `fleurs-en`, medido en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad (WER, fleurs-en, %) | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 241 MB | 16,21 | 4,6x tiempo real (GPU) | 517 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo `float32` sobre entradas reales (1 = idéntico), pero no se publica el valor numérico de fidelidad para `fp16`. No hay resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 517 MB de memoria de proceso en carga ligera para `fp16` según la medición del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB) y CUDA; por el tamaño del modelo (241 MB en `fp16`), cabe holgadamente en cualquier GPU de consumo moderna.
- CPU: el autor midió con un Intel i7-8700K; la precisión `fp16` figura como ejecutable en CPU, GPU, WebGPU y WASM.
- Navegador: WebGPU requiere `onnxruntime-web` 1.30 o posterior con `executionProviders: ["webgpu"]`; WASM funciona desde cualquiera de las dos importaciones.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Throughput: 4,6x tiempo real en GPU (RTX 4070 Ti) para `fp16`. No se publica latencia en CPU ni en navegador.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de benchmarks ni especificaciones de modelos comparables que permitan una comparativa cuantitativa fiable. Como referencia estructural, el modelo base es `nvidia/parakeet_realtime_eou_120m-v1` (mismo modelo en formato nativo, no ONNX), pero no se dispone de sus cifras en esta ficha.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/parakeet-realtime-eou-120m-v1-ONNX | ~120 M | No disponible | ONNX (`fp16`) | `other` (base-model-licence) | Hugging Face |
| nvidia/parakeet_realtime_eou_120m-v1 | ~120 M | No disponible | No disponible | `other` (base-model-licence) | Hugging Face |
| Otras alternativas ASR con EOU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay soporte multilingüe documentado.
- La licencia es `other` y hereda la del modelo base `nvidia/parakeet_realtime_eou_120m-v1`; es necesario revisar los términos de esa licencia antes de cualquier uso comercial.
- Solo se publica la precisión `fp16`; el grafo `float32` de referencia no se distribuye, lo que limita la verificación independiente de la fidelidad.
- En navegador, la importación simple `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que algunos grafos `fp16` producen salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` (1.30 o posterior).
- La memoria medida (517 MB) corresponde a carga ligera; con batches mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- No se publican datos sobre sesgos, tasas de alucinación en transcripción, comportamiento con acentos o ruido, ni límites de longitud de audio.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.
- Es una exportación de terceros, no oficial de NVIDIA; la reproducibilidad de los grafos no está garantizada por el autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/parakeet-realtime-eou-120m-v1-ONNX
- Modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Licencia del modelo base: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
