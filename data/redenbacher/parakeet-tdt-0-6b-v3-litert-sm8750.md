# redenbacher/parakeet-tdt-0.6b-v3-litert-sm8750

## Resumen

Parakeet TDT 0.6B v3 para la NPU Snapdragon 8 Elite es una conversión del modelo de reconocimiento automático del habla Parakeet TDT 0.6B v3 de NVIDIA, compilada por el usuario redenbacher para ejecutarse íntegramente en la unidad de procesamiento neuronal (NPU) del SoC Qualcomm SM8750 mediante LiteRT. El modelo original emplea una arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) y 0,6 mil millones de parámetros, y está publicado por NVIDIA bajo licencia CC BY 4.0.

La relevancia de esta ficha radica en que el artefacto no es un modelo nuevo, sino un empaquetado de despliegue: el binario `.tflite` permite inferencia de ASR en un dispositivo móvil de gama alta sin depender de la nube. El autor documenta una corrección del compilador de Qualcomm (QAIRT) que afectaba a las convoluciones sobre el eje temporal, lo que producía transcripciones incorrectas en el dispositivo; el parche reconstruye esas operaciones como kernels 1xK sobre `[N,1,T,C]` entre dos reshapes, sin modificar los pesos.

El repositorio ocupa 1,3 GB y contiene únicamente el artefacto compilado, no los pesos originales en safetensors ni una versión GGUF. La información disponible sobre idiomas, benchmarks y detalles de entrenamiento es escasa en la model card, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer); artefacto compilado LiteRT/TFLite para NPU |
| Parámetros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el artefacto se denomina `5s`, lo que sugiere ventanas de audio de 5 segundos |
| Tipos de cuantización | no disponible; el artefacto es `f32` (float32) según el nombre del fichero |
| Idiomas soportados | no disponible en la model card; el autor menciona una prueba con audio en inglés |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.tflite` (LiteRT), compilado ahead-of-time para NPU SM8750 |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, un sistema ASR basado en FastConformer con decodificador TDT. El artefacto de este repositorio es el fichero `parakeet_tdt_0.6b_v3_5s_f32_stateful.tflite` de litert-community (revisión `d4eae169c98e8e74706426bf2f81c5402fdf2ae6`), compilado ahead-of-time con el plugin de compilador Qualcomm de LiteRT 2.4.1 y QAIRT 2.52, invocando `apply_plugin_main --soc_manufacturer=Qualcomm --soc_model=SM8750`. Todas las operaciones se ejecutan en la NPU y las firmas de entrada y salida se mantienen sin cambios respecto al artefacto original.

La innovación técnica documentada es un parche al plugin de compilador: las versiones 2.44 y 2.52 de QAIRT compilaban las convoluciones sobre el tiempo (kernels Kx1 sobre entrada `[N,T,1,C]`) usando solo el valor central del kernel, lo que producía texto incorrecto en el teléfono. El plugin parcheado las construye como 1xK sobre `[N,1,T,C]` entre dos reshapes. Los pesos no se modifican. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en el dispositivo.
- Ejecución íntegra en la NPU del Snapdragon 8 Elite mediante el runtime QNN 2.52 de Qualcomm.
- Inferencia con estado (`stateful`), adecuada para procesar audio por ventanas de 5 segundos.
- Funcionamiento offline, sin dependencia de servicios en la nube.
- No se documentan capacidades de traducción, diarización, tool calling ni agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo se ejecuta en la NPU del Snapdragon 8 Elite y permite convertir grabaciones a texto sin enviar audio a servidores externos, lo que reduce latencia y preserva la privacidad.
- Subtitulado en tiempo real de vídeo grabado en el dispositivo: la ventana de 5 segundos y la inferencia con estado encajan con el procesamiento por fragmentos de audio.
- Asistentes de voz locales: al funcionar offline, puede alimentar interfaces de dictado o comandos por voz en aplicaciones Android que requieran baja latencia.
- Accesibilidad: transcripción de conversaciones para personas con dificultades auditivas en un teléfono de gama alta con SM8750.
- Procesamiento por lotes de audio en el propio dispositivo: dado el tiempo medido de 4,1 s para un clip de 74 s (carga incluida) en un Galaxy Z Fold7, es viable transcribir colecciones pequeñas de notas de voz sin conexión.
- Integración en pipelines de aplicaciones móviles con LiteRT `CompiledModel`: desarrolladores que ya usan LiteRT pueden cargar el artefacto y ejecutarlo en la NPU con el runtime QNN, evitando el coste energético de la CPU/GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es una medición del autor: en un Galaxy Z Fold7, cargar el modelo y transcribir un clip de 74 segundos en inglés tardó 4,1 segundos en total.

## Requisitos de hardware

- Hardware objetivo: NPU del Qualcomm Snapdragon 8 Elite (SM8750). El artefacto está compilado ahead-of-time para ese SoC concreto.
- No es ejecutable en GPU de escritorio (A100, H100, RTX 4090) ni en CPU genérica mediante llama.cpp u Ollama, al ser un binario TFLite compilado para NPU Qualcomm.
- Runtime necesario: LiteRT `CompiledModel` con el runtime QNN 2.52 de Qualcomm.
- VRAM: no aplica; el modelo se ejecuta en la NPU del dispositivo móvil. El repositorio ocupa 1,3 GB.
- Latencia medida: 4,1 s para cargar y transcribir 74 s de audio en un Galaxy Z Fold7 (aproximadamente 18x tiempo real incluyendo la carga).
- Throughput: no disponible más allá de la medición puntual citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/parakeet-tdt-0.6b-v3-litert-sm8750 | 0,6 B | no disponible (ventanas de 5 s) | `.tflite` para NPU SM8750 | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | pesos originales (no especificado) | CC BY 4.0 | Hugging Face |
| litert-community/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | `.tflite` genérico | CC BY 4.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento de alternativas como Whisper o modelos ASR de otros fabricantes.

## Limitaciones y advertencias

- El artefacto está compilado específicamente para la NPU del Snapdragon 8 Elite (SM8750); no funcionará en otros SoC sin recompilación.
- Depende de una versión parcheada del plugin de compilador Qualcomm; sin ese parche, las transcripciones en el dispositivo son incorrectas.
- Solo se ha verificado con un clip en inglés; no hay información sobre cobertura multilingüe.
- No se documentan sesgos, tasa de alucinación ni métricas de precisión (WER) en la información disponible.
- El repositorio no incluye los pesos originales ni una versión GGUF, lo que limita su uso fuera del entorno LiteRT/QNN.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y a los conversores; conviene revisar los términos de la licencia del modelo base.
- Al ser un artefacto de despliegue y no un modelo entrenado por el autor, las garantías de calidad dependen del modelo base de NVIDIA.

## Enlaces

- [redenbacher/parakeet-tdt-0.6b-v3-litert-sm8750 en Hugging Face](https://huggingface.co/redenbacher/parakeet-tdt-0.6b-v3-litert-sm8750)
- [nvidia/parakeet-tdt-0.6b-v3 en Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- [litert-community/parakeet-tdt-0.6b-v3 en Hugging Face](https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
