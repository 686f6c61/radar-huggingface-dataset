# ysmeta/EVE-TTS-1.0-Counsel-Ref

## Resumen

EVE-TTS-1.0-Counsel-Ref es un modelo de síntesis de voz (text-to-speech) en coreano, especializado en el dominio de atención al cliente y centros de llamadas. Lo desarrolla el usuario ysmeta como un ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, un transformer de aproximadamente 1.700 millones de parámetros de la familia Qwen3-TTS con una frecuencia de muestreo de tokens de audio de 12 Hz. Con 1.928.677.440 parámetros reales en safetensors, el modelo está entrenado sobre el corpus de voz de consultoría «상담 음성» del repositorio AI Hub surcoreano.

La particularidad de esta variante «Ref» frente al checkpoint original EVE-TTS-1.0-Counsel es que recupera los 76 tensores del codificador de hablante (speaker encoder) del modelo base y activa `tts_model_type = base`, lo que rehabilita el clonado de voz mediante un clip de referencia. Así, el modelo combina la entrega conversacional de asesoramiento que aprendió en el ajuste fino con la posibilidad de elegir el estilo de una línea (pregunta, explicación, disculpa) pasando una grabación de referencia en ese registro.

Es relevante porque aborda un caso de uso muy concreto —voz sintética para atención al cliente en coreano con control de estilo por referencia— y porque documenta con honestidad sus límites: alrededor del 57 % de naturalidad en líneas informativas y solo el 18 % en líneas emocionales. El modelo se distribuye con licencia Apache 2.0 con términos adicionales de datos de AI Hub y solo soporta coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de text-to-speech Qwen3-TTS (tokens de audio a 12 Hz) con codificador de hablante |
| Parametros totales | 1.928.677.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 con términos de datos de AI Hub (`apache-2.0-with-aihub-data-terms`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-TTS-12Hz-1.7B-Base, un sistema de síntesis de voz que opera sobre tokens de audio a 12 Hz. La variante «Ref» no añade entrenamiento nuevo: parte de los pesos de EVE-TTS-1.0-Counsel (10 épocas de ajuste fino) y copia de vuelta los 76 tensores `speaker_encoder.*` desde el modelo base Qwen, fijando `tts_model_type` a `base`. Esto rehabilita el mecanismo de clonado de voz por referencia sobre los pesos ya ajustados.

El ajuste fino se realizó sobre el corpus de voz de consultoría «상담 음성» de AI Hub, financiado por el Ministerio de Ciencia y TIC de Corea del Sur a través de NIA. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación destacable es el control de estilo por referencia: el usuario elige el registro de cada línea pasando un clip de audio en ese estilo, mientras el «talker» ajustado mantiene la entrega de asesoramiento aprendida.

## Capacidades

- Síntesis de voz en coreano a partir de texto, con salida de audio WAV.
- Clonado de voz por referencia: acepta un clip de audio de referencia y un texto de referencia para definir timbre y estilo.
- Control de estilo por situación: preguntas, explicaciones, resúmenes, peticiones, disculpas, saludos, despedidas y líneas empáticas.
- Mantenimiento de la identidad de voz: similitud coseno de embeddings de hablante de 0,98–0,99 respecto a la voz objetivo.
- Uso de clips sintetizados por el propio modelo como referencia, sin necesidad de almacenar grabaciones originales.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada general ni modo de razonamiento.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera respuestas habladas en coreano con la entrega de asesoramiento aprendida, adecuado para flujos de consulta de facturación, plazos de pago o estado de solicitudes.
- Avisos y recordatorios de pago: con un clip de referencia en registro de pregunta o explicación, se generan mensajes claros del tipo «¿ha comprobado la fecha de pago de este mes?», que es justo el ejemplo documentado en la model card.
- Gestión de colas y mensajes en espera: la latencia de 175 ms hasta reproducción continua y el rendimiento de 10× tiempo real en un H200 permiten generar avisos en streaming dentro de una llamada.
- Formación de agentes humanos: se pueden sintetizar diálogos de ejemplo en distintos registros (explicación, disculpa, resumen) para material de entrenamiento, usando clips de referencia sintetizados por el propio modelo.
- Pruebas de concepto de voz de marca: al aceptar referencias sintéticas, un servicio puede definir un estilo de voz sin depender de grabaciones originales ni de consentimientos adicionales de locutores.
- Prototipado de asistentes de voz en coreano: el modelo sirve para validar la experiencia conversacional antes de invertir en un sistema de producción, dado su tamaño moderado (1,9 000 millones de parámetros) y su despliegue con vLLM-Omni.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS. La model card incluye una evaluación interna a pequeña escala con 154 muestras juzgadas por un oyente:

| Situación | Muestras naturales |
|---|---|
| Preguntas | 13 / 18 |
| Explicaciones | 10 / 18 |
| Resúmenes | 10 / 18 |
| Peticiones | 8 / 18 |
| Disculpas | 7 / 18 |
| Saludos | 4 / 18 |
| Despedidas | 3 / 18 |
| Empatía | 1 / 28 |

En conjunto, aproximadamente el 57 % de naturalidad en entrega informativa y el 18 % en líneas emocionales. Además, usar clips sintetizados por el modelo como referencia funcionó igual de bien que grabaciones originales (9/28 frente a 8/28 naturales). En rendimiento de inferencia, medido en una H200 con vLLM-Omni 0.32: un stream a 10× tiempo real (175 ms hasta reproducción continua) y tres streams concurrentes a 7,5× tiempo real cada uno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,9 000 millones de parámetros en bfloat16 se estiman del orden de 4 GB de pesos, más overhead de activaciones y del codificador de hablante.
- GPU recomendadas: H200 para el rendimiento documentado (10× tiempo real); A100 y H100 son alternativas razonables por capacidad.
- Cabe en GPU de consumo: probable en tarjetas con 8–12 GB o más (RTX 4070/4080/4090), aunque no se documenta oficialmente.
- Opciones de despliegue: vLLM-Omni 0.32 (documentado), con la librería `qwen_tts` para uso directo en Python.
- Latencia y throughput: 175 ms hasta reproducción continua en un stream; 10× tiempo real con un stream y 7,5× con tres concurrentes en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonado de voz | Licencia | Contexto |
|---|---|---|---|---|---|
| EVE-TTS-1.0-Counsel-Ref | 1,93 000 M | Coreano | Sí (referencia) | Apache 2.0 + términos AI Hub | No disponible |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | ~1,7 000 M | Multilingüe | Sí (base) | No disponible | No disponible |
| EVE-TTS-1.0-Counsel | ~1,93 000 M | Coreano | No (hablante fijo) | Apache 2.0 + términos AI Hub | No disponible |

La comparación con alternativas de otros proveedores (por ejemplo, sistemas TTS comerciales o de código abierto multilingües) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Las líneas emocionales son el punto débil: solo 1 de 28 muestras de empatía se juzgaron naturales (18 %), frente al 57 % en entrega informativa.
- Solo soporta coreano; no se documentan otros idiomas.
- La voz pertenece a una persona real (una colaboradora de AI Hub); deben comprobarse los términos vigentes de AI Hub/NIA antes de usarla en un servicio comercial.
- Los datos de AI Hub no pueden sacarse del país ni entregarse a terceros; el repositorio solo contiene pesos, no grabaciones ni transcripciones.
- Obligación legal: en Corea del Sur, la Ley Básica de IA (en vigor desde enero de 2026) exige informar a quien llama de que habla con una voz de IA.
- Prohibido su uso para suplantar personas, phishing de voz o engañar a los interlocutores.
- Riesgo de alucinación acústica y de artefactos en la prosodia no cuantificado fuera de la evaluación interna de 154 muestras.
- La licencia combina Apache 2.0 con términos de datos de AI Hub, lo que puede condicionar el uso comercial según la interpretación de dichos términos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ysmeta/EVE-TTS-1.0-Counsel-Ref)
- [Checkpoint original EVE-TTS-1.0-Counsel](https://huggingface.co/ysmeta/EVE-TTS-1.0-Counsel)
- [Modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- [AI Hub (datos de entrenamiento)](https://aihub.or.kr)
