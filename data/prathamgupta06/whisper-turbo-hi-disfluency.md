# prathamgupta06/whisper-turbo-hi-disfluency

## Resumen

whisper-turbo-hi-disfluency es un ajuste fino del modelo openai/whisper-large-v3-turbo para reconocimiento automatico del habla (ASR) en hindi con preservacion de disfluencias. Lo desarrolla el usuario de Hugging Face prathamgupta06 en el contexto de la tarea NPPE-2 del evento DLP 26T3, y resuelve un problema concreto: la mayoria de los sistemas ASR eliminan las muletillas y repeticiones del habla espontanea, mientras que esta variante transcribe de forma literal manteniendo elementos como हम्म, उम्म o अह.

El modelo parte de la arquitectura Whisper large-v3-turbo de OpenAI (transformer encoder-decoder con atencion estandar) y aplica un ajuste LoRA con rango 32 que posteriormente se fusiona en los pesos finales, de modo que el checkpoint distribuido no requiere adaptadores separados. Cuenta con 808.878.080 parametros y un repositorio de 1,6 GB en formato safetensors.

Su relevancia es acotada pero especifica: resulta util para investigacion lingueistica sobre habla espontanea en hindi, para la construccion de corpus verbatim y para cualquier pipeline que necesite transcripcion fiel de entrevistas o conversaciones donde las pausas y muletillas aportan informacion. La licencia MIT facilita su reutilizacion, aunque el volumen de descargas (26) y la ausencia de likes indican que es un modelo de competicion, no una solucion con validacion comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior, no documentada) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante large-v3-turbo, un transformer encoder-decoder disenado para transcripcion de audio. Sobre los pesos base se aplico un ajuste fino con LoRA de rango 32, que despues se fusiono en los pesos, por lo que el artefacto publicado es un checkpoint estandar cargable con `WhisperForConditionalGeneration.from_pretrained`.

El entrenamiento se realizo unicamente con los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, orientados a la tarea de restauracion de disfluencias en hindi. No se documentan en la informacion disponible el numero de horas de audio, la composicion del dataset, el numero de pasos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA fusionado.

## Capacidades

- Transcripcion de voz a texto en hindi con salida verbatim.
- Preservacion de disfluencias: mantiene muletillas como हम्म, उम्म y अह en la transcripcion.
- Reconocimiento de habla espontanea y conversacional, no solo lectura de texto.
- Generacion de transcripciones alineadas con el audio original sin normalizacion agresiva.
- Carga directa mediante la API de Transformers (`WhisperForConditionalGeneration`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la propia tarea ASR.
- Capacidad multilingue limitada al hindi segun la etiqueta de idioma del modelo.

## Casos de uso

- Investigacion en linguistica de corpus: permite generar transcripciones verbatim de entrevistas en hindi conservando muletillas y pausas, material necesario para estudiar patrones de habla espontanea.
- Construccion de datasets de ASR con disfluencias: sirve para etiquetar audio conversacional real y alimentar posteriores entrenamientos de modelos que deban manejar habla natural.
- Analisis de entrevistas clinicas o sociologicas: la transcripcion literal preserva informacion paralinguistica relevante que un ASR normalizado perderia.
- Evaluacion comparativa de sistemas ASR: como variante especializada, permite medir la diferencia entre transcripcion normalizada y verbatim sobre el mismo audio.
- Subtitulado de contenido informal en hindi: util para videos donde se quiere reflejar el habla real del hablante sin limpiar la salida.
- Prototipos de investigacion en el marco de la competicion DLP 26T3 NPPE-2: sirve como referencia reproducible para participantes que quieran comparar sus propios ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB solo para pesos, mas memoria de activaciones y buffers de audio; en la practica conviene reservar 3-4 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 1 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como RTX 3060, RTX 4060 o superiores; A100 y H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: Transformers con `WhisperForConditionalGeneration`, vLLM (soporte de Whisper), TGI y llama.cpp/whisper.cpp para conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prathamgupta06/whisper-turbo-hi-disfluency | 808,9 M | ventanas de 30 s (heredado) | hindi | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue | MIT | Hugging Face |
| whisper-small | 244 M | ventanas de 30 s | multilingue | MIT | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de datos de rendimiento del modelo ajustado frente a alternativas especializadas en hindi con preservacion de disfluencias.

## Limitaciones y advertencias

- Entrenado exclusivamente con los datos de la competicion DLP 26T3 NPPE-2; su generalizacion a otros dominios de audio en hindi no esta validada.
- No se han publicado metricas (WER, CER) ni evaluaciones independientes, por lo que el rendimiento real es desconocido.
- El modelo esta restringido al hindi; su uso con otros idiomas producira resultados no fiables.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de silencio o ruido.
- La preservacion de disfluencias puede ser indeseable en aplicaciones que requieran texto limpio; en esos casos es preferible el modelo base.
- Aunque la licencia es MIT, el modelo base Whisper de OpenAI tambien es MIT, por lo que no hay restricciones conocidas para uso comercial; aun asi, conviene revisar los terminos del dataset de entrenamiento, no documentados.
- El bajo numero de descargas y la ausencia de validacion comunitaria desaconsejan su uso en produccion sin una evaluacion previa sobre datos propios.
- No se documentan sesgos especificos, pero al entrenarse con un corpus de competicion puede reflejar los sesgos demograficos y dialectales de ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamgupta06/whisper-turbo-hi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
