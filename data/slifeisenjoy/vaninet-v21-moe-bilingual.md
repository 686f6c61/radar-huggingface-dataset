# slifeisenjoy/vaninet-v21-moe-bilingual

## Resumen

VaniNet-ALA v2.1-MoE es un modelo de reconocimiento automático del habla (ASR) bilingüe (hindi y inglés) con 37,68 M de parámetros, desarrollado por el usuario slifeisenjoy y publicado en Hugging Face bajo licencia CC-BY-4.0. Emplea una arquitectura propia denominada VaniNet-ALA, que combina atención Anchor-Local, una capa FFN de mezcla de expertos dispersa con top-2 y una cabeza CTC, sin ningún encoder ni modelo de lenguaje preentrenado: se entrena desde cero sobre datos públicos curados.

La versión 2.1 continúa el piloto v2-MoE durante 19.000 pasos adicionales sobre un corpus 4,5 veces mayor (196,76 horas de audio y 76.294 enunciados, con 47.498 en hindi y 28.796 en inglés). El tokenizador compartido es un byte-level BPE de vocabulario 512 y usa decodificación beam con restricciones UTF-8 para evitar fragmentos de bytes inválidos en Devanagari.

Su relevancia radica en ser un artefacto de investigación y línea base de modelo pequeño entrenado desde cero y orientado a entornos de recursos limitados y edge, no en un ASR de calidad de producción ni en un candidato a leaderboards. Mantiene la ventana de contexto de audio dependiente de la longitud de la entrada, sin longitud de contexto textual fija documentada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VaniNet-ALA (Anchor-Local Attention + FFN MoE disperso top-2 + cabeza CTC) |
| Parametros totales | 37.682.146 (~37,7 M) |
| Parametros activos | no disponible (MoE top-2; número de expertos no especificado) |
| Longitud de contexto | no disponible (CTC sobre espectrograma; sin ventana textual fija documentada) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; fp16 usado en entrenamiento) |
| Idiomas soportados | Hindi (`hi`, Devanagari) e inglés (`en`, latino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`best.pt` con pesos solo del modelo, 151 MB fp32; `last.pt` reanudable, 453 MB) |

## Arquitectura y entrenamiento

VaniNet-ALA `v2_moe` combina atención Anchor-Local con una capa feed-forward de mezcla de expertos dispersa con selección top-2 y salida CTC. El modelo se entrena completamente desde cero: no se utiliza encoder ASR preentrenado, ni modelo de lenguaje preentrenado, ni ajuste fino sobre pesos ASR externos. El tokenizador es un byte-level BPE compartido entre ambos idiomas con vocabulario de 512 tokens (`[blank]=0`, `[unk]=1`), idéntico al del piloto.

El entrenamiento de esta versión consistió en 19.000 pasos de optimizador con lote efectivo 64 en fp16 sobre una única Tesla T4, partiendo del piloto entrenado desde cero. El conjunto de datos fue `vani-bilingual-scale-v1`, con 76.294 enunciados y 196,76 horas procedentes de fuentes públicas como google/fleurs, openslr/librispeech_asr, SPRINGLab/IndicVoices-R_Hindi, ai4bharat/Kathbath y VoiceArena/Monsoon_hi_test. El checkpoint `best.pt` corresponde al paso 17.500, con pérdida de validación de 0,5008 sobre el conjunto de desarrollo escalado de 905 enunciados. La innovación principal respecto al piloto es la decodificación beam-8 con restricciones UTF-8: un token solo se añade si el flujo de bytes decodificado sigue siendo un prefijo UTF-8 válido, lo que elimina los fragmentos `U+FFFD` en audio hindi difícil.

## Capacidades

- Reconocimiento de voz bilingüe hindi-inglés con salida en Devanagari y latino respectivamente.
- Transcripción CTC mediante decodificación greedy (argmax) o beam search con restricciones UTF-8.
- Tokenizador compartido byte-level BPE con vocabulario de 512 tokens.
- Métricas evaluadas y optimizables: WER, CER y OIWER (métrica oficial hindi `voi_oiwer`).
- Capacidad de ejecución en CPU y en GPU modesta (entrenado en Tesla T4), orientado a edge.
- No dispone de tool calling, capacidades de agente, visión, audio más allá del ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de voz en hindi y inglés en dispositivos edge: el modelo de 37,7 M de parámetros cabe en hardware modesto y permite ASR local sin servicios en la nube, adecuado para aplicaciones de privacidad.
- Línea base de investigación para ASR desde cero: útil para comparar arquitecturas MoE pequeñas con atención estándar en corpora públicos indic y comparar el impacto de la cantidad de datos a escala.
- Generación de subtítulos bilingües en contenido educativo o audiovisual donde el audio alterna hindi e inglés; el decodificador beam-8 con restricciones UTF-8 mantiene integridad de caracteres Devanagari.
- Evaluación de decodificadores CTC: permite experimentar en rendimiento entre greedy y beam-8 restringido y medir el coste en tiempo de decodificación.
- Preprocesado de grandes corpora de habla india para minería de datos o creación de datasets de texto transcrito con datos públicos de recursos limitados.
- Prototipado de pipelines ASR con monitorización de WER/CER/OIWER en una CPU local (RTFx 27,5–33,4× greedy y 19,8–58,2× beam-8 en Intel i5-1235U).

## Benchmarks y rendimiento

Resultados en porcentaje (menor es mejor). `OIWER` es la métrica oficial hindi `voi_oiwer` para VoiceArena Monsoon y una lattice de una palabra por hueco en transcripciones normalizadas en el resto.

| Conjunto | Idioma | Enunciados | Métrica | Piloto v2-MoE (greedy) | v2.1 greedy | v2.1 beam-8 |
|---|---|---|---:|---:|---:|---:|
| Curated test | hi | 94 | WER | 64,56 | 39,12 | 37,48 |
| Curated test | hi | 94 | CER | 28,96 | 15,77 | 15,48 |
| Curated test | hi | 94 | OIWER | 63,99 | 38,95 | 37,48 |
| Curated test | en | 407 | WER | 40,84 | 25,71 | 25,23 |
| Curated test | en | 407 | CER | 17,63 | 10,46 | 10,23 |
| FLEURS `test` | hi | 418 | WER | 64,15 | 39,73 | 38,35 |
| FLEURS `test` | hi | 418 | CER | 28,75 | 16,37 | 16,21 |
| FLEURS `test` | hi | 418 | OIWER | 63,06 | 39,09 | 38,32 |
| FLEURS `test` | en | 647 | WER | 68,44 | 55,65 | 55,27 |
| FLEURS `test` | en | 647 | CER | 33,95 | 26,18 | 26,00 |
| LibriSpeech `test-clean` | en | 2.620 | WER | 42,55 | 26,23 | 25,88 |
| LibriSpeech `test-clean` | en | 2.620 | CER | 17,93 | 10,09 | 9,89 |
| VoiceArena Monsoon `test` (público) | hi | 753 | WER | 83,23 | 61,14 | 59,43 |
| VoiceArena Monsoon `test` (público) | hi | 753 | CER | 46,53 | 30,16 | 29,90 |
| VoiceArena Monsoon `test` (público) | hi | 753 | OIWER | 80,39 | 56,42 | 55,18 |

Referencia del piloto para el modelo denso de 19,3 M `v1` en greedy: curated hi 72,14 WER / 71,19 OIWER; curated en 48,16; FLEURS hi 71,24 WER / 69,84 OIWER; FLEURS en 74,19; LibriSpeech 49,11; Monsoon 87,13 WER / 84,57 OIWER.

La reducción de error relativo del piloto a v2.1 oscila entre el 19,2 % y el 46,5 % según conjunto y métrica. En VoiceArena Monsoon, el OIWER público de v2.1 (55,18) es aproximadamente 2× el del último sistema listado en el leaderboard hindi (28,12) y unas 4,6× el del puesto 30 (12,12, con 46 sistemas listados a 1 de enero de 2027; el ranking se hace sobre el conjunto privado).

## Requisitos de hardware

- VRAM estimada: pesos de 37,7 M en fp32 ocupan unos 151 MB; el entrenamiento se realizó en fp16 sobre una Tesla T4, por lo que la inferencia cabe con holgadura en cualquier GPU con pocos GB.
- GPU recomendadas: cualquier GPU con soporte PyTorch; el autor solo documenta la Tesla T4 para entrenamiento. No hay datos de inferencia en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no hay mediciones publicadas en tarjetas concretas.
- Opciones de despliegue: PyTorch (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La decodificación beam-8 restringida UTF-8 es Python/NumPy en CPU.
- Latencia y throughput: en CPU local (Intel i5-1235U, 12 hilos lógicos, lote 16), RTFx del forward del modelo de 27,5–33,4× en greedy y 19,8–58,2× en beam-8. El tiempo de pared total (incluyendo colación, tokenización y beam search) es de aproximadamente 185–700 s por conjunto en greedy y 130–820 s en beam-8. No se midieron tiempos en GPU T4 para v2.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / idiomas | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VaniNet-ALA v2.1-MoE | 37,7 M | Hindi + inglés; ventana de audio sin documentar | WER 37,48 curated hi; OIWER 55,18 Monsoon | CC-BY-4.0 | Hugging Face (slifeisenjoy) |
| VaniNet-ALA v2-MoE (piloto) | 37,7 M | Hindi + inglés; mismo tokenizador | 19–47 % de error relativo más que v2.1 | CC-BY-4.0 | Hugging Face, publicado |
| VaniNet-ALA v1 (denso) | 19,3 M | Hindi + inglés; CTC denso | WER 72,14 curated hi greedy; OIWER 71,19 | no disponible | citado en la model card del v2.1 |
| Sistemas del leaderboard hindi (VoiceArena Monsoon) | no disponible | Hindi | OIWER público 28,12 (último) y 12,12 (puesto 30) | no disponible | leaderboard público |

## Limitaciones y advertencias

- El propio autor declara que es un artefacto de investigación e ingeniería, no un ASR de calidad de producción ni un candidato a leaderboard.
- En VoiceArena Monsoon, el OIWER público (55,18) duplica el del último sistema del leaderboard hindi y es 4,6× el del puesto 30.
- WER alto en todos los conjuntos: 25,88 en LibriSpeech test-clean, 55,27 en FLEURS en y 59,43 en Monsoon hi.
- El modo greedy emite fragmentos de bytes inválidos `U+FFFD` en audio hindi difícil (48 de 501 enunciados en curated, 194 de 418 en FLEURS hi, 362 de 753 en Monsoon); se recomienda beam-8 para salida Devanagari.
- El beam-8 restringido UTF-8 es Python/NumPy en CPU y añade tiempo de decodificación; hay que medirlo en el hardware objetivo.
- Sesgos conocidos: no documentados; el entrenamiento usa corpus públicos de hindi e inglés con posible sesgo de dominio y acento.
- Riesgo de alucinación: no cuantificado; al ser un CTC entrenado desde cero sobre 196,76 h, la cobertura de dominios es limitada.
- Solo dos idiomas (hindi e inglés); no hay soporte para otros idiomas indic.
- Licencia CC-BY-4.0: permite uso comercial con atribución, condiciones de compartir igual no aplicables a la licencia; coincide con las fuentes de entrenamiento.
- No dispone de benchmarks en GPU ni integración documentada con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slifeisenjoy/vaninet-v21-moe-bilingual
- Piloto v2-MoE: https://huggingface.co/slifeisenjoy/vaninet-ala-v2-moe-bilingual
- Datasets citados: google/fleurs, openslr/librispeech_asr, SPRINGLab/IndicVoices-R_Hindi, ai4bharat/Kathbath, VoiceArena/Monsoon_hi_test (disponibles en Hugging Face)
- Leaderboard de VoiceArena (referencia en la model card): no disponible como URL específica
