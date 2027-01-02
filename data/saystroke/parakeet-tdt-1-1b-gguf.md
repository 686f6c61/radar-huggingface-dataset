# Saystroke/parakeet-tdt-1.1b-gguf

## Resumen

Parakeet TDT 1.1B GGUF es una redistribución en formato GGUF (cuantización Q8_0) del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 1.1B, publicada por el usuario Saystroke para su uso en la aplicación de transcripción local Saystroke y en el runtime transcribe.cpp. El modelo base lo desarrolla NVIDIA y emplea una arquitectura Token-and-Duration Transducer (TDT) orientada a transcripción de audio en inglés con marcas de tiempo.

El repositorio contiene un único fichero de pesos de 1,27 GB en disco, con 1.070.516.870 parámetros totales según los metadatos del Hub, y está pensado para inferencia local tras la grabación de audio. Su relevancia práctica radica en que empaqueta un modelo ASR de calidad competitiva (1,38 % de WER en LibriSpeech test-clean según mediciones upstream citadas) en un formato portable, sin dependencias de GPU de datacenter y con licencia CC-BY-4.0.

La conversión es una redistribución sin cambios de la publicada por Handy, por lo que no introduce modificaciones propias sobre el modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), modelo base NVIDIA Parakeet TDT |
| Parametros totales | 1.070.516.870 (~1,1 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; no se indica ventana en muestras) |
| Tipos de cuantizacion | Q8_0 (única incluida en el repositorio) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`parakeet-tdt-1.1b-Q8_0.gguf`, 1,27 GB) |

## Arquitectura y entrenamiento

El modelo base es un Token-and-Duration Transducer: una variante de arquitectura transducer para ASR en la que el decodificador predice de forma conjunta el token emitido y su duración, lo que reduce el número de pasos de decodificación frente a un RNN-T clásico y produce alineamientos temporales de forma nativa (el repositorio anuncia soporte de timestamps). El repositorio redistribuye los pesos ya convertidos a GGUF en cuantización Q8_0, sin reentrenamiento ni ajuste posterior.

Los detalles concretos de entrenamiento del modelo original (número de tokens de audio, composición del dataset, uso de RLHF o DPO, técnicas de aumento de datos) no están disponibles en la información proporcionada. La conversión procede de la realizada por Handy sobre `nvidia/parakeet-tdt-1.1b` y se redistribuye sin modificaciones.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de transcripción y marcas de tiempo.
- Transcripción de audio grabado previamente (flujo "transcription after recording" en Saystroke).
- Ejecución local en el equipo del usuario mediante el runtime transcribe.cpp.
- Inferencia dentro de la aplicación Saystroke (selección del modelo desde el catálogo, descarga y uso directo).
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni modo de razonamiento: es un modelo exclusivamente ASR.
- Multilingüe: no; únicamente inglés según la model card.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en inglés en texto con timestamps, útil para actas y búsqueda posterior; la cuantización Q8_0 permite ejecutarlo en portátiles sin GPU dedicada.
- Subtitulado de contenido en inglés: los timestamps nativos del transducer facilitan la generación de subtítulos sincronizados sin un alineador externo.
- Dictado por voz en aplicaciones de escritorio: integrado vía transcribe.cpp, permite dictar texto en herramientas locales manteniendo el audio en el equipo.
- Procesamiento por lotes de archivos de audio: el tamaño reducido (1,27 GB) y la ausencia de dependencias de red lo hacen adecuado para transcribir carpetas completas de grabaciones en un servidor pequeño.
- Documentación clínica o legal en inglés: transcripción local de entrevistas con timestamps para trazabilidad, con la ventaja de que los datos no salen del entorno (verificar cumplimiento normativo y sesgos antes de uso real).
- Prototipado de pipelines ASR: punto de partida rápido para evaluar calidad en un dominio concreto antes de decidir si se necesita un modelo mayor o fine-tuning.

## Benchmarks y rendimiento

Datos citados en la model card (mediciones upstream para esta cuantización, no reproducidas por Saystroke):

| Evaluacion | Resultado |
|---|---:|
| LibriSpeech test-clean (WER) | 1,38 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,27 GB para los pesos Q8_0, más memoria adicional para el motor transcribe.cpp y los búferes de audio (la model card indica explícitamente que hay que reservar memoria extra).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 2-3 GB libres es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-3 GB de VRAM; también es viable en CPU.
- Opciones de despliegue: transcribe.cpp (runtime indicado) y la aplicación Saystroke; no se mencionan otros runtimes compatibles (vLLM, llama.cpp, Ollama, TGI no están documentados para este repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-tdt-1.1b-gguf | 1,07 B | no disponible | WER 1,38 % en LibriSpeech test-clean | CC-BY-4.0 | Hugging Face (GGUF Q8_0) |
| nvidia/parakeet-tdt-1.1b | 1,1 B | no disponible | referencia upstream del anterior | no disponible en la informacion | Hugging Face |
| handy-computer/parakeet-tdt-1.1b-gguf | 1,1 B | no disponible | origen de la medicion de WER citada | no disponible en la informacion | Hugging Face |

Otros modelos ASR comparables (por ejemplo, de la familia Whisper) no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés (`en`); no transcribe otros idiomas.
- Es un modelo ASR puro: no genera texto libre, no razona ni soporta tool calling.
- Riesgo de errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico; el WER de 1,38 % corresponde a LibriSpeech test-clean, un conjunto limpio y de lectura, no a audio real.
- Sesgos conocidos: no disponibles en la información proporcionada; conviene evaluar sobre el dominio objetivo antes de producción.
- La medición de WER no ha sido reproducida independientemente por Saystroke.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el modelo tiene licencia propia, separada de la licencia MIT de la aplicación Saystroke.
- La cuantización Q8_0 puede degradar ligeramente la precisión frente a los pesos originales; el repositorio solo ofrece esa cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Verificar la integridad del fichero con el SHA-256 publicado antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-tdt-1.1b-gguf
- Descarga directa GGUF: https://huggingface.co/Saystroke/parakeet-tdt-1.1b-gguf/resolve/main/parakeet-tdt-1.1b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-tdt-1.1b-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/parakeet-tdt-1.1b-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-1.1b
- Conversión GGUF original de Handy: https://huggingface.co/handy-computer/parakeet-tdt-1.1b-gguf
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
