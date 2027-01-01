# Younicorn/whisper-small.en-ONNX

## Resumen

Younicorn/whisper-small.en-ONNX es una exportación a ONNX Runtime del modelo de reconocimiento automático de voz openai/whisper-small.en, publicada por el usuario Younicorn el 12 de diciembre de 2026. No es un modelo entrenado desde cero: es un repositorio que empaqueta los grafos ONNX del modelo original en varias precisiones (fp16, fp8, int16, yd-q4sf16 y q4f16) junto con sus pesos externos (*.onnx_data), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El interés práctico reside en que reúne en un único repositorio todas las precisiones cuantizadas evaluadas, con métricas de fidelidad respecto al grafo float32 y de WER sobre fleurs-en, lo que facilita elegir el compromiso entre tamaño, velocidad y calidad según el hardware objetivo (GPU CUDA, TensorRT, NPU, CPU, WebGPU o WASM en navegador).

El modelo base es Whisper small.en, un transformer encoder-decoder de 244 millones de parámetros especializado en transcripción de inglés, con una ventana de audio de 30 segundos por segmento. El repositorio ocupa 4,2 GB en total y tiene 143 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small.en) exportado a ONNX |
| Parametros totales | 244 millones (modelo base openai/whisper-small.en) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (activaciones int16, pesos int8, A16W8), yd-q4sf16 (4,5 bits de media, computo fp16), q4f16 (pesos de 4 bits, computo fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

El modelo subyacente, openai/whisper-small.en, es un transformer encoder-decoder de 244 millones de parámetros entrenado por OpenAI para transcripción de voz en inglés. La arquitectura divide el audio en ventanas de 30 segundos que se convierten en espectrogramas Mel y se procesan con el encoder; el decoder genera el texto transcripto de forma autorregresiva. Esta exportación no altera la arquitectura: genera grafos ONNX equivalentes al modelo original en distintas precisiones.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card de esta exportación documenta únicamente el proceso de cuantización: los grafos float32 sirven de referencia para construir el resto, se midió la fidelidad (similitud coseno de las salidas frente al grafo float32) y el WER sobre fleurs-en, y se eliminaron las variantes que perdían calidad o no aportaban ganancia. La fidelidad medida es de 1,000 para fp16 e int16, 0,997 para fp8 y 0,971 para yd-q4sf16 y q4f16.

## Capacidades

- Transcripción de voz a texto en inglés (pipeline automatic-speech-recognition).
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante onnxruntime-web 1.30 o posterior, con proveedores WebGPU y WASM (el import `onnxruntime-web/webgpu` es necesario para las capas de 8 bits de yd-q4sf16 y para evitar salidas incorrectas en algunos grafos fp16).
- Ejecución en GPU CUDA, TensorRT (para fp8), NPU (int16), CPU y WebNN.
- Fidelidad cercana al float32 en las precisiones de 16 bits (1,000) y degradación acotada en las de 4 bits (0,971).
- Velocidad de aproximadamente 35 veces el tiempo real en GPU (fp16 y yd-q4sf16) y 34,4 veces en fp8 y q4f16 sobre una RTX 4070 Ti.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de la transcripción, ni modo thinking.

## Casos de uso

- Transcripción en tiempo real de reuniones o entrevistas en inglés: con una velocidad de aproximadamente 35 veces el tiempo real en GPU, el modelo puede procesar flujos de audio continuos con baja latencia acumulada, incluso en ventanas de 30 segundos.
- Subtitulado de vídeo en el navegador: la versión q4f16 (200 MB) o fp16 (485 MB) puede cargarse con onnxruntime-web 1.30 y WebGPU, permitiendo generar subtítulos en el cliente sin enviar audio a un servidor, lo que reduce costes y problemas de privacidad.
- Asistentes de voz en aplicaciones de escritorio: la exportación ONNX se integra en programas C++ o C# sin dependencia del ecosistema Python de PyTorch, lo que simplifica la distribución de software de escritorio con transcripción local.
- Transcripción por lotes en servidores con GPU: con fp16 a 35 veces el tiempo real y 1.625 MB de memoria, un único contenedor puede procesar múltiples horas de audio en paralelo con lote pequeño, reduciendo el coste por hora transcrita.
- Despliegue en dispositivos con NPU: la variante int16 (399 MB, activaciones int16 y pesos int8) está pensada para NPU, CPU, WebNN y WASM, lo que permite transcripción local en equipos sin GPU dedicada.
- Procesamiento de llamadas de atención al cliente: la variante yd-q4sf16 (306 MB) ofrece un WER de 6,31 % en fleurs-en, mejor que el fp16 (6,53 %), con un 37 % menos de tamaño, adecuada para transcribir grabaciones de centros de contacto en infraestructura limitada.
- Integración en pipelines de análisis de audio con presupuesto de memoria reducido: q4f16 (200 MB, 1.081 MB de proceso) permite ejecutar la transcripción junto a otros modelos en una misma GPU de 12 GB sin agotar la memoria.
- Experimentación con cuantización y comparación de fidelidad: al reunir todas las precisiones con sus métricas en un mismo repositorio, sirve como banco de pruebas para evaluar el impacto de la cuantización en tareas de ASR.

## Benchmarks y rendimiento

La model card proporciona métricas de WER sobre fleurs-en y de fidelidad frente al grafo float32 para las precisiones medidas:

| Precision | Tamano | Plataformas | WER fleurs-en | Fidelidad (coseno a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 485 MB | GPU, CPU, WebGPU, WASM | 6,53 % | 1,000 | 35,0x tiempo real (GPU) | 1.625 MB |
| fp8 | 408 MB | TensorRT, CUDA | No disponible | 0,997 | 34,4x tiempo real | 1.325 MB |
| int16 | 399 MB | NPU, CPU, WebNN, WASM | No disponible | 1,000 | No disponible | No disponible |
| yd-q4sf16 | 306 MB | GPU, CPU, WebGPU, WASM | 6,31 % | 0,971 | 35,0x tiempo real (GPU) | 1.159 MB |
| q4f16 | 200 MB | GPU, CPU, WebGPU, WASM | 6,93 % | 0,971 | 34,4x tiempo real (GPU) | 1.081 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: GPU con CUDA para las precisiones de GPU y CPU para las pensadas para CPU. La velocidad y memoria de fp8 se derivan de la ganancia medida sobre fp16 en TensorRT. Las celdas vacías indican que esa precisión no se midió en sus propias condiciones.

No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) porque el modelo es un sistema de transcripción, no un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.081 MB de proceso para q4f16, 1.159 MB para yd-q4sf16, 1.325 MB para fp8 y 1.625 MB para fp16, medidos con carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- Cabe con holgura en GPU de consumo: los datos se midieron en una RTX 4070 Ti de 12 GB; el consumo de memoria (1,1 a 1,6 GB) es compatible con tarjetas de 4 GB o superiores.
- GPU recomendadas: RTX 4070 Ti (referencia medida); cualquier GPU NVIDIA con CUDA para fp16, fp8 y q4f16; TensorRT para fp8. No se especifican requisitos para A100 o H100 en la información disponible.
- CPU: Intel i7-8700K (referencia medida); todas las precisiones salvo fp8 pueden ejecutarse en CPU.
- Aceleradores especializados: NPU y WebNN para int16.
- Navegador: WebGPU y WASM mediante onnxruntime-web 1.30 o posterior; para las capas de 8 bits de yd-q4sf16 y para evitar salidas incorrectas en algunos grafos fp16 hay que importar `onnxruntime-web/webgpu`.
- Opciones de despliegue: ONNX Runtime en Python, C++ o C# (sesión con ejecución CUDA, TensorRT, WebGPU o WASM), transformers.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: 35,0 veces el tiempo real en fp16 y yd-q4sf16 en GPU; 34,4 veces en fp8 y q4f16. Para int16 no se midió velocidad. No hay mediciones de latencia por segmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER fleurs-en | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/whisper-small.en-ONNX (esta ficha) | 244 millones | No disponible | 6,53 % (fp16), 6,31 % (yd-q4sf16), 6,93 % (q4f16) | Apache 2.0 | ONNX con pesos externos, 5 precisiones | Hugging Face, 143 descargas |
| openai/whisper-small.en | 244 millones | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | PyTorch y safetensors (formato original) | Hugging Face, modelo base |
| Otras exportaciones ONNX de Whisper small.en | 244 millones | No disponible | No disponible | No disponible | ONNX | No se aporta informacion en la busqueda |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita al tamaño, licencia y formato de distribución.

## Limitaciones y advertencias

- Solo soporta inglés: el tag de idioma es en y el modelo base es la variante small.en; no transcribe otros idiomas.
- Riesgo de alucinación típico de Whisper en audio silencioso, con ruido o con acentos no representados en entrenamiento; no se documenta mitigación específica en esta exportación.
- El WER sobre fleurs-en empeora de 6,53 % (fp16) a 6,93 % (q4f16); yd-q4sf16 obtiene un 6,31 %, pero con fidelidad de 0,971 frente a float32.
- En navegador, el import estándar `onnxruntime-web` mantiene el proveedor WebGPU antiguo: las capas de 8 bits de yd-q4sf16 no cargan y algunos grafos fp16 producen salidas incorrectas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La memoria indicada corresponde a carga ligera; procesar lotes mayores o usar el pool de memoria por defecto de ONNX Runtime aumenta el consumo.
- Los grafos float32 de referencia no están publicados, por lo que no es posible reproducir las mediciones de fidelidad a partir de este repositorio.
- Licencia Apache 2.0, heredada de openai/whisper-small.en, permite uso comercial con atribución; no se detallan restricciones adicionales en la información proporcionada.
- El repositorio ha sido creado y actualizado recientemente (diciembre de 2026) y tiene 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/whisper-small.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small.en
