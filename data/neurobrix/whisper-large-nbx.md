# Neurobrix/whisper-large-nbx

## Resumen

`Neurobrix/whisper-large-nbx` es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-large`, publicado por Neurobrix y distribuido a través de la librería `neurobrix`. Se trata de un modelo especializado en transcripción de audio (pipeline `automatic-speech-recognition`) que hereda la arquitectura encoder-decoder Transformer de la familia Whisper de OpenAI y la reempaqueta para inferencia local acelerada con kernels Triton.

El modelo se posiciona en el ecosistema de inferencia local: sus etiquetas (`triton`, `local-inference`, `stt`) indican que el objetivo del ajuste es ejecutar transcripción de voz en hardware propio sin depender de servicios en la nube. El repositorio ocupa 6,4 GB, lo que es coherente con los pesos en precisión completa de un Whisper de la gama *large* (unos 1.550 millones de parámetros).

Es relevante ahora porque combina una licencia permisiva (Apache 2.0) con una librería de inferencia propia, y porque el acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos. El modelo se actualizó por última vez el 25 de diciembre de 2026 y acumula 692 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (herencia de `openai/whisper-large`) |
| Parametros totales | Aproximadamente 1.550 millones (deducido del modelo base `openai/whisper-large`; no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper opera sobre ventanas de audio de 30 segundos; no confirmado para este ajuste) |
| Tipos de cuantizacion | No disponible (empaquetado para Triton; no se detallan precisiones) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 6,4 GB; libreria `neurobrix`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large` (etiquetado como `base_model:finetune:openai/whisper-large`), un encoder-decoder Transformer diseñado para transcripción y traducción de voz. Whisper procesa el audio como espectrograma log-Mel y genera tokens de texto de forma autoregresiva, con soporte nativo para marcas de tiempo y tareas de transcripción/traducción.

El ajuste de Neurobrix añade compatibilidad con la librería `neurobrix` y kernels Triton para inferencia local. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá del empaquetado Triton y la orientación a inferencia local.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) como tarea principal del pipeline.
- Inferencia local acelerada mediante Triton, orientada a ejecución sin servicios en la nube.
- Herencia de las capacidades de Whisper-large: marcas de tiempo, segmentación de audio y, presumiblemente, detección de idioma y traducción (no confirmado en la información disponible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en texto con marcas de tiempo, adecuado para generar actas automáticas en entornos con requisitos de privacidad donde no se puede enviar audio a la nube.
- Subtitulado de vídeo: la salida con timestamps permite generar subtítulos sincronizados para contenido grabado, ejecutándose en local con Triton.
- Dictado y accesibilidad: integración en aplicaciones de escritorio para dictado por voz o subtitulado en tiempo real en herramientas de accesibilidad.
- Archivado de audio histórico: transcripción por lotes de grabaciones (podcasts, entrevistas, archivos) para hacerlas buscables, aprovechando la inferencia local y la licencia Apache 2.0.
- Pipelines de análisis de audio en investigación: extracción de transcripciones para estudios lingüísticos o de ciencias sociales con control total sobre los datos.
- Integración en entornos con GPU propia: al usar kernels Triton, encaja en servidores con GPU NVIDIA donde se quiera evitar dependencias de API externas y controlar la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio de 6,4 GB sugiere pesos en precisión completa (fp16/fp32), por lo que la inferencia en fp16 requeriría aproximadamente 3-4 GB de VRAM más memoria de activaciones; no confirmado.
- GPU recomendadas: no disponible en la información proporcionada. Triton es compatible con GPUs NVIDIA; se desconoce si el modelo está validado en modelos concretos.
- Cabe en GPU de consumo: probablemente sí en GPUs NVIDIA con 6-8 GB o más de VRAM (no confirmado).
- Opciones de despliegue: librería `neurobrix` (nativa) con kernels Triton; compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/whisper-large-nbx | ~1.550 M (heredado) | No disponible | Apache 2.0 | Gated en Hugging Face, libreria `neurobrix` | Ajuste de whisper-large con Triton local |
| openai/whisper-large | ~1.550 M | Ventanas de 30 s | Apache 2.0 (modelo base) | Abierto en Hugging Face | Modelo base original |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | Apache 2.0 | Abierto en Hugging Face | Versión posterior de la familia; no relacionada directamente con este ajuste |

Los datos de comparativa de rendimiento no están disponibles.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar pipelines automatizados.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y los avisos correspondientes.
- Dependencia de la librería `neurobrix`: el uso de kernels Triton puede atar el despliegue a esa librería y a hardware NVIDIA compatible.
- Idiomas soportados: no especificados en la ficha; no se puede asumir cobertura multilingüe completa sin verificarlo.
- Riesgo de alucinación: inherente a los modelos Whisper en audio con ruido, silencios o música; puede producir transcripciones repetitivas o inventadas en segmentos ambiguos.
- Sesgos: heredados del modelo base; no se documenta el dataset de ajuste ni su composición.
- Sin datos de benchmarks: no hay evidencia publicada en la ficha sobre la calidad de la transcripción frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-nbx
- Modelo base: https://huggingface.co/openai/whisper-large
- Papel original de Whisper: no disponible en la información proporcionada
- Repositorio o documentación de la librería `neurobrix`: no disponible en la información proporcionada
