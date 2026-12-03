# Trelis/Duplex-text-1

## Resumen

Duplex-Text-1 es un modelo de lenguaje de texto en streaming y full-duplex desarrollado por Trelis Research, adaptado a partir de `Qwen/Qwen3.5-4B`. Su particularidad es que no funciona por turnos cerrados, sino sobre un reloj fijo de 80 ms (12.5 Hz): en cada tick ingiere los tokens nuevos del interlocutor procedentes de un ASR en streaming, predice una probabilidad de emisión `P(emit)` mediante una cabeza dedicada (`EmitHead`) y decide si emite un token hablado o un bloque atómico de llamada a herramienta. Esto integra de forma nativa la detección de fin de turno (endpointing), las respuestas de retroalimentación breve (backchannels), la cesión ante interrupciones a mitad de frase y el tool calling asíncrono en vivo dentro de un único modelo.

El modelo resuelve un problema concreto de los asistentes de voz y de los agentes conversacionales: la latencia y la rigidez del esquema por turnos. Al mantener la escucha activa mientras se ejecuta una herramienta y al decodificar de forma atómica los argumentos XML de la llamada dentro del mismo tick, elimina el retardo inter-token de 80 ms en los argumentos estructurados. El backbone es la torre de texto de 32 capas de Qwen3.5-4B, con 24 capas Gated DeltaNet y 8 capas de atención completa, y un vocabulario ligado de 248.320 entradas.

Con 4.205.751.296 parámetros totales, el modelo se distribuye en tres variantes de precisión (BF16, FP8 e INT4) dentro del mismo repositorio, con licencia PolyForm Small Business 1.0.0 y acceso condicionado mediante gate en Hugging Face. Es relevante ahora porque traslada patrones de voz full-duplex al texto puro, lo que permite construir agentes conversacionales con herramientas sin necesidad de orquestadores externos de turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (24 capas Gated DeltaNet + 8 capas de atención completa), torre de texto de Qwen3.5-4B con cabezas duplex añadidas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (FineGrainedFP8 block-128), INT4 (BitsAndBytes NF4 double-quant) |
| Idiomas soportados | en (inglés) |
| Licencia | PolyForm Small Business 1.0.0 (acceso condicionado, `license: other`) |
| Formato de pesos | safetensors (BF16 fusionado en raíz, `fp8/` e `int4/` en subcarpetas); cabezas duplex en `duplex_heads.safetensors` FP32 |

## Arquitectura y entrenamiento

El backbone es la torre de texto extraída de `Qwen/Qwen3.5-4B`: 32 capas, de las cuales 24 son Gated DeltaNet y 8 son de atención completa, con un vocabulario ligado de 248.320 entradas. Sobre ese backbone se añaden los módulos duplex (`duplex_heads.safetensors`, 5,3 MB en FP32): cuatro vectores aditivos de stream aprendidos (`partner_emb`, `self_emb`, `tool_emb`, `tick_emb`) y una `EmitHead` binaria de 2 capas con cuello de botella de 512 que predice `P(emit)` a partir del estado oculto de cada tick.

El empaquetado de streams preserva el prefijo nativo `<|im_start|>system` de Qwen3.5 (`STREAM_SYSTEM = 0`, incluidos los esquemas JSON dentro de etiquetas tools). En cada frame de 80 ms, los tokens entrantes del interlocutor van por `STREAM_PARTNER = 1` (`partner_emb`), las respuestas de herramientas `<tool_response>` por `STREAM_TOOL = 4` (`tool_emb`), un token de avance `tick_emb` (`STREAM_TICK = 2`) consulta la `EmitHead` y el `lm_head`, y los tokens emitidos por el asistente o los bloques atómicos de llamada van por `STREAM_SELF = 3` (`self_emb`). El modelo usa un MRoPE de 4 canales con reloj de pared: `position_ids = [seq_pos, frame_pos, frame_pos, frame_pos]`, donde el canal 0 avanza de forma monótona por token empaquetado y los canales 1 a 3 llevan `system_len + frame_idx`, fijo durante todos los tokens de un bloque atómico de llamada. El stepping es de tipo *single-forward deferred-self*: `DuplexStreamer` empaqueta cada token emitido al frente del siguiente pase forward, mientras decodifica los bloques de llamada de forma atómica dentro del tick que los emite. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en streaming sobre un reloj fijo de 80 ms (12.5 Hz).
- Endpointing continuo nativo: tolera pausas a mitad de frase y arranca la respuesta en cuanto el turno se completa.
- Tool calling y function calling asíncronos: emite bloques atómicos `<tool_call>...</tool_call>` con argumentos decodificados de forma voraz en el mismo tick, sin retardo inter-token de 80 ms.
- Ejecución no bloqueante: tras emitir una llamada, sigue escuchando en el reloj de 80 ms, espera `<tool_response>` en `STREAM_TOOL = 4` y gestiona interrupciones o correcciones de parámetros durante la espera.
- Backchannels: emite reconocimientos breves naturales mientras el interlocutor habla.
- Cesión ante interrupciones a mitad de frase (barge-in yielding).
- Entrada de texto en streaming sin marcas de tiempo numéricas por palabra.
- Soporte de esquemas de herramientas JSON en el prefijo de sistema.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo se conecta a un ASR en streaming y emite texto que un TTS convierte en voz, con endpointing nativo que evita temporizadores externos de silencio y reduce la latencia percibida de turno.
- Agentes telefónicos con herramientas: al mantener la escucha durante la ejecución de una herramienta, puede consultar un CRM o un calendario y responder en cuanto llega el resultado, gestionando interrupciones del usuario mientras espera.
- Atención al cliente automatizada multi-turno: los backchannels y la cesión ante barge-in permiten conversaciones naturales donde el usuario puede corregir o interrumpir sin romper el flujo.
- Integración en pipelines de agentes con function calling: los bloques atómicos de llamada con argumentos sin lag de 80 ms encajan en orquestadores que exigen estructura XML estricta y tolerancia cero a llamadas malformadas.
- Sistemas de dictado o subtitulado interactivo: la entrada de texto en streaming sin marcas de tiempo por palabra simplifica el acoplamiento con transcriptores en vivo.
- Pruebas de barge-in y corrección de parámetros: los probes de full-duplex con tool asíncrono (espera, corrección de argumentos, llamadas en paralelo, inyección) lo hacen adecuado para validar detectores acústicos de interrupción como `Trelis/barge-in-detector`.
- Investigación en interacción conversacional: sirve como banco de pruebas para estudiar calibración de emisión, turn-taking y tool calling en vivo sobre un modelo de 4B.

## Benchmarks y rendimiento

Métricas de precisión e inferencia publicadas por el autor (H200 NVL, stepping deferred-self de 1 forward):

| Variante | Ruta | Formato | Disco | VRAM | Top-1 vocab vs BF16 | Emit BCE held-out | ms/tick en vivo (presupuesto 80 ms) |
|---|---|---:|---:|---:|---:|---:|---:|
| BF16 | `.` | safetensors fusionado | 7,86 GB | 7,91 GB | 100,0% | 0,2336 | 18,9 ms (4,24x RT) |
| FP8 | `fp8/` | FineGrainedFP8 block-128 | 4,51 GB | 12,58 GB | 94,7% | 0,2337 | 32,4 ms (2,47x RT) |
| INT4 | `int4/` | BitsAndBytes NF4 double-quant | 2,91 GB | 7,59 GB | 89,4% | 0,2346 | 21,9 ms (3,65x RT) |

Métricas de comportamiento con hablantes reales:

| Métrica | Duplex-Text-1 (80 ms en vivo) | Referencia / baseline |
|---|---:|---:|
| Precisión de decisión de herramienta por voz (263 casos no forzados x 3 = 789 intentos) | 94,42% | 84,92% (Qwen3.5-4B por turnos) |
| Precisión / recall de herramienta | 92,55% / 84,88% | 66,53% / 81,28% |
| Precisión sin herramienta (evitar llamadas innecesarias) | 93,88% | 82,99% |
| Llamadas a herramienta malformadas (de 789 intentos) | 0 | 0 |
| Tasa de éxito en orquestación multi-turno de herramientas (arnés offline de 80 ms) | 12/18 (66,7%) | n/a |
| Probes full-duplex con herramienta asíncrona en vivo (espera, corrección de argumentos con barge-in, paralelo, inyección) | 15/16 (93,8%) | n/a |
| Calibración de tasa de emisión held-out (ratio pred/obs) | 1 (dato truncado en la model card) | n/a |

## Requisitos de hardware

- VRAM estimada: 7,91 GB en BF16, 12,58 GB en FP8 y 7,59 GB en INT4 según las mediciones del autor.
- GPU recomendadas: el benchmark se realizó en una NVIDIA H200 NVL; por el tamaño, cualquier GPU con al menos 8 GB de VRAM efectiva puede ejecutar BF16 o INT4.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); FP8 requiere más VRAM efectiva (12,58 GB), por lo que necesita tarjetas de 16 GB o más.
- Opciones de despliegue: el autor proporciona `DuplexText1.from_pretrained(..., variant=...)` y `DuplexStreamer`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 18,9 ms por tick en BF16 (4,24x tiempo real), 21,9 ms en INT4 (3,65x) y 32,4 ms en FP8 (2,47x), todos dentro del presupuesto de 80 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Full-duplex 80 ms | Tool calling asíncrono | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Duplex-Text-1 | 4,21B | no disponible | Sí | Sí, atómico y no bloqueante | PolyForm Small Business 1.0.0 | Hugging Face con gate |
| Qwen3.5-4B (base) | ~4B | no disponible | No | Sí, por turnos | según Qwen | Hugging Face |
| Alternativas full-duplex de texto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se declaran otros idiomas.
- Licencia PolyForm Small Business 1.0.0 con acceso condicionado: el uso comercial está restringido por requisitos de grupo empresarial, número de empleados e ingresos ajustados por inflación; es necesario confirmar elegibilidad o contar con permiso escrito de Trelis Research.
- El gate de Hugging Face comparte el nombre de usuario y el correo con Trelis Research para gestionar el acceso.
- No se detalla la longitud de contexto soportada, lo que impide planificar conversaciones largas con garantías.
- La tasa de éxito en orquestación multi-turno de herramientas es del 66,7% (12/18), inferior a la de los probes de full-duplex en vivo; conviene validar flujos multi-paso antes de producción.
- El ratio de calibración de emisión aparece truncado en la model card ("1"), por lo que no puede evaluarse la calibración completa.
- En salas ruidosas o con interrupciones inferiores a 300 ms bajo latencia de ASR, el autor recomienda combinarlo con un detector acústico de barge-in externo.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- Las métricas de latencia proceden de una H200 NVL; en GPU de consumo el margen frente al presupuesto de 80 ms puede reducirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/Duplex-text-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Detector de barge-in recomendado: https://huggingface.co/Trelis/barge-in-detector
- Licencia PolyForm Small Business 1.0.0: https://polyformproject.org/licenses/small-business/1.0.0/
