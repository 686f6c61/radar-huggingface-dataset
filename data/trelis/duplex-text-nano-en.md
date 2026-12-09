# Trelis/duplex-text-nano-en

## Resumen

Duplex-Text-Nano-EN es un modelo de lenguaje en streaming de texto completo (full-duplex) desarrollado por Trelis Research, derivado del tower de texto de Qwen/Qwen3.5-0.8B. Con 752 millones de parametros, esta disenado para operar sobre un reloj fijo de 80 ms (12,5 Hz) e ingerir tokens del interlocutor a medida que llegan, decidiendo en cada tick si emitir un token hablado o una llamada a herramienta atomica. Resuelve el problema de la conversacion en tiempo real: turn-taking nativo, tolerancia a pausas, backchanneling y barge-in a mitad de frase.

La innovacion principal es su protocolo de stepping: cuatro canales de entrada (system, partner, tool, self) empaquetados mediante vectores aditivos aprendidos y un EmitHead que predice la probabilidad de emision en cada frame. Las llamadas a herramienta se decodifican de forma atomica dentro del mismo tick, eliminando la latencia inter-token de 80 ms en los argumentos estructurados, y la ejecucion asincrona permite seguir escuchando mientras la herramienta se ejecuta.

Es relevante para desarrolladores que construyen agentes de voz o asistentes conversacionales de baja latencia y bajo coste: ofrece un backbone compacto (1,42 GB en BF16) con variantes FP8 e INT4, licencia PolyForm Small Business y metricas publicadas de comportamiento en conversaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (18 Gated DeltaNet + 6 atencion completa), hidden size 1024, vocabulario ligado de 248.320 |
| Parametros totales | 752.393.024 (0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, FP8 (FineGrainedFP8 block-128), INT4 (BitsAndBytes NF4 double-quant) |
| Idiomas soportados | Ingles (en) |
| Licencia | PolyForm Small Business 1.0.0 (acceso con gate en Hugging Face) |
| Formato de pesos | safetensors (BF16 en raiz, FP8 en `fp8/`, INT4 en `int4/`); cabezas duplex en `duplex_heads.safetensors` FP32 (~2,1 MB) |

## Arquitectura y entrenamiento

El backbone es el tower de texto extraido de Qwen/Qwen3.5-0.8B: 24 capas con 18 capas Gated DeltaNet (atencion lineal) y 6 capas de atencion completa, hidden size 1024 y vocabulario ligado de 248.320 entradas. Sobre el se anaden modulos duplex de aproximadamente 2,1 MB en FP32: vectores aditivos de stream (`partner_emb`, `self_emb`, `tool_emb`, `tick_emb`) y un EmitHead binario de 2 capas con cuello de botella de 512 que predice P(emit) a partir del estado oculto de cada tick.

El stepping usa un MRoPE de 4 canales con reloj de pared: `position_ids = [seq_pos, frame_pos, frame_pos, frame_pos]`, donde el canal 0 avanza monotonicamente por token empaquetado y los canales 1 a 3 llevan `system_len + frame_idx`, fijado durante toda la llamada a herramienta atomica. El esquema de "single-forward deferred-self stepping" empaqueta cada token emitido al frente del siguiente forward, manteniendo una sola pasada por tick. La model card no detalla el volumen ni la composicion del dataset de entrenamiento, ni si se aplico RLHF o DPO; solo reporta metricas de calibracion de emision y BCE en held-out.

## Capacidades

- Generacion de texto en streaming a 12,5 Hz (un token o una llamada a herramienta por tick de 80 ms).
- Endpointing continuo nativo: detecta el final de turno y tolera pausas a mitad de frase.
- Backchanneling: emite reconocimientos breves naturales mientras el interlocutor habla.
- Barge-in: cede el turno a mitad de utterance cuando llega habla nueva del interlocutor.
- Tool calling y function calling con emision atomica de `<tool_call>...</tool_call>` (argumentos estructurados sin latencia inter-token).
- Ejecucion asincrona no bloqueante de herramientas, con reanudacion al recibir `<tool_response>` en el canal de stream 4.
- Entrada de texto en streaming sin necesidad de timestamps por palabra.
- Soporte de esquemas JSON de herramientas mediante el prefijo `<tools>...</tools>` en el bloque de sistema.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Atencion al cliente por voz en tiempo real: el modelo escucha por ASR en streaming, decide cuando responder y puede lanzar consultas a CRM o bases de datos como tool calls atomicas mientras sigue escuchando, sin cortar al cliente.
- Agentes telefonicos con barge-in: adecuado para lineas de soporte donde el usuario interrumpe; el modelo cede el turno a mitad de frase y conserva backchannels naturales.
- Reservas y agenda por voz: la llamada a herramienta de calendario se emite en un unico tick con argumentos completos, lo que reduce errores de parseo frente a modelos que generan JSON token a token.
- Triaje de urgencias o recepcion virtual: el endpointing nativo permite distinguir pausas de duda de final de turno, con una tasa de no-llamada del 86,22% en held-out.
- Asistentes embebidos de bajo coste: con 1,43 GB de VRAM en BF16 y 1,75 GB en INT4, cabe en GPUs de consumo y en servidores modestos para despliegues de muchos canales concurrentes.
- Prototipado de pipelines full-duplex: util como backbone ligero para investigar turn-taking y tool calling asincrono antes de escalar a modelos mayores como Duplex-Text-1 (4B).
- Kioscos y terminales interactivos: latencia media de 26,6 ms por tick en BF16 sobre RTX PRO 6000 Blackwell, con margen amplio frente al presupuesto de 80 ms.

## Benchmarks y rendimiento

Metricas de comportamiento publicadas en la model card (held-out, interlocutores reales y harness offline):

| Metrica | Duplex-Text-Nano-EN (0,8B) | Duplex-Text-1 (4B, referencia) |
|---|---:|---:|
| Precision de decision de tool en voz (263 intentos live a 80 ms) | 82,89% | 93,28% |
| Precision / recall de tool | 66,67% / 59,38% | 90,16% / 97,35% |
| Precision de no-llamada (evitar llamadas innecesarias) | 86,22% | 91,85% |
| Llamadas a herramienta malformadas | 1/263 | 0/789 |
| Orquestacion multi-turno de tools (harness offline 80 ms) | 9/18 (50,0%) | 15/18 (83,3%) |
| Sondas full-duplex con tool asincrona (16 sondas) | 12/16 (75,0%) | 15/16 (93,8%) |

Rendimiento de inferencia por variante de precision, medido en una NVIDIA RTX PRO 6000 Blackwell Server Edition con stepping deferred-self de un solo forward:

| Variante | Formato | Disco | VRAM | Top-1 vocab vs BF16 | Emit BCE held-out | ms/tick medio (presupuesto 80 ms) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | safetensors fusionado | 1,42 GB | 1,43 GB | 100,0% | 0,2385 | 26,6 ms (3,01x tiempo real) |
| FP8 | FineGrainedFP8 block-128 | 0,94 GB | 2,46 GB | 95,2% | 0,2386 | 52,8 ms (1,52x tiempo real) |
| INT4 | BitsAndBytes NF4 double-quant | 0,71 GB | 1,75 GB | 85,8% | 0,2393 | 28,3 ms (2,82x tiempo real) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: 1,43 GB en BF16, 2,46 GB en FP8 y 1,75 GB en INT4 (segun la model card, incluyendo overhead de runtime).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (referencia de benchmark); cualquier GPU con al menos 2,5 GB de VRAM libre para BF16.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), con margen para el resto del pipeline de ASR.
- Opciones de despliegue: el autor proporciona `DuplexText1.from_pretrained(..., variant=...)` y `DuplexStreamer`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 26,6 ms por tick en BF16 (3,01x tiempo real), 52,8 ms en FP8 (1,52x) y 28,3 ms en INT4 (2,82x) sobre RTX PRO 6000 Blackwell; el presupuesto por tick es de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duplex-Text-Nano-EN | 0,8B (752M) | No disponible | Full-duplex 80 ms, tool calling asincrono | PolyForm Small Business 1.0.0 | Hugging Face con gate |
| Duplex-Text-1 (Trelis) | 4B | No disponible | Full-duplex 80 ms, tool calling asincrono | No disponible en la informacion | Referencia interna del autor |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | LLM de texto general (modelo base) | No disponible en la informacion | Hugging Face |

La model card solo ofrece comparacion directa con Duplex-Text-1 (4B) del mismo autor; no se dispone de datos de otros modelos full-duplex comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Precision de tool calling notablemente inferior a la referencia de 4B: recall del 59,38% frente al 97,35%, y orquestacion multi-turno del 50,0% frente al 83,3%.
- Una llamada malformada de 263 en evaluacion live; requiere validacion y parseo defensivo en produccion.
- En habitaciones ruidosas o con interrupciones acusticas inferiores a 300 ms bajo lag de ASR, el autor recomienda combinarlo con un detector acustico de barge-in (Trelis/barge-in-detector).
- Licencia PolyForm Small Business 1.0.0: el uso comercial esta restringido por requisitos de grupo empresarial, numero de empleados e ingresos ajustados por inflacion; el acceso esta gated y comparte usuario y email con Trelis Research.
- Riesgo de alusionacion no cuantificado en la informacion disponible; al ser un modelo de 0,8B, la fidelidad factica es limitada.
- La longitud de contexto no se especifica; el diseno esta orientado a sesiones de streaming, no a documentos largos.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Depende de un reloj fijo de 80 ms y de un pipeline de ASR en streaming; no es un modelo de generacion de texto por lotes convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trelis/duplex-text-nano-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Detector de barge-in recomendado: https://huggingface.co/Trelis/barge-in-detector
- Licencia PolyForm Small Business 1.0.0: referenciada como `LICENSE` en el repositorio del modelo
