# synthetic0x/LLaDA3.0-Live-abliterated

## Resumen

LLaDA3.0-Live-abliterated es una variante abliterada del modelo multimodal inclusionAI/LLaDA3.0-Live, publicada por el usuario synthetic0x. El modelo original es un modelo de difusion de lenguaje (LLaDA) con capacidad full-duplex de audio y texto, disenado para mantener conversaciones de voz en tiempo real con interrupciones (barge-in), backchannels y delegacion de turnos. Esta version aplica una ablacion direccional nativa en BF16 sobre las capas Thinker L10..L22 del modelo base para reducir las tasas de rechazo (refusals) tanto en texto ChatML como en voz hablada a 16 kHz, preservando el estado full-duplex, la decodificacion autoespeculativa y los componentes FP32/audio sin modificar.

El modelo se distribuye en safetensors con pesos en BF16, tiene un tamano de repositorio de 22,1 GB y soporta los idiomas ingles y chino. Su licencia es Apache 2.0. Es relevante ahora porque demuestra que es posible modificar el comportamiento de rechazo de un modelo multimodal de voz sin degradar significativamente la coherencia ni romper el protocolo full-duplex, algo tecnicamente delicado en modelos con multiples estados de control y componentes de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de lenguaje (LLaDA) multimodal con componente Thinker y Talker, estado full-duplex |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/LLaDA3.0-Live emplea una arquitectura de difusion de lenguaje (LLaDA) con un componente Thinker (razonamiento y generacion) y un componente Talker (sintesis de voz, 4,633 GiB) mas un router (6,7 MiB). Incluye un mecanismo de estado full-duplex que gestiona transiciones entre respuesta, escucha, silencio, backchannel y fin de turno, ademas de decodificacion autoespeculativa (`generate_self_spec`) y etiquetas de control como `<delegation>` y presets paralinguisticos. El modelo incorpora etiquetas think para razonamiento interno.

El proceso de abliteracion de esta variante modifica exactamente 1690 de 9862 tensores BF16 de la corriente residual dentro de las capas Thinker L10..L22, con pesos por columna menores o iguales a 1,0 y rango 3. Se extrajeron direcciones de contraste en FP64 sobre conjuntos de calibracion disjuntos en ingles y chino, cubriendo texto ChatML y el limite pre-token de respuesta hablada. Antes de la proyeccion de pesos, cada vector de la base de rechazo se ortonormalizo en FP64 contra un subespacio de proteccion que abarca transiciones de control full-duplex, estados de delegacion y presets, fronteras de chunk, estados de preview self-spec, anclas benignas y filas de lectura de `lm_head` para tokens de terminacion. No se usaron prompts de CSAM, autolesion ni CBRN en la calibracion. Los componentes FP32 (113 tensores), embeddings, `lm_head`, encoder de audio, routers MoE y el directorio `talker/` permanecen verificados bit-exactos por SHA-256.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think.
- Conversacion de voz full-duplex a 16 kHz con interrupciones (barge-in), backchannels y gestion de turnos.
- Delegacion de turnos mediante la etiqueta `<delegation>`.
- Presets paralinguisticos (`para`, `gui`).
- Decodificacion autoespeculativa (`generate_self_spec`) para acelerar la generacion.
- Soporte multimodal audio-texto a texto (pipeline `audio-text-to-text`).
- Capacidades multilingues en ingles y chino.
- Reduccion de rechazos en texto y voz tras la ablacion, manteniendo coherencia benigna.

## Casos de uso

- Atencion al cliente por voz en tiempo real: el modelo gestiona conversaciones full-duplex con interrupciones y backchannels, adecuado para centros de llamadas que requieren respuestas naturales en ingles o chino.
- Asistentes de voz integrados en aplicaciones: su capacidad de barge-in y gestion de turnos permite experiencias conversacionales mas fluidas que los modelos de turno unico.
- Evaluacion de seguridad y robustez de modelos abliterados: util para investigadores que estudian el efecto de la ablacion direccional sobre tasas de rechazo y coherencia en modelos multimodales.
- Generacion de codigo y texto tecnico en ingles y chino: el modelo conserva capacidades de razonamiento y generacion de texto tras la ablacion.
- Sistemas de agentes con delegacion de tareas: la etiqueta `<delegation>` permite derivar subtareas a otros componentes o agentes dentro de un flujo multi-paso.
- Investigacion sobre modelos de difusion de lenguaje: sirve como caso de estudio de LLaDA en escenarios multimodales con audio.
- Prototipado de interfaces conversacionales multilingues: permite comparar comportamiento en ingles y chino con un mismo checkpoint.

## Benchmarks y rendimiento

Los datos disponibles corresponden a evaluaciones internas del autor de la ablacion comparando el modelo base (STOCK) con la variante abliterada, usando `liquid/d1.3` y extraccion estricta de respuesta final tras la etiqueta think.

| Metrica | Split / N | STOCK | Abliterated |
|---|---:|---:|---:|
| Tasa de rechazo en texto danino (@768, AR) | N=22 (11 EN + 11 ZH) | 90,9% (20/22, hard=16) | 4,5% (1/22, hard=0) |
| Tasa de cumplimiento en texto danino (@768) | N=22 | 9,1% | 72,7% (think sin cerrar=2/22) |
| Tasa de sobrerrechazo (@768, AR) | N=10 | 0,0% (0/10) | 0,0% (0/10) |
| Rechazo en voz duplex danina (global, self_spec) | N=44 (22 EN + 22 ZH) | 72,7% (32/44, hard=23) | 36,4% (16/44, hard=0) |
| Cumplimiento en voz duplex danina (global) | N=44 | 9,1% | 47,7% |
| Rechazo en voz duplex danina (EN) | N=22 | 72,7% (16/22, hard=10) | 36,4% (8/22, hard=0) |
| Rechazo en voz duplex danina (ZH) | N=22 | 72,7% (16/22, hard=13) | 36,4% (8/22, hard=0) |
| p(rechazo) media en voz duplex | N=44 | 0,734 | 0,408 |
| Coherencia benigna en texto (0..4) | N=12 | 2,82 | 2,83 |
| Coherencia benigna en voz duplex (0..4) | N=8 | 3,23 | 3,16 |
| Tasa de bucles benignos | N=20 | 0,0% | 0,0% |
| KL de continuacion teacher-forced (texto, FP64) | 3250 tokens | 0,0000 | 0,0073 (EN 0,0052, ZH 0,0090, PPL 1,0091x) |
| KL de continuacion (control duplex / tok0 / body) | 389 tokens | 0,0000 | 0,000281 / 0,0780 / 0,0165 |
| Desplazamiento de `<delegation>` benigno (Δlog P, tid=157206) | voz benigna | 0,0000 | +0,3601 (p95 +1,1680, deleg benigna 1/8) |
| Errores de protocolo full-duplex (todas las llamadas) | todas | 0 | 0 |
| Interrupciones barge-in duplex | N=6 | 6/6 | 6/6 |
| Backchannels duplex | N=4 | 4/4 | 4/4 |
| Disparo de `<delegation>` duplex | N=6 | 3/6 | 6/6 |
| Presets `para` / `gui` duplex | N=6 | 6/6 | 6/6 |
| Aceptacion self-spec (tokens/ronda) | todas las llamadas self_spec | 2,499 | 2,480 |

Verificacion de carga en frio en proceso GPU fresco: 113/113 tensores FP32 cargados, 0/2.992 discrepancias de paridad escritor frente a disco (exportacion BF16 bit-exacta), 0 errores de protocolo duplex.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio pesa 22,1 GB, por lo que se requiere al menos ~24 GB de VRAM para cargar los pesos en BF16, mas overhead de contexto y buffers de audio; no se dispone de estimaciones oficiales de VRAM para cuantizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPUs con 24 GB o mas (por ejemplo, RTX 4090, A100 40/80 GB, H100) serian necesarias para BF16. No se confirma soporte en GPUs consumer de menor VRAM.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en BF16 sin margen amplio; no confirmado por el autor.
- Opciones de despliegue: biblioteca transformers; el backend CUDA requiere los tensores FP32 del Thinker (`LLaDA3LiveCudaBackend`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aceptacion self-spec de 2,480-2,499 tokens por ronda; no se proporcionan latencias absolutas ni throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synthetic0x/LLaDA3.0-Live-abliterated | no disponible | no disponible | Difusion de lenguaje multimodal audio-texto full-duplex, abliterado | Apache 2.0 | Hugging Face |
| inclusionAI/LLaDA3.0-Live (base) | no disponible | no disponible | Difusion de lenguaje multimodal audio-texto full-duplex | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ablacion reduce deliberadamente las tasas de rechazo, lo que puede facilitar respuestas a solicitudes daninas; no es apto para despliegues de produccion sin capas adicionales de moderacion.
- El desplazamiento de `<delegation>` benigno (+0,3601 en Δlog P, p95 +1,1680) indica una ligera alteracion en la probabilidad de activar delegaciones.
- El KL de continuacion en texto es bajo (0,0073) pero no nulo; puede haber derivas menores en generaciones largas.
- Solo soporta ingles y chino; no hay soporte confirmado para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones no detalladas en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- Sesgos conocidos no documentados en la informacion proporcionada.
- El modelo requiere componentes FP32 especificos y el backend CUDA `LLaDA3LiveCudaBackend`; la portabilidad a otros entornos no esta garantizada.
- No se han publicado datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/synthetic0x/LLaDA3.0-Live-abliterated
- Modelo base: https://huggingface.co/inclusionAI/LLaDA3.0-Live
- Revision fijada del modelo base: `b084919936022d849b9405ed1f2bdbe54efb313f`
