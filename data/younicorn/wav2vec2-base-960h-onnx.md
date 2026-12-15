# Younicorn/wav2vec2-base-960h-ONNX

## Resumen

Younicorn/wav2vec2-base-960h-ONNX es una redistribución en formato ONNX del modelo de reconocimiento automático de voz (ASR) wav2vec2-base-960h, originalmente publicado por Meta AI y convertido a ONNX por la comunidad onnx-community. El repositorio empaqueta los grafos ONNX en dos precisiones (fp16 e int16) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebNN, WASM) pueda cargarlos directamente sin necesidad de conversión adicional.

El modelo resuelve la transcripción de voz a texto en inglés (entrenado sobre el corpus LibriSpeech 960h) y está pensado para despliegues ligeros en entornos donde no se dispone de PyTorch o donde se busca ejecución en CPU, GPU o aceleradores NPU/WebGPU. Con un tamaño de repositorio de 0,4 GB y variantes de 122 MB y 189 MB, es un candidato práctico para transcripción en el borde (edge) o en aplicaciones web.

La relevancia actual radica en la proliferación de runtimes ONNX y en la demanda de modelos ASR pequeños y cuantizados que puedan ejecutarse en dispositivos sin GPU dedicada, manteniendo una fidelidad alta respecto al grafo float32 de referencia (99,55 % en fp16 y 98,65 % en int16 según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, ASR) |
| Parametros totales | no disponible (modelo base wav2vec2-base, ~95 M típicamente, no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada, no especificada en la información) |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | inglés (corpus LibriSpeech 960h; no se listan otros idiomas) |
| Licencia | base-model-licence (hereda la licencia de onnx-community/wav2vec2-base-960h-ONNX) |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo subyacente es wav2vec2-base-960h, un modelo de reconocimiento automático de voz basado en un extractor de características convolucional seguido de un encoder transformer. Se entrenó sobre el corpus LibriSpeech 960h (960 horas de audio en inglés) mediante aprendizaje auto-supervisado seguido de fine-tuning supervisado con CTC para transcripción. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a ASR).

La innovación de este repositorio concreto no está en la arquitectura, sino en el empaquetado: se publican grafos ONNX en dos precisiones (fp16 e int16) con pesos externos, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno frente al grafo float32 de referencia: 99,55 % para fp16 y 98,65 % para int16. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés: transcripción de audio a texto.
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Dos precisiones seleccionables según el hardware: fp16 (GPU, CPU, WebGPU, WASM) e int16 (NPU, CPU, WebNN, WASM).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidad multilingüe: no disponible (solo inglés según el corpus de entrenamiento).

## Casos de uso

- Transcripción de audio en aplicaciones web: el grafo fp16 puede ejecutarse en WebGPU o WASM vía transformers.js, permitiendo dictado o subtitulado en el navegador sin backend dedicado.
- Procesamiento en el borde (edge) con NPU: la variante int16 (A16W8) está orientada a NPU, WebNN y WASM, adecuada para dispositivos con aceleradores de bajo consumo.
- Servicios de transcripción en CPU: la variante int16 de 122 MB permite desplegar ASR en servidores sin GPU con ONNX Runtime, reduciendo coste de infraestructura.
- Integración en pipelines C++ o C#: al ser grafos ONNX estándar, se integran en aplicaciones de escritorio o sistemas embebidos sin dependencia de PyTorch.
- Subtitulado de vídeo en lote: con 8,1 clips/s en GPU (fp16, RTX 4070 Ti) según la model card, es viable procesar lotes de clips cortos en inglés.
- Prototipado de sistemas de voz en entornos con recursos limitados: el tamaño reducido (122-189 MB) facilita la carga y el despliegue en contenedores ligeros.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad y velocidad, no benchmarks estándar de ASR (WER) en la información disponible:

| Precision | Tamano | Ejecucion | Calidad (alignment fleurs-en_us, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, CPU, WebGPU, WASM | 99,55 | 8,1 clips/s (GPU) | 675 MB |
| int16 | 122 MB | NPU, CPU, WebNN, WASM | 98,65 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, MMLU, etc.) en la información disponible. Las cifras de calidad son similitud coseno frente al grafo float32 de referencia, no precisión de transcripción.

## Requisitos de hardware

- VRAM estimada: 675 MB de memoria de proceso en carga ligera para fp16 (según la model card); int16 no reporta memoria medida.
- GPU recomendadas: la medición se realizó en NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU, pero al ser un modelo pequeño cabe en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: sí, con amplio margen (675 MB de memoria de proceso en fp16).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU.
- Latencia y throughput: 8,1 clips/s en GPU con fp16 (RTX 4070 Ti); no hay datos de latencia ni throughput para int16 ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-base-960h-ONNX | no disponible (~95 M típicamente) | no disponible | fidelidad 99,55 % (fp16) vs float32 | base-model-licence | ONNX, 122-189 MB |
| onnx-community/wav2vec2-base-960h-ONNX | no disponible | no disponible | modelo base de referencia | licencia del modelo base | ONNX |
| wav2vec2-base-960h (Meta) | ~95 M (típico) | no disponible | ASR inglés LibriSpeech | licencia de Meta (no indicada aquí) | PyTorch/HF |

No se dispone de datos comparativos de benchmarks estándar en la información proporcionada; la comparativa se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Solo inglés: el modelo se entrenó sobre LibriSpeech 960h; no se garantiza transcripción en otros idiomas.
- Riesgo de alucinación en ASR: como todo modelo CTC, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el corpus.
- Licencia: hereda "base-model-licence" de onnx-community/wav2vec2-base-960h-ONNX; es necesario revisar los términos de la licencia del modelo base antes de uso comercial, ya que la ficha no detalla restricciones.
- Los grafos float32 de referencia no se publican, lo que dificulta la verificación independiente de la fidelidad reportada.
- No se documentan sesgos específicos, pero el entrenamiento en LibriSpeech (lectura de audiolibros en inglés) puede introducir sesgos de dominio y acento.
- La variante int16 no reporta velocidad ni memoria medidas; su rendimiento real en NPU/WebNN no está verificado en la ficha.
- No apto para tareas distintas de ASR (no es un modelo generativo ni de razonamiento).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-base-960h-ONNX
- Modelo base: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
- Licencia: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
