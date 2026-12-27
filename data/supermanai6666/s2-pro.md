# supermanai6666/s2-pro

## Resumen

Fish Audio S2 Pro es un modelo de texto a voz (TTS) de Fish Audio disenado para generar habla de alta fidelidad con control inline de prosodia y emocion mediante etiquetas textuales de forma libre. El sistema combina una arquitectura dual-autorregresiva con un codec de audio basado en RVQ (10 codebooks, ~21 Hz) y fue entrenado con mas de 10 millones de horas de audio en mas de 80 idiomas.

El modelo se distribuye en dos componentes asimetricos: un modulo Slow AR de 4B parametros que predice el codebook semantico principal a lo largo del eje temporal, y un modulo Fast AR de 400M parametros que genera los 9 codebooks residuales restantes en cada paso. El total de pesos publicados en el repositorio asciende a aproximadamente 4.561.852.416 parametros con un tamano de repo de 11,0 GB.

Es relevante ahora porque incorpora alineacion mediante aprendizaje por refuerzo, control inline abierto basado en texto libre en lugar de un conjunto cerrado de etiquetas, soporte de generacion multi-hablante y multi-turno, y un motor de inferencia en streaming basado en SGLang que alcanza un RTF de 0,195 con ~100 ms de tiempo hasta el primer audio sobre una H200. Ademas, la arquitectura Dual-AR es estructuralmente isomorfa a un transformer autorregresivo estandar, lo que permite heredar optimizaciones de serving propias de LLM (continuous batching, paged KV cache, RadixAttention, CUDA graphs replayed).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer dual-autorregresivo (Slow AR + Fast AR) con codec de audio RVQ (10 codebooks, ~21 Hz) |
| Parametros totales | 4.561.852.416 (Slow AR de 4B + Fast AR de 400M aproximados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 80+ idiomas: Tier 1 (ja, en, zh), Tier 2 (ko, es, pt, ar, ru, fr, de) y decenas mas (sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo, etc.) |
| Licencia | fish-audio-research-license (uso no comercial gratuito; comercial con licencia separada) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

S2 Pro emplea una arquitectura Dual-Autoregressive compuesta por dos modulos. El Slow AR (4B parametros) opera sobre el eje temporal y predice el codebook semantico principal. El Fast AR (400M parametros) genera en cada paso temporal los 9 codebooks residuales restantes, reconstruyendo el detalle acustico fino. Este diseno asimetrico mantiene la inferencia eficiente sin sacrificar fidelidad de audio. El codec de audio se basa en RVQ con 10 codebooks y una tasa de ~21 Hz. Al ser isomorfa a un transformer autorregresivo estandar, la arquitectura hereda optimizaciones de serving de SGLang como continuous batching, paged KV cache, CUDA graph replayed y prefix caching con RadixAttention.

El modelo fue entrenado con mas de 10 millones de horas de audio en mas de 80 idiomas y combina alineacion mediante aprendizaje por refuerzo con el diseno dual-autorregresivo. La liberacion incluye pesos, codigo de fine-tuning y un motor de inferencia en streaming basado en SGLang. La documentacion detalla soporte de control inline de prosodia y emocion con mas de 15.000 etiquetas unicas, ademas de etiquetas abiertas de texto libre (por ejemplo, descripciones como tono de locucion profesional o susurro en voz baja), lo que permite control a nivel de palabra. Los conjuntos exactos de datos de entrenamiento, la composicion del dataset y los metodos de alineacion concretos (RLHF/DPO) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto a voz (TTS) de alta fidelidad con detalle acustico reconstruido a traves de codebooks RVQ.
- Control inline de prosodia y emocion mediante etiquetas textuales `[tag]` de forma libre y abierta, con mas de 15.000 etiquetas unicas soportadas y descripciones libres como `[whisper in small voice]`, `[professional broadcast tone]` o `[pitch up]`.
- Etiquetas comunes documentadas: pausas, enfasis, risas, suspiros, susurros, gritos, volumen, emociones (enfado, tristeza, sorpresa, deleite), efectos (eco), acento y mas.
- Generacion multi-hablante y multi-turno.
- Inferencia en streaming de baja latencia (~100 ms hasta el primer audio).
- Soporte multilingue con 80+ idiomas y clasificacion en tiers.
- Capacidad de instruction-following aplicada al habla (instrucciones integradas en el texto).
- Compatibilidad estructural con optimizaciones de serving de LLM (batched inference, prefix caching, CUDA graphs).
- Modo thinking: no disponible / no aplica.
- Vision / audio input: no disponible.

## Casos de uso

- Audiolibros y narracion profesional: el modelo permite insertar etiquetas de pausa, enfasis, suspiro y cambios de tono dentro del texto para controlar la locucion a nivel de palabra, lo que resulta adecuado para producir narraciones largas con prosodia natural y coherente.
- Doblaje y localizacion multilingue: con soporte de 80+ idiomas y control de emocion mediante etiquetas, permite generar locuciones en distintos idiomas manteniendo el mismo estilo y caracter de la voz en cada escena.
- Atencion al cliente automatizada con voz sintetica natural: el soporte de streaming con tiempo hasta el primer audio de ~100 ms y RTF de 0,195 permite conversaciones de voz en tiempo real con respuestas de baja latencia, adecuadas para IVR y agentes telefonicos.
- Generacion de contenido para medios y publicidad: las etiquetas abiertas de tono (por ejemplo, tono de locucion profesional o incremento de tono) permiten ajustar el estilo del locutor sin reentrenar, agilizando la produccion de piezas de audio para redes y campanas.
- Asistentes de voz integrados en aplicaciones: la arquitectura hereda optimizaciones de SGLang (continuous batching, prefix caching con RadixAttention) y puede servir a multiple usuarios concurrentes en una misma GPU con throughput de 3.000+ tokens acusticos por segundo.
- Sistemas multi-hablante para dialogos y podcasts: la capacidad de generacion multi-hablante y multi-turno permite producir conversaciones con varias voces y turnos alternos en una sola pasada, util para demos, formacion y contenido conversacional.
- Accesibilidad: la generacion de voz natural en muchos idiomas, incluidos algunos con menor representacion (por ejemplo, euskera o gallego entre los listados), puede emplearse para convertir texto en audio en herramientas de lectura asistida y soporte a personas con discapacidad visual.
- Fine-tuning especifico de dominio: el repositorio incluye codigo de fine-tuning, lo que permite adaptar el modelo a estilos de voz, dominios o idiomas concretos para casos de uso verticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento publicados en la model card son metricas de inferencia sobre una unica GPU NVIDIA H200:

| Metrica | Valor |
|---|---|
| Real-Time Factor (RTF) | 0,195 |
| Time-to-first-audio | ~100 ms |
| Throughput | 3.000+ tokens acusticos/s (RTF < 0,5) |

## Requisitos de hardware

- Tamano del repo de pesos: 11,0 GB en safetensors, con un total de 4.561.852.416 parametros. La VRAM estimada para inferencia en precision completa (según los formatos del repo) se aproxima a los 11 GB de pesos mas overhead de cache KV; las cifras exactas por cuantizacion no estan disponibles.
- GPU de produccion recomendada segun la documentacion: NVIDIA H200 para las metricas publicadas (RTF 0,195, ~100 ms time-to-first-audio, 3.000+ tokens acusticos/s).
- Opciones de despliegue: motor de inferencia en streaming basado en SGLang incluido en la liberacion; estructuralmente compatible con optimizaciones LLM (continuous batching, paged KV cache, CUDA graphs replayed, RadixAttention).
- Si cabe en GPU consumer: no disponible; no se han publicado estimaciones para RTX 4090 u otras GPU de consumo, ni datos de latencia y throughput en estas GPU.
- Latencia y throughput conocidos: se detallan en la tabla de benchmarks para H200; para el resto de hardware no hay datos.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible. Los unicos datos de referencia son los propios del modelo (parametros totales ~4,56B, 80+ idiomas, arquitectura Dual-AR, licencia de investigacion).

## Limitaciones y advertencias

- Licencia: Fish Audio Research License. El uso de investigacion y no comercial es gratuito; el uso comercial requiere una licencia separada de Fish Audio (contacto business@fish.audio).
- El repo exige aceptar condiciones adicionales (extra_gated_prompt): el usuario se compromete a no generar contenido que viole DMCA o leyes locales y a declarar el uso solo no comercial, el pais y una fecha concreta.
- Riesgo de alucinacion en la generacion de audio y en la interpretacion de etiquetas: no hay informacion sobre evaluaciones de robustez.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta publicada; aunque se soportan 80+ idiomas, existe jerarquia (Tier 1: ja, en, zh; Tier 2: ko, es, pt, ar, ru, fr, de) que sugiere distintos niveles de calidad.
- Caveats para produccion: la informacion de cuantizacion y VRAM para inferencia no esta disponible; las metricas publicadas se basan en una sola H200 y no en hardware consumer. El modelo no tiene licencia comercial por defecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene verificar la integridad y el origen antes de un uso en produccion.
- El identificador de la ficha es supermanai6666/s2-pro, mientras que la model card describe Fish Audio S2 Pro; el autor del repositorio de Hugging Face no coincide con la entidad developada en la documentacion, lo que conviene aplicar como advertencia de trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/supermanai6666/s2-pro
- Informe tecnico (paper): https://huggingface.co/papers/2603.08823 y https://arxiv.org/abs/2603.08823
- GitHub: https://github.com/fishaudio/fish-speech
- Playground: https://fish.audio
- Blog / tech report: https://fish.audio/blog/fish-audio-open-sources-s2/
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
