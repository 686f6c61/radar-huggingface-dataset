# TujiaNLP/tujia-ctc-v0.7

## Resumen

tujia-ctc-v0.7 es un sistema de reconocimiento automático del habla (ASR) a nivel de sílaba para el tujia (código ISO `tji`), una lengua minoritaria de la familia sino-tibetana hablada principalmente en la provincia china de Hunan. Lo desarrolla el grupo TujiaNLP y su rasgo diferencial es que no transcribe fonemas ni caracteres, sino sílabas con marca de tono léxico (por ejemplo `la35`, `tsʰi53`), devolviendo además los intervalos temporales de cada una.

El modelo combina un codificador wav2vec2-XLSR-53 afinado sobre 24 capas transformer con una cabeza recurrente ligera (LayerNorm más 2×BiLSTM de 256 unidades) y dos cabezas de salida paralelas: una de 932 clases para sílabas sin tono y otra de 4 clases para el tono (`21`, `35`, `53`, `55`). El resultado se fusiona en el fotograma de máxima probabilidad de cada sílaba.

La versión 0.7 es relevante porque sustituye el codificador congelado de la 0.6 por uno reentrenado por completo y distribuido por separado, y reduce el error de sílaba (SER) del 20,13 % al 13,19 % sobre el mismo conjunto de evaluación de 840 clips. Está pensada para documentación lingüística y preservación de lenguas con pocos recursos, no para producción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2-XLSR-53 (24 capas transformer) + LayerNorm + 2×BiLSTM(256) + dos cabezas CTC (sílaba y tono) |
| Parámetros totales | ~4,69 M en la cabeza (18 MB) + codificador afinado (~1,26 GB, distribuido aparte) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; clips muy cortos, menos de 8 fotogramas del codificador, no producen sílabas) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tujia (`tji`) |
| Licencia | research-use-only (código bajo MIT; pesos con licencia de solo investigación) |
| Formato de pesos | `.pt` (PyTorch) para la cabeza; `model.safetensors` + `config.json` para el codificador |

## Arquitectura y entrenamiento

El sistema es un híbrido CTC de dos cabezas. El codificador es un wav2vec2-XLSR-53 con las 24 capas transformer afinadas sobre el codificador previo v0.3f y publicado como `TujiaNLP/tujia-xlsr53-v07f`. Sobre sus representaciones se aplica LayerNorm y dos capas BiLSTM de 256 unidades que alimentan simultáneamente una cabeza de 932 sílabas sin tono más blank y una cabeza de 4 tonos. Ambas operan a 50 Hz; el decodificador descarta la clase `none` de la cabeza tonal, toma el argmax de cuatro vías y asigna el tono en el fotograma donde la probabilidad de la cabeza principal alcanza su pico, manteniendo alineadas secuencias de distinta longitud.

Los datos de entrenamiento son 15.584 clips base (15,1 h) que, tras perturbación de velocidad (0,9× y 1,1× sobre datos antiguos, 1,4× sobre datos de campo), se expanden a 37.882 filas y 43,8 h. Se publica la época 12, seleccionada sobre un conjunto de campo de 840 clips. La inferencia aplica `pad_sec = 0.2` (200 ms de silencio añadidos y restados de las marcas temporales) y un `default_blank_bias = 1.5` que penaliza la emisión de blank para reducir borrados en habla rápida o tenue. No se documenta RLHF ni DPO.

## Capacidades

- Reconocimiento de habla a nivel de sílaba con marcas de tono léxico (`21`, `35`, `53`, `55`) para tujia.
- Salida con intervalos temporales por sílaba y puntuación de confianza por unidad.
- Formatos de salida alternativos: IPA o romanización `ye`, además de JSON estructurado (`--json`).
- Decodificación de un fragmento concreto del audio mediante `--start` y `--duration`.
- Ajuste del sesgo de blank en inferencia (`--blank-bias`) para priorizar cobertura o fidelidad.
- Preprocesado automático: remuestreo a 16 kHz con torchaudio, mezcla a mono y relleno de silencio controlado.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Documentación lingüística de campo: transcribir grabaciones de hablantes de tujia con marcas de tono y marcas temporales que permiten alinearlas con anotaciones ELAN o Praat para análisis fonológico.
- Creación de corpus anotados: generar transcripciones preliminares de horas de audio que un lingüista revisa y corrige, reduciendo el coste de transcripción manual.
- Preservación de lengua minoritaria: producir material escrito y buscable a partir de archivos orales en peligro de desaparición.
- Investigación en ASR de bajos recursos: servir de línea base reproducible (conjunto de 840 clips, sesgo de blank documentado) para comparar técnicas de adaptación con pocos datos.
- Análisis prosódico y tonal: las marcas de tono por sílaba permiten estudiar patrones tonales y variación dialectal (se reportan métricas separadas para subconjunto norte y sur).
- Herramienta de aprendizaje de la lengua: apoyo a hablantes y estudiantes para contrastar pronunciación con la forma transcrita, siempre con revisión humana.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de 840 clips con relleno de 200 ms, seleccionado para la época 12:

| `blank_bias` | SER de sílaba | Sustitución | Borrado | Inserción |
|---|---|---|---|---|
| 0 | 0,1333 | 11,95 % | 0,97 % | 0,41 % |
| 1,5 (por defecto) | 0,1319 | 11,99 % | 0,74 % | 0,46 % |
| 2,0 | 0,1324 | 11,99 % | 0,74 % | 0,51 % |

Por dialecto con sesgo 1,5: subconjunto norte 0,1288 y subconjunto sur 0,1418 (522 de 2.176 sílabas de referencia). Comparación con la versión anterior sobre el mismo conjunto: v0.6 obtiene 0,2013 con su valor publicado y 0,1985 al reevaluar con el script de la v0.7; v0.7 obtiene 0,1319. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el codificador ocupa ~1,26 GB en precisión original; la cabeza añade 18 MB. En FP32 se puede estimar en torno a 2-3 GB incluyendo activaciones para clips cortos; no se documenta cuantización.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060 o superior cubre el caso con holgura. Para procesamiento por lotes de corpus grandes, A100 o H100 reducen el tiempo total.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 4-6 GB o más.
- Opciones de despliegue: script `infer.py` incluido con PyTorch y torchaudio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo ASR).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota operativa: el codificador se descarga aparte con `fetch_encoder.sh`; en China continental se ofrecen el espejo de ModelScope (`TUJIA_ENCODER_SOURCE=modelscope`) y `HF_ENDPOINT=https://hf-mirror.com`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| tujia-ctc-v0.7 | ASR de sílabas con tono, CTC de dos cabezas | tujia | research-use-only | Hugging Face + ModelScope |
| tujia-ctc-v0.6 | Misma arquitectura, codificador v0.3f congelado | tujia | research-use-only | Hugging Face |
| wav2vec2-XLSR-53 | ASR multilingüe preentrenado, salida a nivel de carácter/fonema | 53 idiomas | Apache 2.0 (según el modelo original) | Hugging Face |

No se dispone de comparación con otros sistemas ASR específicos de tujia en la información proporcionada.

## Limitaciones y advertencias

- El 13,19 % de SER procede de hablantes vistos en entrenamiento y de un conjunto usado para seleccionar época; no es una prueba ciega ni con hablantes retenidos. Se espera un rendimiento peor con hablantes y condiciones de grabación nuevas.
- El subconjunto sur presenta mayor error (0,1418) que el norte (0,1288), lo que sugiere menor cobertura dialectal.
- El codificador v0.7f no es intercambiable con el v0.3f de versiones anteriores; usar pesos incorrectos produce características erróneas y transcripciones inválidas.
- Los clips de menos de 8 fotogramas del codificador no devuelven sílabas.
- El modelo añade 200 ms de silencio internamente; añadir silencio adicional manualmente degrada los resultados.
- Licencia de solo investigación: no se permite uso comercial de los pesos. El código se distribuye bajo MIT, pero la licencia de los pesos prevalece para el modelo.
- Riesgo de alucinación y sustituciones en habla rápida o tenue; el sesgo de blank por defecto prioriza no borrar sílabas a costa de alguna inserción.
- Solo cubre tujia; no es multilingüe ni admite otras tareas.
- No se documentan sesgos demográficos ni de género más allá de la advertencia sobre generalización a nuevos hablantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TujiaNLP/tujia-ctc-v0.7
- Codificador v0.7f: https://huggingface.co/TujiaNLP/tujia-xlsr53-v07f
- Espejo en ModelScope: https://modelscope.cn/models/TujiaNLP/tujia-xlsr53-v07f
- Espejo de Hugging Face: https://hf-mirror.com
- Codificador base XLSR-53: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
