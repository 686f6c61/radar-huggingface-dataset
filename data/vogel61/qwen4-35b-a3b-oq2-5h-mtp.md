# vogel61/Qwen4-35B-A3B-oQ2.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp es una cuantizacion mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario vogel61 mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba, orientado a tareas de imagen-a-texto y generacion de texto con razonamiento. Esta version cuantizada esta pensada para ejecutarse en entornos Apple Silicon a traves de la libreria MLX.

El checkpoint resultante almacena 27.277 millones de parametros logicos en 25.911 GiB, con una media efectiva de 8.160 bits por peso para el conjunto completo y 17.683 bits por peso excluyendo la tabla de embeddings N-gram. La cuantizacion es de precision mixta: combina bloques affine de 4 y 8 bits, tensores BF16, U32 e I64, y una tabla N-gram cuantizada a 4 bits con grupo 32 que concentra el 75% de los pesos logicos.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal de gran tamano en hardware de consumo Apple, a costa de una perdida de precision no documentada por el autor. No se dispone de informacion sobre la licencia, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 27.276.671.635 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, U32, I64, N-gram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 27.8 GB |
| Bits efectivos por peso | 8.160 (checkpoint completo); 17.683 excluyendo embeddings N-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (entrada de imagen y texto, salida de texto). Esta version anade una cabeza MTP (multi-token prediction) de 0.859B de parametros logicos y una tabla de embeddings N-gram de 20.480B de parametros logicos, que domina el recuento total de pesos. El desglose de almacenamiento es: modelo de lenguaje 5.491B (12.683 GiB), embeddings N-gram 20.480B (11.921 GiB), vision 0.447B (0.832 GiB) y cabeza MTP 0.859B (0.475 GiB).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card solo documenta el proceso de cuantizacion. La innovacion tecnica destacable de esta publicacion es la cuantizacion de precision mixta con oQ, que asigna 4 bits a los embeddings N-gram y 8 bits a la mayoria de las capas del transformer, manteniendo algunos tensores en BF16 y U32.

## Capacidades

- Generacion de texto y razonamiento a partir de entradas multimodales (imagen y texto).
- Procesamiento de imagenes combinado con prompts textuales (pipeline image-text-to-text).
- Prediccion multi-token mediante la cabeza MTP incluida en el checkpoint.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede recibir una imagen y generar texto descriptivo, ejecutandose en un Mac con Apple Silicon gracias al formato MLX y a los 25.9 GiB del checkpoint.
- Asistente multimodal de escritorio: integrado en una aplicacion macOS mediante MLX, permite conversaciones que combinan capturas de pantalla o fotografias con preguntas en texto.
- Prototipado de pipelines de vision-lenguaje: util para investigadores que necesitan validar un flujo image-text-to-text sin depender de GPUs dedicadas.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para comparar la precision mixta de oQ frente al modelo base en tareas multimodales.
- Generacion de texto asistida por imagen en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del dispositivo.
- Experimentacion con decodificacion multi-token: la cabeza MTP permite probar estrategias de prediccion especulativa en inferencia MLX.
- Docencia y demostraciones: el tamano manejable en disco (27.8 GB) facilita su distribucion en laboratorios con hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint ocupa 25.911 GiB, por lo que se necesita un Mac con al menos 32 GB de memoria unificada; 36 GB o 48 GB son recomendables para margen de trabajo.
- GPU recomendadas: Apple Silicon de gama alta (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no en GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), oMLX/oQ para gestion del modelo cuantizado. vLLM, llama.cpp, Ollama y TGI no soportan este formato de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-mtp (este) | 27.277B logicos, 8.160 bits/peso | no disponible | no disponible | safetensors MLX | Hugging Face |
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | no disponible | safetensors | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta a 8.160 bits por peso implica una perdida de precision respecto al modelo base no cuantificada por el autor; no hay evaluacion publicada del impacto en calidad.
- La tabla de embeddings N-gram se almacena a 4 bits, lo que puede degradar el rendimiento en tareas que dependan de vocabulario extenso o raro.
- No se especifica la licencia, por lo que no se puede confirmar el uso comercial.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la cuantizacion.
- El checkpoint solo es utilizable con MLX; no hay versiones GGUF ni compatibles con CUDA.
- El autor tiene 0 descargas y 0 likes, sin validacion externa de la calidad del checkpoint.
- No se dispone de informacion sobre sesgos conocidos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vogel61/Qwen4-35B-A3B-oQ2.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
