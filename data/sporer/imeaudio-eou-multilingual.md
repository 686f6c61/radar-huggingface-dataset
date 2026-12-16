# Sporer/imeaudio-eou-multilingual

## Resumen

ImeAudio EOU multilingual es un clasificador de texto ligero que determina si un segmento transcrito de voz "suena terminado" o fue cortado a mitad de frase. Lo desarrolla el autor Sporer como componente del método de entrada por voz ImeAudio: cuando la detección de actividad vocal (VAD) parte una frase en una pausa, el segmento juzgado inacabado se retiene y se vuelve a reconocer junto con el audio del segmento siguiente.

El modelo se construye sobre `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, un transformer multilingüe de 6 capas y dimensión oculta 384, con cabeza de clasificación de secuencia de 2 etiquetas (índice 1 = terminado). Se distribuye como ONNX en float32 de 112 MB, con la tabla de embeddings podada a los 44k tokens que aparecen en texto en chino, inglés, hindi y nepalí. La cuantización dinámica a int8 se descartó porque alteraba demasiadas decisiones en el umbral operativo.

Su relevancia práctica es que resuelve un problema concreto de los sistemas de dictado y de agentes de voz: decidir si conviene cerrar el turno o esperar más audio, con un coste de unos 7 ms por segmento en un solo hilo de CPU y sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLMv2 multilingüe (destilado de XLM-R Large), 6 capas, dimensión oculta 384, clasificación de secuencia con 2 etiquetas |
| Parametros totales | no disponible (repo de 0,1 GB; ONNX float32 de 112 MB con embeddings podados a 44k tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (si excede, se conservan los últimos 62 tokens) |
| Tipos de cuantizacion | Solo float32; la cuantización dinámica int8 se probó y se descartó por degradar las decisiones en el umbral |
| Idiomas soportados | chino (zh), inglés (en), hindi (hi), nepalí (ne); otros idiomas funcionan pero no están evaluados |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) más `vocab.tsv` con el vocabulario SentencePiece de XLM-R |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia basado en MiniLMv2 multilingüe, destilado de XLM-R Large, con 6 capas y dimensión oculta 384. La entrada son `input_ids` y `attention_mask` (int64, `[batch, seq]`) y la salida son `logits` (`[batch, 2]`), donde el índice 1 corresponde a "terminado". El vocabulario es el SentencePiece Unigram de XLM-R, pero la tabla de embeddings está podada a los 44k tokens presentes en texto en zh, en, hi y ne; las piezas eliminadas se mapean a `<unk>` (id 3).

El entrenamiento usa oraciones completas como positivos y truncamientos aleatorios como negativos. Las fuentes son Wikipedia (zh, en, hi, ne; CC BY-SA 4.0), Tatoeba (zh, en, hi; CC BY 2.0 FR), diálogos de Taskmaster-1 (en; CC BY 4.0), transcripciones de IndicVoices de AI4Bharat (hi, ne; CC BY 4.0), etiquetas de `adimyth/indic-smart-turn-data` (hi; CC BY 4.0), clips de IndicVoices en nepalí etiquetados como terminados o inacabados por un modelo de audio (Gemini) usado como profesor, y una pequeña cantidad de texto privado de dictado en chino del autor que no se publica. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

El preprocesado es parte del contrato del modelo: normalización NFKC, eliminación de toda puntuación Unicode (categoría `P*`), colapso de espacios y minúsculas cuando el texto no contiene caracteres Han o Devanagari. Después se tokeniza con el algoritmo Unigram de XLM-R sobre `vocab.tsv` (prefijo `▁` por palabra, segmentación de Viterbi), se añaden `<s>` (0) y `</s>` (2) y, si la secuencia supera 64 tokens, se conservan los últimos 62 porque importa el final del segmento. La decisión operativa es `p_finished = softmax(logits)[1]`, reteniendo el segmento cuando `p_finished < 0,3`. El texto vacío tras normalizar se trata como terminado sin ejecutar el modelo.

## Capacidades

- Clasificación binaria de fin de turno (end-of-utterance) sobre texto transcrito: terminado frente a cortado a mitad de frase.
- Detección de truncamientos en segmentos producidos por VAD en sistemas de dictado y de voz.
- Funcionamiento multilingüe en chino, inglés, hindi y nepalí, con vocabulario compartido XLM-R podado.
- Inferencia en CPU muy rápida (aproximadamente 7 ms por segmento en un hilo), adecuada para bucles en tiempo real.
- Integración sencilla como paso previo a un ASR: retener el segmento y volver a reconocerlo junto con el siguiente.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio; es exclusivamente un clasificador de texto.

## Casos de uso

- Dictado por voz en tiempo real: el modelo decide si un segmento emitido por el VAD debe cerrarse o retenerse; con `p_finished < 0,3` se reenvía el audio junto con el segmento siguiente, reduciendo frases partidas por pausas naturales.
- Asistentes de voz y agentes conversacionales: como señal de fin de turno antes de invocar el LLM, evitando responder a medias frases y mejorando la latencia percibida al no esperar silencios largos.
- Subtitulado y transcripción de reuniones: en flujos tipo AMI, el clasificador filtra cortes de VAD incorrectos antes de consolidar la transcripción final.
- Sistemas de atención al cliente con entrada de voz: permite segmentar intervenciones multi-frase del usuario sin depender solo de umbrales de silencio.
- Pipelines de ASR en producción con presupuesto de CPU: al ser ONNX float32 de 112 MB y ~7 ms por segmento, puede ejecutarse en el mismo servidor que el reconocedor sin GPU dedicada.
- Investigación en turn-taking: como línea base textual para comparar con modelos multimodales en benchmarks de fin de turno, dado su AUC medido en varios conjuntos.
- Aplicaciones de accesibilidad y entrada de texto en dispositivos: el tamaño reducido y la licencia MIT facilitan su inclusión en clientes de escritorio o móviles con presupuesto de memoria limitado.

## Benchmarks y rendimiento

Umbral 0,3. "Caught" = segmentos inacabados detectados; "false" = segmentos terminados retenidos por error.

| Conjunto | Resultado |
|---|---|
| Nepalí, IndicVoices, hablantes reservados, etiquetas de audio de Gemini (n=316) | AUC 0,940; caught 137/177, false 6/139 |
| Nepalí, IndicVoices, cortes de VAD etiquetados a mano (n=92) | caught 21/29, false 4/63 |
| Hindi, adimyth/indic-smart-turn-data dev+test (n=817) | AUC 0,834 |
| Hindi, IndicVoices, cortes de VAD etiquetados a mano (n=94) | caught 22/27, false 7/67 |
| Inglés, cortes de VAD de reuniones AMI (n=97) | caught 9/11, false 8/86 |
| Chino, cortes de VAD de dictado real (n=123) | caught 22/32, false 15/91 |

En `livekit/eot-bench` (si el hablante sigue hablando tras una pausa), un modelo solo de texto es débil: AUC de aproximadamente 0,65 para zh y en. Ese benchmark etiqueta la intención de continuar, que a menudo no es visible en las palabras.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es ONNX float32 de 112 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente (aproximadamente 7 ms por segmento en un hilo).
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos de gama baja, por su tamaño y su dependencia exclusiva de CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se publican pesos en GGUF, safetensors ni formatos para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: unos 7 ms por segmento en un hilo de CPU según la model card; el throughput escala con el número de hilos y el tamaño de lote, aunque no se publican cifras concretas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia estructural, el modelo base `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large` comparte arquitectura (6 capas, 384 de dimensión oculta) y licencia MIT, pero es un modelo de embeddings de propósito general, no un clasificador de fin de turno. El conjunto `adimyth/indic-smart-turn-data` se usa como fuente de etiquetas para hindi, pero no se dispone de sus métricas como modelo comparable. Los benchmarks de `livekit/eot-bench` se mencionan como referencia de evaluación, sin resultados de otros sistemas en la información proporcionada.

## Limitaciones y advertencias

- Solo lee texto: no percibe la entonación, de modo que respuestas cortas como "okay" se juzgan únicamente por su formulación.
- Los errores de reconocimiento en la transcripción reducen la precisión del clasificador.
- No está evaluado fuera de zh, en, hi y ne; en otros idiomas funciona pero sin garantías de rendimiento.
- En tareas de intención de continuar (tipo `livekit/eot-bench`) el rendimiento es débil (AUC ~0,65 en zh/en), porque la intención no suele ser visible en el texto.
- El umbral operativo (0,3) está calibrado para el caso de uso de ImeAudio; otros dominios pueden requerir recalibración.
- La cuantización int8 no está soportada de forma fiable: se probó y degradaba las decisiones en el umbral.
- La ventana de 64 tokens obliga a truncar por el principio; segmentos muy largos pierden contexto inicial.
- El preprocesado (NFKC, eliminación de puntuación, minúsculas condicionales, tokenización Unigram con `vocab.tsv`) debe replicarse exactamente; desviarse de él altera las predicciones.
- Licencia MIT: permite uso comercial, pero el modelo base y el vocabulario XLM-R son de Microsoft (MIT) y los datos de entrenamiento tienen atribuciones propias (CC BY-SA 4.0, CC BY 2.0 FR, CC BY 4.0) que conviene respetar.
- Parte del entrenamiento usa etiquetas generadas por un modelo de audio (Gemini) como profesor en nepalí, lo que puede introducir sesgos del profesor.
- El texto privado de dictado en chino usado en el entrenamiento no se publica, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/Sporer/imeaudio-eou-multilingual
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Repositorio de Microsoft Unilm (MiniLMv2): https://github.com/microsoft/unilm
- Benchmark de fin de turno: https://huggingface.co/datasets/livekit/eot-bench
- Datos de smart-turn en hindi: https://huggingface.co/datasets/adimyth/indic-smart-turn-data
- IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
