# prathamgupta06/whisper-large-v3-hi-disfluency

## Resumen

whisper-large-v3-hi-disfluency es un ajuste fino del modelo de reconocimiento automatico del habla openai/whisper-large-v3, publicado por el usuario prathamgupta06 en Hugging Face. El modelo resuelve una tarea muy concreta: la transcripcion literal (verbatim) de habla en hindi conservando las muletillas y disfluencias propias del habla espontanea, como हम्म, उम्म o अह, que los sistemas ASR convencionales suelen eliminar o normalizar. Se enmarca en el contexto de la competicion DLP 26T3 NPPE-2.

Tecnicamente es un transformer encoder-decoder de tipo Whisper con 1.543.490.560 parametros (aproximadamente 1,54 mil millones), ajustado mediante LoRA con rango 32 cuyas matrices se fusionaron posteriormente en los pesos finales. El resultado se distribuye en formato safetensors con un tamano de repositorio de 3,1 GB y licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia es acotada pero clara: cubre un nicho (ASR verbatim en hindi con preservacion de disfluencias) poco atendido por los modelos generalistas, que tienden a producir transcripciones limpias. El modelo esta entrenado exclusivamente con los datos de entrenamiento de la competicion, lo que limita su generalizacion pero lo hace reproducible y adecuado como base para tareas de anotacion linguistica o investigacion sobre habla espontanea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es convertible a GGUF/INT8/INT4 con herramientas externas |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper large-v3 de OpenAI, un transformer encoder-decoder disenado para ASR multilingue que procesa espectrogramas mel de audio en ventanas de 30 segundos. Sobre esa base se aplico un ajuste fino con LoRA de rango 32, y las matrices de adaptacion se fusionaron en los pesos del modelo, de modo que la inferencia se realiza con el modelo completo sin adaptadores separados. La carga se hace con `WhisperForConditionalGeneration.from_pretrained`.

El entrenamiento se realizo unicamente con los datos de entrenamiento de la competicion DLP 26T3 NPPE-2, orientados a la tarea de restauracion de disfluencias en hindi: transcribir el habla literalmente conservando rellenos como हम्म, उम्म y अह. No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se especifican innovaciones de decodificacion adicionales.

## Capacidades

- Reconocimiento automatico del habla en hindi con salida verbatim.
- Preservacion explicita de muletillas y disfluencias del habla espontanea (हम्म, उम्म, अह).
- Transcripcion de audio de hasta 30 segundos por ventana, segun la arquitectura Whisper.
- Carga directa mediante la API de Transformers con `WhisperForConditionalGeneration`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al hindi segun la model card.
- No se documentan modos especiales (thinking, vision, audio adicional) mas alla del propio ASR.

## Casos de uso

- Anotacion linguistica de corpus de habla espontanea: el modelo permite obtener transcripciones literales que conservan las disfluencias, utiles para estudios de fonetica, psicolinguistica y analisis del discurso oral en hindi.
- Investigacion sobre reconocimiento de habla espontanea: sirve como linea base especializada para comparar sistemas ASR que normalizan frente a los que preservan el habla real, gracias a su ajuste especifico en la tarea.
- Generacion de subtitulos para entrevistas o testimonios: en contextos donde la fidelidad literal es importante (transcripcion judicial, periodismo, historia oral), el modelo mantiene las vacilaciones del hablante en lugar de limpiarlas.
- Entrenamiento de sistemas de deteccion de disfluencias: las salidas del modelo pueden usarse como pseudoetiquetas para construir clasificadores de muletillas y pausas en hindi.
- Prototipado rapido en investigacion: con 1,54 mil millones de parametros y licencia MIT, puede desplegarse en entornos academicos sin coste de licencia y modificarse libremente.
- Evaluacion comparativa de modelos ASR en hindi: al estar ajustado solo con datos de una competicion concreta, resulta util como referencia controlada en experimentos de reproducibilidad.
- Sistemas de transcripcion asistida para hablantes de hindi: integrable en pipelines de Transformers para generar borradores que un humano revisa, manteniendo la informacion de las vacilaciones cuando sea relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, mas memoria de activaciones; en la practica se recomienda al menos 6-8 GB de VRAM para audio de 30 segundos.
- En cuantizacion INT8 se puede reducir el uso a unos 1,6-2 GB de pesos; en INT4, a menos de 1 GB, aunque la model card no documenta cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para procesamiento por lotes de alto rendimiento; RTX 4090, RTX 3090 o RTX 4080 para uso individual con holgura.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en FP16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: Transformers (via `WhisperForConditionalGeneration`), vLLM no aplica de forma nativa a Whisper, llama.cpp/whisper.cpp requiere conversion a GGUF, y Ollama no soporta Whisper de forma estandar. Tambien es posible servir con FastAPI o Gradio alrededor de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-hi-disfluency | 1.543.490.560 | 30 s por ventana | hindi | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 millones aprox. | 30 s por ventana | multilingue (99 idiomas) | MIT | Hugging Face, ampliamente desplegado |
| whisper-large-v3-turbo | 809 millones aprox. | 30 s por ventana | multilingue | MIT | Hugging Face |
| Modelos ASR especificos para hindi (p. ej. AI4Bharat IndicWhisper) | variable | variable | hindi y otras lenguas indias | variable | Hugging Face |

La comparativa se limita a caracteristicas estructurales: no hay datos de benchmarks publicados para este ajuste fino, por lo que no es posible comparar rendimiento numerico con las alternativas. Frente a whisper-large-v3, la diferencia clave es la especializacion en salida verbatim con disfluencias en hindi; frente a whisper-large-v3-turbo, este modelo prioriza la fidelidad en la tarea sobre la eficiencia.

## Limitaciones y advertencias

- Entrenado solo con los datos de la competicion DLP 26T3 NPPE-2, lo que puede provocar un ajuste excesivo a ese dominio y peor generalizacion a otros registros de audio en hindi.
- El modelo esta limitado al hindi; no se documenta soporte para otros idiomas ni para code-switching hindi-ingles, frecuente en habla real.
- Riesgo de alucinacion propio de los modelos Whisper, especialmente en segmentos de silencio o audio con ruido.
- No se han publicado evaluaciones cuantitativas (WER, tasa de preservacion de disfluencias) que permitan estimar su calidad real.
- La licencia MIT permite uso comercial, pero el modelo base whisper-large-v3 tambien es MIT, por lo que no hay restricciones adicionales conocidas; conviene verificar la procedencia de los datos de entrenamiento de la competicion.
- Con solo 26 descargas y 0 likes en el momento de la consulta, no existe validacion comunitaria ni soporte documentado.
- No se detallan sesgos conocidos; al entrenarse en un corpus acotado de hindi, puede reflejar los sesgos dialectales y de genero de ese dataset.
- La ventana de audio de 30 segundos exige segmentacion previa para grabaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamgupta06/whisper-large-v3-hi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Transformers (Whisper): https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio whisper.cpp (para conversion a GGUF): https://github.com/ggerganov/whisper.cpp
- No se han encontrado enlaces adicionales (blog, demo o repositorio del autor) en la informacion disponible.
