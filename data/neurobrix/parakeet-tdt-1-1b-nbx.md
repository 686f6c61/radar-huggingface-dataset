# Neurobrix/parakeet-tdt-1.1b-nbx

## Resumen

`Neurobrix/parakeet-tdt-1.1b-nbx` es una conversión al formato propietario NBX del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-1.1b`, publicada por Neurobrix. El modelo base emplea una arquitectura FastConformer combinada con un decoder TDT (Token-and-Duration Transducer) de aproximadamente 1.100 millones de parámetros, orientado a transcripción de audio en tiempo real o por lotes.

La conversión NBX está pensada para inferencia local acelerada con kernels Triton, según las etiquetas del repositorio (`nbx`, `triton`, `local-inference`). El repositorio ocupa 17,4 GB, lo que sugiere pesos en precisión completa o semi-precisa junto con artefactos de compilación, y su acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Es relevante ahora porque las alternativas de ASR de código abierto de calidad cercana a producción para inglés (Parakeet, Whisper) están migrando a runtimes especializados; esta conversión permite ejecutar el modelo fuera de los frameworks habituales de NVIDIA con mayor control sobre el despliegue local. La información disponible no detalla la lista de idiomas soportados ni los tipos de cuantización incluidos en el paquete NBX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + decoder TDT (Token-and-Duration Transducer), segun modelo base |
| Parametros totales | ~1,1B (indicado en el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo ocupa 17,4 GB; no detalla formato) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NBX (formato propietario de Neurobrix, libreria `neurobrix`); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base `nvidia/parakeet-tdt-1.1b` es un sistema ASR basado en FastConformer (encoder convolucional con atención Transformer de contexto largo) acoplado a un decoder TDT que predice simultáneamente tokens y duración. Esta combinación permite transcripción de audio sin segmentación forzada y con menor latencia que un CTC puro.

La conversión a NBX la realiza Neurobrix sobre los pesos de NVIDIA; el repositorio deja constancia de que se trata de un fine-tune/derivado del modelo base (`base_model:finetune:nvidia/parakeet-tdt-1.1b`). No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original (horas de audio, composición), ni sobre procesos de alineación, RLHF o DPO, ni de innovaciones específicas introducidas por Neurobrix más allá del empaquetado NBX y el uso de Triton para inferencia local.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio, tarea principal del pipeline `automatic-speech-recognition`.
- Transcripción con predicción de duración (TDT), pensada para audio continuo y con segmentación implícita.
- Ejecución local mediante la librería `neurobrix` y kernels Triton (etiquetas del repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un sistema ASR, no un modelo generativo general).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo de razonamiento, visión, audio adicional): no disponibles; el modelo procesa audio y emite transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo base Parakeet TDT está ajustado para ASR de audio continuo; el empaquetado NBX permite ejecución local sin enviar audio a la nube, reduciendo riesgos de privacidad.
- Subtitulado automático de vídeo y podcasts: pipeline por lotes sobre archivos de audio, con latencia reducida gracias al decoder TDT respecto a modelos CTC de tamaño similar.
- Dictado y asistencia por voz en aplicaciones de escritorio: uso con kernels Triton y la librería `neurobrix` como backend local en equipos con GPU.
- Atención al cliente con transcripción de llamadas: procesado local de grabaciones para generar transcripciones revisables antes de análisis posteriores.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de catálogos para indexación textual; el tamaño de ~1,1B parámetros mantiene el coste por hora de audio acotado en GPU única.
- Evaluación de sistemas ASR y comparativas de runtimes: útil como referencia para medir diferencias de rendimiento entre el NBX empaquetado y otros formatos del mismo modelo base (safetensors/NeMo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,2 GB en FP16/BF16 para los ~1,1B parámetros, más memoria para activaciones de audio y compilación de kernels Triton; el repositorio ocupa 17,4 GB, lo que sugiere que incluye múltiples artefactos y no solo los pesos en FP16.
- GPUs recomendadas: no disponibles en la información proporcionada; Triton está optimizado para GPUs NVIDIA (A100, H100, L40S, RTX 4090 y compatibles).
- Cabe en GPU consumer: por tamaño de parámetros, ~1,1B encaja en RTX 3060 12 GB en adelante; no confirmado por el autor.
- Opciones de despliegue: librería `neurobrix` con Triton (según etiquetas); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son runtimes habituales para ASR TDT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Neurobrix/parakeet-tdt-1.1b-nbx | ~1,1B | no disponible | no disponible | CC-BY-4.0 | NBX |
| nvidia/parakeet-tdt-1.1b (base) | ~1,1B | no disponible | no disponible (orientado a inglés segun documentación pública de NVIDIA) | CC-BY-4.0 | safetensors / NeMo |
| whisper-large-v3 (referencia de la categoría) | ~1,55B | 30 s por segmento (ventana fija) | multilingüe | MIT (según el repositorio público) | safetensors / GGUF en conversiones de terceros |

Los dos primeros comparten pesos base y licencia; la diferencia principal es el formato y el runtime de ejecución (Triton/NBX frente a NeMo). Whisper large-v3 es de tamaño comparable, multilingüe y dispone de conversiones a GGUF y runtimes más extendidos, pero no se dispone de comparativas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear pipelines de despliegue automatizados.
- Robustez multilingüe no verificada: los idiomas soportados no aparecen en la información del repositorio; asumir cobertura multilingüe sería un error (el modelo base está orientado a inglés según su documentación pública).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige mantener la atribución a Neurobrix y a NVIDIA y no añadir restricciones adicionales a obras derivadas.
- Riesgo de alucinación y errores de transcripción: como todo ASR neuronal, puede generar palabras plausibles en audio con ruido o silencios; no debe asumirse fidelidad literal sin verificación en dominios delicados (médico, legal).
- Runtime propietario: la dependencia de la librería `neurobrix` y kernels Triton limita la portabilidad frente a runtimes estándar (NeMo, ONNX Runtime, sherpa-onnx).
- El repo de 17,4 GB sugiere artefactos grandes o duplicados; prever espacio en disco y tiempo de descarga considerables.
- No se dispone de información sobre sesgos demográficos, acentos o ruido ambiental en el empaquetado NBX.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/parakeet-tdt-1.1b-nbx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-1.1b
- No se han encontrado en la información proporcionada enlaces adicionales (paper, blog, repositorio de código o demo).
