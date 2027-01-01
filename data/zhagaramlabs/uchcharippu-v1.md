# zhagaramlabs/uchcharippu-v1

## Resumen

Uchcharippu v1 (உச்சரிப்பு, "pronunciación") es un modelo acústico de reconocimiento fonémico del tamil basado en `facebook/wav2vec2-base`, desarrollado por Zhagaram Labs. Con 94,4 millones de parámetros y una cabeza CTC sobre un inventario de 69 tokens fonémicos (tamil estándar más alófonos caldwellianos definidos en la librería `uraikal.g2p`), convierte audio de 16 kHz en secuencias de fonemas y puntúa la articulación frente a pares mínimos.

Su utilidad principal es la evaluación de pronunciación (Goodness of Pronunciation mediante log-likelihood ratio): calcula exactamente `log P(fonemas objetivo | audio) - log P(fonemas confundibles | audio)` para determinar si un hablante articuló el fonema objetivo y no su vecino en pares como விளையாட்டு / விலையாட்டு (ள frente a ல) o வாழ் / வாள் / வால் (ழ frente a ள frente a ல). El modelo se orienta a aprendices de tamil, escolares y terapia del lenguaje, un nicho donde los ASR generalistas apenas discriminan contrastes retroflejos, laterales y nasales.

Es relevante porque publica métricas verificables sobre 891 enunciados de hablantes estrictamente no vistos (0 % de solapamiento de hablante y de texto normalizado respecto al conjunto de entrenamiento de 6.500 enunciados): un PER del 19,17 % y un ROC-AUC macro de 0,7993 en la tarea de pares mínimos, frente a 0,4952 de la cabeza aleatoria sin entrenar. El modelo se publica bajo licencia Apache 2.0, con pesos en `safetensors`, y es compatible con la librería `transformers` mediante `Wav2Vec2ForCTC`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder auto-atentivo) con cabeza CTC; derivado de `facebook/wav2vec2-base` |
| Parametros totales | 94.424.773 (94,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada típica de wav2vec2-base; la model card no especifica longitud máxima ni duracion máxima de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-base`, checkpoint preentrenado auto-supervisado por Facebook (Meta) sobre audio sin etiquetar, y lo ajusta con una cabeza de clasificación CTC (`Wav2Vec2ForCTC`) cuyo vocabulario es el inventario de 69 tokens de `uraikal.g2p` (fonemas del tamil más alófonos caldwellianos, más el token de espacio representado como `|` y el token blank en el índice 0). La salida es una distribución por fotograma sobre ese vocabulario, lo que permite tanto la transcripción fonémica directa como el cálculo de la verosimilitud logarítmica exacta de una secuencia objetivo mediante `F.ctc_loss(..., reduction="sum")`.

El entrenamiento se realizó sobre 6.500 enunciados y se validó con 445, según la model card. El conjunto de evaluación de la tarea Uraikal Track A6 suma 891 enunciados (`A1.fleurs` + `A1.kathbath_unknown`) con 0 % de solapamiento de hablante y de texto normalizado con los conjuntos de entrenamiento y validación. No se indica en la información disponible el número de tokens de audio vistos, la composición exacta del dataset ni si se empleó RLHF o DPO (no procede en un modelo acústico CTC, pero el dato no está publicado). La innovación destacable no es arquitectónica sino metodológica: el uso de la diferencia de log-verosimilitudes CTC entre dos transcripciones fonémicas competidoras como puntuación de articulación, evaluada de forma pareada y simétrica sobre seis contrastes del tamil (ற்ற/ர, ள/ல, ண/ன/ந, ற/ர, ழ/ள, ழ/ல).

## Capacidades

- Transcripción fonémica directa de audio de 16 kHz a una secuencia de fonemas tamil con 69 tokens, con un PER del 19,17 % sobre 891 enunciados de hablantes no vistos.
- Discriminación de contrastes fonéticos finos del tamil: aproximante retrofleja ழ (`zh`), lateral retrofleja ள (`L`), lateral alveolar ல (`l`), nasal retrofleja ண (`N`/`N:`), nasal dental/alveolar ன/ந (`n`/`n:`), rótica y africada alveolar ற/ற்ற/ன்ற (`R`/`tr`/`dr`), vibrante simple ர (`r`), oclusivas sonoras postnasales o intervocálicas (`b, d, D, j, g`) y vocales breves frente a largas (`a/a:, i/i:, u/u:, e/e:, o/o:`).
- Puntuación de pronunciación por pares mínimos: LLR CTC exacto entre los fonemas objetivo y los confundibles, con márgenes medios positivos de +1,17 a +5,53 nats según el par.
- Flujo de dos pasos con G2P: `uraikal.g2p.phonemize` genera la transcripción fonémica de referencia a partir del texto y el modelo la puntúa contra el audio.
- No hay soporte de tool calling, function calling, razonamiento agéntico, visión, audio general ni generación de texto libre: es un modelo puramente acústico-fonémico.
- Compatible con la librería `transformers` (`Wav2Vec2ForCTC`, `Wav2Vec2Processor`) y con `endpoints_compatible` según los tags del Hub.

## Casos de uso

- Evaluación de pronunciación para aprendices de tamil: a partir del audio del estudiante y de la transcripción fonémica de referencia generada con `uraikal.g2p`, se calcula el LLR CTC para cada posición problemática y se devuelve una retroalimentación por fonema. Es adecuado porque discrimina el contraste ள/ல con 0,9436 de ROC-AUC y el de ற்ற/ர con 0,9631, justo los puntos donde fallan los ASR generalistas.
- Herramientas de práctica de pares mínimos en escolarización: ejercicios del tipo "pronuncia விளையாட்டு, no விலையாட்டு", donde el modelo decide automáticamente si la producción del alumno se parece más al fonema objetivo o al confundible, con margen de log-verosimilitud cuantificable en nats.
- Logopedia y terapia del habla en tamil: seguimiento longitudinal del progreso en la adquisición de retroflejas (ழ, ள, ண) y vibrantes (ற, ர), registrando la evolución del margen LLR por sesión del paciente.
- Investigación en fonética y ASR de bajos recursos: obtener transcripciones forzadas alineadas a nivel de fonema y métricas de confusión entre pares mínimos sobre corpus de tamil, usando el modelo como extractor de log-verosimilitudes.
- Puntuación automática en un banco de evaluación oral: integración en un pipeline de evaluación de lengua tamil donde, dado un texto esperado y un audio grabado, se produce una puntuación por palabra y por fonema sin necesidad de un ASR de palabras completo.
- Sistema de asistencia al dictado o a la recitación: transcripción fonémica directa del audio del alumno para compararla con la transcripción de referencia y señalar inserciones, omisiones y sustituciones fonémicas (PER por locutor).
- Componente en un sistema de datos sintéticos de prononciación: filtrar grabaciones de voluntarios y validar automáticamente la calidad de habla de entrenamiento de futuros modelos de ASR en tamil.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 891 enunciados estrictamente no vistos (`A1.fleurs` + `A1.kathbath_unknown`, 0 % de solapamiento de hablante y de texto normalizado con los 6.500 de entrenamiento y 445 de validación):

| Metrica / contraste | Enunciados | Baseline sin entrenar | Uchcharippu v1 | Margen LLR medio (nats) |
|---|---:|---:|---:|---:|
| Phoneme Error Rate (PER, menor es mejor) | 891 | 220,21 % | 19,17 % | — |
| A6 Macro Pairwise Accuracy | 891 | 47,32 % | 72,59 % | +2,49 |
| A6 Macro Symmetric ROC-AUC | 891 | 0,4952 | 0,7993 | — |
| ற்ற vs ர (`tr` vs `r`, ROC-AUC / Acc) | 315 | 0,0194 / 7,3 % | 0,9631 / 90,48 % | +5,53 |
| ள vs ல (`L` vs `l`, ROC-AUC / Acc) | 699 | 0,3250 / 38,5 % | 0,9436 / 86,70 % | +3,13 |
| ண vs ன/ந (`N` vs `n`, ROC-AUC / Acc) | 514 | 0,9318 / 85,6 % | 0,8113 / 71,98 % | +2,03 |
| ற vs ர (`R` vs `r`, ROC-AUC / Acc) | 624 | 0,0025 / 2,2 % | 0,7130 / 64,90 % | +1,17 |
| ழ vs ள (`zh` vs `L`, ROC-AUC / Acc) | 386 | 0,9130 / 81,6 % | 0,6934 / 61,66 % | +1,57 |
| ழ vs ல (`zh` vs `l`, ROC-AUC / Acc) | 386 | 0,7797 / 68,7 % | 0,6712 / 59,84 % | +1,49 |

Conviene leer la tabla con cautela: el baseline es una cabeza CTC inicializada aleatoriamente, cuya ROC-AUC bruta en algún contraste supera 0,9 porque sesga todas las predicciones hacia un mismo token. Lo informativo del modelo entrenado es que los seis contrastes dan simultáneamente márgenes LLR positivos (+1,17 a +5,53 nats) con un PER del 19,17 %. No se publican resultados de benchmarks estándar (MLSU, HumanEval, GSM8K, Common Voice WER) porque no son aplicables a un modelo acústico-fonémico. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 380 MB de pesos (94,4 M × 4 bytes) más activaciones; con audio corto cabe con holgura en cualquier GPU con 2 GB o más. En fp16/bf16 los pesos bajan a unos 190 MB.
- GPU recomendadas: cualquier GPU de datacenter (A100, H100) para procesamiento por lotes a gran escala; para uso individual sirve cualquiera de gama de consumo.
- Cabe en GPU de consumo: sí, incluso en GPU de portátil con 2-4 GB, y en CPU (inferencia por enunciado en el orden de décimas de segundo a una fracción de segundo, sin datos publicados de latencia exacta).
- Opciones de despliegue: `transformers` con `Wav2Vec2ForCTC` y `Wav2Vec2Processor`; exportación a ONNX; `torchserve` o un servicio HTTP propio; los tags indican `endpoints_compatible`. No se mencionan soportes específicos de vLLM, llama.cpp, Ollama ni TGI (los tres primeros no aplican a un modelo de clasificación CTC y no hay pesos GGUF publicados).
- Latencia y throughput: no se han publicado mediciones en la información disponible. El tamaño del repo (0,4 GB) sugiere pesos en fp32; no se especifican cuantizaciones alternativas.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / entrada | Idiomas | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **Uchcharippu v1** | ASR fonemico CTC tamil | 94,4 M | audio 16 kHz; longitud maxima no especificada | ta | Apache 2.0 | PER 19,17 %; ROC-AUC macro 0,7993 en pares minimos | Hugging Face + codigo en GitHub |
| `facebook/wav2vec2-base` | Modelo base auto-supervisado | 95 M aprox. (dato no confirmado en la informacion disponible) | audio 16 kHz | multilingue preentrenamiento; sin cabecera | Apache 2.0 (segun el tag `base_model`) | no aplica (sin cabeza CTC de fonemas tamil) | Hugging Face |
| ASR generalistas de tamil (p. ej. modelos Whisper o MMS para `ta`) | ASR de palabras | no disponible en la informacion suministrada | audio; contexto variable | ta y multilingue | variable segun modelo | no disponible en la informacion suministrada; no se reportan contrastes de pares minimos | Hugging Face |

No se dispone en la información proporcionada de modelos comparables en la misma tarea concreta (puntuación de pronunciación fonémica en tamil con pares mínimos), por lo que la comparativa de rendimiento frente a alternativas queda no disponible. Los modelos ASR generalistas de tamil pueden transcribir palabras, pero no ofrecen el cálculo de LLR entre fonemas confundibles que aquí se publica.

## Limitaciones y advertencias

- Dominio monolingüe: solo tamil (`ta`). Cualquier audio en otro idioma, o tamil mixto con inglés, queda fuera del inventario de 69 tokens.
- El inventario sale de `uraikal.g2p`: cualquier discrepancia entre la transcripción de referencia y la convención del autor del test afectará directamente al LLR, porque el modelo puntúa contra el vocabulario exacto de ese G2P.
- Los contrastes ழ/ள (ROC-AUC 0,6934) y ழ/ல (0,6712) son los más débiles; con una tasa de acierto de 59,84 % en ழ/ல el modelo no está en rango de uso diagnóstico automático para esas parejas sin supervisión humana.
- El baseline de evaluación es una cabeza aleatoria, no un modelo entrenado; las cifras de "mejora" de la model card (por ejemplo 0,9318 de baseline en ண/ன) no deben compararse con sistemas reales.
- Riesgo de alucinación en sentido de ASR: la salida CTC puede emitir fonemas espurios sobre audio ruidoso, con música o con voz no tamil; el PER del 19,17 % implica aproximadamente una de cada cinco unidades fonémicas errónea, lo que degrada cualquier puntuación derivada.
- Los datos de evaluación son 891 enunciados de dos conjuntos concretos (`A1.fleurs`, `A1.kathbath_unknown`): no hay garantía de generalización a acentos regionales, habla infantil o habla patológica, que son justo los usuarios objetivo citados.
- No hay documentación sobre sesgos de hablante, género, edad ni sobre calibración de los márgenes LLR por locutor.
- Licencia Apache 2.0: uso comercial permitido con atribución y sin restricción de campos de uso, siempre que se conserve el aviso de licencia y el modelo base `facebook/wav2vec2-base` (también Apache 2.0) no imponga condiciones adicionales.
- No se publican latencias, throughput ni cuantizaciones, de modo que el dimensionamiento de producción debe medirse empíricamente.
- La longitud máxima de audio no está documentada; wav2vec2-base tiene limitaciones prácticas en audios largos y el uso con enunciados extensos requiere segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/uchcharippu-v1
- Página del modelo en Zhagaram Labs: https://zhagaramlabs.com/models/uchcharippu/
- Código de entrenamiento y evaluación A6: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_uchcharippu_v1.py
- Repositorio Tamil G2P (`uraikal.g2p`): https://github.com/zhagaramlabs/uraikal
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Sitio de Zhagaram Labs: https://zhagaramlabs.com
