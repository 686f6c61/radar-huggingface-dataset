# yashimosh/sorani-asr-zft3000

## Resumen

`sorani-asr-zft3000` es un modelo de reconocimiento automático del habla (ASR) para kurdo sorani (`ckb`, escritura árabe), desarrollado por el usuario de Hugging Face `yashimosh`. Se trata de un ajuste fino (fine-tuning) del modelo base `facebook/omnilingual-asr`, en su variante `omniASR_CTC_300M_v2`, entrenado durante 3000 pasos sobre el conjunto de entrenamiento de FLEURS en `ckb` (10,5 horas) y el Zainab Sorani Kurdish Speech Corpus (24,1 horas).

El modelo resuelve la transcripción de voz en kurdo sorani mediante una cabeza CTC, lo que evita que la decodificación genere bucles o texto inventado. Su relevancia radica en que el kurdo sorani es un idioma con pocos recursos y este checkpoint ofrece una alternativa abierta (Apache-2.0) con métricas publicadas frente a otros motores como Omnilingual 3B y MMS-kurdai.

El checkpoint se distribuye como `model.pt` (1,30 GB) a través de una release de GitHub, no como pesos en el propio repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `omniASR_CTC_300M_v2` con cabeza CTC) |
| Parametros totales | no disponible (la variante base se denomina 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo sorani (`ckb`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.pt` (checkpoint fairseq2, 1,30 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/omnilingual-asr` (`omniASR_CTC_300M_v2`) y se ajusta durante 3000 pasos sobre dos fuentes de datos: el conjunto de entrenamiento de FLEURS en `ckb` (10,5 horas) y el Zainab Sorani Kurdish Speech Corpus (24,1 horas). La decodificación es CTC, lo que implica que el modelo no puede generar bucles ni texto inventado durante la inferencia.

No se dispone de información detallada sobre la composición exacta del dataset, técnicas de regularización, hiperparámetros de entrenamiento ni innovaciones técnicas adicionales más allá del uso de la cabeza CTC y el ajuste fino sobre el modelo base de Meta. El autor advierte que el modelo aprendió la ortografía coloquial del corpus Zainab, lo que afecta a su rendimiento en habla leída con ortografía estándar.

## Capacidades

- Reconocimiento automático del habla en kurdo sorani (`ckb`, escritura árabe).
- Decodificación CTC, que impide la generación de bucles o texto inventado.
- Transcripción de habla conversacional (mejor rendimiento en el conjunto de conversación Zainab).
- Transcripción de habla leída (FLEURS, con rendimiento inferior al modelo base de 3B).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de conversaciones en kurdo sorani: el modelo está ajustado sobre el corpus Zainab y obtiene un WER de 38,1 en conversación, por lo que es adecuado para transcribir diálogos coloquiales en este idioma.
- Subtitulado de contenido audiovisual en kurdo sorani: puede integrarse en pipelines de transcripción para generar subtítulos de vídeos o grabaciones en `ckb`.
- Archivado y búsqueda de audio histórico en kurdo sorani: permite convertir grabaciones en texto indexable para su posterior búsqueda.
- Atención al cliente en kurdo sorani: puede transcribir llamadas o mensajes de voz para su procesamiento posterior en un sistema de gestión.
- Evaluación comparativa de motores ASR: el autor publica un bake-off en GitHub que permite comparar este modelo con Omnilingual 3B y MMS-kurdai en condiciones controladas.
- Investigación en ASR de bajos recursos: sirve como punto de partida para experimentos de fine-tuning en kurdo sorani y otros idiomas con pocos datos.
- Transcripción de habla leída en kurdo sorani: aunque con peor rendimiento que el modelo base de 3B (WER 33,8 frente a 24,4 en FLEURS), puede usarse en escenarios donde no se disponga de ese modelo.

## Benchmarks y rendimiento

| Test set | zft3000 | Omnilingual 3B | MMS-kurdai |
|---|---|---|---|
| Zainab conversation (180 held-out clips) | 38,1 / 13,0 | 44,8 / 17,3 | 58,3 / 18,8 |
| FLEURS read news (150 test sentences) | 33,8 / 7,5 | 24,4 / 6,2 | 38,7 / 9,5 |

Los valores son WER / CER (menor es mejor). El modelo supera a Omnilingual 3B y MMS-kurdai en habla conversacional, pero es peor que Omnilingual 3B en habla leída de FLEURS. El autor advierte que el conjunto de test Zainab comparte transcriptores con su porción de entrenamiento, por lo que la mejora en conversación es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 1,30 GB, por lo que la inferencia en precisión nativa requiere al menos esa cantidad de memoria más overhead.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint sugiere que podría caber en GPU de consumo, pero no se confirma.
- Opciones de despliegue: carga mediante `omnilingual-asr` (`ASRInferencePipeline`) y la model card de fairseq2 `finetune/sorani_zft3000.yaml` del repositorio de GitHub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Zainab | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sorani-asr-zft3000 | no disponible (base 300M) | no disponible | 38,1 | 33,8 | Apache-2.0 | GitHub release (`model.pt`) |
| Omnilingual 3B | 3B (denominación) | no disponible | 44,8 | 24,4 | no disponible | no disponible |
| MMS-kurdai | no disponible | no disponible | 58,3 | 38,7 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo aprendió la ortografía coloquial del corpus Zainab, por lo que su rendimiento en habla leída con ortografía estándar es inferior (WER 33,8 frente a 24,4 de Omnilingual 3B en FLEURS).
- La mejora en habla conversacional es optimista porque el conjunto de test Zainab comparte transcriptores con su porción de entrenamiento.
- La decodificación CTC no puede generar bucles ni texto inventado, pero eso no elimina errores de transcripción.
- El autor recomienda leer cada línea de salida como texto generado por máquina.
- La licencia Apache-2.0 del modelo base se combina con datos CC BY 4.0 (FLEURS de Google y Zainab Sorani Kurdish Speech Corpus de Zainab Salih Ageed y Sarkar Hasan Ahmed, Mendeley Data, DOI 10.17632/75vzr9vpg4.1), que deben atribuirse.
- No se dispone de información sobre sesgos, limitaciones de contexto ni restricciones adicionales para uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/yashimosh/sorani-asr-zft3000
- Repositorio GitHub (código, scores y bake-off): https://github.com/yashimosh/sorani-asr-bakeoff
- Checkpoint `model.pt`: https://github.com/yashimosh/sorani-asr-bakeoff/releases/download/weights-zft3000/model.pt
- Modelo base: `facebook/omnilingual-asr`
- Dataset FLEURS: `google/fleurs`
- Zainab Sorani Kurdish Speech Corpus: Mendeley Data, DOI 10.17632/75vzr9vpg4.1
