# Trelis/duplex-1-200m

## Resumen

duplex-1-200m es un modelo de voz a voz (speech-to-speech) full-duplex de pequeno tamano desarrollado por Trelis, entrenado desde pesos aleatorios sobre conversaciones habladas en ingles. Su particularidad es que modela simultaneamente los dos canales de una conversacion (cada hablante en su propia pista), de modo que puede generar los turnos de ambos interlocutores a la vez, algo que los pipelines clasicos de ASR + LLM + TTS no hacen de forma nativa. Con 225.455.616 parametros (aproximadamente 225 millones), se posiciona como una pieza de investigacion ligera y facil de iterar.

El modelo trabaja sobre tokens de audio del codec Mimi (24 kHz), no sobre texto, y se distribuye en safetensors con licencia Apache 2.0. El repositorio ocupa unos 0,9 GB, lo que lo hace muy manejable en hardware modesto. Segun el propio autor, es un checkpoint de investigacion y no un asistente utilizable: en su benchmark, el habla generada contiene aproximadamente dos tercios de las palabras confirmadas por minuto de una conversacion real.

Su relevancia actual radica en que explora el paradigma full-duplex, la capacidad de escuchar y hablar a la vez con turnos solapados, que es la direccion hacia la que se mueven los asistentes de voz conversacionales de baja latencia. Al ser pequeno y de licencia permisiva, sirve como banco de pruebas para tecnicas de modelado de dialogo hablado, decodificacion de tokens de codec y evaluacion de naturalidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de voz a voz full-duplex sobre tokens del codec Mimi) |
| Parametros totales | 225.455.616 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones ocultas ni mecanismo de atencion). Lo que si se sabe es que el modelo opera en el espacio de tokens de audio del codec Mimi a 24 kHz y que es full-duplex: procesa y genera dos pistas de hablante en paralelo, lo que permite modelar solapamientos y turnos simultaneos. El modelo se entreno desde pesos aleatorios, es decir, sin inicializacion a partir de un modelo de lenguaje preentrenado.

El entrenamiento uso tres datasets propios en formato Mimi v2: `Trelis/duplex-pre-training-yodas3-mimi-v2`, `Trelis/duplex-pre-training-podcasts-mimi-v2` y `Trelis/duplex-conversational-podcasts-mimi-v2`. No se especifican en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La evaluacion se realizo sobre podcasts conversacionales reservados (14 fragmentos) y sobre el test split del dataset AppTek Call-Center Dialogues (58 llamadas), con ventanas de 30 segundos y cada hablante en su canal.

## Capacidades

- Generacion de voz a voz full-duplex: produce audio de ambos hablantes de forma simultanea a partir de una apertura de audio real.
- Continuacion de conversaciones: dado un fragmento inicial de 10 segundos, genera 20 segundos de continuacion coherente con el contexto.
- Modelado de dialogos con solapamiento de turnos, incluyendo conversaciones de podcast y llamadas de centro de atencion.
- Trabajo directo sobre tokens de codec Mimi, sin etapa intermedia de texto.
- Capacidad multilingue limitada al ingles (variedades en-GB, en-AU y en-US presentes en los datos de evaluacion).
- No dispone de tool calling, function calling, agentes, vision, audio de entrada distinto del codec Mimi ni modo de razonamiento explicito, segun la informacion disponible.

## Casos de uso

- Investigacion en modelado de dialogo hablado full-duplex: sirve como base pequena y reproducible para experimentar con generacion simultanea de dos hablantes y medir naturalidad de turnos solapados.
- Prototipado de asistentes de voz de baja latencia: al operar directamente sobre tokens de audio y generar ambos canales, permite explorar arquitecturas sin pipeline ASR-LLM-TTS.
- Generacion de datos sinteticos de conversacion: puede producir continuaciones de dialogos para aumentar datasets de entrenamiento de otros sistemas de voz, siempre con revision humana por su tasa de palabras inferior a la real.
- Evaluacion de codecs neuronales: al usar Mimi como representacion, es un banco de pruebas para estudiar como afecta el codec a la inteligibilidad y naturalidad del habla generada.
- Analisis de conversaciones de centro de atencion: entrenado y evaluado parcialmente en ese dominio, puede usarse para simular llamadas de atencion al cliente en investigacion.
- Benchmarking de metricas de habla conversacional: util para comparar metricas objetivas (palabras por minuto, solapamiento, coherencia de turnos) contra grabaciones reales.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks numericos al uso (MMLU, HumanEval, GSM8K, etc.), sino una evaluacion cualitativa mediante muestras de audio en podcasts reservados y en el test set de AppTek Call-Center Dialogues. El unico dato cuantitativo aportado es que el habla generada contiene aproximadamente dos tercios de las palabras confirmadas por minuto de una conversacion real. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 225 millones de parametros, los pesos en fp32 ocupan unos 0,9 GB; en fp16 o bf16, alrededor de 0,45 GB, mas el coste del decodificador Mimi y del estado de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede alojar el modelo con holgura. Para lotes grandes o experimentos paralelos, A100 o H100 no son necesarias pero aceleran la iteracion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: al no ser un modelo de texto, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI de forma estandar; el despliegue requiere el codigo de inferencia especifico del autor junto con el decodificador Mimi.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duplex-1-200m (Trelis) | 225 M | no disponible | Voz a voz full-duplex sobre Mimi | Apache 2.0 | Hugging Face |
| duplex-0 (Trelis) | no disponible | no disponible | Voz a voz full-duplex, version anterior | no disponible | Hugging Face |
| Modelos speech-to-speech de gran escala (p. ej. familia Moshi o similares) | no disponible | no disponible | Voz a voz full-duplex | varian | no disponible en la informacion |

La informacion proporcionada solo permite comparar con duplex-0, el checkpoint anterior del mismo autor, que segun la model card queda por detras de duplex-1 en las muestras de audio presentadas. Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion y no un asistente utilizable en produccion; el propio autor lo advierte.
- El habla generada rinde aproximadamente dos tercios de las palabras confirmadas por minuto de una conversacion real, por lo que la densidad de contenido es baja.
- Solo soporta ingles; no hay evidencia de capacidad multilingue.
- Riesgo de alucinacion y de contenido incoherente en continuaciones largas, dado el caracter generativo sobre tokens de audio.
- No se documentan sesgos especificos, pero al entrenarse en podcasts y llamadas de centro de atencion puede heredar sesgos de esos dominios y acentos.
- No hay informacion sobre cuantizacion ni sobre el impacto de reducir precision en la calidad del audio generado.
- La licencia Apache 2.0 permite uso comercial, pero la falta de garantias de calidad desaconseja su uso directo en producto sin evaluacion adicional.
- No dispone de tool calling, agentes ni integracion con pipelines de texto, lo que limita su encaje en arquitecturas de asistente convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/duplex-1-200m
- Modelo anterior duplex-0: https://huggingface.co/Trelis/duplex-0
- Dataset de preentrenamiento Yodas3 en Mimi v2: https://huggingface.co/datasets/Trelis/duplex-pre-training-yodas3-mimi-v2
- Dataset de preentrenamiento de podcasts en Mimi v2: https://huggingface.co/datasets/Trelis/duplex-pre-training-podcasts-mimi-v2
- Dataset de podcasts conversacionales en Mimi v2: https://huggingface.co/datasets/Trelis/duplex-conversational-podcasts-mimi-v2
- Dataset AppTek Call-Center Dialogues: https://huggingface.co/datasets/apptek-com/apptek_callcenter_dialogues
