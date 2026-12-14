# Sparkplugx1904/icefall-id

## Resumen

icefall-id es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario Sparkplugx1904 sobre el framework icefall (k2-fsa), orientado a indonesio con mezcla de código inglés. Se trata de un modelo compacto de tipo Zipformer2 con dos cabezas de salida: un transductor stateless (pensado para despliegue con listas de hotwords) y una cabeza CTC (pensada para despliegue con grafos HLG construidos a partir de modelos KenLM forward y reverso). Su vocabulario es un BPE de 8001 tokens (8000 BPE más blank).

El modelo es especialmente relevante por su tamano reducido (58,25 M de parámetros) y por su diseno para inferencia en CPU: al emplear un transductor con emisión de blank, evita el comportamiento de bucle que presentan arquitecturas tipo Whisper en segmentos de audio silenciosos. Esto lo hace atractivo para despliegues ligeros en entornos con recursos limitados.

No obstante, conviene subrayar que el modelo se encuentra en un estado muy incipiente: solo se ha completado 1 epoch de entrenamiento (0,37 horas en una T4 de Colab) y no se ha publicado ninguna métrica de WER. Se trata, por tanto, de un artefacto experimental mas que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (6 stacks, downsampling 1,2,4,8,4,2) + transductor stateless (embedding + Conv1d, dim 384) |
| Parametros totales | 58,25 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta 300 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Indonesio (id) con mezcla de código en inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints); SentencePiece BPE `.model`; KenLM `.bin` |
| Vocabulario | 8001 (BPE 8000 + blank) |
| Framework | icefall (k2 + lhotse + PyTorch) |
| Cabezas de salida | Transductor (RNN-T simplificado) + CTC |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2 de icefall, con seis stacks de encoder cuyas dimensiones son 192, 240, 336, 432, 336 y 240, y dimensiones de feedforward de 333, 499, 666, 998, 666 y 499. El numero de capas por stack es 2, 2, 3, 4, 3 y 2, con factores de downsampling de 1, 2, 4, 8, 4 y 2. La cabeza transductora es stateless (embedding mas Conv1d de dimensión 384), lo que reduce el coste computacional frente a un transductor con predictor recurrente.

El entrenamiento se realizo con icefall sobre Mozilla Common Voice 27.0 en indonesio (split de entrenamiento, aproximadamente 38 horas verificadas) mas un dominio propio de voiceoftrisma (519 utterances). Se empleo una tasa de aprendizaje de 0,003 con warmup de 500 batches, grad clip de 5,0, esquema de decaimiento lineal con factor 0,85 por epoch, y fp16 con las perdidas de transductor y CTC forzadas a fp32. El batch fue de 8 con duración maxima de 300 s por muestra, sobre una unica GPU T4 en Colab. Solo se completo 1 epoch (3830 batches, 0,37 horas), con perdida de transductor de 11,8700 y perdida CTC de 9,8430 (mejor checkpoint). No se menciona RLHF, DPO ni ninguna innovacion adicional mas alla del diseno stateless del transductor.

## Capacidades

- Reconocimiento de voz en indonesio con mezcla de código en inglés.
- Decodificacion mediante transductor con soporte de listas de hotwords (`hotwords_file`) para sesgar el reconocimiento hacia vocabulario de dominio.
- Decodificacion mediante CTC con grafos HLG construidos a partir de KenLM 3-gram forward y reverso.
- Manejo estructural de segmentos silenciosos gracias a la emision de blank del transductor (sin bucles de retroalimentacion como en Whisper).
- Inferencia en CPU disenada para sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, vision, audio mas alla de ASR, ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de audio en indonesio en dispositivos con recursos limitados: el tamano de 58,25 M y su orientacion a CPU permiten ejecutarlo en entornos embebidos o servidores sin GPU, usando sherpa-onnx con el checkpoint transductor.
- Sesgado de vocabulario de dominio mediante hotwords: en aplicaciones con terminologia especifica (nombres propios, marcas, jerga local) se puede pasar una lista de hotwords al decodificador transductor para mejorar el reconocimiento sin reentrenar.
- Prototipado rapido de ASR con mezcla indonesio-ingles: util para experimentar con code-switching en entornos de investigacion, dado su bajo coste de entrenamiento y su licencia MIT.
- Pipeline de transcripcion offline en CPU: integrable en flujos batch donde no hay GPU disponible, usando CTC con HLG y los modelos KenLM incluidos.
- Base para fine-tuning en dominios especificos: al estar construido sobre icefall, sirve como punto de partida para adaptar el modelo a nuevos dominios con el notebook de Colab incluido.
- Investigacion sobre transductores stateless: el diseno sin predictor recurrente y la doble cabeza (transductor + CTC) lo hacen util como banco de pruebas para comparar estrategias de decodificacion.
- No se recomienda su uso en produccion real de atencion al cliente ni en aplicaciones criticas en su estado actual, dado que no hay metricas de WER publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no existe metrica de WER medida, ya que solo se completo 1 epoch en el momento de crear la ficha. Los unicos datos numericos disponibles son las perdidas de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss transductor (epoch 1) | 11,8700 |
| Loss CTC (epoch 1) | 9,8430 |
| Epochs completados | 1 |
| Tiempo total de entrenamiento | 0,37 horas |
| Batches procesados | 3830 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 58,25 M de parametros, el modelo en fp32 ocupa aproximadamente 233 MB y en fp16 unos 117 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una unica T4 (Colab); para inferencia basta con CPU o cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente todas (incluso en iGPU y CPU).
- Opciones de despliegue: sherpa-onnx (via transductor con hotwords o CTC con HLG); el repositorio incluye checkpoints PyTorch y modelos KenLM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| icefall-id (este modelo) | 58,25 M | no disponible | id + en (code-mixing) | MIT | 1 epoch, sin WER |
| Whisper small | 244 M | 30 s de audio | multilingue | MIT | entrenado y evaluado |
| Whisper base | 74 M | 30 s de audio | multilingue | MIT | entrenado y evaluado |
| Wav2Vec2 base (indonesio) | ~95 M | no disponible | id | variable | depende del checkpoint |

La comparacion con Whisper es la mas directa por tamano y por licencia permisiva. La ventaja declarada del modelo es su comportamiento en audio silencioso (sin bucles) y su orientacion a CPU, si bien carece de las metricas de WER y del grado de entrenamiento de las alternativas. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo se ha completado 1 epoch de entrenamiento; el modelo esta en estado experimental y no se ha medido WER.
- La ruta de despliegue CTC + HLG (adaptacion completa de dominio) no ha sido probada; la ruta mas validada es transductor + hotwords en sherpa-onnx.
- El limite de 128 commits diarios en Hugging Face obligo a guardar solo un backup por epoch, sin snapshots intermedios.
- El modelo esta entrenado principalmente en indonesio con mezcla de ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion elevado dado el escaso entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de calidad.
- No apto para produccion en su estado actual; requiere reentrenamiento o fine-tuning antes de cualquier despliegue real.
- No se documentan sesgos especificos, pero el dataset (Common Voice + dominio propio) puede introducir sesgos de acento, genero y registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sparkplugx1904/icefall-id
- Framework icefall (k2-fsa): https://github.com/k2-fsa/icefall
- k2: https://github.com/k2-fsa/k2
- lhotse: https://github.com/lhotse-speech/lhotse
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
