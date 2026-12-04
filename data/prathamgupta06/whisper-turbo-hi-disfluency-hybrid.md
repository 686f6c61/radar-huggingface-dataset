# prathamgupta06/whisper-turbo-hi-disfluency-hybrid

## Resumen

whisper-turbo-hi-disfluency-hybrid es un ajuste fino de openai/whisper-large-v3-turbo desarrollado por el usuario prathamgupta06 para una tarea muy concreta de restauracion de disfluencias en hindi: dado un audio y su transcripcion limpia (inyectada como prompt de Whisper), el modelo genera la transcripcion verbatim incluyendo muletillas como हम्म, उम्म o अह. El objetivo no es transcribir desde cero, sino enriquecer una transcripcion ya existente con las vacilaciones y ruidos de habla reales que un transcriptor convencional suele eliminar.

El modelo se enmarca en la tarea DLP 26T3 NPPE-2 y se ha entrenado exclusivamente con los datos de entrenamiento de esa competicion. La estrategia de entrenamiento es hibrida: el encoder se adapta mediante LoRA (r=32, alpha=64, learning rate 2e-4) que posteriormente se fusiona en los pesos, mientras que el decoder se entrena por completo (learning rate 1e-5), incluidos los embeddings de tokens. Se realizaron 6 epocas, seleccionando la mejor (epoca 5) por WER de validacion, con sobremuestreo 3x de los clips de tres palabras limpias o menos.

Con 808,9 millones de parametros y un repositorio de 1,6 GB en safetensors, es un modelo de tamano medio dentro de la familia Whisper, pensado para un nicho linguistico y una tarea muy especifica. Su relevancia es limitada fuera de ese contexto: no es un ASR generalista ni multilingue, sino una herramienta de postprocesado para pipelines de transcripcion en hindi que necesiten preservar la fidelidad verbatim.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino con LoRA en encoder y entrenamiento completo del decoder |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder orientado a reconocimiento automatico del habla. Sobre esa base, el autor aplica un esquema hibrido de ajuste: el encoder se adapta con LoRA de rango 32 y alpha 64, con learning rate 2e-4, y las matrices resultantes se fusionan en los pesos finales, de modo que en inferencia no se requiere cargar adaptadores separados. El decoder, en cambio, se entrena de forma completa con learning rate 1e-5, incluyendo los embeddings de tokens, lo que permite al modelo aprender a generar el vocabulario de muletillas y disfluencias del hindi.

El entrenamiento se prolonga durante 6 epocas, seleccionando la epoca 5 como mejor modelo segun el WER de validacion. Se aplica un sobremuestreo de 3x a los clips con tres o menos palabras limpias, una decision coherente con la tarea: los segmentos cortos son los mas propensos a que las disfluencias queden diluidas y necesitan mas senal de entrenamiento. No se documentan en la model card el numero total de tokens de audio, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; el entrenamiento se limita a los datos de la competicion DLP 26T3 NPPE-2. La innovacion principal no es arquitectonica sino de planteamiento: usar la transcripcion limpia como prompt para condicionar la generacion verbatim.

## Capacidades

- Restauracion de disfluencias en hindi: inserta muletillas (हम्म, उम्म, अह) en una transcripcion limpia dada, produciendo la version verbatim.
- Generacion condicionada por prompt: requiere que se le pase la transcripcion limpia como prompt de Whisper junto al audio.
- Reconocimiento automatico del habla en hindi como capacidad subyacente del modelo base.
- Ajuste especifico a clips cortos gracias al sobremuestreo de segmentos de tres palabras o menos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio mas alla del propio ASR.
- Capacidad multilingue limitada al hindi; el resto de idiomas del modelo base no se ha preservado de forma explicita.

## Casos de uso

- Postprocesado de transcripciones en hindi para subtitulado verbatim: dado el audio y la transcripcion limpia generada por un ASR previo, el modelo inserta las muletillas y vacilaciones reales, util para subtitulos que deban reflejar el habla original.
- Investigacion linguistica y analisis del discurso: permite estudiar la frecuencia y distribucion de disfluencias en corpus de habla hindi sin anotacion manual, ya que el modelo las restaura de forma automatica a partir de la transcripcion limpia.
- Entrenamiento de correctores de estilo oral: las salidas verbatim sirven como datos de referencia para modelos que deban normalizar habla espontanea en hindi.
- Evaluacion de sistemas ASR: comparar la transcripcion limpia con la version verbatim restaurada ayuda a medir cuanto elimina un ASR comercial del habla real.
- Generacion de datos sinteticos de habla disfluente: las transcripciones verbatim pueden emplearse para construir corpus de entrenamiento de otros modelos de ASR en hindi.
- Participacion en la competicion DLP 26T3 NPPE-2: el modelo esta disenado especificamente para esa tarea y sus metricas de evaluacion, por lo que es directamente reutilizable en ese contexto.
- Prototipado de asistentes de transcripcion para entornos clinicos o judiciales en hindi, donde la fidelidad literal de la declaracion es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que la epoca 5 fue la mejor por WER de validacion, pero no proporciona el valor numerico ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos, mas memoria para activaciones y cache de atencion; en la practica, unos 3-4 GB en fp16 para audio de duracion tipica.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 0,8-1 GB; en 4 bits, a unos 0,4-0,5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o baja latencia, A100 o H100.
- Cabe holgadamente en GPU consumer, incluidas GPUs de portatil con 6-8 GB de VRAM.
- Opciones de despliegue: transformers con `WhisperForConditionalGeneration.from_pretrained`, y servidores compatibles con Whisper como vLLM (soporte ASR), TGI o Faster-Whisper si se convierte el modelo; llama.cpp y Ollama no soportan Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles; dependeran de la duracion del audio y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-hi-disfluency-hybrid | 808,9 M | no disponible | hindi | MIT | Hugging Face (28 descargas) |
| openai/whisper-large-v3-turbo | 809 M | ventana de 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face, ampliamente desplegado |
| openai/whisper-large-v3 | 1.550 M | ventana de 30 s por segmento | multilingue (99 idiomas) | MIT | Hugging Face |
| whisper-small | 244 M | ventana de 30 s por segmento | multilingue | MIT | Hugging Face |

La comparacion directa con el modelo base es la mas relevante: whisper-large-v3-turbo transcribe audio en hindi de forma generalista, mientras que este ajuste asume que ya se dispone de la transcripcion limpia y se limita a restaurar disfluencias. Frente a whisper-large-v3, el modelo ajustado tiene la mitad de parametros y una tarea mucho mas estrecha.

## Limitaciones y advertencias

- El modelo no transcribe de forma autonoma en el sentido habitual: necesita la transcripcion limpia como prompt; sin ella, su comportamiento no esta documentado.
- Entrenado exclusivamente con los datos de la competicion DLP 26T3 NPPE-2, por lo que puede generalizar mal fuera de ese dominio (acentos, registros o canales de audio distintos).
- Solo soporta hindi; el multilingüismo del modelo base no se ha preservado de forma explicita.
- Riesgo de alucinacion de muletillas: al estar entrenado para insertar disfluencias, puede anadir elementos que no aparecen en el audio real.
- Sesgos conocidos: no documentados en la model card; al derivar de Whisper, hereda los sesgos del corpus de entrenamiento original.
- Licencia MIT, que permite uso comercial, pero sin garantias del autor y sin documentacion sobre el dataset de entrenamiento ni sus condiciones de uso.
- Sin benchmarks publicados ni evaluacion independiente; solo 28 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por la comunidad.
- No se documentan variantes cuantizadas ni soporte en frameworks de inferencia de alto rendimiento, lo que puede limitar el despliegue en produccion.
- Fecha de creacion y actualizacion en 2026, posterior a la mayoria de modelos de referencia; conviene verificar la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamgupta06/whisper-turbo-hi-disfluency-hybrid
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
