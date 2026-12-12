# Netprime/mobilewan-5b-gguf

## Resumen

MobileWan-5B GGUF es una conversión cuantizada en formato GGUF del modelo MobileWan, un transformer de difusión para generación de vídeo a partir de texto desarrollado por Qualcomm AI Research. El modelo original deriva de Wan2.2-TI2V-5B y ha sido optimizado para su despliegue en dispositivos móviles mediante técnicas de atención híbrida y poda de cabezas de atención. Esta conversión concreta, publicada por el usuario Netprime, aplica cuantización Q4_0 a las matrices de pesos para reducir el tamaño del checkpoint a aproximadamente 3,12 GB, partiendo de un modelo de unos 4.960 millones de parámetros.

El modelo resuelve la tarea de text-to-video generando vídeo silencioso (sin audio) con una salida nativa de 480×832 píxeles y 81 fotogramas. Su relevancia radica en que acerca la generación de vídeo por difusión a hardware con recursos limitados, un terreno tradicionalmente dominado por modelos de decenas de miles de millones de parámetros que requieren GPUs de centro de datos.

Es importante señalar que esta conversión no es un checkpoint estándar de llama.cpp ni de diffusers: las capas de atención emplean la estructura personalizada de MobileWan (atención híbrida, submódulos `base_attention` y un plan de poda de cabezas), por lo que requiere el paquete `mobilewan` del repositorio upstream para reconstruir el modelo correctamente. El autor advierte además que el archivo no ha sido validado de extremo a extremo en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (derivado de Wan2.2-TI2V-5B) con atención híbrida y poda de cabezas |
| Parametros totales | 4.963.183.424 (~4,96 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 para matrices de pesos (337 tensores); F16 para otras matrices 2D; F32 para tensores 1D (607) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause-Clear (modelo upstream); verificar la licencia de Wan2.2 antes de uso comercial |
| Formato de pesos | GGUF (`mobilewan-5b-Q4_0.gguf`, ~3,12 GB) |

## Arquitectura y entrenamiento

MobileWan es un transformer de difusión para generación de vídeo derivado de Wan2.2-TI2V-5B, adaptado por Qualcomm AI Research para su ejecución en dispositivos móviles. La arquitectura incorpora atención híbrida, submódulos `base_attention` y un plan de poda de cabezas de atención que reduce el coste computacional. Los nombres de los tensores siguen esta estructura personalizada, lo que impide su carga con loaders GGUF estándar.

La conversión a GGUF se realizó mediante cuantización directa por tensor con el paquete Python `gguf`, sin datos de calibración (redondeo al más cercano). Los tensores con dos o más dimensiones, última dimensión divisible por 32 y al menos 1024 elementos se cuantizaron a Q4_0; el resto de tensores 2D pasaron a F16 y los tensores 1D a F32. El error relativo de pesos frente a BF16 se sitúa en torno al 8-13 % en los tensores cuantizados muestreados. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con salida silenciosa, sin audio.
- Resolución nativa de 480×832 píxeles y 81 fotogramas por generación.
- Orientado a despliegue en dispositivos móviles gracias a la poda de cabezas y la atención híbrida.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de vídeo en dispositivos móviles: el modelo está diseñado para ejecutarse en teléfonos y hardware de recursos limitados, permitiendo crear clips de 81 fotogramas a 480×832 sin depender de la nube.
- Prototipado rápido de vídeo generativo: con un checkpoint de ~3,12 GB, permite iterar localmente en estaciones de trabajo con GPUs de gama media para explorar ideas creativas antes de escalar a modelos mayores.
- Creación de contenido para redes sociales: genera clips cortos y silenciosos que pueden servir como base para publicaciones, añadiendo después audio y edición en herramientas externas.
- Investigación en eficiencia de modelos de difusión: sirve como referencia para estudiar el impacto de la cuantización Q4_0 y la poda de cabezas en la calidad de vídeo generado.
- Pruebas de concepto de text-to-video en entornos con restricciones de memoria: el tamaño reducido del GGUF facilita desplegar demos en hardware consumer.
- Evaluación de pipelines de conversión GGUF para modelos de difusión: útil para desarrolladores que quieran replicar el proceso de cuantización con el paquete `gguf` y el cargador `mobilewan`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo GGUF ocupa ~3,12 GB, por lo que se requiere al menos esa cantidad más el overhead del runtime y del pipeline de difusión.
- GPU recomendadas: no disponible; el modelo está orientado a dispositivos móviles, aunque el autor no ha medido el rendimiento en dispositivos objetivo para este archivo.
- ¿Cabe en GPU consumer? No confirmado; el tamaño del checkpoint sugiere que podría caber en GPUs con 8 GB o más de VRAM, pero no hay validación publicada.
- Opciones de despliegue: no es compatible con llama.cpp, Ollama ni loaders GGUF estándar; requiere el paquete `mobilewan` del repositorio upstream. No se menciona soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileWan-5B GGUF (este) | ~4,96 B | no disponible | GGUF Q4_0 | BSD-3-Clause-Clear | Hugging Face (Netprime) |
| MobileWan (upstream) | ~4,96 B | no disponible | safetensors BF16 | BSD-3-Clause-Clear | Hugging Face (Qualcomm-AI-Research) |
| Wan2.2-TI2V-5B | ~5 B | no disponible | diffusers | verificar licencia | Hugging Face (Wan-AI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce una pérdida de calidad medible frente a BF16 (error relativo de pesos del 8-13 % en los tensores muestreados).
- El archivo no ha sido validado de extremo a extremo en este repositorio; la prueba de generación se realizó únicamente sobre el checkpoint BF16.
- No es compatible con aplicaciones que solo cargan archivos GGUF de modelos de lenguaje estándar (llama.cpp, Ollama, etc.).
- El rendimiento en dispositivos objetivo (por ejemplo, teléfonos) no ha sido medido para este archivo.
- La licencia BSD-3-Clause-Clear del upstream puede imponer restricciones; es necesario verificar la licencia de Wan2.2 antes de un uso comercial.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada.
- Limitaciones de idioma y contexto: no disponibles.

## Enlaces

- [Netprime/mobilewan-5b-gguf en Hugging Face](https://huggingface.co/Netprime/mobilewan-5b-gguf)
- [Qualcomm-AI-Research/mobilewan (modelo base)](https://huggingface.co/Qualcomm-AI-Research/mobilewan)
- [Wan-AI/Wan2.2-TI2V-5B-Diffusers (modelo original)](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers)
- [Paper MobileWan (arXiv:2607.06173)](https://arxiv.org/abs/2607.06173)
