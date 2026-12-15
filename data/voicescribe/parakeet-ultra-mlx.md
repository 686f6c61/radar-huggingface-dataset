# VoiceScribe/parakeet-ultra-mlx

## Resumen

Parakeet Ultra - MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo de reconocimiento automático del habla (ASR) Moondream Parakeet Ultra, publicado por VoiceScribe como espejo para su aplicación de macOS. El modelo original, desarrollado por Moondream y derivado de la arquitectura NVIDIA Parakeet-TDT, resuelve la transcripción de audio a texto mediante un decodificador transducer (TDT, Token-and-Duration Transducer).

La conversión remapea los nombres de los pesos al esquema de la librería `parakeet-mlx`, elimina la cabeza de detección de actividad de voz (VAD) por no ser usada por el decodificador transducer y cuantiza los pesos lineales a 8 bits con tamaño de grupo 64, sin reentrenamiento. El resultado ocupa 0,7 GB en el repositorio y suma 235.885.554 parámetros según los metadatos del Hub.

Es relevante porque permite ejecutar un modelo ASR de tamaño medio en hardware Apple Silicon mediante MLX, con una huella de memoria reducida y sin dependencias de CUDA, lo que facilita la integración en aplicaciones de escritorio macOS. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer), derivada de NVIDIA Parakeet-TDT |
| Parametros totales | 235.885.554 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet-TDT de NVIDIA, un transducer que combina un codificador acústico con un decodificador de predicción y emite tokens junto con su duración, lo que permite saltar frames y reducir el coste de decodificación frente a transducers clásicos. Moondream Parakeet Ultra es el modelo base del que deriva esta conversión; no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión realizada por VoiceScribe no implica reentrenamiento: se remapean los nombres de pesos al layout de `parakeet-mlx`, se elimina la cabeza de VAD (no utilizada por el decodificador transducer) y se cuantizan los pesos lineales a 8 bits con group size 64 mediante MLX. El archivo `voicescribe-model-manifest.json` documenta la revisión upstream (`73175eb7aeb0d82f1e2a6b53b3aabc10a90bcd0b`), la cuantización aplicada y el sha256 de `model.safetensors`.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto mediante pipeline `automatic-speech-recognition`.
- Decodificación transducer TDT con emisión conjunta de token y duración.
- Ejecución nativa en Apple Silicon a través de MLX y la librería `parakeet-mlx`.
- Carga directa con `from_pretrained(<carpeta>)` desde `parakeet-mlx`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de reuniones en macOS: la aplicación Voice Scribe puede cargar el modelo con `parakeet-mlx` y transcribir audio capturado localmente sin enviar datos a la nube, aprovechando la cuantización a 8 bits para reducir el consumo de memoria unificada en Apple Silicon.
- Subtitulado de vídeo en escritorio: el pipeline `automatic-speech-recognition` permite generar subtítulos a partir de pistas de audio, integrándose en herramientas de edición para macOS.
- Dictado por voz en aplicaciones nativas: al ejecutarse en MLX sobre hardware Apple, el modelo puede alimentar funciones de dictado en editores y notas con latencia local y sin dependencia de CUDA.
- Procesamiento por lotes de grabaciones: el tamaño de 0,7 GB y la cuantización a 8 bits permiten transcribir archivos de audio en lotes en un Mac con memoria unificada moderada.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos grabados, ejecutándose de forma local.
- Pipelines de análisis de audio en investigación: uso como componente ASR en flujos de extracción de texto para análisis de conversaciones, con la ventaja de la licencia CC BY 4.0 para uso académico y comercial con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,7 GB con pesos cuantizados a 8 bits; la memoria de trabajo adicional para activaciones no está documentada.
- GPU recomendadas: hardware Apple Silicon (MLX no soporta CUDA); no se especifican modelos concretos de chip.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; no hay información sobre ejecución en GPUs NVIDIA o AMD.
- Opciones de despliegue: `parakeet-mlx` (librería oficial de carga para este formato); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VoiceScribe/parakeet-ultra-mlx | 235.885.554 | no disponible | CC BY 4.0 | safetensors (MLX, 8 bits) | Conversión MLX para macOS |
| moondream/parakeet-ultra | no disponible | no disponible | CC BY 4.0 | no disponible | Modelo base original |
| NVIDIA Parakeet-TDT | no disponible | no disponible | no disponible | no disponible | Arquitectura de origen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado de una conversión cuantizada a 8 bits sin reentrenamiento: la cuantización puede introducir degradación en la precisión de transcripción respecto al modelo original, aunque no se documenta su magnitud.
- La cabeza de VAD fue eliminada, por lo que no se dispone de detección de actividad de voz integrada en este checkpoint.
- Idiomas soportados no disponibles: no se puede asumir multilingüismo.
- Riesgo de alucinación en ASR: como todo modelo transducer, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mitigaciones.
- Restricción de licencia: CC BY 4.0 exige atribución a Moondream y a VoiceScribe en usos derivados, incluido el comercial.
- Dependencia de MLX: no es ejecutable directamente en entornos CUDA ni en la mayoría de frameworks de servidor estándar.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se documentan sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/VoiceScribe/parakeet-ultra-mlx
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Librería de carga: https://github.com/senstella/parakeet-mlx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
