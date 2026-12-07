# Trelis/Duplex-text-2

## Resumen

Duplex-Text-2 es un modelo de lenguaje en texto pensado para conversacion en tiempo real, desarrollado por Trelis Research. Se construye a partir del backbone de texto de Qwen/Qwen3.5-4B y lo adapta a un regimen de streaming con un reloj fijo de 80 ms (12,5 Hz), en el que el modelo decide en cada tick si emite un token hablado, un bloque de razonamiento silencioso o una llamada a herramienta. El problema que aborda es el de los asistentes conversacionales full-duplex: turn-taking nativo, endpointing continuo, barge-in a mitad de frase y tool calling asincrono sin cortar la escucha.

La relevancia actual esta en que la mayoria de los LLM operan por turnos completos (peticion-respuesta), lo que obliga a encadenar VAD, ASR, LLM y TTS con latencias acumuladas. Duplex-Text-2 integra la gestion del turno dentro del propio modelo de lenguaje, con modulos duplex especificos (vectores de stream y una EmitHead binaria) y un esquema de posiciones MRoPE de cuatro canales que separa el tiempo de secuencia del tiempo de reloj.

El modelo tiene 4.205.751.296 parametros (aproximadamente 4,2 mil millones) en formato safetensors, un repositorio de 16,4 GB con tres variantes de precision (bf16, fp8 e int4), licencia PolyForm Small Business 1.0.0 con acceso condicionado en Hugging Face, y soporte declarado para once idiomas: ingles, espanol, frances, aleman, portugues, italiano, neerlandes, arabe, hindi, japones y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido extraido de Qwen3.5-4B: 32 capas (24 Gated DeltaNet + 8 de atencion completa), con modulos duplex anadidos (EmitHead y vectores de stream) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (raiz), FP8 FineGrainedFP8 block-128 (`fp8/`), INT4 BitsAndBytes NF4 double-quant (`int4/`) |
| Idiomas soportados | en, es, fr, de, pt, it, nl, ar, hi, ja, zh |
| Licencia | PolyForm Small Business 1.0.0 (acceso condicionado, gated) |
| Formato de pesos | safetensors (variantes bf16, fp8, int4) + `duplex_heads.safetensors` en FP32 |

## Arquitectura y entrenamiento

El backbone es la torre de texto de 32 capas de Qwen3.5-4B, con 24 capas Gated DeltaNet y 8 capas de atencion completa, y un vocabulario atado de 248.320 entradas. Sobre esa base, Trelis anade modulos duplex en `duplex_heads.safetensors` (FP32): cinco vectores aditivos de stream aprendidos (`partner_emb`, `self_emb`, `tool_emb`, `think_emb`, `tick_emb`) y una EmitHead binaria de 2 capas con cuello de botella de 512 dimensiones que predice P(emit) a partir del estado oculto de cada tick. El reloj se implementa con un MRoPE de cuatro canales: `position_ids = [seq_pos, frame_pos, frame_pos, frame_pos]`, donde el canal 0 avanza de forma monotona por token empaquetado y los canales 1 a 3 llevan `system_len + frame_idx`, fijos durante un burst atomico de `<tool_call>` o durante cada chunk de razonamiento por tick.

El stepping es de tipo single-forward con self diferido: `DuplexStreamer` empaqueta cada token hablado emitido al frente del unico forward del siguiente tick, mientras decodifica los bursts de `<tool_call>` y los chunks de razonamiento dentro de sus ticks respectivos. El razonamiento se activa de forma selectiva con `STREAM_THINK = 6`, abriendo etiquetas think para logica multi-paso, aritmetica o comprobaciones de politica, con hasta K = 8 tokens de pensamiento por tick de 80 ms; el tool calling usa `STREAM_TOOL = 4` para bursts XML atomicos con `frame_pos` fijo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en streaming con cadencia fija de 80 ms (12,5 Hz) y decision de emision por tick.
- Razonamiento silencioso en linea mediante etiquetas think, con hasta 8 tokens de pensamiento por tick y capacidad de escuchar correcciones del interlocutor a mitad del razonamiento.
- Tool calling y function calling asincronos: bursts XML atomicos de `<tool_call>`, llamadas en paralelo y absorcion inmediata de `<tool_response>` sin dejar de escuchar.
- Endpointing nativo y gestion de turnos: espera en pausas a mitad de frase, backchannels y cesion a mitad de enunciado ante interrupciones (barge-in).
- Conversacion multilingue en once idiomas.
- Conciencia multi-hablante en salas con etiquetas de hablante, manteniendose en silencio durante conversaciones cruzadas entre otros participantes.
- Formato apto para voz: sin fugas de markdown en los escenarios evaluados (0 fugas en 24 escenarios verticales).
- No se declaran capacidades de vision ni de audio nativo; el modelo procesa texto y transcripciones.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo actua como cerebro de texto de una cascada ASR-LLM-TTS, gestionando turnos con endpointing nativo y cediendo ante interrupciones del cliente sin esperar a terminar la frase.
- Asistentes telefonicos con barge-in: en llamadas reales, el cliente puede corregir al asistente a mitad de respuesta; el modelo procesa los tokens entrantes antes de cada tick y pivota antes de hablar.
- Orquestacion de herramientas en vivo: en un asistente de reservas o soporte, el modelo lanza `<tool_call>` atomicos para consultar APIs mientras sigue escuchando, e integra la respuesta de la herramienta en el siguiente tick.
- Salas de reunion multipartitas: con etiquetas de hablante, el modelo distingue conversaciones cruzadas, se mantiene en silencio durante sidebars y responde solo cuando se le dirige.
- Razonamiento silencioso en tareas de politica o compliance: activa etiquetas think para comprobaciones multi-paso antes de responder, sin que el usuario oiga el razonamiento.
- Evaluacion de cascadas de voz: util como backbone de texto en benchmarks de asistentes conversacionales (Big Bench Audio, VoiceBench) alimentando transcripciones a ritmo real.
- Prototipado de interfaces conversacionales de baja latencia: con un presupuesto de 80 ms por tick y margen de 5,04x en BF16 sobre H200, permite iterar en demos interactivas.

## Benchmarks y rendimiento

Resultados de la evaluacion retenida publicados en la model card, con transcripciones de texto alimentadas en vivo al reloj de 80 ms:

| Metrica | Duplex-Text-2 (live 80 ms) | Duplex-Text-1 (baseline) |
|---|---:|---:|
| Precision de decision de herramienta por voz (789 intentos) | 94,42% (0 malformados, 0 IDs espaciados) | 94,42% (0 malformados, 0 IDs espaciados) |
| Orquestacion multi-turno de herramientas (arnes offline 80 ms) | 13/18 | 12/18 |
| Sondas full-duplex con herramienta asincrona en vivo | 15/16 | 15/16 |
| Cesion ante barge-in a mitad de frase en menos de 1,0 s (8 sondas) | 100,0% (100,0% de uptake) | 100,0% (100,0% de uptake) |
| Formato solo hablado en 24 escenarios verticales | 0 fugas de markdown (100,0% no silencioso) | 0 fugas (100,0% no silencioso) |
| Calibracion temporal fuera de dominio (`emit_ratio`) | 1,0555 | 1,0021 |

Rendimiento por variante de precision, medido en una NVIDIA H200 NVL con stepping single-forward diferido:

| Variante | Formato | Disco | VRAM | Top-1 vocab vs BF16 | Emit BCE retenido | ms/tick en vivo (presupuesto 80 ms) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | safetensors fusionado BF16 | 7,86 GB | 7,84 GB | 100,0% | 0,2233 | 15,9 ms (5,04x RT) |
| FP8 | FineGrainedFP8 block-128 | 4,51 GB | 12,57 GB | 94,1% | 0,2240 | 32,4 ms (2,47x RT) |
| INT4 | BitsAndBytes NF4 double-quant | 2,91 GB | 7,64 GB | 82,3% | 0,2266 | 17,9 ms (4,46x RT) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 7,84 GB en BF16, 12,57 GB en FP8 y 7,64 GB en INT4, segun las mediciones de la model card.
- GPU de referencia: NVIDIA H200 NVL, con latencias de 15,9 ms/tick (BF16), 32,4 ms/tick (FP8) y 17,9 ms/tick (INT4) frente a un presupuesto de 80 ms.
- Cabe en GPU de consumo: con 7,84 GB en BF16 y 7,64 GB en INT4, es viable en tarjetas de 12-16 GB o mas (por ejemplo, RTX 4080/4090 o equivalentes); la variante FP8 consume mas VRAM que BF16 en esta implementacion (12,57 GB), lo que conviene tener en cuenta.
- Opciones de despliegue: la model card documenta la API `DuplexText2.from_pretrained(..., variant=...)` junto con `DuplexStreamer`; no se detalla compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el modelo opera a 12,5 ticks por segundo; el margen de tiempo real medido es de 5,04x (BF16), 2,47x (FP8) y 4,46x (INT4) respecto al presupuesto de 80 ms.
- Existe una API alojada en trelis.com y un Space de demostracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Text-2 (Trelis) | 4,2 B | no disponible | Full-duplex en texto con reloj de 80 ms, endpointing y tool calling en linea | PolyForm Small Business 1.0.0 (gated) | Hugging Face (acceso condicionado) + API alojada |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | no disponible | LLM de texto por turnos | no disponible en la informacion proporcionada | Hugging Face |
| Duplex-Text-1 (Trelis) | no disponible | no disponible | Version anterior del mismo enfoque duplex | no disponible | Hugging Face |

La comparacion cuantitativa con otros backbones full-duplex de la misma categoria no esta disponible en la informacion proporcionada; los unicos datos comparativos publicados son frente a Duplex-Text-1 en la tabla de evaluacion retenida.

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0 con acceso condicionado: el uso comercial esta restringido por requisitos de grupo empresarial, numero de empleados e ingresos ajustados por inflacion; es necesario confirmar elegibilidad o contar con permiso escrito de Trelis Research.
- El acceso en Hugging Face comparte nombre de usuario y correo con Trelis Research para gestionar la solicitud y enviar un correo de bienvenida.
- La variante INT4 conserva solo el 82,3% de coincidencia top-1 de vocabulario frente a BF16, lo que puede degradar la calidad de generacion; FP8 conserva el 94,1%.
- La calibracion temporal fuera de dominio (`emit_ratio` de 1,0555 frente a 1,0021 del baseline) sugiere una ligera desviacion en la cadencia de emision en dominios no vistos.
- El modelo esta disenado para streaming a 80 ms; su uso por turnos convencional no aprovecha las capacidades duplex y puede comportarse de forma distinta a un LLM estandar.
- No se detallan sesgos conocidos, tasas de alucinacion ni el volumen y composicion del dataset de entrenamiento en la informacion disponible.
- No se declaran capacidades de vision ni audio nativo; en cascadas de voz depende de un ASR y un TTS externos.
- La longitud de contexto no esta publicada, lo que limita la planificacion de conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/Duplex-text-2
- API alojada: https://trelis.com/api/duplex-text/
- Demo en vivo (Space): https://huggingface.co/spaces/Trelis/Duplex-text-2
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/Trelis/Duplex-text-2/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
