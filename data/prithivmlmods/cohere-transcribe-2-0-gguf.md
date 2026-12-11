# prithivMLmods/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) y alineamiento forzado multilingüe, publicado por Cohere y Cohere Labs en diciembre de 2026. Este repositorio concreto, mantenido por prithivMLmods, distribuye los pesos del modelo en formato GGUF para su uso con llama.cpp y otras herramientas compatibles. El modelo base tiene 2.000 millones de parámetros y se ha entrenado desde cero, no como un derivado de un modelo de lenguaje existente.

La arquitectura combina un codificador FastConformer (con RoPE, normalización QK, SwiGLU y RMSNorm), un decodificador Transformer con atención de consultas agrupadas (GQA) y dos cabezas dedicadas de timestamps en el codificador. Soporta 14 idiomas de las regiones europea, APAC y MENA, con detección automática del idioma y modos de transcripción conmutables (`verbatim` o `clean`). Genera marcas de tiempo a nivel de palabra con resolución de 10 ms en una sola pasada y también puede realizar alineamiento forzado sobre transcripciones ya existentes.

Su relevancia radica en que ocupa el primer puesto entre los modelos de pesos abiertos en el Open ASR Leaderboard, con un WER medio del 4,97 % en 9 conjuntos de evaluación y 8.718 RTFx sobre H200, además de un 8,13 % de WER en el Far-field ASR Leaderboard. Todo ello bajo licencia Apache 2.0, lo que lo hace atractivo para despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador FastConformer (RoPE, QK normalization, SwiGLU, RMSNorm) + decodificador Transformer con GQA y dos cabezas de timestamps |
| Parametros totales | 151.024.640 (modelo cuantizado en este repo); 2B en el modelo base CohereLabs/cohere-transcribe-2.0 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base se entrenó desde cero con una arquitectura híbrida específica para ASR: un codificador FastConformer que incorpora RoPE (rotary position embeddings), normalización QK, activaciones SwiGLU y RMSNorm, seguido de un decodificador Transformer con atención de consultas agrupadas. Dos cabezas dedicadas en el codificador predicen los timestamps a nivel de palabra con resolución de 10 ms, lo que permite obtener transcripción y alineamiento temporal en una única pasada hacia delante. Esta misma arquitectura permite realizar alineamiento forzado independiente sobre transcripciones ya existentes, sin necesidad de un modelo separado.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card destaca el rendimiento en las leaderboards como principal indicador de calidad, con un 4,97 % de WER medio en el Open ASR Leaderboard, un 8,13 % en el Far-field ASR Leaderboard, un 2,99 % de tasa de error media en FLEURS y un 0,00 % de alucinación en segmentos sin habla según HushBench.

## Capacidades

- Transcripción automática de voz a texto en 14 idiomas con detección automática del idioma.
- Generación de marcas de tiempo a nivel de palabra con resolución de 10 ms en una sola pasada.
- Alineamiento forzado (forced alignment) sobre transcripciones existentes.
- Dos modos de transcripción conmutables: `verbatim` (conserva muletillas y repeticiones) y `clean` (transcripción limpia).
- Buen comportamiento en audio de campo lejano (far-field), según los resultados del Far-field ASR Leaderboard.
- Baja tasa de alucinación en segmentos sin habla (0,00 % en HushBench según la model card).
- Compatibilidad con el ecosistema llama.cpp, vLLM, fast-gpu-asr, mlx-audio, transcribe.cpp, Transformers (>=5.27.0) y LiteRT-LM.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo genera timestamps a nivel de palabra con resolución de 10 ms, lo que permite construir ficheros de subtítulos (SRT, VTT) con sincronización precisa sin necesidad de un alineador posterior.
- Transcripción de reuniones y notas de voz: con detección automática de idioma y modo `clean`, se puede integrar en herramientas de actas que procesen audio multilingüe de participantes en distintas regiones (europea, APAC, MENA).
- Generación de corpus anotados para investigación lingüística: el alineamiento forzado sobre transcripciones existentes facilita anotar tiempos por palabra en corpus ya transcritos, útil para estudios fonéticos y de duración.
- Atención al cliente y centros de contacto: transcripción de llamadas grabadas para análisis de calidad, búsqueda de palabras clave y cumplimiento normativo, aprovechando el buen rendimiento en audio de campo lejano.
- Accesibilidad: generación de subtítulos en directo o diferidos para contenido audiovisual en los 14 idiomas soportados, con despliegue local mediante llama.cpp en entornos sin conectividad.
- Pipelines de datos para entrenamiento de modelos de voz: transcripción masiva de audio a gran escala con alto throughput (8.718 RTFx sobre H200 según la model card) para construir datasets de ASR o TTS.
- Búsqueda y recuperación sobre archivos de audio: indexar transcripciones con timestamps por palabra permite búsquedas que devuelvan el fragmento exacto del audio donde se pronuncia un término.

## Benchmarks y rendimiento

Datos publicados en la model card del modelo base (no verificados de forma independiente en esta ficha):

| Benchmark | Resultado |
|---|---|
| Open ASR Leaderboard (media de 9 conjuntos) | 4,97 % WER |
| Far-field ASR Leaderboard | 8,13 % WER |
| FLEURS (media) | 2,99 % error |
| HushBench (alucinación en no-habla) | 0,00 % |
| Throughput en H200 | 8.718 RTFx |

No se han publicado en la información disponible resultados desglosados por conjunto de evaluación ni comparativas numéricas con modelos concretos.

## Requisitos de hardware

- El fichero principal cuantizado en Q4_K_M ocupa 94,6 MB, por lo que el modelo principal cabe en cualquier GPU consumer e incluso en CPU.
- El proyector multimodal (mmproj) es la parte más pesada: 3,95 GB en BF16 y 2,11 GB en Q8_0. Con la versión Q8_0 del mmproj, el conjunto completo ronda los 2,2 GB, asequible para GPUs consumer de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) y para equipos con 4-8 GB de RAM/VRAM.
- Con el mmproj en BF16 (3,95 GB) más el modelo principal en BF16 (302 MB), el total ronda los 4,3 GB, cómodo en GPUs de 8 GB o más.
- Despliegue mediante llama.cpp (soporte en la rama principal según la model card), además de vLLM, fast-gpu-asr, mlx-audio, transcribe.cpp, Transformers y LiteRT-LM.
- Throughput declarado de 8.718 RTFx sobre H200 para el modelo base; no se dispone de cifras de latencia para las versiones GGUF en hardware consumer.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con alternativas concretas (parámetros, contexto, WER, licencia) más allá de la mención al modelo hermano `cohere-transcribe-2.0-nano` de 450M de parámetros, también bajo Apache 2.0. No se han publicado en la información disponible comparativas detalladas con otros modelos ASR.

## Limitaciones y advertencias

- El repositorio distribuye pesos cuantizados del modelo base; las cuantizaciones de 3 y 4 bits pueden degradar la precisión de la transcripción y de los timestamps, especialmente en audio ruidoso o con acentos marcados.
- No se dispone de información sobre sesgos por idioma, acento, género o edad en la información proporcionada.
- El modelo está especializado en ASR y alineamiento; no es un modelo de lenguaje general y no debe emplearse para generación de texto libre.
- La longitud máxima de audio procesable por segmento no se especifica en la información disponible; para audios largos será necesario segmentar.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el rendimiento en el dominio concreto (por ejemplo, audio telefónico o médico) antes de desplegar en producción.
- Las cifras de benchmarks proceden de la model card del autor y no se han verificado de forma independiente en esta ficha.
- El campo de parámetros totales del repo (151M) corresponde al modelo cuantizado alojado, no al modelo base de 2B; no confundir ambos valores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
