# themohal/saraiki-whisper-small

## Resumen
Saraiki-whisper-small es un ajuste fino (fine-tuning) del modelo openai/whisper-small, desarrollado por el usuario themohal, orientado al reconocimiento automatico del habla (ASR) en idioma saraiki (codigo ISO `skr`), una lengua indoaria hablada principalmente en el sur de la provincia de Punjab (Pakistan). El modelo parte de la arquitectura transformer encoder-decoder de Whisper, con 241,7 millones de parametros, y se distribuye en formato safetensors a traves de la libreria transformers.

El problema que aborda es la escasez de sistemas ASR para lenguas de bajos recursos: Whisper, pese a cubrir decenas de idiomas, no incluye saraiki entre sus lenguas soportadas de forma nativa, por lo que este ajuste busca cubrir esa laguna mediante entrenamiento supervisado sobre un corpus propio (`themohal/saraiki-s2s-dataset`). El modelo se presenta como una herramienta de accesibilidad y transcripcion para una comunidad linguistica sin soporte comercial.

La relevancia actual es limitada pero clara: se trata de un modelo de nicho, con muy pocas descargas (10) y sin likes, lo que indica un proyecto incipiente o de investigacion. Su licencia CC BY-NC 4.0 restringe el uso comercial, y el acceso esta restringido (gated) en Hugging Face, requiriendo aceptar condiciones. No se dispone de datos publicados sobre el rendimiento ni sobre la composicion exacta del corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small trabaja con ventanas de 30 s de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | saraiki (skr); lista oficial de idiomas no disponible |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de openai/whisper-small: un transformer encoder-decoder con atencion multi-cabeza estandar, disenado para transcripcion de audio en ventanas de 30 segundos y con capacidad de traduccion y deteccion de idioma en el modelo original. El ajuste fino se realizo sobre el dataset `themohal/saraiki-s2s-dataset`, cuyo tamano, numero de horas de audio, composicion y proceso de anotacion no estan documentados en la informacion disponible.

No se especifica si se aplicaron tecnicas adicionales como RLHF, DPO, decodificacion especulativa o attention lineal; tratandose de un fine-tuning de Whisper, lo esperable es un entrenamiento supervisado con pares audio-transcripcion y posiblemente aumentacion de datos, pero no hay confirmacion. Tampoco se detalla el numero de tokens de audio ni la division train/validation/test.

## Capacidades
- Reconocimiento automatico del habla (ASR) en saraiki: transcripcion de audio a texto.
- Pipeline `automatic-speech-recognition` integrado en transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingue: limitada al idioma de ajuste (saraiki); no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo general).
- No se documenta vision, audio generativo ni modo thinking.
- Orientado a accesibilidad y transcripcion de contenidos en lengua saraiki.

## Casos de uso
- Transcripcion de entrevistas y testimonios orales en saraiki: el modelo convierte grabaciones de campo en texto para archivos linguisticos y estudios sociolinguisticos, aprovechando el ajuste especifico al idioma.
- Subtitulado de contenido audiovisual local: permite generar subtitulos en saraiki para videos comunitarios, educativos o de medios locales, mejorando la accesibilidad de hablantes que no dominan Urdu o Ingles.
- Documentacion de patrimonio oral: transcripcion de poesía, cuentos y tradicion oral saraiki para su preservacion digital, con revision humana posterior.
- Asistentes de voz para servicios publicos locales: integracion en sistemas de atencion ciudadana en saraiki, aunque con las cautelas de precision de un modelo pequeno y de nicho.
- Investigacion en ASR de bajos recursos: uso como linea base o punto de partida para experimentos de fine-tuning, comparacion de tecnicas de aumentacion y evaluacion en lenguas indoarias.
- Herramientas de accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de conversaciones en saraiki, previa validacion de latencia y calidad.
- Educacion: transcripcion de clases y materiales didacticos en saraiki para entornos rurales con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un modelo de 241,7 M de parametros, la inferencia en FP32 requiere aproximadamente 1 GB de VRAM; en FP16, en torno a 0,5 GB; en cuantizacion de 8 bits, menos de 0,5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer e incluso en dispositivos con poca memoria.
- Opciones de despliegue: transformers (pipeline de ASR), endpoints de Hugging Face; compatibilidad con llama.cpp/Ollama no documentada (Whisper no es un modelo de texto puro y requiere backend especifico).
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| themohal/saraiki-whisper-small | 241,7 M | ventanas de 30 s de audio | saraiki | CC BY-NC 4.0 | gated, 10 descargas |
| openai/whisper-small | 241,7 M | ventanas de 30 s de audio | multilingue (99 idiomas, sin saraiki nativo) | MIT | publico, ampliamente usado |
| openai/whisper-base | 74 M | ventanas de 30 s de audio | multilingue | MIT | publico |
| Modelos ASR especificos para lenguas indoarias de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas especificas para saraiki no esta disponible en la informacion proporcionada; whisper-small es la referencia natural por ser el modelo base, pero no cubre saraiki de forma nativa.

## Limitaciones y advertencias
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; revisar condiciones antes de integrar en productos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados.
- Modelo de nicho con muy pocas descargas y sin validacion externa documentada; riesgo elevado de baja calidad o sobreajuste al corpus de entrenamiento.
- Dataset de entrenamiento no documentado en detalle: se desconoce el tamano, la diversidad de hablantes, acentos y condiciones acusticas, lo que limita la evaluacion de robustez.
- Riesgo de alucinacion y errores de transcripcion, especialmente en audio ruidoso, hablantes no nativos o vocabulario tecnico.
- Limitacion de contexto: ventanas de 30 segundos propias de Whisper; audios largos requieren segmentacion.
- Sin soporte documentado de otros idiomas ni de cambio de codigo (code-switching) con urdu o ingles, frecuente en la comunidad saraiki.
- No es un modelo conversacional ni de razonamiento: no debe usarse para tareas de generacion de texto libre, tool calling o agentes.
- Posibles sesgos derivados de la sobrerrepresentacion de determinados hablantes o registros en el corpus.
- El tamano del repo (60,9 GB) es desproporcionado para los pesos del modelo, lo que sugiere la presencia de checkpoints o artefactos adicionales; conviene revisar antes de descargar.

## Enlaces
- Hugging Face: https://huggingface.co/themohal/saraiki-whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-s2s-dataset
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
