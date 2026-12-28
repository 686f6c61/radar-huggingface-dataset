# Xylolabs/dots.scribe-Tenstorrent-Tensix

## Resumen

dots.scribe es un modelo de reconocimiento automático de voz (ASR) con diarización de hablantes desarrollado por dots studio, orientado a escenarios de conversación solapada ("cocktail party"). Se construye sobre la arquitectura MoE Thinker de Qwen3-Omni y detecta y transcribe explícitamente hablantes concurrentes, en lugar de descartar el solapamiento. La versión aquí descrita, `dots.scribe-Tenstorrent-Tensix`, es una cuantización comunitaria publicada por Xylolabs con pesos empaquetados en formato tile para aceleradores Tenstorrent Tensix, en precisión BFP4/BFP8.

El checkpoint pesa 19,86 GB en formato empaquetado `bfp4-packed/` y corresponde a la revisión `385cc4980b99` del modelo base `dots-studio/dots.scribe`. Los expertos MoE del "thinker" de 48 capas se almacenan en `bfloat4_b`, las proyecciones de atención en `bfloat8_b`, y el encoder de audio de 32 capas, embeddings, routers, normas y LM head se mantienen en BF16 (la torre de visión, no usada, se omite). La licencia es Apache-2.0, igual que el modelo original.

Su relevancia radica en combinar ASR multihablante con diarización de extremo a extremo sin ventanas deslizantes ni diarizadores externos, y en ofrecer una ruta de despliegue para hardware Tenstorrent con un impacto medido en precisión (KL medio de 0,015480 y top-1 del 94,06% frente al checkpoint BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Thinker (Qwen3-Omni MoE) con encoder de audio de 32 capas; thinker de 48 capas; torre de visión omitida |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en expertos MoE; BFP8 (`bfloat8_b`) en proyecciones de atención; BF16 en encoder de audio, embeddings, routers, normas y LM head |
| Idiomas soportados | no disponible (la evaluacion del checkpoint base incluye splits en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tenstorrent (`bfp4-packed/`, 19,86 GB); convertible a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE Thinker de Qwen3-Omni aplicada a ASR y diarización. El componente de audio es un encoder de 32 capas que alimenta a un thinker MoE de 48 capas; en esta variante cuantizada, los expertos del thinker usan BFP4 y las proyecciones de atención BFP8, mientras que el resto de componentes críticos para la estabilidad numérica permanecen en BF16. Los pesos se empaquetan en tiles específicos para los núcleos Tensix de Tenstorrent (Blackhole y Wormhole), lo que permite cargarlos directamente en ese hardware o desempaquetarlos a BF16 con la herramienta `tensix-bfp-gptq`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el modelo base. La cuantización comunitaria de Xylolabs se ha validado en NVIDIA H200 (PyTorch) comparando contra el checkpoint BF16 del thinker en WikiText-2, chat, texto reservado y splits bilingües inglés/coreano, con un KL medio de 0,015480 y un top-1 del 94,06%. No hay innovaciones técnicas adicionales documentadas en la información disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) con detección explícita de habla solapada.
- Diarización de hablantes de extremo a extremo, sin diarizador externo ni ventanas deslizantes.
- Transcripción concurrente de múltiples hablantes en conversaciones tipo "cocktail party".
- Salida en formatos JSON, RTTM, SRT y VTT.
- Procesamiento de audio de reuniones y sesiones multihablante.
- Capacidad multilingüe: no documentada en la model card de la variante cuantizada; los splits de evaluación del modelo base incluyen inglés y coreano.
- Tool calling, agentes y razonamiento multi-paso: no documentadas para esta variante.

## Casos de uso

- Transcripción de reuniones multihablante: el modelo detecta y transcribe hablantes que se solapan, algo habitual en reuniones presenciales y videollamadas, sin necesidad de segmentar previamente el audio ni de ejecutar un diarizador separado.
- Generación de subtítulos con identificación de hablante: la salida nativa en SRT y VTT permite integrar el modelo en pipelines de subtitulado que requieran etiquetar quién habla en cada intervención.
- Análisis forense o periodístico de grabaciones con conversaciones cruzadas: la métrica de recall de solapamiento sostenido (91,90% en CHiME-8 NOTSOFAR-1) lo hace adecuado para recuperar intervenciones que otros sistemas descartan.
- Actas automáticas de sesiones clínicas o legales: la salida RTTM y JSON facilita el almacenamiento estructurado de turnos de palabra y marcas temporales para revisión posterior.
- Investigación en separación y diarización de voz: el modelo sirve como referencia de extremo a extremo para comparar métricas DER y de recall de solapamiento en benchmarks como CHiME-8 NOTSOFAR-1.
- Despliegue en hardware Tenstorrent: la variante Tensix permite ejecutar el modelo en aceleradores Wormhole o Blackhole con pesos ya empaquetados, útil en entornos de borde o centros de datos con esa plataforma.
- Evaluación y reproducción de cuantizaciones BFP4/BFP8: el repositorio incluye scripts de verificación y desempaquetado a BF16, lo que permite auditar la fidelidad de la cuantización antes de desplegar.

## Benchmarks y rendimiento

Resultados del modelo base `dots-studio/dots.scribe` en el benchmark blind single-channel CHiME-8 NOTSOFAR-1 (160 sesiones):

| Metrica | Valor |
|---|---|
| Recall de solapamiento sostenido (`SOR@0.6s`) | 91,90% |
| `DER@0.25s` | 5,43% |
| `tcp@5s` | 23,25% |

Fidelidad de la cuantización BFP4 frente al checkpoint BF16 del thinker, medida en NVIDIA H200 (PyTorch):

| Carpeta | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 `bfp4-packed/` | 19,86 GB | 0,017229 | 0,014337 | 0,014874 | 0,015480 | 94,06% |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete cuantizado ocupa 19,86 GB en disco y el modelo base en BF16 es sensiblemente mayor.
- GPU recomendadas: no documentadas para esta variante; la validación de fidelidad se realizó en NVIDIA H200.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole y Wormhole), para los que están empaquetados los pesos.
- Cabe en GPU de consumo: no disponible; el tamaño de 19,86 GB en BFP4 sugiere que no cabe en GPUs consumer de 16 GB o menos, pero no hay datos confirmados.
- Opciones de despliegue: el modelo base soporta vLLM v0.32.0; esta variante se carga con `tensix-bfp-gptq` (verificación y desempaquetado a BF16) y la librería `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe (BF16) | no disponible | no disponible | 91,90% SOR@0.6s, 5,43% DER@0.25s en CHiME-8 NOTSOFAR-1 | Apache-2.0 | Hugging Face |
| dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| dots.scribe-Tenstorrent-Tensix (BFP4) | no disponible | no disponible | KL medio 0,015480; top-1 94,06% frente a BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo no están documentados.
- Riesgo de alucinación en transcripciones: no cuantificado en la información disponible.
- La variante cuantizada omite la torre de visión del modelo base, por lo que no soporta entradas visuales.
- Los idiomas soportados no están documentados en la model card de esta variante; la evaluación del modelo base se limita a inglés y coreano.
- La cuantización BFP4 introduce una degradación medible frente a BF16 (KL medio de 0,015480 y top-1 del 94,06%), que puede ser relevante en dominios sensibles.
- Los pesos están empaquetados para hardware Tenstorrent; para usar en GPU es necesario desempaquetar a BF16 con `tensix-bfp-gptq`.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las notas de `NOTICE` sobre la revisión fuente y las modificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Modelo base (revisión): https://huggingface.co/dots-studio/dots.scribe/tree/385cc4980b994879b5659d1df2ed4995fb28ef77
- Variante FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/dots.scribe-tenstorrent-tensix/
- Repositorio dots.scribe: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Sitio de dots studio: https://studio.dots.ai/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- MANIFEST: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix/blob/main/MANIFEST
