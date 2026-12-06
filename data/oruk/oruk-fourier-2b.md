# oruk/oruk-fourier-2b

## Resumen

oruk-fourier-2b es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario oruk y publicado en Hugging Face. Se trata de un ajuste fino del modelo Qwen3-ASR-1.7B de Alibaba, orientado a transcripción de audio en inglés con un enfoque en robustez sobre dominios diversos (reuniones, llamadas, discursos, audio financiero y conversacional). El modelo cuenta con aproximadamente 2.038 millones de parámetros totales según los pesos en safetensors, lo que lo sitúa en la gama de 2B, y se distribuye en múltiples formatos: safetensors, ONNX y GGUF, lo que facilita su despliegue tanto en infraestructura de servidor como en entornos de inferencia optimizados.

La relevancia de este modelo reside en su integración con el ecosistema sherpa-onnx y su presencia en el Open ASR Leaderboard, donde declara resultados competitivos en varios conjuntos de evaluación estándar (AMI, Gigaspeech, SPGISpeech, VoxPopuli, entre otros). Al estar construido sobre Qwen3-ASR, hereda la arquitectura del modelo base, aunque el autor no detalla en la información disponible modificaciones arquitectónicas específicas más allá del ajuste fino.

La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial, un aspecto crítico a evaluar antes de integrarlo en producción. El modelo está etiquetado únicamente para inglés y su pipeline principal es automatic-speech-recognition, aunque también incluye la etiqueta "conversational", lo que sugiere capacidad para transcribir diálogos multi-turno. Con 13.105 descargas y 30 likes en el momento de la consulta, es un modelo con tracción moderada dentro de la comunidad ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-ASR-1.7B; detalles específicos no disponibles) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 mencionado en evaluaciones), safetensors (BF16), ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla de la familia Qwen3. La información proporcionada no detalla la arquitectura interna específica (número de capas, dimensión oculta, mecanismo de atención, etc.) ni el proceso de entrenamiento del ajuste fino: no se especifican el número de tokens de audio utilizados, la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí se desprende de la model card y de los artefactos publicados es que el modelo se ha evaluado tanto en BF16 (presumiblemente con transformers) como en formato GGUF Q8_0 mediante transcribe.cpp, y que se integra con sherpa-onnx, lo que indica un esfuerzo de optimización para inferencia en entornos ONNX y CPU. La existencia de un repositorio de 13,3 GB sugiere que se incluyen múltiples formatos de pesos, no solo una única versión.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Evaluado en dominios diversos: reuniones (AMI), audio financiero (Earnings21/Earnings22), discursos (SPGISpeech), audio de YouTube (Gigaspeech), parlamento europeo (VoxPopuli), llamadas de emergencia (URGENT2024) y audio conversacional (Voice Arena Monsoon).
- Soporte de audio de formato largo: evaluaciones en Earnings21 y Earnings22 long-form indican capacidad de transcribir segmentos extensos.
- Integración con sherpa-onnx: despliegue en entornos ONNX para inferencia eficiente.
- Formato GGUF: compatible con herramientas de inferencia basadas en llama.cpp/transcribe.cpp.
- Etiqueta "conversational": posible capacidad para transcribir diálogos multi-turno, aunque no se detalla el mecanismo.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de reuniones corporativas: el modelo ha sido evaluado en AMI-Cleaned con un WER de 6,73, lo que lo hace adecuado para generar actas automáticas de reuniones con múltiples hablantes en inglés, integrándose vía sherpa-onnx en herramientas de videoconferencia.
- Análisis de llamadas de atención al cliente: su evaluación en URGENT2024 (WER 9,03 en general, 4,28 en la variante clean) permite transcribir llamadas de emergencia o soporte para su posterior análisis de calidad y cumplimiento.
- Procesamiento de audio financiero: los resultados en Earnings21 (WER 7,43 con merge_compounds) y Earnings22 (WER 5,61 en Earnings22-Cleaned-AA-chunked) lo hacen útil para transcribir conferencias de resultados empresariales y generar resúmenes financieros.
- Subtitulado de contenido audiovisual: su WER de 1,87 en SPGISpeech y 1,46 en VoxPopuli-AA-Cleaned indica buen rendimiento en discursos limpios, adecuado para generar subtítulos en inglés para vídeos corporativos o educativos.
- Transcripción de podcasts y contenido de YouTube: con un WER de 6,5 en Gigaspeech-Cleaned, puede emplearse para indexar y buscar contenido hablado en plataformas de audio.
- Despliegue en dispositivos con recursos limitados: la disponibilidad de GGUF Q8_0 y ONNX permite ejecutar el modelo en CPU o GPUs de gama baja mediante sherpa-onnx o transcribe.cpp, con un WER de 1,4 en LibriSpeech clean y 3,58 en FLEURS en_us en esa cuantización.
- Investigación en ASR: sirve como baseline reproducible para experimentos académicos gracias a sus evaluaciones publicadas en el Open ASR Leaderboard.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en la model card (no verificados de forma independiente salvo donde se indica la fuente):

| Dataset | WER (%) | Condiciones |
|---|---|---|
| AMI-Cleaned | 6,73 | BF16 |
| Earnings22-Cleaned-AA-chunked | 5,61 | BF16 |
| Gigaspeech-Cleaned | 6,50 | BF16 |
| SPGISpeech | 1,87 | BF16 |
| URGENT2024 | 9,03 | BF16 |
| URGENT2024-Clean | 4,28 | BF16, split extra |
| Voice Arena Monsoon | 3,42 | BF16 |
| Voxpopuli-AA-Cleaned | 1,46 | BF16 |
| GigaSpeechBench (PHL-EN) | 9,68 | BF16, greedy, mindur >0,5 s |
| LibriSpeech (clean) | 1,40 | Q8_0 GGUF, transcribe.cpp |
| FLEURS (en_us) | 3,58 | Q8_0 GGUF, transcribe.cpp |
| Earnings21 (Long-Form) | 7,43 / 7,87 | BF16, merge_compounds=True / False |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo es específicamente de ASR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.038 millones de parámetros, en BF16 se requieren aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y audio; en Q8_0 GGUF, alrededor de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); para Q8_0, GPUs con 4 GB o incluso CPU.
- Cabe en GPUs de consumo: sí, en RTX 3060/4060/4090 y similares; también en CPU mediante GGUF/ONNX.
- Opciones de despliegue: transformers (BF16), sherpa-onnx (ONNX), transcribe.cpp (GGUF), potencialmente llama.cpp si soporta el formato, y vLLM/TGI si el modelo base lo permite (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas (mismo tamaño o misma tarea) en términos de parámetros, contexto, rendimiento y licencia. El modelo base Qwen/Qwen3-ASR-1.7B es la referencia más directa, pero no se han incluido sus métricas en esta ficha. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier aplicación en producción con fines lucrativos requiere una licencia alternativa del autor.
- Solo soporta inglés: no se ha documentado capacidad multilingüe, a pesar de que algunos datasets de evaluación incluyen variantes en otros idiomas (por ejemplo, PHL-EN en GigaSpeechBench), pero el modelo está etiquetado únicamente para "en".
- Riesgo de alucinación en ASR: como todo modelo generativo de transcripción, puede producir texto plausible pero incorrecto en segmentos de audio con ruido, acentos no vistos o solapamiento de hablantes.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre datasets mayoritariamente de inglés estadounidense/europeo, puede tener peor rendimiento en acentos no estándar o variedades dialectales.
- Limitaciones de contexto: no se especifica la longitud máxima de audio que puede procesar en una sola pasada; las evaluaciones long-form sugieren capacidad para segmentos extensos, pero sin cifra concreta.
- Resultados de benchmarks no verificados: la mayoría de los WER declarados en la model card no han sido verificados de forma independiente (verified: false), salvo los que apuntan a recibos de evaluación concretos.
- Dependencia de herramientas específicas: el uso de GGUF Q8_0 requiere transcribe.cpp, y el de ONNX requiere sherpa-onnx, lo que limita la portabilidad a otros stacks sin conversión adicional.
- Fecha de creación futura (2026-11-20): dato atípico que puede indicar un error en los metadatos o una publicación programada; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oruk/oruk-fourier-2b
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Open ASR Leaderboard PR #298: https://github.com/huggingface/open_asr_leaderboard/pull/298
- Open ASR Leaderboard Long-Form PR #304: https://github.com/huggingface/open_asr_leaderboard/pull/304
- Recibo de evaluación GigaSpeechBench PHL-EN: https://huggingface.co/oruk/oruk-fourier-2b/blob/main/evaluations/gigaspeechbench-phl-en/README.md
- Recibo de evaluación Q8 English: https://huggingface.co/oruk/oruk-fourier-2b/blob/main/evaluations/q8-english/README.md
