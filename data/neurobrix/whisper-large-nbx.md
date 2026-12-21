# Neurobrix/whisper-large-nbx

## Resumen

Whisper-large-nbx es una implementación optimizada del modelo de reconocimiento automático de voz Whisper Large de OpenAI, desarrollada por Neurobrix. El modelo se distribuye como un fine-tuning del checkpoint original `openai/whisper-large`, empaquetado con la librería propietaria `neurobrix` y acelerado mediante kernels Triton para inferencia local. Su propósito es ofrecer transcripción de audio a texto de alta precisión ejecutándose íntegramente en hardware local, sin depender de APIs externas.

La relevancia de esta variante radica en su enfoque en despliegue local con aceleración por Triton, lo que permite reducir la latencia y el consumo de memoria frente a la implementación estándar de Whisper en entornos con GPU. El repositorio ocupa 19,1 GB, coherente con el tamaño del modelo Whisper Large (~1.550 millones de parámetros) distribuido en múltiples formatos de pesos.

El acceso al modelo está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. La licencia es Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large) |
| Parametros totales | ~1.550 millones (heredados de openai/whisper-large) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (característica de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (Whisper Large original soporta multilingüe, ~99 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 19,1 GB, probablemente safetensors y/o formatos propios de la librería neurobrix) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large de OpenAI: un transformer encoder-decoder entrenado para transcripción y traducción de voz. El encoder procesa espectrogramas Mel de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. Whisper Large fue entrenado con 680.000 horas de audio supervisado multilingüe y multitarea, incluyendo transcripción, traducción y detección de idioma.

La contribución específica de Neurobrix consiste en la integración con su librería `neurobrix` y el uso de kernels Triton para acelerar la inferencia local. Los tags del repositorio indican `triton` y `local-inference`, lo que sugiere optimizaciones a nivel de operadores (posiblemente atención y capas lineales) para reducir latencia en GPU. No se dispone de información detallada sobre el proceso de fine-tuning, los datos adicionales empleados ni si hubo técnicas de alineación como RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto.
- Traducción de voz a texto (heredada de Whisper Large, si el fine-tuning no la ha eliminado).
- Detección automática de idioma.
- Procesamiento de audio en ventanas de 30 segundos con segmentación automática para audios más largos.
- Inferencia local acelerada con Triton, orientada a entornos con GPU.
- Integración con la librería `neurobrix` para despliegue.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar grabaciones de audio en ventanas de 30 segundos y generar transcripciones con marcas temporales, ejecutándose localmente para cumplir requisitos de privacidad.
- Subtitulado automático de vídeo: integrado en pipelines de postproducción para generar subtítulos en múltiples idiomas a partir de la pista de audio.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call centers para alimentar sistemas de análisis de sentimiento o control de calidad, sin enviar audio a servicios en la nube.
- Documentación clínica por dictado: transcripción de notas médicas dictadas, con la ventaja de que el procesamiento local evita exponer datos sensibles.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos presenciales o streaming.
- Búsqueda sobre archivos de audio: indexación de podcasts, entrevistas o archivos históricos mediante transcripción previa y posterior búsqueda textual.
- Análisis de contenido audiovisual a escala: procesamiento por lotes de grandes volúmenes de audio en infraestructura propia con GPUs, usando la aceleración Triton para reducir coste por hora de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, Whisper Large en fp16 requiere aproximadamente 3-4 GB de VRAM para el modelo más overhead de activaciones; en fp32, alrededor de 6-8 GB.
- GPU recomendadas: no especificadas por el autor. Por el uso de Triton y el tamaño del modelo, se espera compatibilidad con GPUs NVIDIA (A100, H100, RTX 3090/4090) y posiblemente AMD vía ROCm.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 y GPUs con 8 GB o más en fp16, aunque no hay confirmación oficial.
- Opciones de despliegue: librería `neurobrix` (propietaria del autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son estándar para modelos ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/whisper-large-nbx | ~1.550 M | 30 s por ventana | Apache 2.0 | Gated en HF |
| openai/whisper-large | ~1.550 M | 30 s por ventana | Apache 2.0 | Abierto en HF |
| openai/whisper-large-v3 | ~1.550 M | 30 s por ventana | Apache 2.0 | Abierto en HF |
| openai/whisper-large-v3-turbo | ~809 M | 30 s por ventana | Apache 2.0 | Abierto en HF |

La ventaja diferencial de whisper-large-nbx frente al Whisper Large original es la aceleración con Triton y la integración con la librería neurobrix; en cambio, whisper-large-v3 y v3-turbo ofrecen mejoras de precisión y eficiencia publicadas por OpenAI. No hay datos de benchmarks que permitan comparar el rendimiento real de esta variante.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede bloquear descargas automatizadas en CI/CD.
- Dependencia de la librería `neurobrix`: el modelo está empaquetado para esa librería, lo que puede dificultar su uso con frameworks estándar (transformers, faster-whisper).
- Idiomas soportados no documentados: aunque el modelo base es multilingüe, no se confirma si el fine-tuning ha preservado todos los idiomas.
- Riesgo de alucinación en ASR: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Sesgos: hereda los sesgos del dataset de entrenamiento de Whisper Large (dominio del inglés, variación de precisión entre acentos y dialectos).
- Sin benchmarks publicados: no hay evidencia cuantitativa de que la optimización Triton no degrade la precisión respecto al modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de acceso gated y los términos de la librería neurobrix, que puede tener su propia licencia.
- Tamaño del repositorio (19,1 GB): requiere espacio en disco considerable y ancho de banda para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-nbx
- Modelo base: https://huggingface.co/openai/whisper-large
