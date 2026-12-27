# Younicorn/punctuation_fullstop_truecase_english-ONNX

## Resumen

`punctuation_fullstop_truecase_english-ONNX` es una colección de grafos ONNX cuantizados del modelo `1-800-BAD-CODE/punctuation_fullstop_truecase_english`, una red de etiquetado de tokens (token classification) que resuelve tres tareas conjuntas sobre texto en inglés sin puntuación: restaurar signos de puntuación (incluido el punto final de frase), aplicar *true-casing* (recuperar mayúsculas y minúsculas reales) y detectar límites de frase. El modelo lo publica el usuario Younicorn y el modelo base pertenece a 1-800-BAD-CODE.

El problema que aborda es habitual en pipelines de reconocimiento automático de voz (ASR) y en la normalización de transcripciones: los motores ASR suelen emitir texto en minúsculas y sin puntuación, lo que degrada la legibilidad y complica tareas posteriores como el troceado de frases o la extracción de entidades. Este repositorio empaqueta el modelo en siete precisiones distintas (fp32, fp16, `yd-q10f16`, fp8, int16, q8 y mxfp4) para ONNX Runtime, cubriendo desde GPU CUDA y TensorRT hasta CPU, NPU, WebNN, WebGPU y WASM en navegador.

La relevancia actual reside en la unificación de todas las precisiones en un único repositorio (0,9 GB) con pesos externos (`*.onnx_data`) y métricas medidas de calidad, velocidad y memoria en un RTX 4070 Ti con i7-8700K, lo que permite elegir el compromiso tamaño/latencia sin reevaluar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de token-classification; arquitectura concreta no especificada en la información proporcionada) |
| Parametros totales | no disponible (tamaño del grafo fp32: 210 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, yd-q10f16 (10 bits medios, cómputo fp16), fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base `1-800-BAD-CODE/punctuation_fullstop_truecase_english`. Se trata de un modelo de etiquetado de tokens con tres capacidades declaradas en sus etiquetas: `punctuation`, `true-casing` y `sentence-boundary-detection`. No se indica el número de tokens de entrenamiento, la composición del corpus ni si se aplicó ajuste por refuerzo (RLHF/DPO).

La aportación técnica del repositorio es la conversión y cuantización del modelo base a ONNX en siete precisiones, con pesos externos separados, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente. El grafo fp32 actúa como referencia y el resto se construyen a partir de él. Los autores indican que las variantes que perdían calidad o no aportaban ganancia se eliminaron en lugar de listarse.

## Capacidades

- Restauración de puntuación en texto en inglés, incluido el punto final de frase.
- *True-casing*: recuperación de mayúsculas y minúsculas reales del texto.
- Detección de límites de frase.
- Etiquetado de tokens (pipeline `token-classification`).
- Ejecución multiplataforma vía ONNX Runtime: GPU (CUDA, TensorRT), CPU, NPU, WebNN, WebGPU y WASM.
- Ejecución en navegador con `onnxruntime-web` 1.30 o posterior; para WebGPU es necesario importar `onnxruntime-web/webgpu`.
- Soporte de lotes dinámicos (`dynamic`) en las variantes correspondientes.
- No se declaran capacidades de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo *thinking*.

## Casos de uso

- **Posprocesado de transcripciones ASR**: insertar puntuación y mayúsculas en la salida de un motor de reconocimiento de voz en minúsculas y sin signos. El modelo resuelve puntuación, capitalización y límites de frase en una sola pasada de etiquetado de tokens; con `fp32` se miden 2890,7 textos/s en GPU (RTX 4070 Ti), adecuado para procesar audio de forma casi en tiempo real.
- **Segmentación de texto en frases para TTS**: detectar límites de frase para trocear texto largo antes de enviarlo a un sintetizador. La salida de `sentence-boundary-detection` permite dividir párrafos sin signos en unidades aptas para TTS.
- **Normalización de subtítulos y transcripciones**: los archivos SRT/VTT generados por herramientas ASR suelen carecer de mayúsculas y puntuación; el modelo restaura ambos, mejorando la legibilidad de subtítulos antes de su publicación o archivado.
- **Pipelines de extracción de información**: restaurar puntuación y capitalización antes de aplicar reconocimiento de entidades con nombre (NER) o resumen. Muchos modelos NER dependen de mayúsculas; el *true-casing* previo eleva la calidad de la extracción.
- **Procesado en navegador sin servidor**: con la variante `q8` (53 MB, 218,2 textos/s en CPU) o `fp16` vía WebGPU, el modelo se integra en aplicaciones web que procesan texto de usuario localmente, sin enviar datos a un servidor, mediante `onnxruntime-web` 1.30 o posterior.
- **Limpieza de corpus para entrenamiento**: aplicar puntuación y capitalización a grandes volúmenes de texto en minúsculas antes de usarlos en el preentrenamiento o el ajuste de modelos de lenguaje; la variante q8 ofrece 218,2 textos/s por núcleo de CPU con 106 MB de memoria.
- **Despliegue en dispositivos con NPU**: la variante `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, permitiendo integrar el modelo en dispositivos embebidos o móviles con aceleración de red neuronal.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card; calidad medida como `punct_f1` (%) en `fleurs-en`, fidelidad como similitud coseno frente al grafo fp32. Equipo de medida: NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones pensadas para CPU).

| Precision | Tamano | Plataformas | Calidad (punct_f1, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 210 MB | GPU, CPU, WebGPU, WASM | 80,34 | 2890,7 textos/s (GPU) | 457 MB |
| fp16 | 105 MB | GPU, CPU, WebGPU, WASM | 80,16 | 3100,7 textos/s (GPU) | 365 MB |
| yd-q10f16 | 68 MB | GPU, CPU, WASM | 80,29 | 3410,8 textos/s (GPU) | 329 MB |
| fp8 | 53 MB | TensorRT, CUDA | 80,53 | 2954,6 textos/s | 300 MB |
| int16 | 152 MB | NPU, CPU, WebNN, WASM | 80,43 | no medida | no medida |
| q8 | 53 MB | CPU, WASM | 80,09 | 218,2 textos/s | 106 MB |
| mxfp4 | 77 MB | TensorRT, CPU | 81,41 | no medida (sin kernel en el equipo de prueba) | no medida |

Notas de los autores: la velocidad y la memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel de FP4 en el equipo de prueba.

## Requisitos de hardware

- **VRAM/memoria**: entre 53 MB y 210 MB de pesos según precisión; el proceso completo consume de 106 MB (q8 en CPU) a 457 MB (fp32), según las mediciones del autor.
- **GPU recomendadas**: la medición se realizó en un RTX 4070 Ti (12 GB); las variantes fp32, fp16, yd-q10f16 y fp8 corren en GPU con CUDA, y fp8 y mxfp4 están pensadas para TensorRT.
- **GPU de consumo**: sí, cualquier GPU con 1 GB de VRAM disponible es suficiente para cargar los grafos; la variante q8 funciona íntegramente en CPU.
- **CPU/NPU**: q8, int16 y yd-q10f16 cubren CPU y WASM; int16 añade NPU y WebNN.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#), TensorRT, `onnxruntime-web` 1.30 o posterior (WebGPU y WASM). No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: 2890,7 a 3410,8 textos/s en GPU (RTX 4070 Ti) según la precisión; 218,2 textos/s en CPU con q8 (i7-8700K).
- **Navegador**: WebGPU requiere `onnxruntime-web` 1.30 o posterior; con la importación `onnxruntime-web` simple, algunos grafos fp16 producen salidas incorrectas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna del propio repositorio, la comparativa entre precisiones figura en la tabla de benchmarks; frente a otros modelos de puntuación y capitalización, no hay métricas ni especificaciones aportadas para establecer una comparación.

## Limitaciones y advertencias

- Solo procesa inglés; no hay soporte multilingüe declarado.
- El modelo base puede presentar sesgos del corpus con el que se entrenó; no se documentan sesgos concretos.
- Riesgo de alucinación en el sentido de inserciones o sustituciones incorrectas de puntuación y mayúsculas en casos ambiguos; el `punct_f1` medido ronda el 80-81 %, lo que implica un margen de error apreciable.
- La ejecución en WebGPU con `onnxruntime-web` sin importar la ruta `webgpu` puede dar salidas incorrectas en grafos fp16.
- `mxfp4` no dispone de kernel de cómputo FP4 en ONNX Runtime 1.29; su velocidad y memoria no están medidas y requiere GPUs con soporte de cómputo FP4.
- La VRAM/CPU de memoria es para carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribución y aviso de cambios.
- No debe asumirse que la salida de puntuación sea siempre correcta en texto técnico, código, abreviaturas o nombres propios, casos no cubiertos por los datos de evaluación proporcionados.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Younicorn/punctuation_fullstop_truecase_english-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punctuation_fullstop_truecase_english
