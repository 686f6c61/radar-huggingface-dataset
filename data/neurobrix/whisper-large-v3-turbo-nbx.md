# Neurobrix/whisper-large-v3-turbo-nbx

## Resumen

whisper-large-v3-turbo-nbx es una adaptación de openai/whisper-large-v3-turbo publicada por Neurobrix, orientada a la inferencia local de reconocimiento automático del habla (ASR) mediante su propio runtime basado en kernels Triton. El modelo deriva directamente del checkpoint de OpenAI y mantiene el pipeline `automatic-speech-recognition`, por lo que hereda la arquitectura encoder-decoder transformer del Whisper large-v3-turbo original. El repositorio ocupa 6,9 GB y se distribuye con licencia MIT, aunque el acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

La etiqueta principal del proyecto es `triton` junto a `local-inference`, lo que indica que el objetivo de esta variante no es ofrecer un modelo nuevo entrenado desde cero, sino un formato optimizado para ejecutar Whisper en hardware local con el stack de Neurobrix. Es relevante ahora porque las implementaciones aceleradas de Whisper con kernels Triton permiten reducir la dependencia de PyTorch estándar y facilitar despliegues de transcripción en entornos con GPU consumer o servidores propios.

Al ser un finetune/adaptación del modelo base, las capacidades funcionales (transcripción multilingüe, marcas de tiempo, detección de idioma) deben coincidir con las del Whisper large-v3-turbo original, si bien la información disponible no detalla los parámetros exactos ni los datos de entrenamiento adicionales, si los hubiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper), adaptada a runtime Neurobrix con kernels Triton; detalle exacto no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s en Whisper large-v3-turbo, segun el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Whisper large-v3-turbo soporta transcripcion multilingue) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 6,9 GB; libreria `neurobrix`) |

## Arquitectura y entrenamiento

La ficha de Hugging Face identifica el modelo como `base_model:openai/whisper-large-v3-turbo` y `base_model:finetune:openai/whisper-large-v3-turbo`. Esto implica que se parte del checkpoint de OpenAI, que es un transformer encoder-decoder para ASR con una variante "turbo" que reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia. La adaptación de Neurobrix se centra en la capa de ejecución: el tag `triton` y la librería `neurobrix` apuntan a kernels personalizados para inferencia local, no a un reentrenamiento desde cero.

No se han publicado en la información disponible datos sobre tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas de esta variante. Tampoco se detalla si hubo fine-tuning adicional sobre el checkpoint base o si el cambio se limita al formato de pesos y al runtime.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante el pipeline `automatic-speech-recognition`, heredado del modelo base.
- Transcripción multilingüe según las capacidades del Whisper large-v3-turbo original (los idiomas concretos no se enumeran en la informacion disponible).
- Inferencia local acelerada con Triton, segun las etiquetas `triton` y `local-inference`.
- Compatibilidad con el ecosistema Neurobrix (libreria `neurobrix`).
- Capacidades adicionales especificas de esta variante (tool calling, agentes, etc.): no disponibles.
- No se menciona soporte de vision, audio aparte del ASR ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y llamadas en local: el modelo se ejecuta con el runtime Neurobrix sobre GPU propia, evitando enviar audio a servicios externos y manteniendo la latencia controlada gracias a los kernels Triton.
- Subtitulado automatizado de contenido audiovisual: el pipeline `automatic-speech-recognition` permite procesar pistas de audio y generar transcripciones para post-procesado de subtítulos, aprovechando el modo turbo del modelo base para reducir tiempos de inferencia.
- Búsqueda sobre archivos de audio: transcripciones en lote de grabaciones archivadas que posteriormente se indexan para búsqueda textual, con el beneficio de que el repo de 6,9 GB contiene todos los pesos para despliegue offline.
- Despliegue en infraestructura propia sin dependencia de servicios cloud: la licencia MIT y el formato local permiten integrar el modelo en entornos on-premise o edge con stack Triton, algo relevante en sectores con requisitos de privacidad.
- Evaluación comparativa de runtimes: investigadores que comparan la aceleración de kernels Triton de Neurobrix frente a implementaciones estándar de Whisper pueden usar este checkpoint como referencia controlada.
- Prototipado de pipelines de ASR en entornos de desarrollo: la libreria `neurobrix` permite cargar el modelo directamente desde Hugging Face (previa aceptación de la gate) y validar transcripciones antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo pesa 6,9 GB, lo que da una referencia del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible. La mencion a Triton y `local-inference` sugiere GPU con soporte de kernels Triton (NVIDIA con CUDA), pero no se concretan modelos.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: runtime Neurobrix (libreria `neurobrix`) con kernels Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neurobrix/whisper-large-v3-turbo-nbx | no disponible | no disponible | no disponible | MIT | Gated en Hugging Face |
| openai/whisper-large-v3-turbo (modelo base) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | MIT (segun repositorio base) | Publico en Hugging Face |
| Otras variantes ASR (p. ej. family Whisper) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos comparativos del modelo base y de alternativas no se han proporcionado en la informacion disponible; la comparativa se limita a la relación indicada en los tags (`base_model`).

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines automatizados de CI/CD.
- Licencia MIT, que permite uso comercial; aun asi, conviene verificar las condiciones de la gate y la procedencia del checkpoint base.
- Al derivar de Whisper large-v3-turbo, hereda las limitaciones tipicas del modelo base (sesgos de transcripcion, posible alucinacion en audio con ruido o silencios, idiomas no cubiertos), aunque no se detallan explicitamente en la informacion disponible.
- No se documentan datos sobre cuantizacion, idiomas soportados ni benchmarks propres de esta variante, lo que dificulta estimar rendimiento y degradacion frente al original.
- La dependencia de la libreria `neurobrix` y de kernels Triton puede complicar la portabilidad fuera del stack previsto.
- Tamaño del repo (6,9 GB): limitacion practica para entornos con poco espacio en disco o anchos de banda reducidos.
- No se especifican requisitos de VRAM ni latencias, por lo que la planificación de capacidad en producción requiere medir directamente.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/whisper-large-v3-turbo-nbx
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo (segun los tags del repositorio)
