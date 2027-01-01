# Tabahi/mbfa-fallback

## Resumen

mbfa-fallback (también denominado p4mbfa · fallback) es un codificador de fonemas y alineador forzado basado en una CNN sin contexto, desarrollado por el usuario Tabahi como sucesor de CUPE / p3cupe. Su función es asignar etiquetas de fonemas a cada trama de 5 ms de audio y localizar los límites entre fonemas mediante un decodificador de Viterbi segmental sobre una secuencia de fonemas conocida, refinado a precisión sub-trama.

El modelo opera con un campo receptivo de 38,9 ms y clasifica cada trama a partir de como máximo 120 ms de audio, por lo que no puede aprender las fonotácticas de ningún idioma. Se entrenó con 63 idiomas de FLEURS (480 h) y alcanza 14,9 millones de parámetros. Es relevante para tareas de alineación forzada multilingüe y segmentación de fonemas en pipelines de reconocimiento de voz, con la particularidad de generalizar a idiomas no vistos durante el entrenamiento (inglés, griego y urdu).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (context-free CNN), con decodificador de Viterbi segmental |
| Parametros totales | 14.938.739 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 38,9 ms, ventana máxima de audio de 120 ms por trama de 5 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 63: af, am, ar, as, az, be, bg, bs, ca, cmn, cs, cy, da, de, es-419, et, fa, fi, fil, fr, ga, gl, hi, hr, hu, hy, id, is, it, ja, ka, kk, ko, lb, lt, mi, mk, mr, ms, mt, nb, ne, nl, or, pl, ps, pt-BR, ro, ru, sd, sk, sl, sr, sv, sw, ta, te, th, tr, uk, uz, vi, yue |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (inferencia); checkpoint de entrenamiento en PyTorch Lightning (.ckpt, pickle) |

## Arquitectura y entrenamiento

La arquitectura es una CNN puramente local: cada trama de 5 ms se clasifica a partir de un máximo de 120 ms de audio, con un campo receptivo de 38,9 ms. El modelo dispone de tres cabezas de salida: `ph` (270 etiquetas de tokens locales de fallback, incluyendo `<blank>`, `SIL`, `noise` y `<unk>`), `phg` (15 grupos de fonemas dorados compartidos entre grupos de idiomas) y `tone` (22 valores de tono compartidos entre grupos de idiomas). Los límites entre fonemas se obtienen con un decodificador de Viterbi segmental sobre la secuencia de fonemas conocida, refinado a precisión sub-trama en el cruce de las posteriores vecinas.

El entrenamiento se realizó desde pesos aleatorios sobre el split de entrenamiento de FLEURS (63 idiomas, 480 h) con un nivel de ruido de 0,04 (~28 dB SNR). El checkpoint seleccionado corresponde al experimento `mf01a`, época 4, elegido entre 8 épocas según la precisión de inicios de palabra en WildPhonemes dentro de 25 ms (mitad de ajuste de los hablantes, 11 idiomas: ar, es, fr, ja, ko, ru, ta, th, vi, yue, zh). El inglés, el griego y el urdu se excluyeron del entrenamiento y del ajuste para evaluar la generalización a idiomas no vistos. TIMIT y Buckeye no se usaron ni para entrenar ni para elegir el checkpoint.

## Capacidades

- Reconocimiento de fonemas locales a partir de audio en tramas de 5 ms, con 270 etiquetas de tokens.
- Alineación forzada de texto a audio: dada una secuencia de fonemas conocida, localiza los límites entre fonemas con decodificación de Viterbi segmental y refinamiento sub-trama.
- Segmentación de fonemas con resolución temporal en milisegundos (error absoluto medio de 16,14 ms en TIMIT sobre límites emparejados).
- Capacidad multilingüe: 63 idiomas de FLEURS en un solo modelo, con tokens no vinculados a idioma.
- Generalización a idiomas no vistos: resultados evaluados en inglés, griego y urdu, reservados fuera del entrenamiento.
- Predicción de grupos de fonemas (`phg`, 15 etiquetas) y valores de tono (`tone`, 22 etiquetas).
- Exposición de posteriores logarítmicas por trama de las tres cabezas mediante `encode`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de reconocimiento y alineación de fonemas.

## Casos de uso

- Alineación forzada de transcripciones en pipelines de ASR: dado el audio y la secuencia de fonemas producida por G2P (por ejemplo, `zerzabar.G2P().phonemize`), el modelo devuelve los intervalos `start_ms` y `end_ms` de cada fonema con refinamiento sub-trama, útil para etiquetado a nivel de fonema de corpus.
- Generación de datasets de segmentación fonética multilingüe: con 63 idiomas cubiertos y 59,41 % de precisión en inicios de palabra dentro de 25 ms en WildPhonemes, permite anotar automáticamente corpus de entrenamiento de modelos acústicos.
- Evaluación de calidad de pronunciación: comparando los límites predichos con los de referencia se pueden detectar inserciones, omisiones o pausas inesperadas en grabaciones de lectura.
- Estimación de tasas de habla y detección de silencios: la etiqueta `SIL` y los límites entre fonemas permiten segmentar turnos de habla en grabaciones largas sin modelos de VAD adicionales.
- Adaptación a nuevos idiomas: el repo incluye el checkpoint de entrenamiento para reanudar el ajuste o entrenar un nuevo grupo de idiomas sobre el troncal y la cabeza `phg` compartida.
- Procesamiento de audio de baja latencia: al operar por tramas de 5 ms con ventana máxima de 120 ms, el modelo es apto para tareas de segmentación en streaming o de bajo coste de memoria.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 59,41 |
| `wild_acc_25ms_holdout` | 58,64 |
| `wild_acc_25ms_unseen_el` | 59,38 |
| `wild_acc_25ms_unseen_en` | 55,22 |
| `wild_acc_25ms_unseen_ur` | 64,98 |
| `timit_f1_25ms` | 71,88 |
| `timit_f1_10ms` | 53,63 |
| `timit_abs_err_ms` | 16,14 |

`wild_*`: porcentaje de inicios de palabra colocados dentro de la tolerancia de la referencia corregida manualmente en WildPhonemes (Common Voice, nunca usado en entrenamiento). `tune` es la mitad de hablantes que eligió el checkpoint; `holdout` es la otra mitad. `timit_*`: 400 clips de TIMIT (inglés, nunca entrenado) fonemizados con zerzabar 0.1.7, alineados y comparados con los límites manuales de TIMIT: F1 a 25 ms y 10 ms, y error absoluto medio de los límites emparejados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 14,9 millones de parámetros en safetensors y un tamaño de repo de 0,1 GB, la huella es reducida.
- GPU recomendadas: no se especifican GPU concretas; por tamaño, el modelo es apto para cualquier GPU de consumo y también para CPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (no se dispone de cifras de latencia medidas).
- Opciones de despliegue: biblioteca `p4mbfa` del repositorio `tabahi/bfa_models` con `MbfaAligner.from_pretrained("Tabahi/mbfa-fallback")`; `from_pretrained` descarga solo `config.json` y `model.safetensors`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| mbfa-fallback (p4mbfa) | 14,9 M | Trama de 5 ms, ventana máxima de 120 ms | AGPL-3.0 | Hugging Face `Tabahi/mbfa-fallback` |
| CUPE / p3cupe (predecesor) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de alineación forzada (p. ej. Montreal Forced Aligner, Whisper-based aligners) | no disponible | no disponible | no disponible | no disponible |

No se han publicado tablas comparativas con otros modelos en la información disponible más allá de la mención a CUPE / p3cupe como predecesor.

## Limitaciones y advertencias

- Los tokens son pronunciaciones de diccionario gold de zerzabar 0.1.7 (inventario `9438371ed6dd`), no transcripciones fonéticas de lo realmente pronunciado; la salida refleja lo esperado según el diccionario, no variantes acústicas reales.
- El modelo no puede aprender fonotácticas de ningún idioma por su carácter local (campo receptivo de 38,9 ms, ventana máxima de 120 ms), lo que limita el uso de contexto lingüístico.
- Es un alineador forzado: requiere la secuencia de fonemas conocida; no realiza reconocimiento de voz libre.
- Los tokens no están ligados a idioma; el alineamiento en idiomas no entrenados "puede funcionar, sin probar" según la model card.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre el código que lo incorpora o modifica y sobre la prestación como servicio en red; revisar implicaciones antes de uso comercial propietario.
- El checkpoint de entrenamiento incluido es un pickle de PyTorch Lightning: cargarlo solo si se confía en el repositorio, por riesgo de ejecución de código.
- Los resultados de TIMIT son de inglés no visto y se evaluaron una sola vez tras elegir el checkpoint, con la media de dos mitades de clips.
- Riesgo de alucinación: no aplicable en el sentido de generación de texto; el riesgo se traslada a alinear fonemas incorrectamente cuando el texto no coincide con el audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-fallback
- Código de inferencia y entrenamiento (`p4mbfa/`): https://github.com/tabahi/bfa_models
- Proyecto zerzabar (G2P y tokens gold): https://github.com/tabahi/zerzabar
- Dataset de entrenamiento: google/fleurs
