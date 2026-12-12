# Trelis/Duplex-text-2

## Resumen

Duplex-Text-2 es un modelo de lenguaje de texto en modo full-duplex desarrollado por Trelis, adaptado a partir del tower de texto del modelo Qwen/Qwen3.5-4B. Su particularidad es que no funciona con el esquema clasico de peticion-respuesta, sino sobre un reloj fijo de 80 ms (12,5 Hz): en cada tick ingiere los tokens que llegan del interlocutor, predice mediante una cabeza dedicada (`EmitHead`) si debe hablar o callar, y emite o bien un token hablado, o bien una rafaga atomica de llamada a herramienta, o bien un fragmento de razonamiento silencioso.

El modelo resuelve el problema del turn-taking nativo en conversaciones habladas o transmitidas en streaming: endpointing continuo, barge-in a mitad de frase, backchannels, conversaciones multiparticipe con etiquetas de hablante y llamadas a herramientas asincronas mientras sigue escuchando. Todo ello dentro de un unico modelo de lenguaje en lugar de una cascada de VAD, ASR, LLM y TTS con logica externa de turnos.

Con 4.205.751.296 parametros, licencia Apache 2.0 y soporte para once idiomas, es relevante ahora porque permite construir agentes conversacionales de baja latencia (presupuesto de 80 ms por tick) con razonamiento y tool calling integrados, sin depender de infraestructura propietaria. El repositorio incluye tres variantes de precision (BF16, FP8 e INT4) y las cabezas duplex en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 32 capas (24 Gated DeltaNet + 8 full attention), tower de texto de Qwen3.5-4B con cabezas duplex anadidas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana nativa de Qwen3.5-4B no especificada en la informacion; el stepping opera sobre secuencias empaquetadas con `seq_pos` monotono) |
| Tipos de cuantizacion | BF16, FP8 (FineGrainedFP8 block-128), INT4 (BitsAndBytes NF4 double-quant); cabezas duplex en FP32 |
| Idiomas soportados | en, es, fr, de, pt, it, nl, ar, hi, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en raiz, `fp8/` e `int4/` en subcarpetas); `duplex_heads.safetensors` en FP32 |

## Arquitectura y entrenamiento

El backbone es el tower de texto extraido de Qwen/Qwen3.5-4B, con 32 capas que combinan 24 capas Gated DeltaNet (atencion lineal/SSM hibrida) y 8 capas de atencion completa, y un vocabulario atado de 248.320 entradas. Sobre ese backbone, Trelis anade modulos duplex entrenados: cinco vectores aditivos de stream (`partner_emb`, `self_emb`, `tool_emb`, `think_emb`, `tick_emb`) y una `EmitHead` binaria de 2 capas con cuello de botella de 512 dimensiones que predice P(emit) a partir del estado oculto de cada tick.

El reloj se implementa con un MRoPE de 4 canales: `position_ids = [seq_pos, frame_pos, frame_pos, frame_pos]`. El canal 0 avanza de forma monotona por token de secuencia empaquetada; los canales 1 a 3 llevan `system_len + frame_idx` y se mantienen fijos durante toda una rafaga atomica de `<tool_call>` o durante el chunk de razonamiento de un tick. El stepping es de tipo deferred-self en un unico forward pass: `DuplexStreamer` empaqueta cada token hablado emitido al frente del forward del tick siguiente, y decodifica las rafagas de herramienta y los chunks de razonamiento dentro de sus ticks respectivos. El razonamiento silencioso se abre de forma selectiva con `STREAM_THINK = 6` y decodifica hasta K = 8 tokens de pensamiento por tick de 80 ms; el tool calling usa `STREAM_TOOL = 4`.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos figuran como no disponibles. La evaluacion publicada se hizo con transcripciones de texto inyectadas en el reloj de 80 ms, incluyendo transcripciones de Big Bench Audio y VoiceBench para medir el backbone de texto dentro de una cascada de voz.

## Capacidades

- Generacion de texto en streaming sobre un reloj fijo de 80 ms (12,5 Hz), con prediccion explicita de emitir o callar en cada tick.
- Razonamiento silencioso inline mediante etiquetas think, abierto de forma selectiva para logica multi-paso, aritmetica o comprobaciones de politica, con hasta 8 tokens de pensamiento por tick.
- Manejo de interrupciones a mitad de pensamiento: los tokens del interlocutor llegan antes de cada tick dentro del bloque de razonamiento activo, de modo que el modelo escucha correcciones y pivota antes de hablar.
- Endpointing nativo y turn-taking: espera en pausas a mitad de frase, produce backchannels y cede la palabra a mitad de utterance cuando le interrumpen.
- Tool calling y function calling asincrono en vivo: emite rafagas XML `<tool_call>...</tool_call>` atomicas con posicion de frame fija y sin lag inter-token, sigue escuchando mientras las herramientas se ejecutan e integra los `<tool_response>` de inmediato.
- Soporte de llamadas paralelas a herramientas.
- Conversacion multiparticipe con etiquetas de hablante: permanece en silencio durante conversaciones cruzadas entre otros participantes y responde cuando se le dirige la palabra.
- Capacidades multilingues en once idiomas (en, es, fr, de, pt, it, nl, ar, hi, ja, zh).
- Formato solo-hablado: no filtra markdown en las respuestas (0 fugas en 24 escenarios verticales).

## Casos de uso

- Agentes de voz en produccion: el modelo actua como cerebro de un pipeline ASR -> Duplex-Text-2 -> TTS, gestionando turnos, interrupciones y llamadas a herramientas dentro del mismo modelo; encaja porque el endpointing y el barge-in son nativos y el presupuesto por tick es de 80 ms.
- Atencion al cliente telefonica: conversaciones multi-turno con correcciones a mitad de frase y consultas a sistemas internos mediante tool calling asincrono, sin cortar la escucha mientras se resuelve la herramienta.
- Asistentes de reuniones multiparticipe: con etiquetas de hablante por participante, el modelo distingue cuando se le pregunta de cuando los asistentes hablan entre ellos, y puede resumir o consultar datos sin interrumpir.
- Automatizacion de operaciones con herramientas en vivo: agentes que lanzan busquedas, consultas a bases de datos o acciones sobre APIs en paralelo mientras mantienen la conversacion; la emision atomica de `<tool_call>` evita respuestas truncadas.
- Kioscos y terminales de atencion presencial: el modelo puede razonar en silencio (etiquetas think) antes de responder a preguntas con logica multi-paso o aritmetica, manteniendo la latencia dentro del reloj de 80 ms.
- Evaluacion e investigacion en interaccion conversacional: banco de pruebas para estudiar turn-taking, barge-in y calibracion temporal con un modelo abierto de 4B y licencia Apache 2.0, reproducible en una sola GPU.
- Despliegue en hardware modesto: con la variante INT4 (2,91 GB en disco, 7,64 GB de VRAM) cabe en GPUs de consumo para prototipos y demos en streaming.

## Benchmarks y rendimiento

Rendimiento de las variantes de precision, medido en una NVIDIA H200 NVL con stepping deferred-self de un forward:

| Variante | Ruta | Formato | Disco | VRAM | Top-1 vocab vs BF16 | Emit BCE held-out | ms/tick en vivo (presupuesto 80 ms) |
|---|---|---|---:|---:|---:|---:|---:|
| BF16 | `.` | safetensors BF16 fusionado | 7,86 GB | 7,84 GB | 100,0% | 0,2233 | 15,9 ms (5,04x RT) |
| FP8 | `fp8/` | FineGrainedFP8 (block-128) | 4,51 GB | 12,57 GB | 94,1% | 0,2240 | 32,4 ms (2,47x RT) |
| INT4 | `int4/` | BitsAndBytes NF4 double-quant | 2,91 GB | 7,64 GB | 82,3% | 0,2266 | 17,9 ms (4,46x RT) |

Evaluacion held-out con transcripciones de texto inyectadas en el reloj de 80 ms:

| Metrica | Duplex-Text-2 (80 ms en vivo) | Duplex-Text-1 (baseline) |
|---|---:|---:|
| Precision de decision de herramienta por voz (789 intentos) | 94,42% (0 malformadas, 0 IDs con espacios) | 94,42% (0 malformadas, 0 IDs con espacios) |
| Orquestacion multi-turno de herramientas (arnes offline 80 ms) | 13/18 | 12/18 |
| Sondas full-duplex con herramienta asincrona en vivo | 15/16 | 15/16 |
| Ceder ante barge-in a mitad de frase en menos de 1,0 s (8 sondas) | 100,0% (100,0% de uptake) | 100,0% (100,0% de uptake) |
| Formato solo-hablado en 24 escenarios verticales | 0 fugas de markdown (100,0% no silencioso) | 0 fugas (100,0% no silencioso) |
| Calibracion temporal fuera de dominio (`emit_ratio`) | 1,0555 | 1,0021 |
| Big Bench Audio, transcripciones de texto (1.000 items, 80 ms en vivo) | 83,6% | 34,9% |
| Sondas de logica congeladas (`logic_16`, exact match) | 81,2% | n/a |
| Sondas de barge-in a mitad de pensamiento (`barge_4`) | 75,0% | n/a |
| Sondas multilingues (`ml_18`, K = 8) | 77,8% (186,7 ms de lag medio) | n/a |
| Sondas multiparticipe (`mp_8`, dirigido / silencio en sidebar) | 100,0% / 87,5% | n/a |
| VoiceBench, transcripciones de texto (AlpacaEval / CommonEval / SD-QA USA) | 3,85 / 3,87 / 49,91% | 3,23 / 3,22 / 41,59% |

## Requisitos de hardware

- VRAM estimada: 7,84 GB en BF16, 7,64 GB en INT4 y 12,57 GB en FP8 (la variante FP8 ocupa mas VRAM que BF16 segun la tabla del autor, probablemente por el manejo de escalas y el materializado de bloques).
- GPU recomendadas: NVIDIA H200 NVL es la plataforma de referencia de los benchmarks; A100 y H100 son adecuadas por memoria y compatibilidad con los kernels requeridos.
- GPU de consumo: la variante INT4 (7,64 GB de VRAM) y la BF16 (7,84 GB) caben en tarjetas con 12 GB o mas, como RTX 4070 Ti, RTX 4080 o RTX 4090; en tarjetas de 8 GB el margen es muy ajustado.
- Despliegue: el quickstart oficial usa `transformers>=5.26,<6`, `safetensors`, `huggingface_hub`, `kernels>=0.19.1` y `bitsandbytes`, con carga mediante `DuplexText2.from_pretrained(..., variant=...)` y el script `duplex_inference.py` del repositorio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 15,9 ms por tick en BF16 (5,04x tiempo real), 17,9 ms en INT4 (4,46x RT) y 32,4 ms en FP8 (2,47x RT), sobre un presupuesto de 80 ms por tick en una H200 NVL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Text-2 | 4,21B | no disponible | Texto full-duplex con reloj de 80 ms, razonamiento inline y tool calling asincrono | Apache 2.0 | Hugging Face y API alojada de Trelis |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | no disponible | LLM de texto convencional por turnos | no disponible en la informacion | Hugging Face |
| Duplex-Text-1 (Trelis) | no disponible | no disponible | Version anterior del mismo enfoque duplex | no disponible en la informacion | Hugging Face |

La informacion proporcionada no incluye datos de benchmarks de otros modelos duplex comparables, por lo que la comparativa de rendimiento se limita al baseline Duplex-Text-1 recogido en la tabla de evaluacion.

## Limitaciones y advertencias

- El modelo es un tower de texto: no procesa audio de forma nativa. Para voz requiere una cascada externa de ASR y TTS; las metricas de Big Bench Audio y VoiceBench se obtuvieron con transcripciones de texto, no con audio real.
- El barge-in a mitad de pensamiento alcanza un 75,0% en las sondas `barge_4`, y el silencio en conversaciones cruzadas multiparticipe un 87,5% en `mp_8`: hay margen de error en escenarios exigentes.
- La calibracion temporal fuera de dominio (`emit_ratio` = 1,0555) se desvia mas que el baseline Duplex-Text-1 (1,0021), lo que puede traducirse en una tendencia a emitir de mas en dominios alejados de los datos de entrenamiento.
- El lag medio en sondas multilingues es de 186,7 ms con K = 8, superior al tick de 80 ms; en produccion puede notarse en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a un modelo de 4B, especialmente en razonamiento multi-paso y en la seleccion de argumentos de herramientas; la precision de decision de herramienta por voz es del 94,42%, no del 100%.
- La variante INT4 conserva solo el 82,3% del top-1 de vocabulario respecto a BF16, lo que puede degradar la calidad del texto generado.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan en la informacion los sesgos conocidos del modelo ni las condiciones de la API alojada de Trelis.
- No se especifican la longitud de contexto nativa ni el volumen y composicion de los datos de entrenamiento, lo que dificulta evaluar el riesgo de contaminacion de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/Duplex-text-2
- Demo en vivo (Space): https://huggingface.co/spaces/Trelis/Duplex-text-2
- API alojada: https://trelis.com/api/duplex-text/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
