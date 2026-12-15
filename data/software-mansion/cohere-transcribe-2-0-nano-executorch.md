# software-mansion/cohere-transcribe-2.0-nano-ExecuTorch

## Resumen

Cohere Transcribe 2.0 nano en formato ExecuTorch es la exportación del modelo de reconocimiento automático del habla (ASR) `cohere-transcribe-2.0-nano` de CohereLabs, publicada por Software Mansion para su uso en dispositivos mediante la librería React Native ExecuTorch. El repositorio contiene un programa `.pte` cuantizado (8da4w/8da8w) de 307 MiB junto con los tokenizadores necesarios, pensado para ejecutarse en el runtime de ExecuTorch v1.6.0 sin depender de servidores externos.

El modelo resuelve transcripción de voz multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) con soporte de marcas de tiempo a nivel de palabra mediante el método `align`. Su relevancia actual radica en que permite ASR de calidad cercana a fp32 en móviles y dispositivos de borde, con una huella de disco de unos 300 MiB y procesamiento de hasta 35 segundos de audio por pasada.

La información disponible no detalla la arquitectura interna ni el número de parámetros del modelo base; esta ficha se limita a los datos publicados en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base CohereLabs/cohere-transcribe-2.0-nano; exportado a ExecuTorch con métodos `encode`, `decode` y `align`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de audio de 35 s por pasada) |
| Tipos de cuantizacion | 8da4w (grupo 32) en lineales generales; 8da8w en decoder, projector y cabeza de salida |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (runtime v1.6.0), backend xnnpack; tokenizadores en JSON |
| Tamano del repositorio | 0,3 GB (programa `.pte` de 307 MiB) |
| Backend de ejecucion | XNNPACK |
| Libreria | executorch / react-native-executorch |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es la exportación: un único programa ExecuTorch con tres métodos (`encode`, `decode` y `align`) que cubren la codificación del audio, la decodificación del texto y la alineación para marcas de tiempo por palabra.

La cuantización aplicada es mixta: los lineales generales usan 8da4w con grupo 32, mientras que el decoder, el projector y la cabeza de salida se mantienen en 8da8w para preservar precisión en las partes más sensibles. Según la tabla publicada, esta configuración iguala o mejora ligeramente al modelo fp32 en WER (CER para coreano y japonés) en varios idiomas, con una degradación mínima en coreano (5,1 fp32 frente a 5,6 cuantizado). El tokenizador de alineación (`alignment_tokenizer.json`) es necesario únicamente para generar marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Transcripción con idioma especificado (la evaluación se realizó con el idioma dado, en modo limpio).
- Generación de marcas de tiempo a nivel de palabra mediante el método `align` y el tokenizador de alineación.
- Procesamiento de hasta 35 segundos de audio por pasada.
- Ejecución en dispositivo (on-device) mediante ExecuTorch y React Native ExecuTorch, sin conexión a red.
- Tres métodos expuestos en un único programa: `encode`, `decode` y `align`.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el programa `.pte` de 307 MiB se integra en React Native ExecuTorch y permite transcribir grabaciones de hasta 35 s por pasada directamente en el dispositivo, sin enviar audio a servidores, lo que reduce latencia y cumple requisitos de privacidad.
- Subtitulado con marcas de tiempo: usando el método `align` junto con `alignment_tokenizer.json` se obtienen timestamps por palabra, adecuados para generar subtítulos sincronizados en apps de edición de vídeo o reproductores.
- Asistentes de voz offline: en entornos sin conectividad (aulas, vehículos, zonas rurales), el modelo transcribe comandos o dictado en cualquiera de los 14 idiomas soportados en el propio terminal.
- Actas y resúmenes de reuniones en el borde: dividiendo el audio en segmentos de hasta 35 s y encadenando pasadas, se puede transcribir una reunión localmente en un portátil o móvil de gama alta antes de pasar el texto a un LLM.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo casi real de conversaciones presenciales en aplicaciones de asistencia, con la ventaja de no requerir conexión.
- Procesamiento por lotes de archivos de audio en dispositivos de borde: en kioscos, grabadoras o dispositivos IoT con NPU/CPU capaces de ejecutar XNNPACK, se puede transcribir audio almacenado localmente en varios idiomas sin infraestructura cloud.
- Evaluación de calidad de audio o centros de contacto: transcripción de llamadas cortas en varios idiomas para análisis posterior, con marcas de tiempo que facilitan la localización de fragmentos.

## Benchmarks y rendimiento

La model card publica WER (CER para coreano y japonés) con idioma conocido y modo limpio, comparando fp32 frente al archivo cuantizado:

| Idioma | fp32 | Este archivo (8da4w/8da8w) |
|---|---|---|
| en | 11,3 | 11,1 |
| fr | 6,6 | 6,3 |
| de | 8,4 | 8,4 |
| ko (CER) | 5,1 | 5,6 |
| ja (CER) | 4,2 | 4,2 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el programa `.pte` ocupa 307 MiB en disco, por lo que se espera un consumo de memoria del mismo orden más los buffers de activación de XNNPACK.
- GPU recomendadas: no se especifican; el backend publicado es XNNPACK, orientado a CPU y aceleradores de borde en móviles y dispositivos embebidos.
- Cabe en GPU de consumo: no disponible; el diseño apunta a ejecución en dispositivo (móvil, tablet, portátil) más que a GPU de escritorio.
- Opciones de despliegue: runtime ExecuTorch v1.6.0 (no hay garantía de compatibilidad hacia adelante con versiones anteriores) y React Native ExecuTorch mediante la constante de modelo del registro de la librería. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica que cada pasada procesa hasta 35 s de audio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros, ni benchmarks de alternativas ASR como Whisper o similares). La comparativa queda, por tanto, como no disponible.

| Modelo | Parametros | Contexto / audio por pasada | Licencia | Formato |
|---|---|---|---|---|
| Cohere Transcribe 2.0 nano (ExecuTorch) | no disponible | 35 s por pasada | Apache 2.0 | `.pte` (ExecuTorch) |
| Alternativas ASR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluación publicada asume el idioma conocido y modo limpio; el rendimiento en detección automática de idioma o audio ruidoso no está documentado.
- El coreano muestra una degradación de WER/CER al cuantizar (5,1 a 5,6), mayor que en el resto de idiomas evaluados.
- La ventana de audio es de 35 s por pasada; audios más largos requieren segmentación y ensamblado manual de transcripciones y marcas de tiempo.
- Compatibilidad estricta con ExecuTorch v1.6.0: versiones anteriores del runtime pueden fallar al cargar el `.pte`, y no hay garantía de compatibilidad hacia adelante.
- No se documentan sesgos, pero al tratarse de un modelo ASR multilingüe es esperable variabilidad según acento, dialecto y calidad de micrófono; no hay datos publicados al respecto.
- Riesgo de alucinación en transcripciones con audio muy ruidoso o silencios largos: no se documentan mecanismos específicos de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si añade restricciones adicionales.
- El tokenizador de alineación es imprescindible para `align`; sin él no se pueden generar marcas de tiempo por palabra.
- No se especifican requisitos mínimos de memoria ni de CPU/NPU para móviles, por lo que el rendimiento real en dispositivo debe validarse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/cohere-transcribe-2.0-nano-ExecuTorch
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Recetas de exportación: https://github.com/software-mansion-labs/executorch-export-recipes/tree/main/exporter_models/cohere_transcribe
