# Neurobrix/parakeet-tdt-1.1b-nbx

## Resumen

Neurobrix/parakeet-tdt-1.1b-nbx es un modelo de reconocimiento automático del habla (ASR) desarrollado por Neurobrix, derivado mediante ajuste fino del modelo base nvidia/parakeet-tdt-1.1b de NVIDIA. Se distribuye a través de la librería propia neurobrix, etiquetada como compatible con Triton y orientada a inferencia local, lo que sugiere un enfoque en despliegue eficiente en hardware propio en lugar de depender exclusivamente de servicios en la nube.

El modelo emplea la arquitectura TDT (Token-and-Duration Transducer) desarrollada por NVIDIA para la familia Parakeet, un diseño de transducer que predice conjuntamente tokens y duraciones, lo que permite transcripciones más rápidas y precisas que los enfoques CTC o attention encoder-decoder clásicos. Con 1.1 mil millones de parámetros, se sitúa en la gama media de los modelos ASR modernos, ofreciendo un equilibrio entre precisión y requisitos de cómputo.

Su relevancia actual radica en la combinación de una licencia permisiva (CC-BY-4.0), la orientación a inferencia local con Triton y el respaldo de un modelo base ampliamente utilizado en la comunidad ASR. No obstante, el acceso está restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de la descarga, y la información pública disponible sobre el ajuste realizado por Neurobrix es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), derivada de nvidia/parakeet-tdt-1.1b |
| Parametros totales | 1.1 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (tamano del repo: 13.0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura TDT (Token-and-Duration Transducer) de NVIDIA, presentada en la familia Parakeet. Los transducers TDT combinan un predictor de tokens con un predictor de duraciones, lo que permite al modelo emitir varios tokens por paso de decodificación y reducir la latencia frente a transducers convencionales. El modelo base nvidia/parakeet-tdt-1.1b cuenta con aproximadamente 1.1 mil millones de parámetros, lo que lo sitúa en la gama media de los modelos ASR.

Neurobrix ha realizado un ajuste fino (finetune) sobre el modelo base, según las etiquetas del repositorio. No se dispone de información pública sobre los datos de entrenamiento empleados en este ajuste, el número de tokens, la composición del dataset ni si se aplicaron técnicas de optimización como RLHF o DPO (poco habituales en ASR). La etiqueta "triton" indica que el modelo está preparado para ejecutarse con kernels Triton, orientado a inferencia local eficiente. Tampoco se detalla si se modificó la arquitectura interna o si el ajuste se limitó a los pesos.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, tarea principal del pipeline declarado.
- Inferencia local: etiquetado como "local-inference", pensado para ejecutarse en hardware propio.
- Compatibilidad con Triton: kernels optimizados para GPU NVIDIA.
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado soporte multilingüe ni capacidades de visión o audio más allá de la transcripción.
- No se ha documentado un modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo puede convertir grabaciones de audio en texto para generar actas o resúmenes, ejecutándose localmente con Triton para evitar enviar audio sensible a servicios externos.
- Subtitulado automático de vídeo: integrado en un pipeline de postproducción, el modelo TDT permite generar subtítulos con baja latencia gracias a la predicción conjunta de tokens y duraciones.
- Atención al cliente con voz: transcripción en tiempo real de llamadas para alimentar sistemas de análisis de sentimiento o bases de conocimiento, aprovechando la inferencia local para cumplir requisitos de privacidad.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos educativos o institucionales, con la ventaja de la licencia CC-BY-4.0 para uso comercial.
- Archivado y búsqueda de audio: indexación de grandes volúmenes de grabaciones (podcasts, entrevistas, llamadas) para permitir búsqueda por texto, desplegando el modelo en servidores propios con GPU.
- Investigación en ASR: punto de partida para experimentos de ajuste fino adicional o comparación de arquitecturas TDT frente a CTC y encoder-decoder, dado que el modelo base es de referencia en la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.1 mil millones de parámetros, en precisión FP16 se estiman aproximadamente 2.2 GB solo para pesos, más memoria para activaciones y buffers; el tamaño del repositorio (13.0 GB) sugiere que puede incluir múltiples formatos o checkpoints.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU consumer como RTX 3090, RTX 4090 o RTX 4080; también en A100, H100 o L40S para despliegue en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en FP16, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: librería neurobrix (propia del autor) con soporte Triton; no se ha documentado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neurobrix/parakeet-tdt-1.1b-nbx | 1.1B (aprox.) | no disponible | CC-BY-4.0 | Gated en Hugging Face |
| nvidia/parakeet-tdt-1.1b | 1.1B (aprox.) | no disponible | no disponible en esta ficha | Modelo base en Hugging Face |
| Whisper large-v3 (OpenAI) | 1.55B | 30 s de audio por ventana | MIT | Abierto en Hugging Face |
| Canary-1b (NVIDIA) | 1B | no disponible | CC-BY-4.0 | Abierto en Hugging Face |

El modelo de Neurobrix comparte arquitectura y tamaño con el base de NVIDIA, por lo que su rendimiento debería ser cercano al de este último salvo que el ajuste fino haya introducido mejoras o degradaciones no documentadas. Frente a Whisper large-v3, la arquitectura TDT de Parakeet está diseñada para menor latencia en streaming, mientras que Whisper emplea un encoder-decoder con ventanas de 30 segundos. Canary-1b es otra alternativa de NVIDIA con licencia CC-BY-4.0 y tamaño comparable.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar la automatización de pipelines.
- Idiomas soportados no documentados: se desconoce si el ajuste fino mantiene el multilingüismo del modelo base o se ha especializado en un idioma concreto.
- Sin benchmarks publicados: no hay evidencia pública del rendimiento tras el ajuste fino de Neurobrix frente al modelo base de NVIDIA.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se especifican condiciones adicionales del ajuste fino.
- Dependencia de la librería neurobrix: el despliegue puede requerir esta librería propia, con menor adopción y soporte comunitario que frameworks estándar como transformers o vLLM.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos no vistos en entrenamiento o vocabulario técnico.
- Tamaño del repositorio (13.0 GB) desproporcionado para 1.1B parámetros: sugiere múltiples formatos o checkpoints, lo que puede complicar la gestión de almacenamiento.
- No se han documentado sesgos específicos ni limitaciones de contexto, pero la ausencia de información pública sobre el ajuste fino impide evaluar su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/parakeet-tdt-1.1b-nbx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-1.1b
