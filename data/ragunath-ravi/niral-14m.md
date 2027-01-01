# ragunath-ravi/niral-14m

## Resumen

Niral-14M es un modelo de reconocimiento automático del habla (ASR) para tamil, desarrollado por ragunath-ravi y publicado con licencia Apache 2.0. Se trata de un modelo ultraligero de 14,58 millones de parametros (55,8 MB de checkpoint) entrenado estrictamente desde cero, sin pesos preentrenados ni kernels CUDA personalizados, orientado tanto a transcripcion offline como a streaming.

Su propuesta de valor es la eficiencia: alcanza un factor de tiempo real (RTF) de 0,0130-0,0136 en CPU, lo que supone entre 74 y 77 veces mas rapido que el tiempo real, e incorpora de forma nativa marcas de tiempo a nivel de palabra con recorte por pausas. La arquitectura combina un SSM de doble escala temporal, convoluciones causales multiescala, atencion GQA fragmentada y FFN con SwiGLU, con un frontend estrictamente causal a 25 Hz (40 ms por trama).

El modelo se entrena sobre el corpus Vaani Tamil (aproximadamente 840 horas de tamil coloquial hablado, 354 shards) y reporta un CER del 3,72 % y un WER del 10,54 % en el shard de evaluacion no visto de Vaani, aunque su rendimiento cae de forma notable en dominios formales como FLEURS (CER del 28-30 %, WER del 71-79 %). Es relevante ahora por su tamano minimo combinado con marcas de tiempo nativas y capacidad de streaming, lo que lo hace apto para despliegue en CPU y dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NiralASR (DualTimescaleSSM + CausalMultiScaleConv + ChunkedCausalGQA + SwiGLUFFN) |
| Parametros totales | 14.575.126 (14,58 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tramas de 40 ms a 25 Hz; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`, 55,8 MB) |

## Arquitectura y entrenamiento

Niral-14M usa una arquitectura híbrida denominada NiralASR que combina un SSM de doble escala temporal (DualTimescaleSSM), convoluciones causales multiescala (CausalMultiScaleConv), atencion con query grouping fragmentada y causal (ChunkedCausalGQA) y un feed-forward con activacion SwiGLU (SwiGLUFFN). El frontend y el stem son estrictamente causales, con una tasa de tramas de 25 Hz (40 ms por trama), lo que habilita tanto la inferencia offline como el modo streaming. El tokenizador es SentencePiece Unigram con 1.024 tokens.

El entrenamiento se realizo desde cero sobre el corpus vaani-tamil-flac16k (354 shards, aproximadamente 840 horas de tamil coloquial hablado), hasta el paso 66.000 (unas 9,4 epocas), en precision bfloat16 y sobre una RTX PRO 6000 Blackwell. No se menciona el uso de RLHF ni DPO. El modelo se publica con pesos en PyTorch (`best.pt`), configuracion (`config.yaml`), tokenizador, curva de entrenamiento (`metrics.jsonl`) y un JSON con los resultados brutos de los benchmarks. El autor declara que no se usaron pesos preentrenados, ni la libreria k2, ni kernels CUDA personalizados.

## Capacidades

- Reconocimiento automatico del habla en tamil, en modo offline y en modo streaming.
- Marcas de tiempo a nivel de palabra con recorte por pausas ("pause-trimmed"), con calibracion especifica para las salidas CTC y RNN-T.
- Decodificacion dual: RNN-T (`t += 1`) y CTC con rango de calibracion `[-14, +1]`.
- Inferencia en CPU con un RTF extremadamente bajo (0,0130-0,0136 en modo offline RNN-T, aproximadamente 74-77 veces el tiempo real).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio multimodal.
- Capacidades multilingues limitadas: solo tamil (idioma `ta`).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de audio en dispositivos con recursos escasos: el modelo cabe en 55,8 MB de checkpoint y ejecuta a RTF de 0,0136 en CPU, lo que permite transcribir audio en moviles, Raspberry Pi o entornos sin GPU.
- Subtitulado y sincronizacion de contenido en tamil: al generar marcas de tiempo a nivel de palabra con MAE de inicio por debajo de 90 ms y sesgo mediano de +3,5 ms en RNN-T, es adecuado para alinear subtitulos o anotar transcripciones de forma automatica.
- Reconocimiento en streaming para interfaces de voz en tiempo real: el frontend causal a 25 Hz y el modo streaming CTC (`c=8, la=2`) permiten transcribir audio en directo con una latencia acotada y sin esperar al final del fichero.
- Procesamiento por lotes de grandes volumenes de audio: la rapidez en CPU (46-77 veces el tiempo real segun el modo) reduce el coste de procesar horas de grabacion en servidores sin GPU.
- Investigacion sobre ASR desde cero en lenguas de bajos recursos: el autor publica la receta de entrenamiento, la configuracion y la curva completa, lo que lo convierte en una base reproducible para estudiar arquitecturas SSM y convolucionales en ASR.
- Indexacion y busqueda de audio: las marcas de tiempo por palabra permiten construir indices que enlazan fragmentos transcritos con instantes concretos del audio para busqueda o archivado.
- Prototipado y educacion: el tamano minimo y la ausencia de dependencias exotica (sin k2 ni kernels CUDA) permiten ejecutar el modelo en portatiles y entornos de aprendizaje.

## Benchmarks y rendimiento

Vaani Tamil Unseen Held-Out Shard (`00354`):

| Modo | Clips | CER | WER (raw / sin puntuacion) | Start MAE (sesgo) | End MAE (sesgo) | CPU RTF |
|---|---:|---:|---:|---:|---:|---:|
| Offline RNN-T (`t += 1`) | 500 | 3,72 % | 10,54 % / 10,47 % | 89,3 ms (+40 ms) | 114,0 ms (-30 ms) | 0,0130 (~77x RT) |
| Offline CTC (`[-14, +1]`) | 500 | 3,87 % | 11,76 % / 11,61 % | 107,5 ms (+28 ms) | 97,5 ms (+13 ms) | 0,0217 (~46x RT) |
| Offline CTC (shard completo) | 2.580 | 3,87 % | 11,23 % / 10,88 % | no disponible | 96,2 ms (+56 ms) | 0,0217 (~46x RT) |
| Streaming CTC (`c=8, la=2`) | 200 | 4,83 % | 13,77 % / 13,59 % | no disponible | 101,7 ms (+8 ms) | 0,1120 (~9x RT) |

Cross-domain `google/fleurs` (`ta_in`, `test`, 591 clips / 2,13 h):

| Modo | CER (raw / sin puntuacion) | WER (raw / sin puntuacion) | CPU RTF |
|---|---:|---:|---:|
| Offline RNN-T (`t += 1`) | 30,17 % / 29,34 % | 74,08 % / 71,51 % | 0,0136 (~74x RT) |
| Offline CTC (`[-14, +1]`) | 28,34 % / 27,26 % | 79,17 % / 76,18 % | 0,0188 (~53x RT) |

Auditoria de marcas de tiempo con Meta `MMS_FA` (20 clips de FLEURS):

| Modo | Palabras | Start MAE | Sesgo mediano de inicio | End MAE | Sesgo mediano de fin |
|---|---:|---:|---:|---:|---:|
| CTC calibrado (`[-14, +1]`) | 249 | 89,1 ms | +8,0 ms | 121,0 ms | +106,4 ms |
| RNN-T calibrado (`t += 1`) | 241 | 90,0 ms | +3,5 ms | 129,0 ms | +102,3 ms |

No se han publicado comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 55,8 MB en bfloat16; en CPU no requiere VRAM y en GPU el consumo cabria en menos de 1 GB incluyendo activaciones para audio de duracion tipica.
- GPU recomendadas: cualquier GPU moderna; el propio autor entreno en una RTX PRO 6000 Blackwell, pero el modelo esta diseñado para inferencia en CPU y no requiere GPU dedicada.
- Cabe en consumer GPU: si, en cualquier GPU consumer (RTX 3090, RTX 4090, incluso GPUs integradas), y en CPU sin GPU.
- Opciones de despliegue: ejecucion directa con PyTorch segun el quickstart del repositorio de GitHub (`best.pt`, `config.yaml`, `tokenizer.model`). No se documentan integraciones directas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0130-0,0136 en CPU para el modo offline RNN-T (aproximadamente 74-77 veces el tiempo real); RTF de 0,1120 para streaming CTC (aproximadamente 9 veces el tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Niral-14M | 14,58 M | audio causal a 25 Hz; offline y streaming | Vaani: CER 3,72 %, WER 10,54 %; FLEURS: CER 30,17 %, WER 74,08 % | Apache 2.0 | HF y GitHub |
| Meta MMS_FA (solo auditoria de marcas de tiempo) | no disponible | no disponible | usado como referencia de marcas de tiempo | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion proporcionada otros modelos tamil de ASR con parametros y resultados directamente comparables.

## Limitaciones y advertencias

- El modelo se entreno solo con tamil coloquial de Vaani; en tamil formal o leido (FLEURS) el CER sube hasta el 28-30 % y el WER hasta el 71-79 % por cambios de registro, sandhi aglutinante y diferencias ortograficas.
- El WER es notablemente alto en dominios fuera de distribucion, aunque el CER sea mas contenido; para tamil formal debe validarse antes de produccion.
- Sesgo de marcas de tiempo: los tiempos de fin presentan un sesgo mediano positivo de hasta +106 ms, relevante si la sincronizacion precisa es critica.
- Solo soporta tamil; no hay capacidad multilingue documentada ni cambios de idioma.
- No se documentan mecanismos de mitigacion de sesgos ni datos sobre alucinacion; en ASR el riesgo equivalente es la insercion o sustitucion de palabras en audio ruidoso, no cuantificado en la informacion disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero se recomienda verificar las condiciones del corpus de entrenamiento Vaani, no detalladas en la ficha.
- No se documentan esquemas de cuantizacion ni integraciones con frameworks de servicio (vLLM, Ollama, TGI); el despliegue depende del codigo del repositorio GitHub.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragunath-ravi/niral-14m
- Repositorio GitHub: https://github.com/Ragu-123/niral-14m
- Corpus de entrenamiento citado: `vaani-tamil-flac16k`
- Benchmark externo citado: `google/fleurs` (ta_in)
- Auditoria de marcas de tiempo con `MMS_FA`
