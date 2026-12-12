# Younicorn/whisper-base-ONNX

## Resumen

whisper-base-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-base, publicada por el usuario Younicorn. El repositorio empaqueta los grafos ONNX de cada componente del modelo (encoder y decoder) en varias precisiones numéricas dentro de un mismo espacio, de modo que cualquier programa que use ONNX Runtime —Python, C++, C#, transformers.js— pueda cargarlos directamente sin necesidad de convertir los pesos originales de PyTorch.

El modelo base es Whisper base de OpenAI, un transformer encoder-decoder orientado a transcripción y traducción de voz, con aproximadamente 74 millones de parámetros y una ventana de audio de 30 segundos por segmento. Esta versión no modifica la arquitectura ni el entrenamiento: se limita a exportar y cuantizar los pesos, por lo que las capacidades lingüísticas y de transcripción son las del modelo original.

La relevancia actual del repositorio reside en la disponibilidad de variantes cuantizadas (fp16, fp8, int16 y q8f16) con métricas de calidad, velocidad y consumo de VRAM medidas sobre una NVIDIA RTX 4070 Ti, lo que facilita el despliegue en entornos con recursos limitados, GPU de consumo, WebGPU o NPU. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a grafos ONNX |
| Parametros totales | no disponible (el modelo base Whisper base tiene aproximadamente 74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s por segmento) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos de 8 bits, computo fp16) |
| Idiomas soportados | no disponible en la model card (heredados de openai/whisper-base; se reportan evaluaciones en ingles y frances) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper base de OpenAI: un transformer encoder-decoder que recibe espectrogramas mel de audio y genera tokens de texto. El encoder procesa ventanas de 30 segundos y el decoder genera la transcripción de forma autorregresiva, con tokens especiales para detección de idioma, transcripción y traducción. Esta publicación no aporta información sobre el entrenamiento original ni sobre datos adicionales; se limita a la exportación y cuantización del modelo base.

La innovación técnica del repositorio es el empaquetado de múltiples precisiones en un único espacio con una nomenclatura uniforme (`onnx/{componente}_{precision}.onnx`) y pesos externos adjuntos. La model card indica que las variantes que perdían calidad fueron eliminadas y que los grafos float32 de referencia no se publican. Se documentan métricas de fidelidad respecto a float32 (similitud coseno de las salidas) para las precisiones sin medidas de velocidad o VRAM.

## Capacidades

- Transcripción de voz a texto en multiples idiomas, heredada de Whisper base.
- Traducción de voz a texto en ingles (tarea de traducción de Whisper).
- Detección automatica de idioma mediante tokens especiales del decoder.
- Ejecución en ONNX Runtime en Python, C++, C#, WebGPU y wasm, según la precisión.
- Despliegue en GPU, CPU, NPU (variante int16) y WebGPU (variantes fp16 y q8f16).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio de hasta 30 segundos por segmento en texto; con la variante fp16 se midió una velocidad de 41,4 veces tiempo real en una RTX 4070 Ti, adecuada para procesar grabaciones largas por segmentos.
- Subtitulado automático de vídeo en inglés y francés: las evaluaciones reportadas en fleurs-en (WER 11,15 %) y fleurs-fr (WER 25,10 %) permiten estimar la calidad esperada para generar subtítulos.
- Aplicaciones web en el navegador: la variante q8f16 funciona en wasm y WebGPU, lo que permite transcripción local en el cliente sin enviar audio a un servidor.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) está pensada para NPU, útil en portátiles y equipos de borde con aceleradores de inferencia.
- Integración en pipelines C++ o C#: al ser grafos ONNX estándar, se cargan directamente desde aplicaciones nativas con ONNX Runtime sin dependencia de PyTorch.
- Prototipado con requisitos mínimos de VRAM: la variante q8f16 ocupa 976 MB de VRAM y la fp16 1.251 MB, lo que permite ejecutar en GPU de consumo de gama media.
- Procesamiento por lotes de audio en servidores con GPU: la variante fp8 (W8A8) está orientada a CUDA y TensorRT para maximizar el rendimiento en hardware compatible con FP8.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precisión sea solo para CPU. La calidad se expresa como WER (menor es mejor); la fidelidad es la similitud coseno con las salidas del grafo float32 (1 = idéntico).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 348 MB | GPU, WebGPU | fleurs-en WER 11,15 %; fleurs-fr WER 25,10 %; long-fr WER 30,65 % | 41,4x tiempo real | 1.251 MB |
| fp8 | 78 MB | CUDA, TensorRT | fidelidad a float32 0,996 | no disponible | no disponible |
| int16 | 289 MB | NPU | fidelidad a float32 0,999 | no disponible | no disponible |
| q8f16 | 319 MB | GPU, wasm | fleurs-en WER 11,34 %; fleurs-fr WER 25,63 %; long-fr WER 30,63 % | 46,5x tiempo real | 976 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.251 MB para fp16 y 976 MB para q8f16, según medidas del autor en una RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA para fp16 y q8f16; hardware con FP8 (CUDA/TensorRT) para la variante fp8.
- Cabe en GPU de consumo: sí, con las variantes fp16 y q8f16 (menos de 1,3 GB de VRAM).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, WebGPU y wasm; TensorRT para fp8; NPU para int16.
- Latencia y throughput: 41,4x tiempo real con fp16 y 46,5x tiempo real con q8f16 en la RTX 4070 Ti; sin datos para fp8 e int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-base-ONNX (fp16) | no disponible (base: aprox. 74 M) | ventanas de 30 s | fleurs-en WER 11,15 %; fleurs-fr WER 25,10 % | apache-2.0 | ONNX en Hugging Face |
| openai/whisper-base | aprox. 74 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | PyTorch en Hugging Face |
| Otras variantes ONNX de Whisper base | no disponible | ventanas de 30 s | no disponible | según autor | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- No se documentan sesgos específicos; al heredar Whisper base, arrastra los sesgos del modelo original, no evaluados en esta publicación.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla solapada, comportamiento conocido de la familia Whisper.
- Calidad inferior en francés que en inglés según los WER reportados (25,10 % frente a 11,15 % en fleurs), y degradación adicional en audio largo (30,65 % en long-fr).
- La model card no detalla la lista de idiomas soportados; debe consultarse la del modelo base.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el modelo original.
- Las variantes fp8 e int16 no tienen medidas de velocidad ni VRAM; su rendimiento depende del hardware específico (FP8, NPU).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets de evaluación citados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-base-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base
