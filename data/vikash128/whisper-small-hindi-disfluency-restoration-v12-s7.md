# vikash128/whisper-small-hindi-disfluency-restoration-v12-s7

## Resumen

Whisper-small-hindi-disfluency-restoration-v12-s7 es un ajuste fino de openai/whisper-small publicado por el usuario vikash128 en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper (241.734.912 parametros) y se especializa en una tarea poco habitual dentro del ASR: la restauracion de disfluencias en hindi. En lugar de transcribir audio a texto limpio, el modelo recibe como prompt la transcripcion limpia junto con el audio y genera la transcripcion verbatim, es decir, con muletillas, repeticiones y falsos arranques presentes en el habla real.

La relevancia de este modelo es acotada pero concreta: cubre un nicho dentro del procesado de voz en hindi donde la mayoria de sistemas ASR eliminan las disfluencias por defecto. Para investigacion en linguistica computacional, evaluacion de sistemas de reconocimiento o generacion de datos de entrenamiento con habla natural, disponer de un modelo que reconstruya la forma verbatim a partir de la forma limpia resulta util. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors.

El proyecto tiene un alcance muy limitado: 24 descargas, sin likes y sin pipeline declarado en la model card. La documentacion es minima y remite a un notebook de inferencia para conocer el procedimiento exacto de decodificacion. No hay informacion publicada sobre el dataset de entrenamiento, los resultados de evaluacion ni las condiciones de uso recomendadas mas alla de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-small: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto condicionado por tokens especiales de idioma y tarea. El ajuste fino modifica el comportamiento del decoder para que, dado un prompt con la transcripcion limpia entre las etiquetas startofprev y startoftranscript, produzca la transcripcion verbatim con disfluencias.

La model card indica que el ajuste se realizo para "DLP 26T3 NPPE-2", una referencia interna sin contexto publico. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni la procedencia de los datos de audio y texto. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso del prompt con la transcripcion limpia como condicionamiento. El notebook inference.ipynb referenciado en la model card es la unica fuente para reproducir el pipeline de decodificacion.

## Capacidades

- Reconocimiento automatico del habla en hindi a partir de audio.
- Restauracion de disfluencias: dado un audio y su transcripcion limpia, genera la version verbatim con muletillas y repeticiones.
- Condicionamiento mediante prompt con etiquetas especiales de Whisper (startofprev, startoftranscript, idioma, tarea transcribe, notimestamps).
- Generacion de texto token a token en el decoder, con la misma dinamica autorregresiva que Whisper-small.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Capacidad multilingue limitada al hindi segun la model card.

## Casos de uso

- Investigacion en linguistica computacional: generar corpus de habla verbatim en hindi a partir de grabaciones y sus transcripciones limpias para estudiar patrones de disfluencia.
- Generacion de datos de entrenamiento: producir pares (audio, texto verbatim) que sirvan para entrenar o evaluar otros sistemas ASR orientados a habla espontanea.
- Evaluacion de sistemas ASR: comparar la salida de un ASR convencional con la reconstruccion verbatim del modelo para medir cuanto se pierde en la normalizacion.
- Transcripcion de entrevistas y material oral: obtener una version fiel al habla original cuando el analisis cualitativo requiere preservar las muletillas del hablante.
- Prototipado en procesado de voz en hindi: servir como componente de experimentacion en pipelines academicos con requisitos de licencia permisiva.
- Analisis de calidad de doblaje o locucion: detectar y cuantificar disfluencias en grabaciones comparando la transcripcion limpia de referencia con la salida verbatim del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1 GB para los pesos, mas memoria para activaciones y buffers de audio.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para los pesos, con overhead adicional del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con PyTorch, pipeline de automatic-speech-recognition de Hugging Face, y potencialmente llama.cpp u Ollama no aplican porque no es un modelo de lenguaje puro. vLLM y TGI no estan pensados para Whisper en esta configuracion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-hindi-disfluency-restoration-v12-s7 | 241,7 M | ventana de 30 s de audio | hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | ventana de 30 s de audio | multilingue (99 idiomas) | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-base | 74 M | ventana de 30 s de audio | multilingue | Apache 2.0 | Hugging Face, OpenAI |

La comparativa con whisper-small es directa porque el modelo es un fine-tune del mismo. La diferencia principal es la especializacion en la tarea de restauracion de disfluencias frente a la transcripcion limpia estandar, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Documentacion muy escasa: no se detalla el dataset de entrenamiento, el procedimiento de evaluacion ni las metricas obtenidas.
- Riesgo de alucinacion: como todo modelo generativo de Whisper, puede producir texto no presente en el audio, especialmente en segmentos con ruido o silencios.
- Sesgos desconocidos: al no publicarse la composicion del corpus de entrenamiento, no es posible evaluar sesgos de genero, dialecto o registro.
- Cobertura limitada al hindi: no se ha validado su comportamiento en otras lenguas ni en variantes regionales del hindi.
- Dependencia de un prompt especifico: el modelo espera la transcripcion limpia en un formato concreto de etiquetas; usarlo fuera de ese esquema puede degradar la salida.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias del autor sobre calidad o idoneidad para produccion.
- Proyecto con muy poca traccion (24 descargas, 0 likes): no hay comunidad ni soporte que valide el modelo en escenarios reales.
- No apto como sustituto generico de un ASR: su funcion es la restauracion de disfluencias, no la transcripcion limpia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/whisper-small-hindi-disfluency-restoration-v12-s7
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de referencia de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
