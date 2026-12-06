# Retrieve0/Qwen3-ASR-1.7B-TensorRT-Encoder

## Resumen

Este repositorio no contiene un modelo completo, sino la exportación a ONNX del codificador de audio (encoder) del modelo Qwen3-ASR-1.7B de Alibaba Qwen, preparada para inferencia con TensorRT. Lo publica el usuario Retrieve0 como parte del proyecto Qwen3-ASR-TensorRT, cuyo objetivo es acelerar la transcripción de voz sobre GPU NVIDIA combinando este encoder con un decodificador de texto compatible, como el decodificador EXL3 del mismo autor. El modelo base resuelve reconocimiento automático de habla (ASR) con una arquitectura multimodal audio-texto de aproximadamente 1.700 millones de parámetros.

La relevancia de este artefacto es de ingeniería de despliegue: ofrece los pesos del encoder en dos precisiones (BF16 como referencia y FP16 para GPUs antiguas sin soporte BF16) en formato ONNX, de modo que el usuario pueda compilar localmente un motor TensorRT adaptado a su arquitectura de GPU. No incluye los ficheros `.engine` precompilados porque dependen del hardware y del entorno de TensorRT. El repositorio ocupa 3,2 GB y se distribuye bajo licencia Apache-2.0.

Conviene subrayar que se trata de una pieza intermedia de un pipeline: por sí sola no transcribe audio. Requiere un decodificador de texto Qwen3-ASR compatible y el repositorio de integración para funcionar de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportacion ONNX del encoder de audio de Qwen3-ASR (modelo base multimodal audio-texto) |
| Parametros totales | 1.7B (modelo base Qwen3-ASR-1.7B); desglose encoder/decoder no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia) y FP16 (compatibilidad); no se publican pesos de 8 o 4 bits en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder-window.bf16.onnx` + `.data`, `encoder-window.fp16.onnx` + `.data`) |

## Arquitectura y entrenamiento

El artefacto es únicamente el codificador de audio del modelo Qwen3-ASR-1.7B, exportado a ONNX para su compilación con TensorRT. La arquitectura interna del encoder (número de capas, dimensión oculta, mecanismo de atención, resolución temporal de las ventanas de audio) no se detalla en la model card. El sufijo "window" en los nombres de fichero sugiere que la exportación procesa el audio por ventanas, aunque la longitud exacta de cada ventana no se especifica.

No se proporcionan datos sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de decodificación. La aportación técnica de este repositorio es puramente de despliegue: dos precisiones (BF16 y FP16) para cubrir GPUs modernas y antiguas, y la decisión deliberada de no distribuir motores TensorRT precompilados, obligando a compilar en el hardware objetivo para garantizar compatibilidad con la arquitectura y la versión de TensorRT.

El entorno de referencia indicado es CUDA 12.8, TensorRT 11.4.0.106 y Python 3.10–3.13. Windows está probado y soportado; Linux debería funcionar con versiones compatibles de CUDA, TensorRT, PyTorch y ExLlamaV3.

## Capacidades

- Reconocimiento automático de habla (transcripción de audio a texto) cuando se combina con un decodificador Qwen3-ASR compatible.
- Exportación en BF16 para GPUs NVIDIA con soporte nativo de esa precisión.
- Exportación en FP16 para GPUs NVIDIA más antiguas sin BF16.
- Integración con TensorRT para acelerar la fase de codificación de audio.
- Compatibilidad con el decodificador EXL3 publicado por el mismo autor.
- Soporte de tool calling, agentes, visión, audio adicional o modo thinking: no disponible en la información proporcionada (el repositorio solo cubre el encoder ASR).
- Capacidades multilingües: no disponible.

## Casos de uso

- Transcripción de reuniones en tiempo casi real: el encoder compilado con TensorRT reduce la latencia de la fase de codificación de audio, lo que permite procesar flujos de voz continuos con un decodificador Qwen3-ASR acoplado.
- Subtitulado automático de vídeo: se puede integrar el pipeline encoder-decoder en un servicio que reciba pistas de audio y devuelva subtítulos, aprovechando la aceleración por GPU.
- Servicio de dictado para aplicaciones de productividad: desplegar el encoder en un servidor con GPU NVIDIA y exponer una API de transcripción para clientes de escritorio o móvil.
- Procesamiento por lotes de archivos de audio: usar TensorRT para maximizar el throughput en la codificación de grandes volúmenes de grabaciones (por ejemplo, archivos de call center).
- Investigación en ASR: servir como componente reproducible para experimentar con distintos decodificadores manteniendo fijo el encoder y comparar calidades y latencias.
- Despliegue en Windows con GPU de consumo: al estar probado en Windows y ofrecer FP16, encaja en estaciones de trabajo con tarjetas NVIDIA sin BF16 para prototipos locales de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA; el repositorio no funciona en CPU ni en aceleradores no NVIDIA según los requisitos indicados.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,2 GB, por lo que el encoder en BF16/FP16 requiere del orden de unos pocos GB, pero la cifra exacta de inferencia no se documenta.
- GPU recomendadas: no se enumeran modelos concretos; se indica compatibilidad con GPUs que soporten BF16 (para la exportación de referencia) y GPUs más antiguas mediante FP16.
- ¿Cabe en GPU de consumo? No confirmado; al ser un encoder de 1.7B en BF16/FP16 es plausible en tarjetas con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: TensorRT (compilación local de motores `.engine`), ONNX Runtime como formato de pesos; el pipeline completo requiere el repositorio Qwen3-ASR-TensorRT y un decodificador EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Retrieve0/Qwen3-ASR-1.7B-TensorRT-Encoder | 1.7B (encoder) | no disponible | Apache-2.0 | ONNX (BF16/FP16) | Solo encoder, requiere decodificador |
| Qwen/Qwen3-ASR-1.7B-hf | 1.7B | no disponible | Apache-2.0 | safetensors (formato Hugging Face) | Modelo base completo |
| Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder | no disponible | no disponible | no disponible | EXL3 | Decodificador complementario del mismo autor |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un decodificador Qwen3-ASR compatible no produce transcripciones.
- No incluye motores TensorRT precompilados; es necesario compilar en el hardware objetivo, lo que añade complejidad operativa.
- Dependencia de un stack concreto (CUDA 12.8, TensorRT 11.4.0.106) que puede no coincidir con entornos de producción existentes.
- Windows es el entorno probado; Linux funciona solo con versiones compatibles de las dependencias, lo que introduce riesgo en despliegues servidor.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponibles en la información proporcionada.
- Aunque la licencia es Apache-2.0, se debe conservar la atribución y licencia del modelo upstream Qwen3-ASR.
- El número de descargas (90) y de likes (0) es bajo, lo que sugiere poca validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-TensorRT-Encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Decodificador EXL3 complementario: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder
- Repositorio de integración en GitHub: https://github.com/lost0427/Qwen3-ASR-TensorRT
