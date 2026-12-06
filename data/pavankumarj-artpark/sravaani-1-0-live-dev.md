# PavanKumarJ-ARTPARK/SraVaani-1.0-live-dev

## Resumen

SraVaani-1.0-live es un modelo de reconocimiento automático del habla (ASR) en streaming, multilingüe, orientado a lenguas y dialectos de la India. Lo desarrolla PavanKumarJ-ARTPARK (vinculado al ecosistema ARTPARK-IISc) y se presenta como el miembro de baja latencia de la familia SraVaani, sucesor de SraVaani-0.5-live. Resuelve el problema de transcribir audio en tiempo real en un contexto lingüístico muy fragmentado: cubre 65 lenguas y dialectos indios, con conmutación de código hacia inglés.

Técnicamente es un encoder FastConformer con memoria de caché (cache-aware), un decoder TDT (Token-and-Duration Transducer) y una cabeza CTC auxiliar. Un único checkpoint permite cuatro configuraciones de latencia (1040, 480, 80 y 0 ms de lookahead) más decodificación offline de contexto completo, conmutables en tiempo de ejecución sin recargar el modelo. El tamaño es de aproximadamente 475M parámetros (433M en el encoder), con vocabulario de 16.384 tokens SentencePiece.

Es relevante porque combina latencia configurable, cobertura lingüística amplia y un empaquetado TorchScript que solo requiere PyTorch (sin NeMo). No obstante, la propia model card advierte que es una página de borrador interno: los pesos y el código aún no están publicados en el repositorio, por lo que el código de inicio rápido no funciona contra este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) + decoder TDT + cabeza CTC auxiliar |
| Parametros totales | ~475M (encoder 433M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio en streaming; configuraciones de lookahead de 1040/480/80/0 ms y modo offline) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecución en fp32 en CPU) |
| Idiomas soportados | 65 lenguas y dialectos indios más inglés (conmutación de código) |
| Licencia | MIT |
| Formato de pesos | TorchScript export con wrapper de `transformers` (no se publican pesos aún) |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer con atención cache-aware, lo que permite procesar audio por bloques manteniendo un estado de caché entre fragmentos sin recalcular el pasado. Sobre el encoder se sitúa un decoder TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, y una cabeza CTC auxiliar que puede seleccionarse al cargar el modelo con `decoder_type="ctc"`. El vocabulario pasa de 5.000 BPE en la versión 0.5 a 16.384 tokens SentencePiece en la 1.0.

La entrada es audio mono a 16 kHz, consumido fragmento a fragmento; la salida es texto, con las palabras en inglés escritas en alfabeto latino. El calendario de streaming es idéntico al de NeMo cache-aware. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información no está disponible. La innovación destacable es la conmutación en tiempo de ejecución entre cinco modos de contexto mediante `att_context_size` (notación `[izquierda, derecha]`), sin recargar el modelo.

## Capacidades

- Reconocimiento automático del habla en streaming con latencia configurable (1040, 480, 80 y 0 ms de lookahead).
- Decodificación offline de contexto completo (`[-1, -1]`) para transcripción por lotes cuando la latencia no es crítica.
- Dos decodificadores: TDT (por defecto, greedy) y CTC auxiliar.
- Cobertura de 65 lenguas y dialectos indios, incluidas lenguas programadas y lenguas regionales de bajos recursos.
- Conmutación de código hacia inglés, con salida en alfabeto latino para las palabras inglesas.
- Procesamiento de audio en vivo desde micrófono mediante `new_stream()`, `stream_audio()` y `finalize()`.
- Transcripción por fragmentos con impresión de transcripciones parciales (`verbose_chunks=True`, `--partials`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en directo de emisiones y reuniones: el modo de 480 ms de lookahead ofrece un equilibrio entre precisión y retardo (retardo de palabra PR50 de 372 ms), adecuado para subtítulos casi en tiempo real.
- Atención al cliente por voz en lenguas indias: el modelo puede transcribir conversaciones multi-turno en hindi, tamil, bengalí o telugu, y la conmutación de código permite manejar frases mixtas con inglés.
- Asistentes de voz de baja latencia: con el modo de 80 ms o 0 ms de lookahead se obtiene una respuesta ágil para interfaces conversacionales, a costa de mayor exigencia de cómputo en CPU.
- Transcripción de archivos por lotes: el modo offline (`[-1, -1]`) procesa la locución completa de una vez, útil para generar actas o archivos de audio ya grabados.
- Accesibilidad y documentación clínica o administrativa en regiones con lenguas de bajos recursos: cubre idiomas como bhojpuri, chhattisgarhi, khortha, magadhi, mizo o nyishi, evaluados en la propia model card.
- Investigación lingüística y creación de corpus: la variedad de dialectos y la salida de transcripciones parciales facilitan la anotación y el análisis de variedades poco documentadas.
- Integración en pipelines de PyTorch: al ser un export TorchScript con wrapper de `transformers`, se puede desplegar sin depender de NeMo, lo que simplifica su inclusión en servicios existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de latencia por configuración:

| `att_context_size` | Chunk | Lookahead | Retardo de palabra PR50 | Retardo de palabra PR90 |
|---|---|---|---|---|
| `[70, 13]` | 1,12 s | 1040 ms | 612 ms | 1080 ms |
| `[70, 6]` | 0,56 s | 480 ms | 372 ms | 637 ms |
| `[70, 1]` | 0,16 s | 80 ms | 273 ms | 434 ms |
| `[70, 0]` | 0,08 s | 0 ms | 239 ms | 382 ms |

En cuanto a velocidad, la model card indica que una GPU mantiene todas las configuraciones dentro del tiempo real; en CPU (fp32), los modos de 1040 ms y 480 ms van más rápido que el tiempo real, mientras que los de 80 ms y 0 ms requieren una CPU rápida. No se aportan cifras de WER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~475M parámetros, la inferencia en fp32 ronda los 2 GB de pesos, pero la cifra no está confirmada en la model card.
- GPU recomendadas: no se especifican modelos concretos; la model card solo afirma que una GPU mantiene todas las configuraciones dentro del tiempo real.
- CPU: los modos de 1040 ms y 480 ms funcionan más rápido que el tiempo real en fp32; los de 80 ms y 0 ms necesitan una CPU rápida.
- Despliegue: PyTorch con `transformers` y `trust_remote_code=True`; no requiere NeMo. Se mencionan dependencias como `sentencepiece`, `soundfile` y `huggingface_hub`.
- Latencia y throughput: se conocen los retardos de palabra por configuración (ver tabla de benchmarks); el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Latencia en streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.0-live | ~475M | 65 lenguas indias + inglés | 1040/480/80/0 ms + offline | MIT | Pesos no publicados (página de borrador) |
| SraVaani-0.5-live | no disponible | no disponible | 1040/480/80/0 ms | no disponible | Referenciado como predecesor |
| Otros modelos ASR multilingües indios | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara con su predecesor SraVaani-0.5-live, del que indica que usaba decoder CTC, vocabulario de 5.000 BPE y un primer fragmento con padding. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Página de borrador: los pesos y el código no están publicados; el código de inicio rápido no se ejecuta contra este repositorio.
- No hay resultados de WER ni de precisión publicados, por lo que no se puede evaluar la calidad de transcripción.
- En modo en vivo, las características se normalizan con las estadísticas del audio escuchado hasta el momento, de modo que las primeras palabras pueden diferir ligeramente de la transcripción del mismo archivo con `transcribe()`.
- Los modos de 80 ms y 0 ms exigen una CPU rápida si no se dispone de GPU.
- La cobertura de 65 lenguas no implica el mismo rendimiento en todas: la model card solo evalúa explícitamente 25 lenguas.
- No se documentan sesgos conocidos, riesgos de alucinación ni restricciones adicionales de la licencia MIT más allá de las habituales.
- La información sobre datos de entrenamiento, cuantización y requisitos de hardware es escasa, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/PavanKumarJ-ARTPARK/SraVaani-1.0-live-dev
- Modelo predecesor: https://huggingface.co/ARTPARK-IISc/SraVaani-0.5-live
- arXiv referenciado en los tags: arXiv:2603.28714 (no verificable en la información disponible)
