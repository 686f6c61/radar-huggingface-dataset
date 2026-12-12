# Younicorn/whisper-base.en-ONNX

## Resumen

Whisper-base.en-ONNX es una redistribución en formato ONNX del modelo de reconocimiento automático de voz (ASR) openai/whisper-base.en, publicada por el usuario Younicorn. El modelo original es un transformer encoder-decoder de OpenAI entrenado para transcripción de voz a texto en inglés, con 74 millones de parámetros y una ventana de audio de 30 segundos por segmento. Esta versión no modifica los pesos ni el entrenamiento: su aportación es empaquetar el modelo en grafos ONNX en múltiples precisiones (fp16, fp8, int16, q8f16 y una cuantización propietaria denominada yd-q4mf16) dentro de un único repositorio de 1,3 GB.

La relevancia de esta ficha es práctica: ofrece a desarrolladores que despliegan ASR en producción la posibilidad de ejecutar Whisper base.en en ONNX Runtime desde Python, C++, C#, WebGPU o wasm sin depender de PyTorch. El autor reporta métricas medidas en una RTX 4070 Ti con ONNX Runtime 1.29, incluyendo WER de 8,97 % en FLEURS-en para fp16 y q8f16, y velocidades de 52 a 61 veces tiempo real según la precisión.

Se trata de un modelo de nicho (0 descargas, 0 likes en el momento de la consulta) y solo para inglés. No debe confundirse con una mejora del modelo base: es una conversión de formato con cuantización, útil para integración en infraestructura ONNX, no para investigación de ASR de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI), exportado a grafos ONNX |
| Parametros totales | 74 millones (heredados de openai/whisper-base.en) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica de Whisper) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos 8 bits, cómputo fp16), yd-q4mf16 (4,85 bits medios, cómputo fp16) |
| Idiomas soportados | Inglés únicamente (variante .en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base.en: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado por OpenAI sobre pares audio-transcripción en inglés. El modelo original se entrenó con 680 000 horas de audio débilmente supervisado, con una mezcla de datos de reconocimiento y traducción, y se ajustó para transcripción en inglés. No hay información en la model card sobre el proceso de entrenamiento del propio modelo base, y esta conversión no introduce ningún entrenamiento adicional: solo exporta y cuantiza los grafos.

La innovación técnica de esta publicación es la infraestructura de cuantización, no el modelo. El autor empaqueta cada componente en un archivo `onnx/{componente}_{precisión}.onnx` con pesos externos, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente. La variante yd-q4mf16 (Youni Dynamic) emplea 4,85 bits de media con cómputo en float16 y es la única cuantización de 4 bits publicada; el autor indica que eliminó las variantes que perdían calidad en lugar de listarlas. Los grafos float32 de referencia no se publican.

## Capacidades

- Transcripción de voz a texto en inglés (ASR), la tarea principal del modelo.
- Detección de idioma y transcripción multilingüe: no disponible en esta variante, que es solo para inglés.
- Traducción de voz a texto: no disponible (la variante .en no traduce).
- Timestamps a nivel de palabra o segmento: capacidad heredada de Whisper, no documentada en la model card de esta conversión.
- Tool calling / function calling: no soportado (es un modelo de audio, no de texto generativo con instrucciones).
- Razonamiento multi-paso o agentes: no aplica.
- Ejecución en WebGPU, wasm, CPU y GPU según la precisión elegida.
- Capacidad especial: la variante int16 está orientada a NPU y la fp8 a TensorRT/CUDA.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones web: la variante q8f16 (319 MB, 295 MB de VRAM) puede ejecutarse en WebGPU o wasm dentro del navegador, permitiendo transcripción local en inglés sin enviar audio a un servidor.
- Subtitulado automático de vídeo en pipelines de edición: la fp16 alcanza 52,5 veces tiempo real en una RTX 4070 Ti, suficiente para procesar horas de material en minutos y generar subtítulos en inglés.
- Asistentes de voz embebidos en dispositivos con NPU: la variante int16 (A16W8, 289 MB) está pensada para aceleradores de inferencia de bajo consumo, donde el cómputo en float16 no es eficiente.
- Servicios de transcripción por lotes en servidores con CUDA: la fp8 (127 MB, W8A8) reduce el uso de memoria y se integra en TensorRT para maximizar throughput en GPUs con soporte FP8.
- Integración en aplicaciones de escritorio en C# o C++: al ser ONNX con pesos externos, se carga desde ONNX Runtime nativo sin dependencia de Python ni de PyTorch, lo que simplifica el empaquetado de software comercial.
- Prototipado rápido de pipelines ASR en transformers.js: la variante q8f16 está etiquetada para wasm y GPU, lo que permite probar la transcripción en un frontend JavaScript sin infraestructura de servidor.
- Evaluación comparativa de precisión frente a velocidad: las cinco precisiones publicadas permiten medir el compromiso entre WER y consumo de VRAM en el mismo hardware antes de fijar una configuración de producción.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, salvo las precisiones solo para CPU. La calidad es WER en FLEURS-en (menor es mejor) o fidelidad al grafo float32 (similitud coseno, 1 = idéntico).

| Precisión | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 348 MB | GPU, WebGPU | WER FLEURS-en 8,97 % | 52,5x tiempo real | 1 025 MB |
| fp8 | 127 MB | CUDA, TensorRT | fidelidad a float32 0,970 | no disponible | no disponible |
| int16 | 289 MB | NPU | fidelidad a float32 1,000 | no disponible | no disponible |
| q8f16 | 319 MB | GPU, wasm | WER FLEURS-en 8,97 % | 61,5x tiempo real | 295 MB |
| yd-q4mf16 | 262 MB | GPU, CPU, wasm | WER FLEURS-en 9,06 % | 56,4x tiempo real | 374 MB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR. El autor no proporciona cifras de velocidad ni VRAM para fp8 e int16 porque requieren hardware específico (FP8, NPU).

## Requisitos de hardware

- VRAM estimada: 1 025 MB para fp16, 295 MB para q8f16 y 374 MB para yd-q4mf16 en GPU, según mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti o superior para las cifras reportadas; cualquier GPU con soporte CUDA para fp16 y q8f16; GPUs con FP8 nativo (serie H100, L40S, RTX 40) para la variante fp8.
- Cabe en GPU de consumo: sí, todas las variantes GPU caben en GPUs con 4 GB o más de VRAM; q8f16 y yd-q4mf16 son las más ligeras.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), WebGPU, wasm y TensorRT para fp8. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 52,5x tiempo real (fp16), 61,5x (q8f16) y 56,4x (yd-q4mf16) en la RTX 4070 Ti citada; sin datos para CPU ni para fp8/int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/whisper-base.en-ONNX | 74 M | 30 s de audio | Inglés | Apache 2.0 | ONNX (5 precisiones) |
| openai/whisper-base.en | 74 M | 30 s de audio | Inglés | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-small.en | 244 M | 30 s de audio | Inglés | Apache 2.0 | PyTorch |
| openai/whisper-tiny.en | 39 M | 30 s de audio | Inglés | Apache 2.0 | PyTorch |

La comparación relevante es con el modelo original: esta conversión no mejora la calidad (WER 8,97 % en fp16 y q8f16 frente al rendimiento del modelo base, no reportado aquí) pero reduce el tamaño de 348 MB a 127-319 MB según la precisión y elimina la dependencia de PyTorch. Frente a whisper-small.en, este modelo es más rápido y ligero pero menos preciso; frente a whisper-tiny.en, es más preciso pero más pesado. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la variante .en no transcribe ni traduce otros idiomas, lo que la inutiliza para audios multilingües.
- Ventana de 30 segundos: los audios más largos requieren segmentación previa, con el riesgo de cortes en fronteras de palabras.
- Riesgo de alucinación: Whisper puede generar texto inventado en silencios, ruido o audio musical, un problema documentado del modelo base que esta conversión no corrige.
- Sesgos: el modelo base se entrenó con datos mayoritariamente de dominio público y puede tener peor rendimiento en acentos no estadounidenses, audio con ruido o habla espontánea.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre las métricas reportadas ni sobre la reproducibilidad de las cuantizaciones.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento.
- Limitaciones de las cuantizaciones: yd-q4mf16 pierde 0,09 puntos de WER frente a fp16 (9,06 % frente a 8,97 %), y fp8 solo reporta fidelidad coseno de 0,970, sin WER medido.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las comparaciones de fidelidad sin el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-base.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base.en
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
