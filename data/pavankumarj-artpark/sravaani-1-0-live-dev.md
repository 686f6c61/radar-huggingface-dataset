# PavanKumarJ-ARTPARK/SraVaani-1.0-live-dev

## Resumen

SraVaani-1.0-live es un modelo de reconocimiento automático del habla (ASR) en streaming, multilingüe, orientado a lenguas y dialectos de la India. Lo desarrolla PavanKumarJ-ARTPARK (con referencias en la model card al repositorio ARTPARK-IISc) y es el miembro de baja latencia de la familia SraVaani, sucesor de SraVaani-0.5-live. Emplea un codificador FastConformer con mecanismo de caché (cache-aware) y un decodificador TDT (Token-and-Duration Transducer) acompañado de una cabeza CTC auxiliar.

El modelo resuelve la transcripción de audio de 16 kHz mono en tiempo real con un único checkpoint configurable en cuatro ajustes de latencia (de 1040 ms a 0 ms de lookahead) más un modo offline de contexto completo, conmutables en tiempo de ejecución sin recargar pesos. Con unos 475 M de parámetros (433 M en el codificador), cubre según la model card 65 lenguas y dialectos indios, incluyendo code-switching con inglés.

Es relevante porque aborda un nicho poco cubierto (ASR en streaming para lenguas indias de bajos recursos) con una arquitectura moderna y una licencia permisiva (MIT). No obstante, la propia model card indica que es una página en borrador de desarrollo: los pesos y el código aún no están publicados en el repositorio, por lo que los ejemplos de inicio rápido no son ejecutables contra este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) + TDT (decoder) + cabeza CTC auxiliar |
| Parametros totales | ~475 M (encoder 433 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto de atención configurable: `[70, 13]`, `[70, 6]`, `[70, 1]`, `[70, 0]` y `[-1, -1]` (offline, utterance completa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 65 lenguas y dialectos indios; evaluados en la card: as, bn, brx, doi, gu, hi, kn, mai, ml, mni, mr, ne, or, pa, sa, sd, ta, te, en, bhojpuri, chhattisgarhi, khortha, magadhi, mizo, nyishi |
| Licencia | MIT |
| Formato de pesos | TorchScript export con wrapper de `transformers` (no publicados todavía) |

## Arquitectura y entrenamiento

El modelo combina un codificador FastConformer con atención cache-aware, que permite procesar audio por bloques manteniendo un estado de caché entre chunks, y un decodificador TDT (Token-and-Duration Transducer) como cabeza principal, con una cabeza CTC auxiliar seleccionable mediante `decoder_type="ctc"`. El vocabulario es de 16 384 tokens SentencePiece, frente a los 5 000 BPE de la versión 0.5-live. Respecto a la versión anterior, el decodificador pasa de CTC a TDT y el calendario de streaming se alinea con el esquema cache-aware de NeMo.

La entrada es audio mono a 16 kHz en streaming; la salida es texto, con las palabras en inglés escritas en alfabeto latino (salida code-switched). En modo en vivo, las características se normalizan con estadísticas del audio escuchado hasta el momento (sin acceso al futuro), por lo que las primeras palabras de un flujo pueden diferir ligeramente respecto a `transcribe()` sobre el mismo fichero. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en streaming con cuatro niveles de latencia (1040, 480, 80 y 0 ms de lookahead) y modo offline de contexto completo.
- Conmutación de modo en tiempo de ejecución mediante `set_att_context_size` sin recargar el modelo.
- Decodificación TDT greedy por defecto y cabeza CTC auxiliar alternativa.
- Soporte de code-switching: palabras en inglés transcritas en alfabeto latino.
- Cobertura de 65 lenguas y dialectos indios (lenguas programadas y de bajos recursos).
- API de streaming en vivo (`new_stream`, `stream_audio`, `finalize`) para audio procedente de micrófono u otras fuentes por bloques.
- Transcripción por lotes con `transcribe()` y salida de transcripciones parciales por chunk (`verbose_chunks=True`).

## Casos de uso

- Subtitulado en tiempo real de vídeo o retransmisiones en lenguas indias: con el modo `[70, 6]` (480 ms de lookahead) se obtienen transcripciones con retardo de palabra PR50 de 393 ms, adecuado para subtítulos sincronizados.
- Asistentes de voz y agentes conversacionales para usuarios de lenguas indias: la API de streaming en vivo permite alimentar el ASR con bloques de micrófono y emitir texto parcial continuamente.
- Atención al cliente telefónica multilingüe: el modelo cubre 65 lenguas y dialectos, lo que permite transcribir llamadas de hablantes de hindi, tamil, bengalí o bhojpuri sin modelos separados por idioma.
- Transcripción de reuniones y notas de voz con code-switching hindi-inglés: la salida escribe las palabras en inglés en alfabeto latino, facilitando el procesamiento posterior del texto.
- Procesamiento por lotes de archivos de audio sin requisito de latencia: el modo `[-1, -1]` transcribe la utterance completa de una sola pasada, útil para archivado y análisis offline.
- Integración en pipelines de accesibilidad (subtítulos para personas con discapacidad auditiva) en contenidos regionales de bajos recursos, donde faltan modelos ASR específicos.
- Evaluación comparativa de ASR en lenguas indias de bajos recursos: el modelo expone configuraciones de latencia y modos de decodificación que permiten medir el compromiso precisión-latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de latencia por configuración:

| `att_context_size` | Chunk | Lookahead | Retardo de palabra PR50 | Retardo de palabra PR90 |
|---|---|---|---|---|
| `[70, 13]` | 1,12 s | 1040 ms | 649 ms | 1119 ms |
| `[70, 6]` | 0,56 s | 480 ms | 393 ms | 660 ms |
| `[70, 1]` | 0,16 s | 80 ms | 264 ms | 429 ms |
| `[70, 0]` | 0,08 s | 0 ms | 224 ms | 380 ms |
| `[-1, -1]` | utterance completa | offline | no disponible | no disponible |

No se proporcionan cifras de WER/CER por idioma ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~475 M de parámetros, una estimación orientativa en FP16 sería del orden de 1-2 GB, pero no está confirmada por el autor.
- GPU recomendadas: no disponible. La model card solo indica que en GPU cada configuración se ejecuta holgadamente dentro del tiempo real.
- Cabe en GPU consumer: no confirmado; por tamaño de parámetros es plausible, pero no hay datos publicados.
- Opciones de despliegue: TorchScript export con wrapper de `transformers` (solo PyTorch, sin NeMo); dependencias: `torch`, `transformers`, `sentencepiece`, `soundfile`, `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los retardos de palabra por configuración figuran en la tabla de benchmarks; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | Decodificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.0-live | ~475 M (encoder 433 M) | 4 modos streaming (1040-0 ms) + offline | TDT + CTC | MIT | Borrador; pesos no publicados |
| SraVaani-0.5-live | no disponible | 1040 / 480 / 80 / 0 ms | CTC | no disponible | Publicado en ARTPARK-IISc/SraVaani-0.5-live |
| Otros modelos ASR indios | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada en la información disponible es con SraVaani-0.5-live, su predecesor: cambia el decodificador de CTC a TDT (con cabeza CTC auxiliar), amplía el vocabulario de 5 000 BPE a 16 384 SentencePiece y alinea el calendario de streaming con NeMo cache-aware. No hay datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Página en borrador de desarrollo: los pesos y el código no están publicados en el repositorio, por lo que el código de inicio rápido no funciona contra este repo.
- En modo en vivo, la normalización de características usa solo el audio escuchado hasta el momento, lo que puede provocar diferencias en las primeras palabras respecto a la transcripción offline del mismo fichero.
- No se han publicado métricas de precisión (WER/CER) por idioma ni por configuración de latencia.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni riesgos específicos de alucinación.
- La cobertura declarada es de 65 lenguas y dialectos, pero la evaluación documentada en la card abarca un subconjunto de 26.
- No se especifican requisitos de hardware ni opciones de cuantización.
- Aunque la licencia es MIT, el estado de borrador impide el uso en producción hasta que se publiquen los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/PavanKumarJ-ARTPARK/SraVaani-1.0-live-dev
- Modelo predecesor: https://huggingface.co/ARTPARK-IISc/SraVaani-0.5-live
- arXiv referenciado en tags: arxiv:2603.28714 (no se ha verificado el contenido del paper en la información disponible)
