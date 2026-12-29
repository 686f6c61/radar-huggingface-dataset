# Tabahi/mbfa-fallback

## Resumen

mbfa-fallback (también denominado p4mbfa, sucesor de CUPE / p3cupe) es un codificador de fonemas CNN sin contexto y un alineador forzado («forced aligner») desarrollado por Tabahi. Su objetivo es segmentar audio de voz en fonemas y alinear una secuencia de fonemas conocida contra la señal de audio, con precisión de sub-fotograma. Cada fotograma de 5 ms se clasifica usando como máximo 120 ms de audio (campo receptivo de 38,9 ms), de modo que el modelo no puede aprender la fonotáctica de ningún idioma en concreto.

El modelo es relevante porque unifica el alineamiento forzado multilingüe en un único conjunto de pesos entrenado desde cero sobre FLEURS (63 idiomas, 480 horas) y evaluado en idiomas que nunca vio durante el entrenamiento (inglés, griego y urdu). Con solo 14,9 millones de parámetros y un repositorio de 0,1 GB, es un modelo ligero pensado para integrarse en pipelines de procesamiento de voz, no para generación de texto.

Incluye tres cabezas de salida: `ph` (270 tokens locales del grupo «fallback»), `phg` (15 grupos de fonemas compartidos entre idiomas) y `tone` (22 valores de tono compartidos). Los límites de fonema se obtienen mediante un decodificador de Viterbi segmental sobre la secuencia de fonemas conocida, refinado a precisión de sub-fotograma en el cruce de posteriores vecinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (context-free), codificador de fonemas con decodificador de Viterbi segmental |
| Parámetros totales | 14.938.739 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (campo receptivo de 38,9 ms; ventana máxima de 120 ms por fotograma de 5 ms) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 63 idiomas: af, am, ar, as, az, be, bg, bs, ca, cmn, cs, cy, da, de, es, et, fa, fi, fil, fr, ga, gl, hi, hr, hu, hy, id, is, it, ja, ka, kk, ko, lb, lt, mi, mk, mr, ms, mt, nb, ne, nl, or, pl, ps, pt, ro, ru, sd, sk, sl, sr, sv, sw, ta, te, th, tr, uk, uz, vi, yue |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (inferencia); checkpoint de entrenamiento en PyTorch Lightning (.ckpt, pickle) |
| Librería | PyTorch |
| Dataset de entrenamiento | google/fleurs |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una CNN sin contexto que clasifica cada fotograma de 5 ms a partir de como máximo 120 ms de audio, con un campo receptivo de 38,9 ms. Al no disponer de contexto suficiente para modelar la fonotáctica de ningún idioma, el modelo se comporta como un codificador acústico-fonético genérico. Sobre las posteriores por fotograma se aplica un decodificador de Viterbi segmental que utiliza la secuencia de fonemas conocida como restricción, y los límites se refinan a precisión de sub-fotograma en el cruce de posteriores vecinas.

El entrenamiento se realizó desde pesos aleatorios sobre el split de entrenamiento de FLEURS: 63 idiomas, 480 horas, con un nivel de ruido de 0,04 (~28 dB SNR). El checkpoint seleccionado corresponde al experimento `mf01a`, época 4, elegido sobre la métrica WildPhonemes de inicios de palabra dentro de 25 ms (mitad de ajuste, media sobre ar, es, fr, ja, ko, ru, ta, th, vi, yue y zh), el mejor de 8 épocas. El griego, el inglés y el urdu se excluyeron deliberadamente del entrenamiento y de la selección del checkpoint para medir el rendimiento en idiomas nunca vistos. Las etiquetas son pronunciaciones de diccionario de zerzabar 0.1.7 (inventario gold `9438371ed6dd`), no transcripciones fonéticas de lo realmente pronunciado.

## Capacidades

- Alineamiento forzado de audio con una secuencia de fonemas conocida, con límites refinados a sub-fotograma.
- Reconocimiento y segmentación de fonemas a nivel de fotograma (5 ms).
- Codificación de audio en posteriores por fotograma para las tres cabezas (`ph`, `phg`, `tone`) mediante `aligner.encode(wav)`.
- Soporte multilingüe en 63 idiomas entrenados; el autor indica que, al no estar los tokens ligados a un idioma, otros idiomas podrían alinearse también, aunque no se ha probado.
- Manejo de valores de tono (cabeza `tone`, 22 etiquetas) compartidos entre grupos de idiomas.
- Integración con zerzabar para la conversión texto -> tokens (`zerzabar.G2P().phonemize`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni modo de razonamiento; es un modelo exclusivamente de voz/fonética.

## Casos de uso

- Alineamiento forzado de corpus de voz multilingüe: dado un audio y su transcripción fonemizada con zerzabar, el modelo devuelve los tiempos de inicio y fin de cada fonema, útil para construir datasets de voz con etiquetas a nivel de fonema en 63 idiomas.
- Subtitulado y sincronización a nivel de fonema: en pipelines de doblaje o locución, permite ajustar la duración de cada fonema para encajar la voz con una pista temporal, gracias a la precisión de sub-fotograma en los límites.
- Evaluación de pronunciación en aprendizaje de idiomas: comparando los límites predichos con los esperados se pueden detectar inserciones, omisiones o desplazamientos temporales de fonemas en grabaciones de estudiantes.
- Análisis acústico-fonético para investigación: al ser una CNN sin contexto con campo receptivo de 38,9 ms, sirve como sonda para estudiar qué información fonética es localmente distinguible sin recurrir a la fonotáctica del idioma.
- Preprocesado para modelos de voz posteriores: la segmentación por fonemas y los valores de tono pueden alimentar sistemas de síntesis, reconocimiento o conversión de voz que necesiten alineamientos precisos.
- Detección de idioma o verificación de pronunciación en habla no vista: el modelo se evaluó en inglés, griego y urdu sin entrenamiento previo, por lo que puede emplearse como línea base en idiomas no incluidos en el conjunto de entrenamiento (con la cautela de que no se ha probado en otros).
- Ajuste fino para nuevos grupos de idiomas: el checkpoint de entrenamiento permite reentrenar las cabezas `ph` y `tone` sobre el tronco congelado y la cabeza `phg` compartida, útil para añadir idiomas o dominios acústicos nuevos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 59,41 |
| `wild_acc_25ms_holdout` | 58,64 |
| `wild_acc_25ms_unseen_el` | 59,38 |
| `wild_acc_25ms_unseen_en` | 55,22 |
| `wild_acc_25ms_unseen_ur` | 64,98 |
| `timit_f1_25ms` | 71,88 |
| `timit_f1_10ms` | 53,63 |
| `timit_abs_err_ms` | 16,14 |

Las métricas `wild_*` corresponden a WildPhonemes (Common Voice, nunca usado en entrenamiento) y miden el porcentaje de inicios de palabra colocados dentro de la tolerancia de 25 ms respecto a la referencia revisada por humanos; `tune` y `holdout` son mitades disjuntas de hablantes. Las métricas `timit_*` corresponden a 400 clips de TIMIT (inglés, nunca entrenado): el texto de cada clip se fonemiza con zerzabar 0.1.7, se alinea y se comparan los inicios predichos con los límites etiquetados a mano de TIMIT (F1 a 25 y 10 ms, y error absoluto medio de los límites emparejados). No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,9 millones de parámetros en fp32 el modelo ocupa aproximadamente 60 MB de pesos, más el audio y las activaciones intermedias. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente; también puede ejecutarse en CPU para audio de duración moderada.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU con al menos unos cientos de MB de VRAM libre.
- Opciones de despliegue: el autor proporciona código de inferencia en el repositorio `p4mbfa/` de GitHub (`MbfaAligner.from_pretrained("Tabahi/mbfa-fallback")`), con carga de `config.json` y `model.safetensors`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de alineamiento forzado o reconocimiento de fonemas en la información proporcionada. El autor menciona que mbfa-fallback es el sucesor de CUPE / p3cupe, pero no se incluyen métricas de esos modelos para comparar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mbfa-fallback (p4mbfa) | 14,9 M | no aplica (CNN sin contexto, ventana de 120 ms) | AGPL-3.0 | Hugging Face (Tabahi/mbfa-fallback) |
| CUPE / p3cupe (predecesor) | no disponible | no disponible | no disponible | no disponible |
| Otros alineadores forzados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las etiquetas son pronunciaciones de diccionario de zerzabar 0.1.7, no transcripciones fonéticas de lo realmente pronunciado; esto puede introducir discrepancias en habla con variantes dialectales o errores de pronunciación.
- El modelo se entrenó sin inglés, griego ni urdu; su rendimiento en esos idiomas es zero-shot y no se ha probado en otros idiomas fuera de los 63 entrenados.
- La precisión de los límites es de 16,14 ms de error absoluto medio en TIMIT y F1 de 53,63 a 10 ms, por lo que no es adecuado para tareas que exijan precisión por debajo de la decena de milisegundos.
- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye el modelo o se ofrece como servicio en red, puede exigir la publicación del código fuente derivado. Es una restricción importante para uso comercial propietario.
- El checkpoint de entrenamiento (`ckpt/fallback_fleurs480h_mf01a_e4_wild_acc_25ms=59.41.ckpt`) es un pickle de PyTorch Lightning; el autor advierte de que solo debe cargarse si se confía en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta sesgos ni evaluaciones de robustez fuera de los conjuntos citados.
- No se dispone de información sobre cuantizaciones, latencia, throughput ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/mbfa-fallback
- Código de inferencia y entrenamiento (p4mbfa): https://github.com/tabahi/bfa_models
- zerzabar (G2P y tokens): https://github.com/tabahi/zerzabar
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
