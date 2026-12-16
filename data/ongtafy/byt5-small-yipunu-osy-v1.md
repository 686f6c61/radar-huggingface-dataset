# ongtafy/byt5-small-yipunu-osy-v1

## Resumen

`byt5-small-yipunu-osy-v1` es un ajuste fino (versión piloto) del modelo `google/byt5-small` desarrollado por Brice Alain MAMBINGA MBIBA en el marco de las ONG TAFY y OSDY (programas PROSY-IA y VOSANU IA). Su propósito es la normalización ortográfica del yipunu (código ISO 639-3 `puu`, lengua bantú B.43) desde grafías fragmentadas o heterogéneas hacia la Ortografía Estandarizada del Yipunu (OSY), basada en el Alfabeto Estandarizado del Yipunu (ASY).

El modelo emplea una arquitectura encoder-decoder T5 a nivel de bytes, con 299.637.760 parámetros, lo que le permite operar sin tokenizador de subpalabras y manejar de forma robusta variantes ortográficas, fragmentaciones morfológicas y caracteres diacríticos propios del yipunu. Está pensado como paso previo de limpieza dentro de pipelines lingüísticos mayores, no como traductor ni generador libre.

Su relevancia radica en que aborda un cuello de botella habitual en lenguas de bajos recursos: la falta de una norma ortográfica consistente en los corpus digitales. Al estandarizar texto antes de alimentar otros sistemas (traducción, ASR, TTS, búsqueda), mejora la calidad de todo el pipeline. La licencia CC BY-NC-SA 4.0 restringe el uso comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 a nivel de bytes (encoder-decoder, text-to-text) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | yipunu (`puu`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un transformer encoder-decoder de la familia T5 que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabras. Esta decisión es especialmente adecuada para el yipunu, ya que evita problemas de vocabulario cerrado y permite representar cualquier variante ortográfica, incluyendo caracteres diacríticos y grafías no estándar.

El ajuste fino se realizó sobre un corpus paralelo interno verificado de pares «yipunu fragmentado → OSY», procedente de los trabajos de las ONG TAFY y OSDY y de los programas PROSY-IA y VOSANU IA. Las reglas de normalización aplicadas incluyen: soldadura de morfemas fragmentados, eliminación de grafemas no atestiguados en yipunu (`c`, `h`, `q`, `x`), supresión de acentos vocálicos sobre la vocal `e` y preservación de los marcadores tonales. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Normalización ortográfica monolingüe del yipunu fragmentado hacia la norma OSY.
- Reconstitución y soldadura morfológica de palabras divididas o mal segmentadas.
- Estandarización de grafías antiguas o heterogéneas hacia el alfabeto ASY.
- Eliminación de grafemas no atestiguados y de acentos vocálicos no normativos.
- Preservación de marcadores tonales durante la normalización.
- Procesamiento a nivel de bytes, lo que le permite manejar cualquier cadena UTF-8 sin errores de vocabulario.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No está diseñado para traducción francés ↔ yipunu ni para generación libre.
- Capacidades multilingües: únicamente yipunu (`puu`).

## Casos de uso

- Limpieza previa de corpus para pipelines de traducción automática: el modelo normaliza texto yipunu fragmentado antes de alimentar un sistema francés ↔ yipunu, reduciendo la variabilidad ortográfica que degrada la calidad de la traducción.
- Estandarización de transcripciones ASR: las salidas de reconocimiento de voz en yipunu suelen presentar grafías inconsistentes; este modelo las lleva a OSY antes de almacenarlas o indexarlas.
- Preparación de datos para TTS: un modelo de síntesis de voz necesita entradas homogéneas; la normalización previa garantiza pronunciación consistente.
- Construcción de corpus de referencia: investigadores que digitalizan textos históricos en yipunu pueden pasar las transcripciones por el modelo para obtener una capa normalizada, siempre con validación humana posterior.
- Indexación y búsqueda documental: la normalización permite que variantes ortográficas de una misma palabra se recuperen bajo una forma canónica en un motor de búsqueda o base de datos.
- Digitalización de materiales educativos: textos escolares o catequéticos con grafías mixtas se normalizan a OSY para su uso en materiales didácticos estandarizados.
- Preprocesamiento en proyectos de preservación lingüística: las ONG y equipos académicos pueden aplicar el modelo en lote sobre archivos para homogeneizar la ortografía antes de publicarlos en repositorios abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los pesos (299,6 M de parámetros), más overhead de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2-4 GB.
- VRAM estimada en fp16/bf16: en torno a 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (biblioteca nativa del modelo), `vLLM`, `TGI`, `llama.cpp` (si se convierte a GGUF) y `Ollama` (mediante conversión). El formato nativo es safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ongtafy/byt5-small-yipunu-osy-v1` | 299,6 M | no disponible | Normalización ortográfica yipunu → OSY | CC BY-NC-SA 4.0 | Hugging Face |
| `google/byt5-small` | ~300 M | 512 bytes (configuración estándar de ByT5-small) | Text-to-text general multilingüe | Apache 2.0 | Hugging Face |
| `google/mt5-small` | ~300 M | 512 tokens | Text-to-text multilingüe | Apache 2.0 | Hugging Face |

El modelo se diferencia de `google/byt5-small` y `google/mt5-small` en que está especializado en una tarea muy concreta (normalización ortográfica del yipunu) y en una única lengua de bajos recursos, mientras que los modelos base son genéricos y multilingües. No se dispone de comparativas con otros modelos específicos de yipunu en la información proporcionada.

## Limitaciones y advertencias

- Es una versión piloto (`v1`): toda salida generada debe ser validada por un hablante competente antes de incorporarse a un corpus de referencia.
- Uso comercial prohibido sin autorización escrita previa del autor (CC BY-NC-SA 4.0).
- Atribución obligatoria al autor (Brice Alain MAMBINGA MBIBA — ONG TAFY / ONG OSDY / PROSY-IA / VOSANU IA) en cualquier publicación, cita o modelo derivado.
- Licencia copyleft (SA): los modelos derivados deben distribuirse bajo la misma licencia.
- No está diseñado para traducción ni para generación libre; usarlo fuera de su ámbito (normalización monolingüe) produce resultados no fiables.
- Riesgo de alucinación en entradas muy degradadas o fuera de distribución: el modelo puede «inventar» una normalización plausible pero incorrecta.
- Cobertura limitada a un único idioma (`puu`) y a una única norma ortográfica (OSY/ASY).
- No se han publicado métricas de evaluación, por lo que no es posible cuantificar su precisión real.
- El modelo base ByT5 opera a nivel de bytes, lo que implica secuencias más largas que un modelo con tokenizador de subpalabras; la longitud de contexto efectiva no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ongtafy/byt5-small-yipunu-osy-v1
- Modelo base: https://huggingface.co/google/byt5-small
- Paper de ByT5: https://arxiv.org/abs/2105.13626
- Repositorio de transformers: https://github.com/huggingface/transformers
