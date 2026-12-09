# Twu31/Haru-122B-A10B-Preview-INT4-W4A16-LowLatency

## Resumen

Haru-122B-A10B-Preview-INT4-W4A16-LowLatency es una cuantizacion experimental de tipo post-training (PTQ) del checkpoint Haru-122B-A10B-Preview, un modelo de voz a voz (speech-to-speech) en modo full-duplex desarrollado originalmente por higurashi-ai. La version cuantizada la publica el usuario Twu31 y reduce el peso del modelo desde aproximadamente 247 GB en BF16 hasta 74,56 GB de shards, manteniendo la pila de audio original en BF16. El objetivo es hacer viable la inferencia full-duplex de un modelo de 123.340 millones de parametros en una sola GPU de clase 80 GiB.

La receta aplica INT4 simetrico con grupo de 128 exclusivamente a las capas de expertos enrutados (48 capas), con calibracion de activaciones sobre llamadas sinteticas en mandarin y un ajuste posterior de escalas en las proyecciones gate y up de determinados expertos. El resto de componentes (atencion, GDN, expertos compartidos, embeddings, cabeza de lenguaje, router en BF16 con sesgo FP32 y la cabeza MeanFlow de generacion de audio) se mantiene en BF16.

El modelo es relevante por su enfoque: demuestra que es posible reducir a la mitad el footprint de un modelo de voz conversacional de gran tamano y mejorar la latencia de respuesta audible (de 4,43 s a 1,36 s de mediana frente a INT4 uniforme G128) en un perfil de una sola GPU. No obstante, el propio autor lo etiqueta como experimental y reporta problemas de calidad conversacional en mandarin, por lo que debe tratarse como un artefacto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y estado GDN; pila de audio MeanFlow y codec VibeVoice |
| Parametros totales | 123.340.813.569 |
| Parametros activos | no disponible (el nombre sugiere ~10B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (perfil de referencia: 4.096 posiciones) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, grupo 128, en expertos enrutados; resto en BF16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / Marlin) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora capas GDN (gated delta network o similar) y una pila de audio especifica: cabeza MeanFlow para generacion de audio, proyecciones de audio y codec acustico VibeVoice. La cuantizacion afecta unicamente a las 48 capas de expertos enrutados, que se empaquetan en INT4 simetrico con grupo de 128 y activaciones BF16 mediante compressed-tensors y kernel Marlin. La atencion, los expertos compartidos, las capas GDN, los embeddings, la cabeza de lenguaje y el router se mantienen en BF16; el sesgo de enrutamiento aprendido se conserva en FP32, igual que el computo de logits de turno (PAD/EOP).

El proceso de calibracion registra 1.903 posiciones de frame en vivo a partir de replay sintetico de llamadas en mandarin, con 748 frames de ajuste (dos llamadas) y 1.155 frames reservados (una llamada mas larga) para comprobaciones de reconstruccion local. Se calibran los 24 expertos con mayor contribucion de enrutamiento ponderada en cada una de las capas 0, 24 y 47. Posteriormente se refinan los pesos empaquetados y las escalas de las proyecciones gate y up de los expertos seleccionados en las capas 0 y 47, alternando redondeo con ajustes de minimos cuadrados ponderados; esto modifica 192 entradas de tensor respecto al padre calibrado. Los scripts de ajuste de escalas usan guiones de cafe y viajes, y el conjunto de validacion comparte guion y voz de referencia con el benchmark en vivo. No se dispone de informacion sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Conversacion de voz a voz full-duplex: procesa audio de entrada y genera audio de salida de forma simultanea, con logica nativa de turno (PAD/EOP).
- Generacion de audio a 24 kHz con 3.200 muestras por frame.
- Manejo de conversaciones multi-turno con contexto de hasta 4.096 posiciones en el perfil medido.
- Respuesta de baja latencia: RTT de frame P95 de 100,6 ms frente a un intervalo de frame de 133,3 ms.
- Soporte de voz de referencia y descripcion de rol para condicionar el personaje.
- Capacidades de texto y razonamiento heredadas del modelo base (no documentadas en la informacion disponible).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo chino (zh) declarado.
- Capacidades especiales: modo full-duplex, codec acustico VibeVoice, cabeza MeanFlow.

## Casos de uso

- Prototipado de asistentes de voz conversacionales en mandarin: el modelo permite construir un demo de agente telefonico full-duplex en una sola GPU de 80 GiB, con latencia de frame inferior al intervalo de frame, adecuado para validar la experiencia de usuario antes de invertir en infraestructura mayor.
- Investigacion sobre cuantizacion de modelos MoE de audio: sirve como caso de estudio reproducible de PTQ calibrada por activaciones en expertos enrutados, con benchmark y configuracion de despliegue publicados.
- Evaluacion de latencia en sistemas speech-to-speech: el perfil de loopback y las metricas de RTT permiten comparar estrategias de cuantizacion (INT4 uniforme frente a calibrada) en condiciones controladas.
- Demos de personajes con voz sintetica: la combinacion de voz de referencia y descripcion de rol permite generar prototipos de personajes conversacionales para pruebas internas.
- Benchmarking de kernels Marlin y compressed-tensors: el checkpoint es util para validar el soporte nativo de Haru-122B en vLLM-Omni y medir el rendimiento de kernels INT4 en GPUs Ampere.
- Pruebas de robustez conversacional: dado que el autor documenta fallos de coherencia en mandarin, el modelo sirve para disenar protocolos de evaluacion que detecten deriva tematica y perdida de detalles en respuestas de audio.
- No recomendado para produccion en atencion al cliente real sin una evaluacion BF16 frente a INT4 y una validacion de calidad exhaustiva.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| VRAM pico (perfil single-GPU) | 73,00 GiB |
| RTT de frame P95 | 100,6 ms (frente a intervalo de frame de 133,3 ms) |
| Inicio de respuesta audible (mediana) | 1,36 s (frente a 4,43 s con INT4 uniforme G128) |
| Turnos sin respuesta | contabilizados como 7 s en la mediana |
| Ventanas de respuesta con audio audible y palabras clave esperadas | 5 de 39 |
| Tamano del checkpoint | 74,56 GB (69,44 GiB) frente a ~247 GB en BF16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 73,00 GiB pico en el perfil medido (TP 1, una conversacion, 4.096 posiciones, 512 MiB de cache KV, utilizacion de memoria 0,95).
- GPU recomendadas: GPU de clase 80 GiB (A100 80GB, H100 80GB) como punto de partida practico; arquitectura Ampere SM 8.0 validada.
- Cabe en GPU consumer: no disponible; el pico de 73 GiB supera la VRAM de las RTX 4090 (24 GB) y no hay datos de configuraciones multi-GPU consumer.
- Opciones de despliegue: vLLM 0.34.0 con vLLM-Omni (commit f2fd25ed47e3fff321b753a221d4f2cf4ba28965), configuracion haru_122b_ampere.yaml, modo eager, estado GDN en BF16, ocho frames de warmup.
- Stack de software probado: PyTorch 2.14.0+cu130, transformers 5.22.2, driver NVIDIA 595.71.05.
- Latencia y throughput: RTT de frame P95 de 100,6 ms; inicio de respuesta audible mediano de 1,36 s. No se dispone de datos de throughput en tokens o frames por segundo mas alla de estas metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru-122B-A10B-Preview-INT4-W4A16-LowLatency | 123,3B | 4.096 posiciones (perfil medido) | INT4 W4A16 en expertos, BF16 resto | Apache 2.0 | Hugging Face (1 descarga) |
| Haru-122B-A10B-Preview (BF16) | 123,3B | no disponible | BF16 | Apache 2.0 | Hugging Face (higurashi-ai) |
| INT4 uniforme G128 (referencia del benchmark) | 123,3B | no disponible | INT4 uniforme G128 | no disponible | no disponible |

No se dispone de datos de otros modelos speech-to-speech comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad conversacional degradada: el autor reporta que en pruebas con guion en mandarin solo 5 de 39 ventanas de respuesta comparables contenian audio audible y las palabras clave esperadas; las respuestas multi-turno omitieron detalles o derivaron de tema.
- Deriva tematica: en un replay digital, el checkpoint BF16 original respondio de forma audible a un plan de reunion corregido pero se desvio hacia horarios de clase y una salida al parque.
- Falta de comparacion controlada BF16 frente a INT4: el autor indica que aun se necesita una ejecucion emparejada con el mismo audio, voz de referencia, prompt y protocolo para medir el efecto de la cuantizacion en la calidad.
- Calibracion limitada: solo 1.903 posiciones de frame y tres capas calibradas (0, 24, 47); los scripts de ajuste son de cafe y viajes, lo que puede no cubrir otros dominios.
- Idioma: solo chino (zh) declarado; no hay soporte multilingue documentado.
- Contexto limitado en el perfil medido: 4.096 posiciones, insuficiente para conversaciones muy largas.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y los fallos de calidad desaconsejan su uso en produccion sin validacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero la deriva tematica observada sugiere precaucion.
- Dependencia de un stack muy concreto: vLLM-Omni con un commit especifico y una configuracion YAML; otras GPU, kernels o niveles de concurrencia requieren medir memoria y plazos de frame por cuenta propia.
- Solo 1 descarga y 0 likes en Hugging Face: sin validacion comunitaria independiente.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Twu31/Haru-122B-A10B-Preview-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview
- Limitaciones del modelo base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview#limitations
- Guia de uso del modelo base: https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview#usage
- Benchmark del autor: ./benchmark.json (incluido en el repositorio)
- Soporte nativo en vLLM-Omni: https://github.com/vllm-project/vllm-omni/commit/f2fd25ed47e3fff321b753a221d4f2cf4ba28965
