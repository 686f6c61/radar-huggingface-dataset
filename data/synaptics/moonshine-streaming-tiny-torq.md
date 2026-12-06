# Synaptics/moonshine-streaming-tiny-torq

## Resumen

Synaptics/moonshine-streaming-tiny-torq es una compilación para hardware de borde del modelo de reconocimiento automático del habla (ASR) Moonshine Streaming Tiny, desarrollado originalmente por Useful Sensors. La versión que nos ocupa ha sido empaquetada por Synaptics para su despliegue en los microprocesadores (MPU) de la serie Astra SL2600 mediante el compilador Torq. Se trata, por tanto, de un artefacto de despliegue y no de un modelo entrenado desde cero: hereda la arquitectura y los pesos del modelo base y los adapta al formato ejecutable de Torq.

El modelo base, Moonshine Streaming Tiny, emplea una arquitectura encoder-decoder de tipo transformer con atención de ventana deslizante en el encoder (introducida en Moonshine V2, 2026). Esta innovación permite emitir el primer token sin esperar a recibir la totalidad del audio, reduciendo el time-to-first-token (TTFT) y habilitando reconocimiento en tiempo real. Frente a Whisper, que procesa fragmentos fijos de 30 segundos, Moonshine calcula únicamente la duración real del habla recibida, lo que rebaja el coste computacional en audios cortos.

La relevancia de esta ficha reside en su orientación a inferencia local en dispositivos con recursos muy limitados: el modelo tiny cuenta con unos 27 millones de parámetros y el repositorio completo ocupa 0,3 GB. Está pensado para aplicaciones de voz embebidas (asistentes, comandos por voz, transcripción en el dispositivo) donde no es viable enviar audio a la nube. La licencia MIT facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atención de ventana deslizante en el encoder (Moonshine V2) |
| Parámetros totales | ~27 M (versión tiny del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por entrada (ventana de audio, no tokens de texto) |
| Tipos de cuantización | no disponible; la model card indica "Quantization: None" para el modelo base |
| Idiomas soportados | inglés (el modelo base se publicó en inglés); no se detallan otros idiomas |
| Licencia | MIT |
| Formato de pesos | artefactos compilados para Torq (no safetensors ni GGUF); los ficheros fuente están marcados como "TBD" |
| Entrada | waveform cruda mono a 16 kHz (array 1D de floats) |
| Salida | secuencia de token IDs (enteros) |
| Librería / runtime | torq (compilador Torq v2.1.0) |
| Plataforma objetivo | Synaptics Astra SL2600 (SL2610) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema encoder-decoder de Moonshine. El encoder procesa la waveform de entrada y, gracias a la atención de ventana deslizante incorporada en Moonshine V2, puede ir emitiendo representaciones ("streaming" de frames) hacia el decoder antes de haber consumido todo el audio. El decoder genera la secuencia de tokens de texto de forma autorregresiva. Esta separación permite medir por separado el coste del encoder y del decoder, algo que la model card refleja en sus métricas de RTF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card del artefacto Torq no detalla el proceso de entrenamiento del modelo base; únicamente describe la arquitectura y las capacidades de streaming. Tampoco se documenta en la información proporcionada ninguna innovación adicional más allá de la atención de ventana deslizante y el procesamiento de audio de longitud variable.

Cabe subrayar que este repositorio no contiene el entrenamiento, sino los artefactos compilados por Torq para ejecutarse en el MPU Astra SL2610. La recompilación es posible siguiendo la documentación del compilador Torq.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio mono a 16 kHz.
- Procesamiento de audio de longitud variable de hasta 30 segundos por entrada, sin relleno a ventanas fijas.
- Streaming de reconocimiento: el encoder emite frames de forma incremental, lo que reduce el TTFT y habilita transcripción en tiempo real.
- Salida como secuencia de token IDs, apta para post-procesado o decodificación a texto.
- Inferencia en dispositivo (on-device) sobre MPU de bajo consumo de la familia Astra SL2600.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio de entrada distinto de voz ni modo "thinking".
- Capacidades multilingües: no disponibles; el modelo base se publicó en inglés.

## Casos de uso

- Comandos de voz en dispositivos empotrados: el modelo puede ejecutarse en el propio MPU Astra SL2610 y transcribir órdenes cortas sin conexión a la nube, aprovechando su reducido tamaño (~27 M de parámetros) y su RTF inferior a 1 en la plataforma objetivo.
- Asistentes de voz locales para electrodomésticos e IoT: la licencia MIT y el despliegue sobre Torq permiten integrar el ASR en productos de consumo con presupuesto de cómputo y energía muy ajustado.
- Transcripción en tiempo real de reuniones o notas de voz en el dispositivo: la atención de ventana deslizante del encoder permite empezar a emitir texto antes de que termine el audio, mejorando la sensación de inmediatez.
- Subtitulado en directo de contenido audiovisual corto: al procesar únicamente la duración real del habla, el coste computacional se reduce frente a esquemas de ventana fija de 30 segundos.
- Preprocesado de voz en pipelines de agentes: la salida en token IDs puede alimentar etapas posteriores (NLU, comandos, búsqueda) dentro de un sistema mayor ejecutado en el borde.
- Prototipado e investigación en ASR eficiente: sirve como referencia para evaluar técnicas de streaming y atención deslizante en hardware embebido, comparando métricas de RTF y tokens/s por etapa.
- Wearables y dispositivos portátiles con micrófono: el bajo consumo implícito en un modelo tiny y la ejecución local evitan el envío continuo de audio a servidores externos.

## Benchmarks y rendimiento

La model card proporciona métricas de eficiencia medidas en la plataforma Synaptics Astra SL2610 con Torq v2.1.0 (media global). No se publican resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible.

| Plataforma | Etapa del modelo | Entorno | RTF | Tokens/s | Tipo de métrica |
|---|---|---|---|---|---|
| SL2610 | Encoder Moonshine Tiny | Torq v2.1.0 | 0,38 | N/A | Media (promedio global) |
| SL2610 | Decoder Moonshine Tiny | Torq v2.1.0 | 0,68 | 36,6 | Media (promedio global) |

Un RTF de 0,38 en el encoder y 0,68 en el decoder indica que ambas etapas se ejecutan por debajo del tiempo real en el hardware objetivo, lo que permite streaming continuo. El throughput del decoder es de 36,6 tokens por segundo.

## Requisitos de hardware

- Plataforma objetivo oficial: Synaptics Astra SL2600 (concretamente SL2610) con runtime Torq v2.1.0.
- VRAM estimada para GPU: no aplica; el modelo está compilado para MPU, no para GPU. El tamaño del repositorio (0,3 GB) incluye los artefactos compilados, no pesos en formato convencional.
- GPU recomendadas: no disponibles; no es el destino de despliegue previsto.
- ¿Cabe en GPU de consumo? No se documenta; el artefacto es específico de Torq/Astra y no se distribuye en formatos como GGUF o safetensors para su uso en llama.cpp u Ollama.
- Opciones de despliegue: runtime Torq sobre Astra SL2600; recompilación mediante el compilador Torq (documentación oficial). Ejemplos de uso en el repositorio synaptics-torq/torq-examples (moonshine_streaming).
- Latencia y throughput: RTF 0,38 (encoder) y 0,68 (decoder); 36,6 tokens/s en el decoder sobre SL2610.

## Comparativa con modelos similares

La información proporcionada no incluye datos de otros modelos ASR comparables (por ejemplo, variantes de Whisper o el propio Moonshine base) medidos en la misma plataforma. Se ofrece una comparación cualitativa limitada a lo documentado:

| Modelo | Parámetros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moonshine Streaming Tiny (Torq) | ~27 M | hasta 30 s, longitud variable, streaming | MIT | Repositorio HF con artefactos Torq |
| Moonshine base (referencia del autor) | no disponible en la información | no disponible | no disponible | no disponible |
| Whisper (referencia mencionada en la model card) | no disponible | ventanas fijas de 30 s | no disponible | no disponible |

No se dispone de cifras de precisión (WER) ni de rendimiento cruzado que permitan una comparación cuantitativa rigurosa. Cualquier comparación numérica adicional sería especulativa.

## Limitaciones y advertencias

- El artefacto está compilado específicamente para Synaptics Astra SL2600 con Torq; no es directamente ejecutable en GPU, CPU convencional ni en runtimes como vLLM, llama.cpp u Ollama.
- Los ficheros de pesos fuente figuran como "TBD" en la model card; la reproducibilidad del pipeline de compilación depende de la documentación de Torq.
- Idioma: el modelo base se publicó en inglés; no se documenta soporte multilingüe, por lo que su uso en castellano u otros idiomas no está garantizado.
- Entrada limitada a audio mono a 16 kHz y hasta 30 segundos por invocación; audios más largos requieren segmentación externa.
- No se publican métricas de precisión (WER) ni evaluación de sesgos; existe riesgo de errores de transcripción en acentos, ruido de fondo o vocabulario específico de dominio.
- Riesgo de alucinación en la transcripción: como todo modelo generativo, el decoder puede producir tokens no presentes en el audio, especialmente con entradas ruidosas.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las condiciones del modelo base (UsefulSensors/moonshine-streaming-tiny) y de las dependencias del compilador Torq.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente ASR.
- Los enlaces de búsqueda web encontrados corresponden a la web corporativa de Synaptics y a controladores de touchpad, sin relación técnica con este modelo; no aportan información adicional verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/moonshine-streaming-tiny-torq
- Documentación del compilador Torq: https://synaptics-torq.github.io/torq-compiler/v/latest/
- Repositorio de ejemplos Torq (moonshine_streaming): https://github.com/synaptics-torq/torq-examples
- Synaptics AI Developer Zone: https://developer.synaptics.com
- Portal de soporte Astra: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
- Página corporativa de Synaptics: https://www.synaptics.com/
