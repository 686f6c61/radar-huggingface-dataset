# strangelab/streaming-turn-detection-onnx

## Resumen

Streaming-turn-detection-onnx es la exportación a ONNX Runtime del modelo p99turn 2.0.0 de p99lab, un detector de fin de turno (end-of-turn), interrupción y actividad de voz diseñado específicamente para agentes de voz en tiempo real. Lo publica Strange Lab como artefacto listo para producción en CPU, con dos grafos ONNX en FP32 que suman 21,54 MB. El objetivo es sustituir la dependencia de PyTorch en el despliegue de detección de turnos, reduciendo el espacio instalado un 73 % (de 748.232 KiB a 202.792 KiB en un entorno Python limpio sobre Apple silicon) sin alterar las decisiones de umbral.

El modelo resuelve un problema concreto de los pipelines de voz conversacional: decidir cuándo el usuario ha terminado de hablar, cuándo interrumpe al agente y cuándo hay actividad vocal, a partir de audio multicale sincronizado a 16 kHz. A diferencia de un VAD clásico, devuelve puntuaciones por hablante con granularidad de 20 ms y un paso de entrada de 160 ms, lo que permite aplicar políticas de respuesta en la aplicación (por ejemplo, responder, esperar o ceder el turno).

La relevancia actual está en su naturaleza stateful y streaming: se invoca una vez con `model.stream(channels=N)` y se le empujan bloques sincronizados, con lo que encaja en agentes de voz de baja latencia sobre infraestructura CPU convencional, sin GPU ni framework de deep learning pesado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal exportada a dos grafos ONNX (encode y decide); arquitectura interna del modelo base no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana de historial configurable vía `history_samples` y paso de 160 ms (8 puntuaciones de 20 ms por paso) |
| Tipos de cuantizacion | FP32 (exportación indicada como FP32; no se documentan otras precisiones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encode.onnx, decide.onnx), más config.json y frontend.npz |
| Modelo base | p99lab/turn-1-mini |
| Tamaño de los grafos | 21,54 MB en total (FP32) |
| Entrada de audio | 16 kHz mono, multicanal sincronizado o canal único con señal de actividad de reproducción |
| Salida | Puntuaciones por hablante de end-of-turn, interrupción y actividad de voz, a 20 ms por frame |
| Runtime | onnxruntime (CPUExecutionProvider) |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base p99lab/turn-1-mini ni los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí se documenta es la topología del artefacto exportado: dos grafos ONNX en FP32, uno de codificación (`encode.onnx`) y otro de decisión (`decide.onnx`), acompañados de un frontend de características en `frontend.npz` que incluye ventana y banco de filtros, y un `config.json` con parámetros como `step_samples` y `history_samples`.

El procesamiento es stateful y por bloques: cada paso de 160 ms de entrada genera ocho puntuaciones de 20 ms por canal. El frontend aplica ventana y banco de filtros (probablemente un espectrograma tipo mel) antes de la codificación. La exportación se validó contra la implementación en PyTorch sobre dos diálogos Map Task y una reunión AMI, cubriendo uno, dos y cuatro canales de voz, señal de actividad de reproducción y reinicio de stream. No se documentan innovaciones como decodificación especulativa ni atención lineal; la innovación relevante es la paridad numérica de la conversión a ONNX y el diseño streaming con buffer de paso parcial.

## Capacidades

- Detección de fin de turno (end-of-turn) por hablante en audio de 16 kHz.
- Detección de interrupciones del hablante sobre la reproducción del agente.
- Detección de actividad de voz (VAD) con resolución de 20 ms.
- Procesamiento streaming stateful con paso de 160 ms y buffer para el paso parcial final.
- Soporte de uno, dos y cuatro canales de voz sincronizados.
- Soporte de canal único con señal de actividad de reproducción.
- Reinicio de stream para reutilizar la instancia entre sesiones.
- Ejecución en CPU sin dependencia de PyTorch.
- No soporta tool calling, generación de texto, visión ni audio más allá de la detección de turnos.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo decide si el usuario ha terminado de hablar antes de que el agente genere respuesta, con resolución de 20 ms y paso de 160 ms, lo que permite respuestas ágiles sin cortar al usuario.
- Gestión de interrupciones (barge-in): al detectar que el usuario habla mientras el agente reproduce audio, la aplicación puede pausar la reproducción y ceder el turno, usando la señal de actividad de reproducción como entrada auxiliar.
- Endpointing en pipelines ASR: sustituir temporizadores fijos por puntuaciones de fin de turno reduce la latencia percibida y los cortes prematuros en transcripción en streaming.
- Reuniones y transcripción multihablante: con dos o cuatro canales sincronizados (por ejemplo, pistas de auriculares del corpus AMI), permite segmentar turnos por hablante en tiempo real.
- Despliegue en edge y contenedores CPU: al ocupar 21,54 MB y no requerir PyTorch, encaja en servicios con presupuesto de disco y memoria ajustado, como funciones serverless o dispositivos locales.
- Telefonía y centros de contacto: integrado en pasarelas SIP/RTP, detecta actividad vocal y fin de turno por canal para enrutar y segmentar llamadas.
- Evaluación de calidad de diálogo: las puntuaciones por frame permiten analizar solapamientos e interrupciones en grabaciones de soporte, como el dataset Perit Duplex Support English.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Métrica | Resultado |
|---|---|
| Decisiones de umbral coincidentes con PyTorch | 46.752 de 46.752 |
| Diferencia absoluta máxima de puntuación | 0,0001171 |
| Tamaño instalado del entorno ONNX (KiB) | 202.792 |
| Tamaño instalado del entorno PyTorch (KiB) | 748.232 |
| Reducción de espacio en disco | 73 % |
| Tamaño de los dos grafos ONNX FP32 | 21,54 MB |

El conjunto de prueba son dos diálogos Map Task y una reunión AMI, con uno, dos y cuatro canales, señal de actividad de reproducción y reinicio de stream. El autor indica que la precisión en dominios nuevos no se ha medido; estas cifras miden paridad de conversión, no calidad de detección.

## Requisitos de hardware

- Inferencia en CPU: el artefacto está exportado para `CPUExecutionProvider` de onnxruntime; no requiere GPU.
- VRAM: no aplica; el consumo es de memoria RAM del proceso, no documentado de forma explícita más allá del tamaño de los grafos (21,54 MB) y del entorno (202.792 KiB instalado).
- GPU: no se documentan requisitos ni recomendaciones de GPU; el uso previsto es CPU.
- Cabe en cualquier equipo consumer: portátil, mini-PC o instancia cloud de bajo coste, dado el tamaño del modelo.
- Despliegue: onnxruntime con Python 3.12; dependencias fijadas en `huggingface-hub==2.4.0`, `numpy==2.5.5`, `onnxruntime==1.32.0`, `scipy==1.18.1` y `soundfile==0.14.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de latencia ni de frames por segundo; solo se documenta el paso de 160 ms y la generación de ocho puntuaciones de 20 ms por paso y canal.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores de turno en la información disponible. Como referencia estructural, el propio modelo base p99lab/turn-1-mini en PyTorch sería la alternativa directa, con mayor tamaño de entorno (748.232 KiB frente a 202.792 KiB) y paridad de decisiones declarada. No hay datos para comparar con VAD genéricos como Silero VAD ni con detectores de end-of-turn comerciales.

| Modelo | Formato | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| streaming-turn-detection-onnx | ONNX FP32 | 21,54 MB (grafos) | Apache 2.0 | Exportación CPU, paridad con PyTorch declarada |
| p99lab/turn-1-mini | PyTorch | no disponible | no disponible | Modelo base; requiere PyTorch |
| Otros detectores de turno/VAD | no disponible | no disponible | no disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; el rendimiento en otros idiomas no está medido.
- Precisión en dominios nuevos no medida: los benchmarks miden paridad de conversión con PyTorch sobre Map Task y AMI, no calidad de detección en datos reales de producción.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false`.
- Dependencia de umbrales: las puntuaciones requieren una política de respuesta definida en la aplicación; el modelo no decide por sí mismo cuándo responder.
- Entrada restringida: audio a 16 kHz mono y canales sincronizados; el uso con señales desincronizadas o con otra frecuencia requiere remuestreo previo.
- Sin datos de sesgo ni de robustez ante ruido, acentos o solapamientos severos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base p99lab/turn-1-mini, no detallada en la información disponible.
- El repositorio figura con tamaño 0.0 GB, lo que puede indicar que los pesos se sirven por separado o que la métrica no está actualizada; verificar la descarga antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/streaming-turn-detection-onnx
- Modelo base: https://huggingface.co/p99lab/turn-1-mini
- Benchmark y configuración de prueba: https://huggingface.co/strangelab/streaming-turn-detection-onnx/blob/9714cc0242732f41e4c887f657c73afc88482030/README.md
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Pista de ejemplo AMI (Headset-0): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-0.wav
- Pista de ejemplo AMI (Headset-1): https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-1.wav
- Dataset Perit Duplex Support English: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en
