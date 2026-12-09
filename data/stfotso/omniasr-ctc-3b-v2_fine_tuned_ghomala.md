# stfotso/omniasr-ctc-3b-v2_fine_tuned_ghomala

## Resumen

El modelo `stfotso/omniasr-ctc-3b-v2_fine_tuned_ghomala` es un sistema de reconocimiento automático del habla (ASR) especializado en ghomala' (ISO 639-3: `bbj`), una lengua bantú de los Grassfields que se habla en el oeste de Camerún, concretamente en el dialecto de Bandjoun. Lo desarrolla el usuario stfotso como ajuste fino del modelo base `hf-audio/omniasr-ctc-3b-v2` de Meta, un sistema omnilingüe con licencia Apache 2.0. El resultado es un modelo CTC de 3.081 millones de parámetros entrenado sobre el corpus Ghomala Spoken Bible.

El problema que resuelve es concreto: las lenguas de bajos recursos como el ghomala' apenas tienen sistemas ASR funcionales, y los modelos multilingües genéricos rinden muy mal en ellas (CER del 33,2 % en zero-shot con el propio modelo base de 3B). Tras el ajuste fino, el CER baja al 6,00 % y el WER al 19,41 %, con una tasa de error del 2,80 % en CER cuando se ignoran los diacríticos tonales.

Es relevante porque demuestra que un ajuste fino ligero (1,6 horas en una sola A100 de 80 GB) sobre un modelo omnilingüe grande basta para llevar una lengua africana de bajos recursos a una calidad utilizable en transcripción, y porque publica una evaluación honesta y desglosada por configuración, incluyendo el rendimiento con y sin marcas de tono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre encoder transformer con torre convolucional de audio (base `omniasr-ctc-3b-v2`) |
| Parametros totales | 3.081.398.832 (3,08B); 3,076B entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentacion por `max_seconds=90.0` en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en inferencia) |
| Idiomas soportados | ghomala' (`bbj`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 12,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `hf-audio/omniasr-ctc-3b-v2`, un sistema ASR omnilingüe de Meta con cabeza CTC y un front-end convolucional de subsampling que se mantuvo congelado durante el ajuste fino. Se entrenaron 3,076B de parámetros sobre el corpus `flagship-ai/ghomala-spoken-bible`, con 6.766 enunciados limpios de entrenamiento (~15,4 horas), 441 de validación (~1,0 horas) y 426 de test (~0,95 horas, 16 capítulos no vistos). Se excluyeron los encabezados de capítulo hablados.

El entrenamiento se hizo en una NVIDIA A100-SXM4-80GB con AdamW (betas 0,9/0,98, weight decay 0,0, lr 1e-5, warmup lineal de 300 pasos y decaimiento lineal a 0), batching dinámico por longitud con `max_seconds=90.0`, precisión bfloat16 y gradient activation checkpointing. Se ejecutaron 5.000 pasos en 5.701 segundos (~1,6 horas), con checkpoints cada 500 pasos seleccionados por menor CER de validación; el mejor fue el paso 5.000. No se menciona RLHF ni DPO: es un ajuste fino supervisado puro sobre transcripciones.

## Capacidades

- Transcripción de audio a texto en ghomala' (dialecto de Bandjoun), con salida en ortografía GACL.
- Distinción correcta del alfabeto ghomala': `ɑ` (a abierta) frente a `ə` (schwa), `ɔ` (o abierta), oclusivas glotales (`ʼ`/`'`) y combinaciones nasales.
- Marcado de tonos: identifica correctamente 554 de 1.705 letras acentuadas (32,49 % de precisión en tono).
- Decodificación CTC greedy y decodificación por lotes con padding.
- Entrada de audio mono a 16 kHz; admite lotes de audios de distinta duración.
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingüe: únicamente `bbj`; el conocimiento omnilingüe del modelo base no se ha evaluado en esta ficha.

## Casos de uso

- Transcripción de archivos de audio de la Biblia hablada en ghomala': el escenario natural del corpus de entrenamiento, con un CER del 6,00 % y un WER del 19,41 % sobre el split de test, suficiente para generar borradores que un revisor humano corrija.
- Digitalización de patrimonio oral: convertir grabaciones de sermones, historias y cantos en texto buscable, usando la decodificación por lotes para procesar horas de audio en una sola pasada.
- Subtitulado y documentación lingüística: generar transcripciones alineadas con audio para corpus de investigación en lenguas Grassfields Bantu, aprovechando la distinción correcta de `ɑ`, `ə` y `ɔ`.
- Herramientas de aprendizaje del ghomala': producir transcripciones de referencia para materiales didácticos, aceptando que los tonos requerirán revisión (32,49 % de acierto en marcas tonales).
- Pre-anotación para entrenar modelos más pequeños: usar las salidas del 3B como pseudoetiquetas para destilar un CTC de 300M, ya que el autor reporta que el 3B reduce el error relativo un 30,9 % en CER y un 34,8 % en WER frente al 300M ajustado.
- Investigación en ASR de bajos recursos: reproducir el ajuste fino (1,6 horas en una A100) sobre otros corpus bíblicos o dialectos con el mismo pipeline y comparar contra los resultados publicados.
- Búsqueda por voz en aplicaciones locales: indexar contenido en ghomala' a partir de consultas habladas, siempre con un paso de corrección ortográfica posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de Ghomala Spoken Bible (426 enunciados, 0,95 horas, 16 capítulos no vistos). Métricas a nivel de corpus.

| Modelo / configuracion | Parametros | CER con tonos | CER sin tonos | WER con tonos | WER sin tonos | Precision de tonos |
|---|---|---|---|---|---|---|
| CTC 300M zero-shot | 326M | 34,80 % | 28,60 % | 84,80 % | 76,10 % | 14,80 % |
| CTC 3B zero-shot | 3,08B | 33,20 % | 27,40 % | 81,20 % | 72,90 % | 6,40 % |
| LLM 3B zero-shot (`bbj_Latn`) | ~3,8B | 29,40 % | 19,50 % | 75,20 % | 54,00 % | 28,40 % |
| CTC 300M ajustado | 326M | 7,39 % | 4,05 % | 23,88 % | 12,28 % | 25,51 % |
| CTC 3B ajustado (este modelo) | 3,08B | 6,00 % | 2,80 % | 19,41 % | 8,01 % | 32,49 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 6-7 GB solo para pesos (3,08B × 2 bytes), más overhead de activaciones y del front-end de audio; con 8 GB de VRAM debería ser ajustado, y 12-16 GB es una cifra cómoda.
- El autor entrenó con 1× NVIDIA A100-SXM4-80GB; para inferencia no se necesita esa GPU.
- GPU recomendadas para producción: A100, H100, L40S o A10G para throughput alto; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU de consumo con 12 GB o más en bfloat16; en GPU con menos VRAM habría que recurrir a cuantización, para la que no se publican instrucciones ni formatos.
- Despliegue: `transformers >= 5.24` con `AutoModelForCTC` y `AutoProcessor`, más `soundfile` o `torchaudio`. El autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CTC, no son las rutas habituales.
- Latencia y throughput: no disponibles. El único dato de rendimiento de cómputo es el entrenamiento (5.701 segundos para 5.000 pasos en una A100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER (bbj, con tonos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CTC 3B ajustado) | 3,08B | segmentos de audio, 16 kHz | 6,00 % | Apache 2.0 | Hugging Face |
| CTC 300M ajustado (mismo autor) | 326M | segmentos de audio, 16 kHz | 7,39 % | no disponible | Hugging Face |
| `hf-audio/omniasr-ctc-3b-v2` (base, zero-shot) | 3,08B | segmentos de audio, 16 kHz | 33,20 % | Apache 2.0 | Hugging Face |
| LLM 3B zero-shot (`bbj_Latn`) | ~3,8B | no disponible | 29,40 % | no disponible | no disponible |

La comparación se limita a las configuraciones evaluadas por el propio autor en el mismo split; no se dispone de datos de otros sistemas ASR públicos para ghomala'.

## Limitaciones y advertencias

- El corpus de entrenamiento son 15,4 horas de una única fuente (Biblia hablada) y un único dialecto (Bandjoun); el rendimiento fuera de ese dominio y registro es desconocido y probablemente peor.
- La precisión de las marcas de tono es baja (32,49 %), con 228 tonos espurios detectados; el texto con diacríticos requiere revisión humana o un paso de rescoring con n-gramas, como sugiere el autor.
- El WER con tonos (19,41 %) es más de el doble que el WER sin tonos (8,01 %), lo que indica que la ortografía tonal es el principal punto débil.
- Riesgo de alucinación en audio ruidoso, con música o con hablantes de otros dialectos: no se documentan pruebas de robustez.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); no hay evaluación independiente.
- Solo soporta `bbj`; no se ha validado el comportamiento multilingüe del modelo base tras el ajuste fino.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base y el corpus de entrenamiento pueden tener sus propias condiciones que conviene revisar.
- No se publican formatos cuantizados ni instrucciones de despliegue en servidores de inferencia de alto throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stfotso/omniasr-ctc-3b-v2_fine_tuned_ghomala
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-3b-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flagship-ai/ghomala-spoken-bible
