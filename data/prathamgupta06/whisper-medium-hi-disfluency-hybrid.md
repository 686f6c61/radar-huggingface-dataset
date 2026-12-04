# prathamgupta06/whisper-medium-hi-disfluency-hybrid

## Resumen

whisper-medium-hi-disfluency-hybrid es un ajuste fino de openai/whisper-medium desarrollado por el usuario prathamgupta06 para una tarea muy concreta: la restauracion de disfluencias en hindi. El modelo parte de una transcripcion limpia (pasada como prompt al decodificador mediante la etiqueta startofprev) y genera la transcripcion verbatim, conservando muletillas como हम्म, उम्म o अह que un ASR convencional tiende a eliminar.

La relevancia de este modelo es acotada pero clara: los sistemas ASR estandar estan optimizados para producir texto legible y suelen normalizar o eliminar las disfluencias, lo que destruye informacion prosodica y linguistica valiosa para investigacion en linguistica de corpus, evaluacion de fluidez o entrenamiento de sistemas de correccion de habla. Este ajuste invierte esa tendencia y preserva explicitamente esos marcadores.

Tecnicamente es un Whisper medium (arquitectura encoder-decoder transformer) con aproximadamente 764 millones de parametros, entrenado mediante LoRA con rango 32 sobre el encoder (posteriormente fusionado en los pesos) y entrenamiento completo del decodificador durante 6 epocas, seleccionando la mejor epoca por WER de validacion. El modelo se distribuye bajo licencia MIT y solo soporta hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Metodo de ajuste | LoRA r=32 en encoder (fusionado) + decodificador completo |
| Epocas de entrenamiento | 6 (mejor epoca por WER de validacion) |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper medium: un encoder transformer que procesa espectrogramas Mel de audio de hasta 30 segundos y un decoder autoregresivo que genera tokens de texto. El ajuste fino se realizo en dos fases diferenciadas: LoRA con rango 32 aplicado al encoder, cuyos pesos se fusionaron posteriormente en el modelo final, y entrenamiento directo de todos los parametros del decodificador.

La innovacion principal no esta en la arquitectura sino en la formulacion de la tarea: el modelo recibe la transcripcion limpia como prompt del decodificador (usando la etiqueta startofprev) y debe producir la transcripcion verbatim con disfluencias. El entrenamiento se realizo exclusivamente con los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, sin datos adicionales. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en hindi con preservacion de disfluencias (muletillas, repeticiones, falsos inicios).
- Generacion de transcripcion verbatim a partir de una transcripcion limpia proporcionada como prompt.
- Conservacion explicita de marcadores de fluidez como हम्म, उम्म y अह.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hindi; el modelo base soporta mas idiomas pero el ajuste esta especializado en hindi.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.

## Casos de uso

- Investigacion en linguistica de corpus: generar transcripciones verbatim de entrevistas o grabaciones en hindi que conserven las disfluencias para analisis de fluidez, pausas y patrones de habla espontanea.
- Entrenamiento de sistemas de correccion de habla: disponer de pares limpio-verbatim permite entrenar modelos que normalicen o preserven disfluencias segun el contexto de aplicacion.
- Evaluacion de calidad de ASR: comparar la transcripcion limpia de entrada con la salida verbatim para medir cuanto se desvian los sistemas ASR convencionales respecto al habla real.
- Creacion de datasets anotados: generar automaticamente transcripciones con marcadores de disfluencia para corpus de habla espontanea en hindi.
- Analisis de patologias del habla: la preservacion de repeticiones y muletillas puede ser util en estudios preliminares de fluidez, siempre con validacion clinica adicional.
- Subtitulado especializado: en contextos donde se requiere fidelidad literal al habla (documentales, entrevistas, actas), el modelo mantiene el texto tal como se pronuncio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que la mejor epoca se selecciono por WER de validacion, pero no proporciona el valor numerico ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5-2 GB para los pesos, mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp32: aproximadamente 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna de consumo puede ejecutarlo.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), potencialmente llama.cpp/whisper.cpp si se generan conversiones GGUF, y servidores de inferencia compatibles con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-hi-disfluency-hybrid | 764 M | 30 s | hindi | MIT | Hugging Face |
| openai/whisper-medium | 764 M | 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-small | 244 M | 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | 30 s | multilingue | MIT | Hugging Face |

Frente a whisper-medium original, este ajuste anade la capacidad de preservar disfluencias en hindi a costa de perder generalidad multilingue. Frente a whisper-large-v3, ofrece menor tamano y requisitos de hardware mas bajos, pero no se dispone de datos de rendimiento comparativo. La ventaja diferencial es la tarea especifica de restauracion de disfluencias, que ninguno de los modelos base realiza de forma nativa.

## Limitaciones y advertencias

- Especializado exclusivamente en hindi; su uso con otros idiomas producira resultados degradados.
- Entrenado solo con los datos de la competicion DLP 26T3 NPPE-2, lo que puede limitar la generalizacion a dominios, acentos o condiciones acusticas no representadas.
- Requiere que se proporcione la transcripcion limpia como prompt; sin ella, el comportamiento del modelo no esta documentado.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de audio con ruido o silencios.
- No se documentan sesgos especificos, pero al derivar de Whisper medium hereda los sesgos del modelo base.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Solo 23 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se han publicado benchmarks ni WER numericos, lo que impide evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamgupta06/whisper-medium-hi-disfluency-hybrid
- Modelo base: https://huggingface.co/openai/whisper-medium
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
