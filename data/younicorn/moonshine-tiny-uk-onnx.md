# Younicorn/moonshine-tiny-uk-ONNX

## Resumen

`Younicorn/moonshine-tiny-uk-ONNX` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) `UsefulSensors/moonshine-tiny-uk`, la variante para ucraniano de la familia Moonshine de Useful Sensors. El repositorio reúne en un único espacio los grafos ONNX de todos los componentes del modelo en cinco precisiones distintas (`fp32`, `fp16`, `int16`, `q4` y `q8`), de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, WebNN) puede cargarlos directamente sin depender de PyTorch.

El interés de esta ficha radica en que empaqueta un modelo ASR pequeño (del orden de decenas de MB por precisión) con métricas de fidelidad, velocidad y memoria medidas por el autor sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29), lo que facilita la elección de la precisión adecuada para despliegues en borde, navegador o servidor. El repositorio ocupa 1,6 GB porque incluye todas las variantes y sus pesos externos (`*.onnx_data`).

No se dispone de información sobre arquitectura interna, número de parámetros, contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: UsefulSensors/moonshine-tiny-uk) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q4 (pesos 4 bits, cómputo fp32), q8 (int8 dinámico) |
| Idiomas soportados | ucraniano (según el sufijo `uk` del modelo base; no se detalla en la model card) |
| Licencia | other — base-model-licence (la del modelo base UsefulSensors/moonshine-tiny-uk) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repositorio | 1,6 GB |
| Descargas / likes | 30 / 0 |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-14 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `UsefulSensors/moonshine-tiny-uk` ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único que se documenta es el proceso de exportación a ONNX: cada componente del modelo se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes en `*.onnx_data`, y el grafo `fp32` se publica como referencia a partir del cual se construyen las demás precisiones.

Las precisiones disponibles y sus características técnicas son:

- `fp16`: pesos y cómputo en float16.
- `fp32`: pesos y cómputo en float32 (referencia).
- `int16`: activaciones int16 y pesos int8 (A16W8). Nota: no incluye `decoder_with_past_model`; debe tomarse el de `fp16`.
- `q4`: pesos de 4 bits con cómputo en float32.
- `q8`: int8 dinámico (pesos y activaciones en int8).

El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales; una ejecución ("run") corresponde a una llamada de cada componente sobre entradas grabadas.

## Capacidades

- Reconocimiento automático del habla (ASR) para ucraniano, heredado del modelo base `moonshine-tiny-uk`.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y WebNN (según la precisión).
- Cuantización integrada con distintos compromisos de calidad, tamaño y velocidad: `fp16` y `int16` mantienen fidelidad 1.000 frente a `fp32`; `q4` ofrece 0.953 y `q8` 0.867.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; se trata de un modelo ASR, no de un LLM conversacional.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de audio en navegador: usar la precisión `fp16` o `fp32` con WebGPU/WASM y transformers.js para transcribir ucraniano en cliente sin backend, con 39,3–43,4 runs/s en GPU según la tabla del autor.
- Despliegue en dispositivos de borde con NPU: emplear `int16` (72 MB, fidelidad 1.000) en NPU o WebNN, recordando usar el `decoder_with_past_model` de `fp16` porque `int16` no lo incluye.
- Servicio de transcripción de bajo consumo en CPU: usar `q4` (63 MB, 18,8 runs/s, 100 MB de memoria) para entornos con presupuesto de memoria reducido y tolerancia a una fidelidad de 0.953.
- Aplicaciones con restricciones extremas de tamaño: usar `q8` (38 MB, 78 MB de memoria, 7,5 runs/s) cuando el espacio de almacenamiento o la memoria disponible manden por encima de la velocidad y la fidelidad (0.867).
- Integración en aplicaciones C++/C# de escritorio: cargar los grafos ONNX directamente con ONNX Runtime sin dependencia de PyTorch, aprovechando los pesos externos `*.onnx_data`.
- Prototipado y validación de pipelines ASR: usar el grafo `fp32` (147 MB) como referencia para comparar salidas de otras precisiones mediante similitud coseno.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir en un mismo entorno fidelidad, velocidad y memoria de las cinco precisiones sobre el mismo modelo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32 (1 = idéntico). La velocidad se mide en runs/s y la memoria es el consumo del proceso en carga ligera.

| Precisión | Tamaño | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 74 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,3 runs/s (GPU) | 409 MB |
| `fp32` | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 43,4 runs/s (GPU) | 479 MB |
| `int16` | 72 MB | NPU, CPU, WebNN, WASM | 1.000 | no medida | no medida |
| `q4` | 63 MB | CPU, WASM | 0.953 | 18,8 runs/s | 100 MB |
| `q8` | 38 MB | CPU, WASM | 0.867 | 7,5 runs/s | 78 MB |

No se han publicado resultados de benchmarks estándar (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. Las celdas vacías de velocidad y memoria en `int16` indican que no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM/memoria estimada: entre 78 MB (`q8`) y 479 MB (`fp32`) de consumo de proceso en carga ligera según las mediciones del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se detallan otras GPU.
- Cabe en GPU de consumo: sí, con amplio margen, dado que el consumo máximo medido es de 479 MB en `fp32` y 409 MB en `fp16`.
- CPU de referencia: Intel i7-8700K; `q4` y `q8` están pensadas para CPU y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y WebNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX de este tipo).
- Latencia y throughput: 43,4 runs/s (`fp32`) y 39,3 runs/s (`fp16`) en GPU; 18,8 runs/s (`q4`) y 7,5 runs/s (`q8`) en CPU. No se proporcionan latencias en milisegundos ni throughput en tiempo real de audio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Las alternativas naturales serían otras variantes de la familia Moonshine (por ejemplo, `moonshine-tiny` o `moonshine-base` en otros idiomas) o exportaciones ONNX de otros modelos ASR, pero no se han incluido datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible, por lo que no se puede construir una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-uk-ONNX | no disponible | no disponible | 39,3–43,4 runs/s (GPU); 7,5–18,8 runs/s (CPU) | other (base-model-licence) | Hugging Face, ONNX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser un modelo ASR entrenado para ucraniano, el rendimiento fuera de ese idioma no está garantizado.
- Riesgo de alucinación: no se documenta tasa de error (WER) ni comportamiento en audio ruidoso o fuera de dominio; la fidelidad reportada es frente al grafo float32, no frente a transcripciones humanas.
- Limitaciones de contexto o idioma: solo se indica ucraniano por el sufijo `uk`; no se detalla cobertura de acentos, dialectos ni code-switching.
- Restricciones de licencia: la licencia es `other` con nombre `base-model-licence`, heredada de `UsefulSensors/moonshine-tiny-uk`; debe consultarse el enlace de licencia del modelo base antes de cualquier uso comercial.
- Caveats de producción: `int16` no incluye `decoder_with_past_model` y hay que tomar el de `fp16`; las métricas de memoria y velocidad se midieron en carga ligera y con ONNX Runtime 1.29, por lo que pueden variar con otras versiones, batches o pools de memoria; `q8` reduce la fidelidad a 0.867, lo que puede degradar la calidad de transcripción.
- El repositorio ocupa 1,6 GB porque incluye todas las precisiones y pesos externos; en producción conviene descargar solo la precisión necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Enlace de licencia: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
