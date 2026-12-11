# SonoJot/sonojot-parakeet-v1

## Resumen

SonoJot Parakeet v1 es un modelo de reconocimiento automático de voz (ASR) en inglés, desarrollado por SonoJot para su aplicación de dictado. Se trata de un ajuste fino (fine-tune) del modelo de NVIDIA Parakeet TDT 0.6B v2, concretamente la revisión `ae9ad070`, con el objetivo de reducir errores en dictado y habla conversacional. La arquitectura, el tokenizer y el decodificado se mantienen sin cambios respecto al modelo original: un encoder FastConformer con un decodificador TDT (Token-and-Duration Transducer).

El modelo resuelve el problema de la transcripción precisa de voz en entornos de dictado y reuniones, donde el habla espontánea y los micrófonos de proximidad presentan retos distintos a los del habla leída. Su relevancia radica en que mejora los errores del modelo base en dominios concretos (dictado, reuniones, habla espontánea) manteniendo el mismo coste computacional y el mismo formato de despliegue que el original, lo que facilita su integración en producción.

Con 0.6 mil millones de parámetros, el modelo se distribuye en formato ONNX cuantizado (int8 y fp16) para el runtime sherpa-onnx, con un tamaño de repositorio de 2.9 GB. Está disponible únicamente en inglés y bajo licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + TDT (Token-and-Duration Transducer) decoder |
| Parámetros totales | 0.6B (600 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (662 MB) y fp16 (1.26 GB) |
| Idiomas soportados | inglés únicamente |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`; versiones fp16 equivalentes) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer como encoder y un decodificador TDT (Token-and-Duration Transducer), la misma que el modelo base de NVIDIA Parakeet TDT 0.6B v2. El ajuste fino se realizó sobre todos los pesos excepto las estadísticas de BatchNorm del encoder, durante 5.000 pasos, seguido de una interpolación en el espacio de pesos (promedio elemento a elemento entre los pesos ajustados y los originales, con alpha 0.5).

Los objetivos de entrenamiento fueron transcripciones generadas por Qwen3-ASR 1.7B (Apache-2.0), conservadas solo cuando coincidían con Parakeet v2, con la transcripción fuente original o con IBM Granite Speech 4.1 2B NAR (Apache-2.0). El audio de entrenamiento, todo con licencias permisivas, incluye audiolibros leídos (LibriHeavy sobre LibriVox, dominio público), vídeos web con subtítulos Creative Commons (YODAS English, CC BY 3.0), grabaciones públicas (The People's Speech, solo subconjuntos CC-BY), discursos del Parlamento Europeo (VoxPopuli, CC0), micrófonos de reuniones de proximidad (AMI y NOTSOFAR-1, CC BY 4.0; DiPCo, CDLA-Permissive-1.0) y aproximadamente 14 horas de grabaciones propias del desarrollador de SonoJot (aproximadamente el 1,1% del audio de entrenamiento), aportadas con consentimiento y no distribuidas.

La exportación se realizó con el exportador ONNX de NeMo y la receta de sherpa-onnx v1.13.8. La cuantización int8 usa cuantización dinámica de ONNX Runtime (desde la revisión del 15 de noviembre de 2026, las 24 convoluciones depthwise del encoder permanecen en fp32), y la fp16 usa onnxconverter-common con entradas y salidas fp32.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, con salida de transcripción de texto.
- Optimizado para dictado y habla conversacional, con mejoras específicas en micrófonos de proximidad y reuniones.
- Decodificado TDT (Token-and-Duration Transducer), que combina predicción de tokens con predicción de duración.
- Funciona con el runtime sherpa-onnx 1.13.8 o superior, con `model_type="nemo_transducer"`.
- Compatible con despliegue en CPU (int8) y GPU (fp16).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de ASR.
- Capacidad multilingüe: no disponible (solo inglés).
- No dispone de modo thinking, visión ni audio más allá de la transcripción de voz.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio y móviles: el modelo está específicamente ajustado para reducir errores en dictado, con una WER del 1,31% en las dictaciones retenidas del desarrollador (frente al 1,70% del modelo base), lo que lo hace adecuado para integrarse en la app SonoJot y en herramientas similares.
- Transcripción de reuniones con micrófonos de proximidad: su ajuste sobre AMI y NOTSOFAR-1 reduce la WER del 8,81% al 7,72% en AMI y del 8,60% al 6,88% en NOTSOFAR-1, lo que permite generar actas y resúmenes de reuniones con mayor fidelidad.
- Subtitulado y transcripción de habla espontánea: en conjuntos de habla espontánea pública (People's Speech y Common Voice Spontaneous) baja la WER del 8,56% al 7,54%, adecuado para transcripción de pódcast, entrevistas y vídeos informales.
- Transcripción de discursos con acento: en VoxPopuli con acento inglés reduce la WER del 18,95% al 16,28%, útil para material parlamentario y conferencias con hablantes no nativos.
- Procesamiento por lotes en CPU: la versión int8 (662 MB) permite desplegar transcripción masiva en servidores sin GPU mediante sherpa-onnx, con un coste de memoria reducido.
- Integración en pipelines de accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva, usando la versión fp16 en GPU para menor latencia.
- Análisis de llamadas y atención al cliente: en Earnings-22 (llamadas de resultados empresariales) la WER se reduce del 20,60% al 20,02% en int8 y al 19,25% en fp16, lo que permite transcribir llamadas para análisis posterior, aunque con limitaciones en audio telefónico.

## Benchmarks y rendimiento

Los resultados se miden en WER (%, menor es mejor) tras el normalizador de inglés de Whisper. Los modelos Parakeet se decodificaron con sherpa-onnx 1.13.8 en CPU, cada clip o segmento completo. Las diferencias se probaron con un bootstrap de conglomerados de 10.000 extracciones; la negrita marca un resultado int8 cuyo intervalo del 95% contra el int8 de stock excluye cero. "Stock" es la exportación int8 publicada del modelo original.

| Test set | Palabras | Stock int8 | Este modelo, int8 | Este modelo, fp16 |
|---|---:|---:|---:|---:|
| Dictados retenidos del desarrollador (39) | 5.047 | 1,70 | **1,31** | 1,37 |
| Grabaciones de reunión retenidas del desarrollador (2) | 15.887 | 4,68 | **4,01** | 3,63 |
| Habla espontánea pública (People's Speech y Common Voice Spontaneous, 187 clips) | 5.282 | 8,56 | **7,54** | 7,76 |
| VoxPopuli inglés con acento (400 clips) | 10.675 | 18,95 | **16,28** | 17,12 |
| Reuniones AMI, micrófonos de diadema (test) | 15.754 | 8,81 | **7,72** | 7,51 |
| Reuniones NOTSOFAR-1, proximidad (dev set 1) | 46.212 | 8,60 | **6,88** | 6,75 |
| LibriSpeech test-other | 52.882 | 3,27 | 3,27 | 3,20 |
| Charlas TED (12) | 1.233 | 3,97 | 3,89 | 3,89 |
| Llamadas Earnings-22 (30 extractos) | 1.039 | 20,60 | 20,02 | 19,25 |

AMI, NOTSOFAR-1 y VoxPopuli tienen particiones de entrenamiento en la mezcla (sus hablantes de test se mantuvieron fuera), por lo que esas ganancias son en parte en dominio. People's Speech, Common Voice, TED, Earnings-22 y LibriSpeech están fuera de dominio.

Comparación contra Qwen3-ASR 1.7B, un modelo multilingüe más grande (WER %; * = el intervalo del 95% de la diferencia int8 − Qwen Q8 excluye cero):

| Test set | Este modelo, int8 | Este modelo, fp16 | Qwen3-ASR 1.7B Q8 | Qwen3-ASR 1.7B Q4_K_M |
|---|---:|---:|---:|---:|
| Dictados del desarrollador | 1,31 | 1,37 | 1,70 | 1,84 |
| Micrófono de reunión del desarrollador | 4,01* | 3,63 | 3,15 | 3,63 |
| Habla espontánea pública | 7,54 | 7,76 | 7,16 | 7,06 |
| Charlas TED | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: la versión int8 requiere aproximadamente 662 MB de memoria para los pesos, más el overhead del runtime; la versión fp16 requiere aproximadamente 1,26 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para fp16; para int8 puede ejecutarse en CPU sin GPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, así como en iGPU y CPU.
- Opciones de despliegue: sherpa-onnx 1.13.8 o superior con `model_type="nemo_transducer"`; también puede ejecutarse mediante el ecosistema NeMo/ONNX Runtime.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | WER dictado (referencia) |
|---|---|---|---|---|---|---|
| SonoJot Parakeet v1 | 0.6B | no disponible | inglés | CC BY 4.0 | ONNX (int8/fp16) | 1,31 (int8) |
| NVIDIA Parakeet TDT 0.6B v2 (stock) | 0.6B | no disponible | inglés | CC BY 4.0 | ONNX (int8/fp16) | 1,70 (int8) |
| Qwen3-ASR 1.7B | 1.7B | no disponible | multilingüe | Apache-2.0 | GGUF | 1,70 (Q8) / 1,84 (Q4_K_M) |

El modelo de SonoJot mejora al stock de NVIDIA en los conjuntos de dictado, reuniones y habla espontánea, y supera a Qwen3-ASR 1.7B en dictado y en habla espontánea pública, aunque Qwen3-ASR es mejor en el micrófono de reunión del desarrollador (3,15 frente a 4,01 en int8). La principal ventaja de SonoJot es su menor tamaño (0.6B frente a 1.7B) y su formato ONNX optimizado para sherpa-onnx, lo que reduce los requisitos de hardware.

## Limitaciones y advertencias

- Solo soporta inglés; no es multilingüe.
- Es un modelo de ASR puro: no genera texto libre, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede producir palabras o frases no presentes en el audio, especialmente en audio ruidoso o con acentos fuertes.
- Los conjuntos AMI, NOTSOFAR-1 y VoxPopuli tienen particiones de entrenamiento en la mezcla, por lo que las ganancias en esos dominios son en parte en dominio y pueden no generalizar a otros hablantes.
- El rendimiento en audio telefónico (Earnings-22) sigue siendo alto en errores (20,02% en int8), lo que limita su uso en call centers sin preprocesado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero NVIDIA no respalda esta modificación; es necesario conservar la atribución a NVIDIA y a SonoJot.
- Las grabaciones propias del desarrollador no se distribuyen, lo que puede afectar a la reproducibilidad del ajuste fino.
- No se han publicado datos sobre sesgos demográficos o acústicos específicos.
- La longitud de contexto no está documentada; el modelo procesa segmentos completos, pero se desconoce el límite máximo.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-parakeet-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Aplicación SonoJot: https://sonojot.com
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Exportación stock int8 de referencia: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
- Exportación stock fp16 de referencia: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-fp16
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
