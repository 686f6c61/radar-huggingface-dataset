# SECT19N/whisper-small-kurdish

## Resumen

Whisper-small-kurdish es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario SECT19N en Hugging Face. El objetivo es adaptar Whisper al reconocimiento de las dos variedades principales del kurdo: el kurdo central o sorani (codigo ISO ckb) y el kurdo septentrional o kurmanji (codigo ISO kmr), idiomas con escasa representacion en los corpus de entrenamiento originales de Whisper.

El modelo hereda la arquitectura transformer encoder-decoder de Whisper-small, con aproximadamente 244 millones de parametros y una ventana de audio de 30 segundos procesada en segmentos de mel-espectrograma. Al tratarse de un ajuste fino sobre el checkpoint base de OpenAI, conserva la tokenizacion multilingue original y anade capacidad especifica para transcribir audio en kurdo.

La relevancia del modelo radica en la escasez de sistemas ASR de calidad para lenguas minoritarias como el kurdo, hablado por decenas de millones de personas en Turquia, Irak, Iran y Siria. Sin embargo, la informacion publica disponible es muy limitada: no hay model card detallada, no se documentan los datos de entrenamiento ni se han publicado resultados de benchmarks, y el acceso esta restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | ~244 millones (heredados de whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento; contexto textual de 448 tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32/fp16) |
| Idiomas soportados | Kurdo central (ckb) y kurdo septentrional (kmr) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado y 117.000 horas de audio multilingue. El encoder procesa espectrogramas mel de 80 canales correspondientes a ventanas de 30 segundos, y el decoder genera tokens de transcripcion de forma autorregresiva.

No se dispone de informacion publica sobre el procedimiento de ajuste fino: no se documenta el volumen de audio en kurdo utilizado, la procedencia del corpus, si se aplicaron tecnicas de augmentacion de datos, ni si hubo etapas de validacion con metricas WER/CER. Tampoco se especifica si se congelaron capas del encoder o si se realizo un entrenamiento completo. El repositorio incluye logs de TensorBoard, lo que sugiere que el autor registro el proceso de entrenamiento, pero esos datos no se han transcrito a la model card.

## Capacidades

- Transcripcion de audio a texto en kurdo central (sorani) y kurdo septentrional (kurmanji).
- Reconocimiento de habla continua con ventanas de hasta 30 segundos por segmento.
- Capacidad multilingue residual heredada de Whisper-small, aunque el ajuste fino puede haber degradado el rendimiento en otros idiomas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision ni audio mas alla de la transcripcion.
- No se documenta traduccion automatica del habla (speech translation) en la informacion disponible.

## Casos de uso

- Transcripcion de entrevistas y material audiovisual en kurdo: el modelo puede convertir grabaciones de audio de hasta 30 segundos por segmento en texto, util para documentacion de patrimonio oral y medios de comunicacion en kurdo.
- Subtitulado automatico de videos en kurmanji y sorani: integrado en pipelines de postproduccion, permite generar subtitulos preliminares que despues se revisan manualmente.
- Investigacion linguistica de lenguas minoritarias: permite construir corpus transcritos de kurdo para estudios de fonetica, morfologia o sociolinguistica, alli donde no existen transcripciones previas.
- Atencion al ciudadano en administraciones con poblacion kurda: un sistema de transcripcion de llamadas o mensajes de voz puede facilitar la gestion de servicios publicos en regiones con habla kurda.
- Archivado y busqueda de audio en bibliotecas digitales: transcribir colecciones de audio en kurdo para hacerlas indexables y buscables por texto.
- Prototipado de asistentes de voz en kurdo: como componente ASR en un pipeline de voz a texto, aunque con las cautelas propias de un modelo sin benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de WER (word error rate) ni de CER (character error rate) sobre conjuntos de evaluacion en kurdo, ni comparaciones con otros sistemas ASR para estas lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5-1 GB, dado el tamano de 244 millones de parametros.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida.
- Tambien puede ejecutarse en CPU con latencia mayor, adecuado para transcripcion por lotes no interactiva.
- Opciones de despliegue: transformers (pipeline de automatic-speech-recognition), faster-whisper, whisper.cpp, vLLM con soporte de audio (segun version), y Ollama no soporta Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la duracion del audio. Para un modelo de este tamano, en una RTX 4090 se espera procesamiento en tiempo real o superior, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SECT19N/whisper-small-kurdish | ~244 M | 30 s por segmento | ckb, kmr | MIT | Gated en HF |
| openai/whisper-small | ~244 M | 30 s por segmento | 99 idiomas (kurdo no incluido de forma explicita) | MIT | Publico en HF |
| openai/whisper-medium | ~769 M | 30 s por segmento | 99 idiomas | MIT | Publico en HF |
| Modelos ASR especificos para kurdo | no disponible | no disponible | ckb/kmr | no disponible | no disponible |

No se conocen en la informacion proporcionada otros checkpoints publicos especificos para ASR en kurdo con los que comparar directamente.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de la calidad de transcripcion en kurdo central ni septentrional.
- Datos de entrenamiento no documentados: se desconoce el volumen, la procedencia y la calidad del audio utilizado en el ajuste fino, lo que impide evaluar sesgos de dominio o de acento.
- Riesgo de alucinacion en ASR: como todos los modelos Whisper, puede generar texto plausible en silencios o audio ruidoso, especialmente en lenguas de bajos recursos.
- Cobertura limitada a dos variedades del kurdo: no se documenta soporte para zazaki, gorani ni otras lenguas iranies cercanas.
- Posible degradacion del multilingue original: el ajuste fino sobre un solo par de idiomas puede haber reducido el rendimiento en los 99 idiomas originales de Whisper-small.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso en produccion y para auditoria del modelo.
- Licencia MIT: permite uso comercial, pero al ser un derivado de Whisper-small conviene verificar las condiciones del modelo base de OpenAI.
- Sin model card detallada ni documentacion de sesgos: no se puede evaluar el comportamiento diferencial por genero, acento o registro del habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SECT19N/whisper-small-kurdish
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
