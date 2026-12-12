# Younicorn/whisper-large-v3-ONNX

## Resumen

Younicorn/whisper-large-v3-ONNX es una redistribución en formato ONNX del modelo de reconocimiento automático de voz openai/whisper-large-v3, publicada por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de OpenAI a grafos ONNX en varias precisiones (q4, q4f16, q8f16 y fp8), empaquetados en un único repositorio de 9,2 GB. El objetivo es facilitar el despliegue de Whisper large-v3 fuera del ecosistema PyTorch, en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js).

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es escueta. La propuesta de valor es la disponibilidad de todas las precisiones en un solo lugar con métricas de calidad, velocidad y VRAM medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. El modelo base, Whisper large-v3, es un transformer encoder-decoder de 1.550 millones de parámetros especializado en transcripción y traducción de voz, con soporte para decenas de idiomas.

Al ser una conversión y no un modelo nuevo, sus capacidades y limitaciones son las del Whisper large-v3 original. La licencia Apache 2.0 se hereda del modelo de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), exportado a grafos ONNX |
| Parametros totales | 1.550 millones (modelo base Whisper large-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos por ventana de audio (ventana nativa de Whisper); procesamiento de audio largo por fragmentacion |
| Tipos de cuantizacion | q4 (pesos 4 bits, computo float32), q4f16 (4 bits, computo float16), q8f16 (8 bits, computo float16), fp8 (E4M3, W8A8) |
| Idiomas soportados | no disponible en la model card; el modelo base Whisper large-v3 soporta transcripcion multilingue y traduccion al ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con atención estándar, entrenado por OpenAI sobre audio y texto emparejados a gran escala para tareas de transcripción, traducción al inglés y detección de idioma. Esta ficha no cubre el entrenamiento original, sino la conversión: el autor ha generado grafos ONNX por componente y precisión con el patrón `onnx/{componente}_{precision}.onnx`, acompañados de pesos externos. Los grafos float32 de referencia no se publican; el resto se construyen a partir de ellos.

La model card indica que las variantes que perdían calidad fueron eliminadas y no se listan. No se documentan detalles sobre el proceso de cuantización, calibración ni sobre si se aplicó alguna técnica de optimización adicional (por ejemplo, fusión de operadores o decodificación especulativa). Tampoco se especifican los datasets de calibración empleados.

## Capacidades

- Transcripción de voz a texto en múltiples idiomas (heredadas de Whisper large-v3).
- Traducción de voz a inglés.
- Detección de idioma.
- Marcas de tiempo a nivel de segmento y de palabra (según las capacidades del modelo base; no confirmado explícitamente en la model card).
- Ejecución en CPU (q4) y en GPU/WebGPU (q4f16), GPU/wasm (q8f16) y CUDA/TensorRT (fp8).
- Integración en programas que usen ONNX Runtime en Python, C++, C# o transformers.js.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido, ya que no son capacidades de un modelo ASR.

## Casos de uso

- Transcripción por lotes en servidores sin PyTorch: cargar los grafos q8f16 con ONNX Runtime en GPU permite procesar audio a unas 16,4 veces el tiempo real, útil para pipelines de subtitulado masivo.
- Subtitulado en tiempo casi real en estaciones de trabajo con GPU de consumo: la variante q4f16 requiere unos 2.960 MB de VRAM y alcanza 14,8 veces el tiempo real en una RTX 4070 Ti, adecuada para generar subtítulos de reuniones o directos.
- Despliegue en el navegador con transformers.js y WebGPU: la variante q4f16 está pensada para ejecutarse en WebGPU, lo que permite transcripción local en aplicaciones web sin enviar audio a un servidor.
- Transcripción en CPU para entornos sin GPU: la variante q4 (2.534 MB) está orientada a CPU y sirve para procesar notas de voz o entrevistas en portátiles o servidores modestos.
- Traducción de audio a inglés en flujos de documentación: usar el modelo base para transcribir y traducir contenido audiovisual multilingüe antes de su publicación.
- Inferencia de baja latencia con TensorRT: la variante fp8 (648 MB, W8A8) está pensada para CUDA y TensorRT, con una fidelidad de 0,984 respecto a float32, útil en servicios de transcripción con requisitos estrictos de latencia.
- Archivado y búsqueda de audio corporativo: transcribir grandes volúmenes de grabaciones y indexar el texto resultante para búsqueda interna.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de la conversión, no del modelo base frente a otros modelos. Se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| q4 | 2.534 MB | CPU | waves-fr: 5249,25; fleurs-en WER 4,88 %; fleurs-fr WER 4,17 %; long-fr WER 7,62 % | no medida | no medida |
| q4f16 | 2.211 MB | GPU, WebGPU | waves-fr: 4491,75; fleurs-en WER 5,18 %; fleurs-fr WER 4,02 %; long-fr WER 6,93 % | 14,8x tiempo real | 2.960 MB |
| q8f16 | 3.797 MB | GPU, wasm | waves-fr: 5369,75; fleurs-en WER 4,90 %; fleurs-fr WER 3,90 %; long-fr WER 6,28 % | 16,4x tiempo real | 4.440 MB |
| fp8 | 648 MB | CUDA, TensorRT | fidelidad a float32: 0,984 | no medida | no medida |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: 2.960 MB para q4f16 y 4.440 MB para q8f16, medidas en una RTX 4070 Ti. Para q4 y fp8 no se publican cifras de VRAM.
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU con al menos 4-5 GB de VRAM libre para q4f16 y q8f16. fp8 requiere soporte de FP8 (CUDA/TensorRT en GPUs compatibles).
- Cabe en GPU de consumo: sí, las variantes q4f16 y q8f16 caben en GPUs consumer de gama media-alta con 8 GB o más.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js con WebGPU, wasm, TensorRT para fp8.
- Latencia y throughput: 14,8x tiempo real (q4f16) y 16,4x tiempo real (q8f16) en RTX 4070 Ti. Sin datos para q4 y fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-large-v3-ONNX | 1.550 M | 30 s por ventana | ONNX (multiples precisiones) | Apache 2.0 | Hugging Face, 0 descargas |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | PyTorch (safetensors/bin) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras conversiones ONNX de Whisper large-v3 | 1.550 M | 30 s por ventana | ONNX | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación por terceros.
- La model card no documenta el proceso de cuantización, los datasets de calibración ni la metodología exacta de las métricas.
- El modelo base Whisper es propenso a alucinaciones en audio con ruido, silencios largos o música; esta conversión hereda ese comportamiento.
- Ventana de audio nativa de 30 segundos; el audio más largo requiere fragmentación y puede introducir errores en las fronteras.
- No se confirman en la model card los idiomas soportados ni el rendimiento por idioma, más allá de las métricas en inglés y francés.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI.
- No se publican los grafos float32 de referencia, lo que dificulta reproducir las comparaciones de fidelidad.
- Las cifras de velocidad y VRAM solo están disponibles para q4f16 y q8f16; para q4 y fp8 no hay mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
