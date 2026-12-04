# prathamgupta06/whisper-large-v3-hi-disfluency-e8

## Resumen

whisper-large-v3-hi-disfluency-e8 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-large-v3, desarrollado por el usuario prathamgupta06. El modelo resuelve una tarea muy concreta: la restauracion de disfluencias en transcripciones de hindi, es decir, dado un transcrito limpio proporcionado como prompt, el modelo genera el transcrito verbatim conservando muletillas y vacilaciones como हम्म, उम्म o अह. Forma parte de la tarea DLP 26T3 NPPE-2 y se entreno exclusivamente con los datos de entrenamiento de esa competicion.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper large-v3, con 1.543.490.560 parametros totales (aproximadamente 1,54 mil millones) y un repositorio de 3,1 GB en formato safetensors. El ajuste se realizo mediante LoRA con r=32 y alpha=64 aplicado a las capas de atencion y MLP, posteriormente fusionado en los pesos finales, durante 8 epocas.

Su relevancia es acotada pero especifica: cubre un nicho poco atendido como es la transcripcion literal con disfluencias en hindi, un paso previo habitual en pipelines de limpieza, analisis linguistico o evaluacion de sistemas de ASR. La licencia MIT facilita su reutilizacion, aunque el volumen de descargas (22) y la ausencia de likes indican que es un modelo de investigacion reciente y de difusion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper large-v3: 30 s por segmento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3: un encoder de audio y un decoder autoregresivo basados en transformer, disenados para transcripcion de voz. Sobre esta base se aplico un ajuste fino con LoRA de rango 32 y alpha 64 en las capas de atencion y MLP, que posteriormente se fusiono en los pesos del modelo. El entrenamiento duro 8 epocas y utilizo unicamente los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, sin que la model card detalle el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal no reside en la arquitectura sino en el planteamiento de la tarea: el transcrito limpio se inyecta como prompt de Whisper mediante la etiqueta de contexto previo (startofprev) y el modelo produce la version verbatim con disfluencias. Esto convierte al modelo en un restaurador de disfluencias condicionado, mas que en un ASR convencional. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de transcripciones verbatim en hindi a partir de audio, condicionadas por un transcrito limpio previo.
- Restauracion de disfluencias: conserva muletillas y vacilaciones (हम्म, उम्म, अह) que un ASR estandar tiende a eliminar.
- Reconocimiento automatico del habla en hindi (pipeline automatic-speech-recognition).
- Uso de prompt de contexto previo (startofprev) para condicionar la salida al texto limpio.
- Carga mediante WhisperForConditionalGeneration.from_pretrained.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de la tarea ASR.
- Capacidad multilingue limitada al hindi segun la model card.

## Casos de uso

- Evaluacion de sistemas ASR: comparar la salida limpia de un ASR con la version verbatim generada por este modelo para medir cuanto se pierde en la normalizacion de disfluencias.
- Analisis linguistico de habla espontanea: obtener transcripciones literales con muletillas para estudiar patrones de vacilacion en hindi.
- Construccion de datasets de ASR verbatim: generar pares audio-transcripcion literal a partir de transcripciones limpias ya existentes, ampliando corpus de entrenamiento.
- Investigacion en disfluency detection: usar las salidas como referencia para entrenar o validar clasificadores de disfluencias.
- Pipelines de subtitulado fiel: producir subtitulos que reflejen el habla real, util en contextos de documentacion o investigacion periodistica.
- Prototipado en entornos de competicion: servir como baseline reproducible para la tarea DLP 26T3 NPPE-2 gracias a su licencia MIT y su integracion directa con la libreria Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision fp16: en torno a 3-4 GB para los pesos (1,54 mil millones de parametros), mas memoria para activaciones y audio; se recomienda al menos 8 GB para trabajar con comodidad.
- GPU recomendadas: NVIDIA A100, H100 o L4 para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16; en fp32 serian necesarios aproximadamente 6-7 GB solo para pesos.
- Opciones de despliegue: Transformers (WhisperForConditionalGeneration), vLLM no aplica de forma directa por ser encoder-decoder de audio, TGI con soporte de Whisper, o llama.cpp/Ollama solo si se generan conversiones GGUF (no documentadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-hi-disfluency-e8 | 1.543.490.560 | no disponible (segmentos de 30 s) | hi | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 millones aprox. | segmentos de 30 s | multilingue | MIT | Hugging Face |
| whisper-large-v3-turbo | 809 millones aprox. | segmentos de 30 s | multilingue | MIT | Hugging Face |
| whisper-small | 244 millones aprox. | segmentos de 30 s | multilingue | MIT | Hugging Face |

La comparativa se limita a la familia Whisper porque no se dispone de informacion sobre otros modelos especializados en restauracion de disfluencias en hindi. Frente a whisper-large-v3, este ajuste anade la capacidad de generar transcripciones verbatim condicionadas, a costa de perder generalidad multilingue.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (restauracion de disfluencias en hindi) y no debe emplearse como ASR general.
- Requiere que se le proporcione un transcrito limpio como prompt; sin el, su comportamiento no esta documentado.
- Entrenado exclusivamente con los datos de la competicion DLP 26T3 NPPE-2, por lo que puede generalizar mal fuera de ese dominio.
- Solo soporta hindi; no se documenta cobertura de otros idiomas ni de code-switching.
- Riesgo de alucinacion inherente a los modelos generativos de Whisper, especialmente en segmentos de audio ruidosos o con habla solapada.
- No se documentan sesgos especificos, pero al derivar de Whisper large-v3 puede heredar sesgos del corpus original de OpenAI.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio objetivo antes de produccion.
- El numero de descargas (22) y la ausencia de likes sugieren poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/prathamgupta06/whisper-large-v3-hi-disfluency-e8
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
