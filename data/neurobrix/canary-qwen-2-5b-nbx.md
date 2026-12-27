# Neurobrix/canary-qwen-2.5b-nbx

## Resumen

Neurobrix/canary-qwen-2.5b-nbx es una conversión y empaquetado del modelo nvidia/canary-qwen-2.5b, un sistema de reconocimiento automático del habla (ASR) de NVIDIA basado en la arquitectura Canary-Qwen, que combina un codificador de audio con un modelo de lenguaje Qwen de 2.500 millones de parámetros. Lo desarrolla el usuario Neurobrix y se distribuye a través de Hugging Face con la librería propia `neurobrix`, orientada a inferencia local con kernels Triton. El repositorio ocupa 5,2 GB y acumula 728 descargas desde su creación el 13 de noviembre de 2026.

El modelo resuelve la transcripción de voz a texto con la ventaja de apoyarse en un LLM como decodificador, lo que permite aprovechar su conocimiento lingüístico para mejorar la precisión en nombres propios, puntuación y contexto. Es relevante ahora porque ofrece una alternativa de ASR de alta calidad ejecutable en local sin depender de APIs en la nube, con pesos en un formato optimizado para GPU de consumo. La información pública disponible sobre esta ficha concreta es limitada: no se detallan parámetros activos, longitud de contexto, cuantizaciones ni idiomas soportados en la metadata del repositorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información del repositorio (el modelo base Canary-Qwen combina codificador de audio con un LLM Qwen de 2,5B) |
| Parámetros totales | 2.500 millones (según el nombre del modelo base, canary-qwen-2.5b) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No disponible en detalle; librería `neurobrix`, tamaño de repo 5,2 GB, ejecución con kernels Triton |

## Arquitectura y entrenamiento

El modelo deriva de nvidia/canary-qwen-2.5b y se presenta como un fine-tune del mismo. El nombre indica una arquitectura de tipo audio-LLM: un codificador de audio (familia Canary) acoplado a un modelo de lenguaje Qwen de 2.500 millones de parámetros que actúa como decodificador. Esta configuración es típica de los sistemas ASR modernos que emplean un LLM para aprovechar su modelado del lenguaje en la transcripción.

La ficha de Neurobrix no documenta detalles del entrenamiento del modelo base ni del proceso de conversión: no hay datos sobre número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO, ni innovaciones específicas. La aportación de Neurobrix se centra en el empaquetado para la librería `neurobrix` y el uso de kernels Triton para inferencia local.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, tarea principal declarada en el pipeline.
- Decodificación basada en LLM (Qwen de 2,5B) para mejorar la calidad de la transcripción y la coherencia del texto generado.
- Ejecución en local mediante la librería `neurobrix` con kernels Triton, pensada para GPU de consumo.
- Capacidades de tool calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en el repositorio).
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en local: el modelo convierte el audio en texto sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad o datos confidenciales.
- Generación de subtítulos y transcripciones para contenido audiovisual: el decodificador basado en Qwen puede producir texto más coherente y con puntuación mejorada respecto a ASR puras.
- Asistentes de voz integrados en aplicaciones de escritorio: al ejecutarse con Triton en GPU local, puede integrarse en aplicaciones que requieran entrada por voz sin latencia de red.
- Investigación en procesamiento de voz: como base para experimentos de fine-tuning o evaluación de ASR en español y otros idiomas (dependiendo de los idiomas que soporte el modelo base).
- Procesamiento por lotes de archivos de voz en pipelines de datos: útil para transcribir grandes colecciones de audios en servidores con GPU antes de indexarlos o analizarlos.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real o diferido de conversaciones en dispositivos locales, con la ventaja de la licencia CC-BY-4.0 para uso comercial con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,2 GB, lo que sugiere pesos en precisión de 16 bits (~5 GB) o fp32 parciales; con cuantización a 8 bits podría reducirse a ~2,5-3 GB, aunque no se documentan cuantizaciones disponibles.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar compatibilidad con GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16, y GPUs de centro de datos como A100 o H100.
- Uso de kernels Triton: el tag `triton` indica optimizaciones específicas para GPU NVIDIA.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más de VRAM si se dispone de cuantización, aunque no está confirmado.
- Opciones de despliegue: la librería `neurobrix` es el método declarado; no consta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Notas |
|---|---|---|---|---|
| Neurobrix/canary-qwen-2.5b-nbx | 2,5B | ASR | CC-BY-4.0 | Conversión de nvidia/canary-qwen-2.5b para inferencia local con Triton |
| nvidia/canary-qwen-2.5b | 2,5B | ASR | No disponible en esta ficha | Modelo base original de NVIDIA |
| Otros modelos ASR comparables (Whisper, Parakeet) | No disponible | ASR | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa cuantitativa (WER, contexto, rendimiento) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la ficha del repositorio.
- Riesgo de alucinación: al emplear un LLM como decodificador, existe el riesgo típico de generar texto plausible pero incorrecto en pasajes de audio ruidoso o ininteligible; debe validarse en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo base de NVIDIA puede tener condiciones adicionales que deben revisarse.
- Acceso restringido (gated): el repositorio requiere aceptar condiciones en Hugging Face antes de descargar; esto afecta a la automatización de pipelines de despliegue.
- Documentación escasa: no hay datos de cuantizaciones, benchmarks ni requisitos de hardware documentados, lo que dificulta la evaluación previa a producción.
- Dependencia de librería propia: el uso de `neurobrix` y kernels Triton limita la portabilidad frente a formatos estándar como GGUF o safetensors con transformadores de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neurobrix/canary-qwen-2.5b-nbx
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
