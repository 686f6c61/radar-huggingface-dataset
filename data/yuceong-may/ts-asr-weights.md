# YuCeong-May/TS-ASR-weights

## Resumen

WakeCue-ASR es un framework de reconocimiento automático de voz (ASR) orientado a un hablante objetivo, desarrollado por YuCeong-May. Se presenta como un modelo de tipo speech-LLM que, a partir de una palabra de activación (wake word) proporcionada como pista textual, transcribe únicamente al hablante que la pronuncia e ignora al resto. Si la pista no aparece en el audio o la dice otro hablante, el modelo devuelve una etiqueta de rechazo. El modelo está publicado en Hugging Face bajo el identificador `YuCeong-May/TS-ASR-weights`.

La arquitectura combina un codificador de pista textual, un codificador acústico basado en Conformer condicionado por atención cruzada y un decodificador LLM Qwen2.5-0.5B con adaptación LoRA. El conjunto de pesos ocupa 1,6 GB en un único fichero `model.pt` que incluye los pesos base de Qwen2.5-0.5B. El modelo está pensado para chino mandarín, audio a 16 kHz y ventanas de hasta 20 segundos.

Su relevancia radica en que elimina la necesidad de enrolamiento de hablante, de un módulo de huella de voz o de delimitación manual de la palabra de activación, lo que simplifica el despliegue en escenarios de interacción humano-máquina con ruido y solapamiento de hablantes. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speech-LLM híbrida: CueEncoder (Transformer) + AcousticEncoder (Conformer con atención cruzada a la pista) + proyector + decodificador Qwen2.5-0.5B con LoRA |
| Parámetros totales | 494 M base (Qwen2.5-0.5B) + 45 M LoRA + 7,5 M CueEncoder + 27,5 M AcousticEncoder + 3,6 M proyector + 2,2 M cabeza CTC + 1,8 M cabeza de hablante |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio recomendado de hasta 20 segundos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch), 1,6 GB, SHA-256 `870aef70a8a8c2b292b3eb959ea4a0907edc751848729070aea04465b449fcf5` |

## Arquitectura y entrenamiento

El front end utiliza características kaldi fbank de 80 dimensiones, ventana de 25 ms y desplazamiento de 10 ms, con submuestreo convolucional 4x que reduce la secuencia a 25 Hz. El CueEncoder convierte la palabra de activación en representaciones léxicas contextuales mediante un vocabulario de 8406 unidades (caracteres y subpalabras chinas) y 4 capas Transformer de dimensión 256, con 7,5 M de parámetros. El AcousticEncoder consta de 9 capas Conformer (dimensión 256, 4 cabezas, FFN de 2048, kernel convolucional de 15) y cada capa aplica atención cruzada a la representación de la pista, con 27,5 M de parámetros. El proyector es un Conv1d con compuerta sobre 4 fotogramas y stride 2, que produce 12,5 tokens de audio por segundo y proyecta a dimensión 896 con cuello de botella, con 3,6 M de parámetros.

El decodificador es Qwen2.5-0.5B (24 capas, hidden 896) con LoRA de rango 64 y alpha 128 aplicado a q/k/v/o, gate/up/down y lm_head, sumando 45 M de parámetros adaptados sobre 494 M base. Durante el entrenamiento se emplean dos cabezas auxiliares que no se usan en inferencia: una cabeza CTC sobre la pila Conformer (solo etapa 1, 2,2 M) y una cabeza de clasificación de hablante (solo etapa 4, 1,8 M). La generación de datos de entrenamiento combina síntesis de voz con Qwen3-TTS preservando la identidad del hablante, alineamiento con Qwen3-ForcedAligner para delimitar palabra de activación y comando, emparejamiento de ejemplos positivos y de rechazo (mismo hablante y distinto hablante) y simulación en línea de mezclas con hablantes interferentes, silencio y ruido de fondo. En inferencia el LLM recibe un prompt en chino con la pista y las características acústicas proyectadas, y decodifica de forma voraz.

## Capacidades

- Reconocimiento de voz dirigido a un hablante objetivo mediante pista textual de palabra de activación, sin enrolamiento.
- Rechazo explícito mediante la etiqueta `<reject/>` cuando la pista no aparece en el audio o la pronuncia otro hablante.
- Transcripción de comandos en chino mandarín con audio a 16 kHz.
- Manejo de escenarios con solapamiento de hablantes (hasta dos simultáneos) y ruido doméstico.
- Procesamiento de audio de hasta 20 segundos recomendados por inferencia.
- No requiere módulo de huella de voz ni delimitación manual de la palabra de activación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al chino mandarín.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Asistentes de voz para el hogar: el modelo identifica al usuario que pronuncia la palabra de activación y transcribe solo su comando, ignorando televisiones, música u otras conversaciones de fondo, lo que resulta adecuado en entornos con ruido de electrodomésticos.
- Control de dispositivos por voz en entornos ruidosos: con SNR de -5 a 5 dB y solapamiento de hablantes, el modelo puede integrarse en sistemas de domótica para ejecutar comandos dirigidos sin confundirlos con habla ajena.
- Interacción humano-máquina sin enrolamiento: al no requerir registro previo de la voz, se puede desplegar en dispositivos compartidos por varios usuarios sin configuración individual.
- Filtrado de comandos en grabaciones multi-hablante: dado un audio con varias personas, se puede extraer únicamente la intervención del hablante que dijo una palabra clave concreta, útil para post-procesado de reuniones o notas de voz.
- Sistemas de atención al cliente con verificación por palabra clave: el modelo puede transcribir solo al cliente que pronuncia una palabra de activación acordada, descartando ruido de fondo o voces de terceros.
- Automatización de pruebas de calidad de ASR: la capacidad de rechazo explícito permite validar pipelines que necesitan distinguir entre ausencia de la pista y presencia de la pista por otro hablante.
- Integración en dispositivos embebidos: con 494 M de parámetros base y pesos en un único fichero de 1,6 GB, es viable en entornos con recursos moderados, aunque los requisitos exactos no están publicados.

## Benchmarks y rendimiento

Resultados publicados en el conjunto midea-test (1838 enunciados con solapamiento de habla e interferencia doméstica, SNR de -5 a 5 dB, solapamiento de hablantes de 0 a 100 % y como máximo dos hablantes simultáneos). Todas las métricas están en porcentaje. La información disponible solo incluye el inicio de la descripción de la métrica pos-CER, sin los valores numéricos completos.

| Métrica | Valor |
|---|---|
| pos-CER | no disponible (dato truncado en la información proporcionada) |
| Resto de métricas | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los pesos ocupan 1,6 GB en `model.pt`, por lo que en precisión completa se requiere al menos esa cantidad más overhead de activaciones y del codificador acústico.
- GPU recomendadas: no disponible. Por tamaño (494 M base + 45 M LoRA), el modelo es compatible con GPUs de consumo, aunque no se publican recomendaciones concretas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los pesos, pero no se confirma en la información disponible.
- Opciones de despliegue: el autor proporciona el paquete `inference` y el script `infer.py` del repositorio de GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de categoría, el modelo se apoya en Qwen2.5-0.5B como decodificador, pero no se ofrecen datos de rendimiento frente a otros sistemas de ASR dirigido a hablante objetivo.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WakeCue-ASR (TS-ASR-weights) | 494 M base + 45 M LoRA + componentes auxiliares | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta chino mandarín; no se documentan otros idiomas.
- El audio debe ser a 16 kHz y se recomienda que no supere los 20 segundos por inferencia.
- Está diseñado para un máximo de dos hablantes simultáneos en el audio; escenarios con más solapamiento no están cubiertos por la información disponible.
- El prompt de inferencia debe ser el mismo en chino que en entrenamiento; no se garantiza comportamiento correcto con prompts en otros idiomas.
- Las cabezas CTC y de hablante son auxiliares de entrenamiento y no están disponibles en inferencia.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni métricas de robustez fuera del conjunto midea-test.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento sintéticos.
- No se publican requisitos de hardware, latencia ni throughput, lo que dificulta la planificación de producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YuCeong-May/TS-ASR-weights
- Paper: https://arxiv.org/abs/2611.19844
- Código: https://github.com/YuCeong-May/WakeCue-ASR
- Demo: https://huggingface.co/spaces/YuCeong-May/WakeCue-ASR
- Challenge Midea AI: https://ai.midea.com/#/match-detail
