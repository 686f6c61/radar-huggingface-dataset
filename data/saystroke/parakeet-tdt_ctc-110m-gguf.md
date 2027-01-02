# Saystroke/parakeet-tdt_ctc-110m-gguf

## Resumen

Parakeet TDT-CTC 110M (GGUF) es una conversión cuantizada a formato GGUF del modelo de reconocimiento automático de voz `nvidia/parakeet-tdt_ctc-110m`, publicada por el usuario Saystroke para su uso en la aplicación Saystroke y en el runtime `transcribe.cpp`. Resuelve la transcripción de voz a texto en inglés con un modelo compacto de 114 M de parámetros y etiquetas temporales, pensado para ejecutarse en local sobre el equipo del usuario tras grabar el audio.

La distribución pesa aproximadamente 0,1 GB en el repositorio y el archivo GGUF Q8_0 ocupa 135,4 MB en disco. Se trata de una redistribución sin cambios de la conversión GGUF de Handy del modelo original de NVIDIA, reempaquetada bajo el identificador de Saystroke. Su relevancia radica en ofrecer una alternativa de STT ligera, offline y con licencia CC BY 4.0 para aplicaciones de escritorio y pipelines de transcripción con requisitos de memoria muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Parakeet TDT-CTC de NVIDIA; detalles de arquitectura no incluidos en la información proporcionada) |
| Parametros totales | 114.113.670 (114 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (`parakeet-tdt_ctc-110m-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento ni si se aplicaron fases de RLHF o DPO. El nombre del modelo indica que el original de NVIDIA combina decodificación TDT (Token-and-Duration Transducer) y CTC, pero esta ficha no dispone de la descripción técnica detallada de esas cabeceras ni de la composición del corpus de entrenamiento.

La conversión a GGUF es una cuantización Q8_0 del modelo base `nvidia/parakeet-tdt_ctc-110m`, realizada por Handy y redistribuida sin modificaciones por Saystroke. El runtime objetivo es `transcribe.cpp` y el modelo expone marcas de tiempo en la transcripción, según la model card. No se dispone de información sobre innovaciones técnicas adicionales ni sobre el proceso de cuantización más allá del formato Q8_0.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en inglés.
- Generación de transcripciones con marcas de tiempo.
- Ejecución en local mediante el runtime `transcribe.cpp`.
- Integración en la aplicación Saystroke para transcripción posterior a la grabación.
- No se documentan capacidades de traducción, diarización, emoción, tool calling, agentes ni multimodalidad.

## Casos de uso

- Transcripción de notas de voz en escritorio: el modelo convierte grabaciones en inglés a texto con marcas de tiempo, ejecutándose en local con un archivo de 135,4 MB y sin dependencia de servicios en la nube.
- Aplicaciones de productividad offline: integración en herramientas de toma de notas o editores que transcriben reuniones y entrevistas en inglés en equipos sin GPU dedicada.
- Subtitulado de vídeo en inglés: las marcas de tiempo permiten alinear los segmentos transcritos con la pista de audio en flujos de postproducción.
- Pipelines de procesamiento por lotes: transcripción de grandes volúmenes de audio en inglés en servidores CPU gracias a la baja huella de memoria y al formato GGUF compatible con `transcribe.cpp`.
- Prototipado de asistentes de voz: uso como componente STT en prototipos y demos en inglés donde se prioriza el despliegue local y la licencia permisiva.
- Archivado y búsqueda de audio: generación de transcripciones indexables para buscar contenido dentro de grabaciones en inglés sin enviar datos a terceros.

## Benchmarks y rendimiento

La model card incluye una medición de tasa de error de palabras (WER) atribuida a la conversión GGUF de Handy, no reproducida de forma independiente por Saystroke.

| Evaluación | WER |
|---|---:|
| LibriSpeech test-clean | 2,43 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 135,4 MB en disco y la model card indica que hay que reservar memoria adicional para el motor y los búferes de audio.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia local mediante `transcribe.cpp` y no se especifican GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 114 M de parámetros y 135,4 MB de pesos, aunque la información proporcionada no lo confirma ni enumera modelos concretos.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado en la model card) y la aplicación Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables en la misma categoría (STT en inglés de tamaño similar en GGUF) más allá de las referencias al modelo original y a la conversión de Handy.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-tdt_ctc-110m-gguf | 114 M | no disponible | WER 2,43 % en LibriSpeech test-clean | CC BY 4.0 | GGUF Q8_0 en Hugging Face |
| nvidia/parakeet-tdt_ctc-110m | 114 M | no disponible | no disponible en esta información | no disponible en esta información | modelo base en Hugging Face |
| handy-computer/parakeet-tdt_ctc-110m-gguf | 114 M | no disponible | WER 2,43 % en LibriSpeech test-clean (origen de la medición) | no disponible en esta información | GGUF en Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta cobertura multilingüe.
- El WER de 2,43 % procede de una medición de terceros (conversión de Handy) y Saystroke declara que no la ha reproducido de forma independiente.
- La model card no detalla sesgos, dominio de entrenamiento ni rendimiento fuera de LibriSpeech test-clean, por lo que el comportamiento en audio con ruido, acentos o vocabulario técnico no está documentado.
- Licencia CC BY 4.0: permite uso comercial con atribución; es independiente de la licencia MIT de la aplicación Saystroke y debe respetarse la atribución al modelo original de NVIDIA.
- La cuantización Q8_0 puede degradar ligeramente la precisión respecto al modelo original en punto flotante, aunque no se aportan métricas comparativas.
- No se documentan funciones de puntuación, diarización de hablantes ni detección de idioma.
- El modelo se distribuye sin verificación independiente de Saystroke y con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/parakeet-tdt_ctc-110m-gguf
- Archivo GGUF Q8_0: https://huggingface.co/Saystroke/parakeet-tdt_ctc-110m-gguf/resolve/main/parakeet-tdt_ctc-110m-Q8_0.gguf
- Licencia: https://huggingface.co/Saystroke/parakeet-tdt_ctc-110m-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/parakeet-tdt_ctc-110m-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Conversión GGUF de Handy: https://huggingface.co/handy-computer/parakeet-tdt_ctc-110m-gguf
- Catálogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
