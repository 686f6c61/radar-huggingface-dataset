# Xsysrith/VesperASR

## Resumen

VesperASR-0.7B-EOU es un sistema de reconocimiento de voz en streaming desarrollado por Xsysrith que combina un modelo ASR congelado (NVIDIA Nemotron 3.5 ASR Streaming 0.6B) con 98 millones de parámetros adicionales en forma de cabezas ligeras que leen las capas internas del encoder. El resultado es un runtime unificado que devuelve transcripción, detección de fin de turno, detección de interrupciones (barge-in) y detección de susurros en una sola llamada por bloque de audio.

El problema que resuelve es la gestión de turnos en agentes de voz: en lugar de depender de un temporizador de silencio fijo, VesperASR evalúa cada pausa según el contenido y la prosodia de lo dicho, decidiendo cuándo enviar el texto al LLM y cuándo iniciar la respuesta. En el leaderboard TurnBench v2 del 8 de diciembre de 2026 ocupa la tercera posición de 13 en fin de turno y la cuarta de 13 en interrupción.

Es relevante para desarrolladores que construyen agentes conversacionales de baja latencia, ya que elimina la necesidad de ajustar manualmente umbrales de silencio y ofrece un rendimiento de 3,6x tiempo real en CPU Intel i7-12700F y 12,5x en GPU NVIDIA RTX 5070. El modelo se distribuye en formato ONNX cuantizado a int8 para el encoder, decoder y joiner, con pesos en fp16 para el encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR streaming (Nemotron) con cabezas ligeras de clasificación sobre taps del encoder |
| Parametros totales | 0.6B (ASR base congelado) + 98M (cabezas VesperTurn, VesperSend, VesperVocalization) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por bloques, sin ventana fija documentada) |
| Tipos de cuantizacion | int8 (encoder, decoder, joiner y cabezas), fp16 (pesos del encoder) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT y OpenMDW 1.1 (licencia compuesta, ver enlace) |
| Formato de pesos | ONNX (encoder, decoder, joiner) y PyTorch .pt (cabezas) |

## Arquitectura y entrenamiento

VesperASR se construye sobre NVIDIA Nemotron 3.5 ASR Streaming 0.6B, que permanece congelado durante todo el proceso. Sobre las capas internas del encoder se conectan dos cabezas ligeras: VesperTurn, con una rama de decisión que evalúa si el usuario sigue hablando, si el pensamiento está completo, qué tipo de pausa es y cuánto esperaría una persona, además de detectar intención de interrumpir frente a retroalimentación pasiva; y VesperVocalization, opcional, que clasifica si el habla fue susurrada. Una política de envío (VesperSend) toma dos decisiones por pausa: Send, que entrega las palabras al LLM en el momento más temprano sensato, y Commit, que inicia la respuesta un poco después, cancelándose si el usuario continúa.

El pipeline incluye un detector de voz Silero como etapa previa. El encoder procesa bloques de audio de 16 kHz mono de cualquier longitud, con un chunk de 560 ms para el grafo CUDA. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO para las cabezas. La innovación principal es la sustitución del temporizador de silencio fijo por una decisión contextual por pausa, junto con la integración de transcripción, timing de turno, barge-in y detección de susurros en un único runtime.

## Capacidades

- Transcripción de voz en streaming en inglés con salida de palabras a medida que se reconocen.
- Detección de fin de turno (end-of-turn) con decisión contextual por pausa, sin temporizador de silencio fijo.
- Detección de interrupción (barge-in): distingue intención de cortar al agente frente a retroalimentación pasiva mientras el agente habla.
- Detección de susurros: cada transcripción indica si el habla fue susurrada.
- Política de envío con dos umbrales (Send y Commit) y cancelación de envío si el usuario continúa hablando.
- Integración como servicio de speech-to-text en Pipecat, tomando las decisiones de turno por sí mismo.
- Procesamiento por bloques de audio de cualquier longitud a 16 kHz mono.
- Perfiles de comportamiento configurables: instant, snappy, balanced, careful y patient.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa; su función es ASR y gestión de turno.

## Casos de uso

- Agentes de voz conversacionales: el modelo entrega eventos Send y Commit por pausa, permitiendo que el LLM empiece a generar antes de que el usuario termine de hablar y que el agente responda sin esperar un silencio artificial de 0,7 s.
- Sistemas de atención al cliente telefónica: la detección de barge-in permite que el usuario interrumpa al agente sin que el sistema confunda retroalimentación pasiva ("ajá", "mmm") con una interrupción real.
- Integración en pipelines Pipecat: se usa como servicio de speech-to-text que asume las decisiones de turno, simplificando la orquestación de agentes de voz existentes.
- Aplicaciones de accesibilidad: la detección de susurros permite adaptar la respuesta del agente cuando el usuario habla en voz baja, útil en entornos compartidos o durante la noche.
- Transcripción en streaming de bajo coste: con 3,6x tiempo real en CPU i7-12700F, puede desplegarse en servidores sin GPU para transcripción en vivo con timing de turno incluido.
- Prototipado rápido de agentes de voz: el demo con micrófono y los perfiles de comportamiento predefinidos permiten evaluar la latencia y el comportamiento de turno sin entrenar nada.
- Sistemas de dictado o notas de voz: la transcripción por bloques con cancelación de envío evita entregar texto parcial cuando el usuario aún está construyendo la frase.

## Benchmarks y rendimiento

Resultados publicados en la model card (TurnBench v2, 8 de diciembre de 2026):

| Metrica | VesperASR (balanced) | Smart Turn re-ajustado | Temporizador de silencio 0,7 s |
|---|---|---|---|
| Palabras enviadas al LLM antes de que el usuario empiece a hablar | 76% | 42% | 64% |
| Deja esperando al usuario (terminado, sin respuesta 2 s después) | 7,5% | 39% | 1,5% |
| Empieza a hablar en una pausa a mitad de pensamiento | 2,2% | 1,8% | 21% |
| Posición en TurnBench v2 (fin de turno) | 3.º de 13 | no disponible | no disponible |
| Posición en TurnBench v2 (interrupción) | 4.º de 13 | no disponible | no disponible |

Rendimiento de inferencia declarado: 3,6x tiempo real en CPU Intel i7-12700F y 12,5x en GPU NVIDIA RTX 5070. No se han publicado resultados de benchmarks ASR estándar (WER en LibriSpeech, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,1 GB, por lo que la inferencia en GPU con los pesos int8/fp16 debería caber holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: NVIDIA RTX 5070 (12,5x tiempo real medido); cualquier GPU CUDA compatible con el grafo ONNX `encoder_taps_gpu.onnx` para el chunk de 560 ms.
- CPU: funciona sin GPU; medido a 3,6x tiempo real en Intel i7-12700F.
- Cabe en GPU de consumo: sí, dado el tamaño del repo (1,1 GB) y la cuantización int8.
- Opciones de despliegue: runtime propio `vesperasr` (Python), ONNX Runtime para encoder/decoder/joiner, integración con Pipecat mediante `vesperasr_pipecat.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput: 3,6x tiempo real en CPU i7-12700F y 12,5x en RTX 5070; latencia por bloque no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de turno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VesperASR-0.7B-EOU | 0.6B + 98M | streaming por bloques | Cabezas sobre encoder con política Send/Commit | MIT + OpenMDW 1.1 | Hugging Face y GitHub |
| NVIDIA Nemotron 3.5 ASR Streaming 0.6B | 0.6B | streaming | Sin detección de turno nativa | no disponible en la información | Hugging Face (nvidia) |
| Smart Turn (re-ajustado) | no disponible | no disponible | Clasificador de turno independiente | no disponible | referenciado en TurnBench v2 |
| Temporizador de silencio 0,7 s | no aplica | no aplica | Umbral fijo | no aplica | baseline |

La comparativa se limita a los sistemas citados en la model card; no se dispone de datos de otros modelos ASR con detección de turno integrada en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe documentado.
- El modelo base ASR está congelado, por lo que la calidad de transcripción depende enteramente de Nemotron 3.5 ASR Streaming 0.6B y no puede mejorarse con fine-tuning sobre VesperASR.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de robustez ante acentos o ruido de fondo.
- La licencia es compuesta (MIT y OpenMDW 1.1) y remite a un enlace externo; es necesario revisar las condiciones antes de uso comercial.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Los benchmarks se limitan a TurnBench v2 y a métricas de política de envío; no hay WER publicado ni comparación con sistemas ASR estándar.
- La integración con Pipecat requiere el fichero `vesperasr_pipecat.py` del repositorio de GitHub, no incluido en los pesos de Hugging Face.
- El grafo CUDA `encoder_taps_gpu.onnx` está pensado para un chunk de 560 ms; otros tamaños de bloque pueden no aprovechar la aceleración GPU.
- No se documentan requisitos de VRAM exactos ni latencias por bloque, lo que dificulta el dimensionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xsysrith/VesperASR
- Repositorio GitHub (código, docs y resultados completos): https://github.com/Xsysrith/VesperASR
- Licencias: https://github.com/Xsysrith/VesperASR#licences
- Vídeo demo de 45 segundos: https://www.youtube.com/watch?v=iAGSRQjhzHE
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Leaderboard TurnBench v2: https://turnbench.sesame.com
- Pipecat: https://github.com/pipecat-ai/pipecat
