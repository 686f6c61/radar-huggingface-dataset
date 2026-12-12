# Trelis/Duplex-text-1

## Resumen

Duplex-Text-1 es un modelo de lenguaje de texto en streaming y full-duplex desarrollado por Trelis, adaptado a partir de Qwen/Qwen3.5-4B. Su proposito es resolver un problema concreto de los asistentes conversacionales: la gestion natural de turnos en tiempo real. En lugar de operar por turnos cerrados (esperar a que el usuario termine de hablar y generar una respuesta completa), el modelo corre sobre un reloj fijo de 80 ms (12,5 Hz) y decide en cada tick si debe emitir un token hablado, permanecer en silencio o lanzar una llamada a herramienta.

La innovacion central es la integracion nativa de endpointing continuo, backchanneling (breves asentimientos), cesion ante interrupciones a mitad de frase (barge-in) y tool calling asincrono en vivo dentro de un unico modelo de lenguaje en streaming. Cuando el modelo decide invocar una herramienta, emite la llamada XML completa de forma atomica dentro del mismo tick, eliminando la latencia entre argumentos, y sigue escuchando mientras la herramienta se ejecuta.

Con 4.205.751.296 parametros (aproximadamente 4,2 mil millones), una torre de texto de 32 capas y licencia Apache 2.0, esta pensado como backbone para pipelines de voz conversacional de baja latencia. Es relevante ahora porque cubre un hueco practico: la mayoria de los LLM no estan disenados para operar sobre un reloj de frames ni para gestionar interrupciones, y este modelo lo hace de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (24 capas Gated DeltaNet + 8 capas de atencion completa), adaptado para full-duplex con MRoPE de 4 canales |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (FineGrainedFP8 block-128), INT4 (BitsAndBytes NF4 double-quant) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 en raiz, FP8 en `fp8/`, INT4 en `int4/`; cabezas duplex en `duplex_heads.safetensors` FP32) |

## Arquitectura y entrenamiento

El backbone es la torre de texto extraida de Qwen/Qwen3.5-4B: 32 capas compuestas por 24 capas Gated DeltaNet (atencion lineal) y 8 capas de atencion completa, con un vocabulario atado de 248.320 entradas. Sobre esta base, Trelis anade modulos duplex (`duplex_heads.safetensors`, 5,3 MB en FP32): cuatro vectores aditivos aprendidos (`partner_emb`, `self_emb`, `tool_emb`, `tick_emb`) y una `EmitHead` binaria de 2 capas con cuello de botella de 512 que predice `P(emit)` a partir del estado oculto de cada tick.

El protocolo de stepping empaqueta los tokens en cuatro flujos: sistema (`STREAM_SYSTEM = 0`, incluye esquemas JSON de herramientas), interlocutor (`STREAM_PARTNER = 1`), token de avance del tick (`STREAM_TICK = 2`), asistente (`STREAM_SELF = 3`) y herramienta (`STREAM_TOOL = 4`). Se usa un MRoPE de 4 canales donde `position_ids = [seq_pos, frame_pos, frame_pos, frame_pos]`; el canal 0 avanza de forma monotona por token y los canales 1 a 3 llevan `system_len + frame_idx`, fijado durante toda una rafaga atomica de `<tool_call>`. El `DuplexStreamer` aplica un esquema de "single-forward deferred-self": cada token emitido se empaqueta al frente del siguiente pase forward, y las rafagas de llamada a herramienta se decodifican de forma greedy dentro del mismo tick.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en streaming sobre un reloj fijo de 80 ms (12,5 Hz) con prediccion de emision por tick.
- Endpointing continuo nativo: tolera pausas a mitad de frase y arranca la respuesta al completarse el turno.
- Backchanneling: emite asentimientos breves y naturales durante el habla del interlocutor.
- Barge-in: cede a mitad de frase cuando llega nuevo habla del interlocutor (100% de cesion en menos de 1,0 s en las pruebas reportadas).
- Tool calling y function calling asincrono en vivo, con rafagas atomicas de `<tool_call>...</tool_call>` sin latencia entre argumentos.
- Ejecucion no bloqueante: tras emitir una llamada, sigue escuchando, admite correcciones de parametros o interrupciones y reanuda al recibir `<tool_response>`.
- Entrada de texto en streaming simple, sin necesidad de marcas de tiempo por palabra en inferencia.
- Capacidades multilingues: solo ingles.
- No se reporta soporte de vision ni de audio nativo (es un backbone de texto; el audio entra via ASR externo).

## Casos de uso

- Atencion al cliente por voz: el modelo gestiona conversaciones multiturno sobre el reloj de 80 ms, espera pausas naturales y responde en cuanto el cliente termina, lo que reduce la sensacion de latencia en lineas de soporte.
- Agentes telefonicos con herramientas: al emitir llamadas atomicas a funciones (consultar pedidos, reservas, estado de cuenta) y seguir escuchando mientras se ejecutan, permite flujos donde el usuario puede corregir un dato a mitad de la consulta.
- Asistentes de voz para reservas y agenda: el endpointing nativo y la tolerancia a pausas encajan con peticiones habladas fragmentadas, y el tool calling cubre la escritura en calendarios o sistemas de reserva.
- Triaje y recepcion virtual en sanidad o servicios publicos: el backchanneling y la cesion ante interrupciones permiten conversaciones mas humanas en las que el usuario puede interrumpir para corregir sintomas o datos.
- Integracion en pipelines de ASR en streaming: el modelo consume tokens comprometidos de un ASR en vivo y se puede emparejar con un detector acustico de barge-in (como `Trelis/barge-in-detector`) para entornos ruidosos.
- Prototipado de agentes conversacionales de baja latencia: al ofrecer variantes BF16, FP8 e INT4 en el mismo repositorio, permite iterar en una sola GPU y desplegar despues con menor huella de disco o VRAM.
- Evaluacion de estrategias de turn-taking: util como banco de pruebas para investigar calibracion de emision, solapamiento de habla y silencio mutuo en dialogos cerrados.

## Benchmarks y rendimiento

Metricas de comportamiento reportadas por el autor (evaluacion held-out sobre tool calling por voz y turn-taking):

| Metrica | Duplex-Text-1 (80 ms en vivo) | Referencia / baseline |
|---|---:|---:|
| Precision en decision de herramienta por voz (263 casos x 3 = 789 intentos) | 94,42% | 84,92% (Qwen3.5-4B por turnos) |
| Precision / recall de herramienta | 92,55% / 84,88% | 66,53% / 81,28% |
| Precision sin herramienta (evitar llamadas innecesarias) | 93,88% | 82,99% |
| Llamadas malformadas (de 789 intentos) | 0 | 0 |
| Orquestacion multiturno de herramientas (arnes offline 80 ms) | 12/18 (66,7%) | n/a |
| Sondas full-duplex con herramienta asincrona (espera, correccion de argumentos, paralelo, inyeccion) | 15/16 (93,8%) | n/a |
| Calibracion de tasa de emision (ratio predicho/observado) | 1,021 | 1,000 (ideal humano) |
| Calibracion de solapamiento con interlocutor (ratio predicho/observado) | 0,829 | 1,000 (ideal humano) |
| BCE de `EmitHead` held-out | 0,2336 nats | 0,3833 sin entrenar |
| Silencio mutuo / solapamiento de habla en llamadas en bucle cerrado | 32,0% / 0,87% | 35,2% / 2,21% (referencia humana real) |
| Barge-in a mitad de frase en vivo (8 sondas): cesion en 1,0 s / uptake | 100,0% / 100,0% | n/a |
| Formato solo hablado en 24 escenarios de politica (fugas de markdown) | 0 fugas (79,2% de reglas) | 50 fugas (45,8%, Qwen3.5-4B por turnos) |

Rendimiento de inferencia medido en una sola NVIDIA H200 NVL con stepping deferred-self de 1 forward:

| Variante | Ruta | Formato | Disco | VRAM | Top-1 vocab vs BF16 | BCE de emision held-out | ms/tick medio en vivo (presupuesto 80 ms) |
|---|---|---|---:|---:|---:|---:|---:|
| BF16 | `.` | BF16 merged safetensors | 7,86 GB | 7,91 GB | 100,0% | 0,2336 | 18,9 ms (4,24x RT) |
| FP8 | `fp8/` | FineGrainedFP8 (block-128) | 4,51 GB | 12,58 GB | 94,7% | 0,2337 | 32,4 ms (2,47x RT) |
| INT4 | `int4/` | BitsAndBytes NF4 double-quant | 2,91 GB | 7,59 GB | 89,4% | 0,2346 | 21,9 ms (3,65x RT) |

## Requisitos de hardware

- VRAM de inferencia segun la tabla del autor: 7,91 GB en BF16, 12,58 GB en FP8 y 7,59 GB en INT4.
- GPU de referencia para las mediciones: NVIDIA H200 NVL (una sola unidad).
- Cabe en GPU de consumo con al menos 8 GB de VRAM en BF16 o INT4; FP8 exige mas VRAM por el formato de pesos (12,58 GB), por lo que requiere tarjetas de gama alta (RTX 4090, RTX 5090 o superiores).
- Opciones de despliegue: el modelo se carga con `DuplexText1.from_pretrained(..., variant=...)` sobre `transformers>=5.24,<6`, con `safetensors`, `huggingface_hub`, `kernels>=0.18.2,<0.19.0` y `bitsandbytes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,9 ms por tick en BF16 (4,24x tiempo real), 21,9 ms en INT4 (3,65x RT) y 32,4 ms en FP8 (2,47x RT), siempre dentro del presupuesto de 80 ms por frame.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Text-1 | 4,2B | no disponible | Full-duplex 80 ms con endpointing y tool calling en vivo | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | ~4B | no disponible | LLM por turnos, base del modelo | no disponible en esta ficha | Hugging Face |
| Trelis/barge-in-detector | no disponible | no disponible | Detector acustico de barge-in, complementario | no disponible en esta ficha | Hugging Face |

La comparacion cuantitativa directa con alternativas full-duplex de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones de muy larga duracion.
- La calibracion de solapamiento con el interlocutor (0,829 frente al ideal 1,000) indica que el modelo tiende a infraestimar el solapamiento respecto a la referencia humana.
- La orquestacion multiturno de herramientas en el arnes offline alcanza 12/18 (66,7%), por lo que los flujos complejos de varias herramientas aun fallan en un tercio de los casos.
- En entornos ruidosos o con interrupciones por debajo de 300 ms bajo retardo de ASR, el autor recomienda emparejar con un detector acustico de barge-in externo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede generar contenido incorrecto, especialmente en llamadas a herramientas con argumentos inferidos.
- El modelo depende de un reloj de frames y de un protocolo de stepping especifico; no es un reemplazo directo de un LLM convencional en pipelines por turnos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones heredadas del modelo base Qwen/Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/Duplex-text-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Detector de barge-in complementario: https://huggingface.co/Trelis/barge-in-detector
