# Younicorn/wav2vec2-emotion-recognition-ONNX

## Resumen

Repositorio de grafos ONNX del modelo de clasificación de emociones en voz `wav2vec2-emotion-recognition`, derivado de `onnx-community/wav2vec2-emotion-recognition-ONNX` y publicado por el usuario Younicorn. Empaqueta en un único repositorio cuatro precisiones de inferencia (`fp16`, `fp8`, `int16` y `q4f16`) del encoder wav2vec2, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin pasar por PyTorch.

El modelo resuelve clasificación de audio: a partir de una señal de voz etiqueta la emoción predominante del hablante (etiquetas `emodb`/`jl`). Está orientado a despliegue ligero en GPU de consumo, CPU y navegador (WebGPU/WASM), con tamaños de entre 67 MB y 189 MB por gráfico y una fidelidad respecto al grafo float32 de referencia entre 0,988 y 1,000 en similitud coseno.

Su relevancia radica en la cuantización agresiva con pérdida mínima de calidad: `q4f16` ocupa 67 MB con fidelidad 0,990, y `fp8` alcanza 54,6 clips/s en RTX 4070 Ti (frente a 44,7 clips/s de `fp16`), lo que permite análisis de emociones en tiempo real en entornos de recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder transformer de audio, según el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de wav2vec2 base; dato no especificado en el repo) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4f16 (4 bits pesos, cómputo fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de audio derivado de `onnx-community/wav2vec2-emotion-recognition-ONNX`, es decir, un modelo de la familia wav2vec2 adaptado a clasificación de emociones en voz (`pipeline_tag: audio-classification`). Este repositorio no reentrena el modelo: exporta el modelo base a grafos ONNX en cuatro precisiones, con pesos externos adyacentes, y elimina las variantes que perdían calidad o no aportaban ganancia frente a float32.

Los grafos float32 de referencia no se publican, pero sirven de base para medir la fidelidad de cada precisión mediante similitud coseno sobre entradas reales (1 = idéntico). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o ajuste supervisado. Tampoco se especifica implementación de decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación de emociones en audio de voz (etiquetas de emoción sobre los conjuntos `emodb` y `jl`).
- Inferencia en múltiples backends ONNX Runtime: Python, C++, C# y transformers.js.
- Ejecución en GPU (CUDA y TensorRT), CPU, NPU, WebNN, WebGPU y WASM.
- Compatibilidad con navegador mediante `onnxruntime-web` 1.30 o superior (proveedor WebGPU propio de ONNX Runtime).
- Soporte de cuantización a 4 bits y 8 bits como parte del mismo artefacto.
- Multilingüe: no, declarado solo en inglés (`en`).
- Tool calling, agentes, razonamiento multi-paso, visión, audio generativo o modo thinking: no son capacidades de este modelo (es un clasificador de audio).

## Casos de uso

- Análisis de sentimiento en llamadas de atención al cliente: ejecutar inferencia ONNX sobre los audios grabados para etiquetar la emoción predominante turno a turno, permitiendo métricas de satisfacción por agente o por segmento.
- Sistemas embebidos y edge (NPU/CPU): el grafo `int16` (A16W8) está pensado para NPU y CPU, lo que permite desplegar clasificación de emociones en dispositivos sin GPU.
- Aplicaciones web en el navegador: usar `fp16` con WebGPU o WASM para analizar la voz del usuario localmente sin enviar audio a un servidor, reduciendo coste y mejorando la privacidad.
- Detección de estados de ánimo en voicebots y asistentes: clasificar la emoción del turno de entrada para adaptar la respuesta del bot (tono, escalado a humano).
- Análisis de UX o investigación en ciencias sociales: procesar corpus de audio de entrevistas para etiquetar emociones y construir estadísticas agregadas con `fp8` en GPU de consumo (hasta ~54 clips/s en RTX 4070 Ti).
- Pipelines de moderación o supervisión de contenido en audio: filtrar clips con emociones de alta intensidad (ira, enfado) antes de su revisión manual, ejecutando `q4f16` (67 MB) en hardware modesto.

## Benchmarks y rendimiento

Datos de calidad y fidelidad publicados por el autor (por precisión, comparando con su grafo float32 de referencia):

| Precisión | Tamaño | Calidad `emodb-de` (aciertos) | Calidad `jl-en` (aciertos) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 189 MB | 64,62 % | 71,50 % | 1,000 | 44,7 clips/s (GPU) | 581 MB |
| `fp8` | 100 MB | 64,10 % | 73,00 % | 0,988 | 54,6 clips/s | 453 MB |
| `int16` | 123 MB | 64,62 % | 71,50 % | 1,000 | no medido | no medido |
| `q4f16` | 67 MB | 65,64 % | 70,50 % | 0,990 | 43,3 clips/s (GPU) | 361 MB |

Notas de la model card: `fp8` se mide en TensorRT (ganancia sobre `fp16` aplicada a la fila `fp16`); el resto con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K. La fidelidad es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/aproximadamente según precisión y memoria del proceso medida por el autor: `fp16` 581 MB, `fp8` 453 MB, `q4f16` 361 MB. `int16` sin medición publicada.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue la GPU usada en las pruebas; para `fp8` se requiere TensorRT/CUDA. `int16` apunta a NPU y CPU (WebNN/WASM).
- Cabe en GPUs de consumo: sí, con tamaños de 67–189 MB y memoria del proceso por debajo de 600 MB, por lo que también cabe en GPUs inferiores a la 4070 Ti (VRAM suficiente en cualquier GPU moderna de consumo).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU/WASM, versión 1.30 o superior), TensorRT para `fp8`. En el repo no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican al ser un modelo de audio).
- Latencia/throughput: según la model card, 44,7 clips/s (`fp16`, GPU), 54,6 clips/s (`fp8`), 43,3 clips/s (`q4f16`, GPU). Para `int16` no hay datos de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `Younicorn/wav2vec2-emotion-recognition-ONNX` | Clasificador de emociones audio, export ONNX cuantizado | no disponible | no disponible | 64,62 % emodb-de / 71,50 % jl-en (`fp16`) | MIT |
| `onnx-community/wav2vec2-emotion-recognition-ONNX` | Modelo base ONNX (sin las variantes empaquetadas por Younicorn) | no disponible | no disponible | no disponible | MIT |
| Modelos wav2vec2 de clasificación de audio (no especificados) | Transformer de audio | no disponible | no disponible | no disponible | variable |

No se han proporcionado datos de benchmarks comparativos con otras familias (por ejemplo, Wav2Vec2-Base fine-tuned específicos, HuBERT o Whisper encoders) en la información disponible; la única comparación interna es entre las cuatro precisiones.

## Limitaciones y advertencias

- Sesgos: el repo solo declara idioma inglés (`en`) y etiquetas de emoción; no hay información de sesgos por género, edad, acento o dialecto.
- Riesgo de alucinación: no aplica generación de texto; sí existe riesgo de clasificación errónea en audios con ruido, solapamiento de hablantes o emociones mixtas.
- Idiomas: no se soportan idiomas distintos del inglés según la model card.
- Licencia MIT: permite uso comercial con atribución, pero se recomienda verificar las condiciones del modelo base `onnx-community/wav2vec2-emotion-recognition-ONNX` y del preentrenado subyacente.
- Calidad limitada: los aciertos reportados rondan el 64–73 %, insuficientes para aplicaciones críticas; usar como señal auxiliar, no como única fuente de decisión.
- WebGPU: la model card advierte de que la importación genérica de `onnxruntime-web` mantiene un proveedor WebGPU antiguo con resultados incorrectos en algunos grafos `fp16`; usar `onnxruntime-web/webgpu` 1.30+ y `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que la validación frente al original requiere recurrir al modelo base.
- No es un modelo de generación: no soporta tool calling ni agentes.

## Enlaces

- [Hugging Face: Younicorn/wav2vec2-emotion-recognition-ONNX](https://huggingface.co/Younicorn/wav2vec2-emotion-recognition-ONNX)
- [Modelo base: onnx-community/wav2vec2-emotion-recognition-ONNX](https://huggingface.co/onnx-community/wav2vec2-emotion-recognition-ONNX)
- Paper de wav2vec2 (referencia de la arquitectura): [arXiv 2006.11477](https://arxiv.org/abs/2006.11477)
- Documentación de ONNX Runtime Web: [https://onnxruntime.ai/docs/tutorials/web/](https://onnxruntime.ai/docs/tutorials/web/)
- Repositorio de ONNX Runtime: [https://github.com/microsoft/onnxruntime](https://github.com/microsoft/onnxruntime)
