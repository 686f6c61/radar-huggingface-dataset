# sngram/surn-marathi

## Resumen

Surn Marathi (v1) es un modelo de reconocimiento automático de voz (ASR) en maratí con capacidad de predicción de cambios de hablante y solapamiento, desarrollado por Sangram Patil y publicado en Hugging Face bajo el identificador `sngram/surn-marathi`. Con 166,01 millones de parámetros, está diseñado para inferencia rápida en CPU y GPU en entornos offline, transcribiendo audio maratí de 16 kHz con mezcla de tokens en inglés (code-switching) y emitiendo predicciones a nivel de trama de cambio de hablante (`<sc>`, `<s1>`–`<s4>`) a 12,5 Hz.

El modelo parte de un backbone Conformer de 10 capas fuertemente comprimido, podado de `ai4bharat/indic-conformer-600m-multilingual` (MIT), sobre el que se construyeron y entrenaron desde cero el tokenizador BPE (`marathi_4096.model`), el puente de pirámide de características, la rama temprana de hablante/solapamiento, la cola ConvNeXt multi-escala con RoPE, la cabeza CTC auto-condicionada y el decodificador Conv-RNN-T sin estado (sin LSTM), mediante SFT por etapas y RL GRPO multidominio.

Su relevancia actual radica en tres factores: se distribuye como ONNX int8 y fp32 sin dependencia de PyTorch, alcanza un RTF de 0,0075 (133× tiempo real) en una T4 de Kaggle y un RTF de 0,0629 (16× tiempo real) en un solo hilo de CPU con 253 MB de RAM, y publica todos los números de benchmark, incluidas las métricas en las que pierde. Es un checkpoint v1 de un autor individual, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer podado (10 capas, FFN 1536, d=1024) + cola ConvNeXt multi-escala con RoPE + cabeza CTC auto-condicionada + decodificador Conv-RNN-T sin estado |
| Parámetros totales | 166,01 M (149,93 M backbone podado + 16,08 M cola y cabezas personalizadas) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio; se reportan métricas para clips ≤12 s y >12 s) |
| Tipos de cuantización | INT8 dinámico (`model_int8.onnx`), FP32 (`model_fp32.onnx`, `best_grpo_v2_weights_fp32.pt`) |
| Idiomas soportados | Maratí (mr) e inglés (en), con soporte de code-switching |
| Licencia | Apache-2.0 (backbone base MIT) |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp32.onnx`), PyTorch (`best_grpo_v2_weights_fp32.pt`, 633,6 MB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Conformer derivado de `ai4bharat/indic-conformer-600m-multilingual`, reducido de 24 a 10 capas, con FFN de 4096 a 1536 y dimensión de modelo d=1024. El subsampling aplica un stride con convoluciones depthwise de 8×, lo que sitúa la tasa de tramas en 80 ms (12,5 Hz). La cola personalizada de 16,08 M de parámetros comprende `DynamicFPNBridge`, `EarlySpeakerBranch`, dos bloques `MultiScaleConvNeXt1D`, un bloque `GlobalRoPEBlock`, una cabeza `SelfCond CTC` y un decodificador `Stateless Conv-RNN-T` sin celdas LSTM.

El entrenamiento se realizó en dos fases: SFT por etapas seguido de RL con GRPO multidominio. Los datos citados incluyen `ai4bharat/IndicVoices`, `IISc/RESPIN`, `sarvamai/indic-diarbench` y `SpeechArenaBench`. El tokenizador BPE `marathi_4096.model` se construyó desde cero. El punto de control publicado corresponde a `best_grpo_strong.pt` en el paso 800 con decodificación greedy. La salida combina texto en devanagari o latino con etiquetas de hablante opcionales (`<s1>`–`<s4>`, `<sc>`) y logits de solapamiento y cambio de hablante (SCD) a 12,5 Hz.

## Capacidades

- Reconocimiento de voz en maratí a 16 kHz mono, con salida en devanagari y tokens en inglés cuando hay code-switching.
- Predicción de cambio de hablante a nivel de trama con etiquetas `<sc>` y `<s1>`–`<s4>`.
- Predicción de solapamiento de voz mediante logits a 12,5 Hz y ratio de solapamiento por clip.
- Decodificación CTC greedy, CTC beam-6 (beam search con anchura 6) y Conv-RNN-T.
- Inferencia standalone con ONNX Runtime en Linux, macOS y Windows, en CPU o CUDA, sin dependencia de PyTorch.
- Multilingüe limitado: maratí como idioma principal e inglés como idioma secundario en contextos de mezcla de código.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento explícito.

## Casos de uso

- Transcripción offline de reuniones y llamadas en maratí: el modelo procesa audio de 16 kHz y añade etiquetas `<s1>`–`<s4>` y `<sc>`, lo que permite separar turnos de hablante sin un pipeline de diarización externo. Es adecuado porque emite la predicción de cambio de hablante a 12,5 Hz en la misma pasada.
- Subtitulado y archivado de contenido audiovisual maratí en entornos sin GPU: con `model_int8.onnx` y un hilo de CPU se obtiene un RTF de 0,0629 (16× tiempo real) en audio de 5 segundos, con 253 MB de RAM, lo que permite procesar horas de grabación en servidores modestos.
- Análisis de llamadas de atención al cliente con mezcla maratí-inglés: el soporte de code-switching y las etiquetas de hablante permiten transcribir conversaciones bilingües y medir el ratio de solapamiento (`overlap_ratio`) para detectar interrupciones entre agente y cliente.
- Despliegue en dispositivos de borde y sistemas embebidos: el formato ONNX int8 dinámico y la ausencia de dependencia de PyTorch reducen el tamaño del runtime, y el modelo puede ejecutarse en CPU ARM o x86 con un solo hilo por worker.
- Investigación en diarización y solapamiento de habla: los logits de SCD y solapamiento a 12,5 Hz permiten evaluar modelos de segmentación de hablante sobre `sarvamai/indic-diarbench` y comparar F1 de SCD y de solapamiento.
- Evaluación comparativa de ASR de bajos recursos: el modelo publica WER y CER en `google/fleurs` (mr_in), `Vaani-Benchmark-V1.0` y `indic-diarbench`, por lo que sirve como línea base reproducible con pesos abiertos para maratí.
- Procesamiento por lotes en servidores multinúcleo: la recomendación del autor es fijar `threads=1` por worker y ejecutar un worker por vCPU, lo que encaja en colas de transcripción masiva con contenedores ligeros.

## Benchmarks y rendimiento

Resultados publicados por el autor en benchmarks held-out sin fuga de datos (WER y CER en %, menor es mejor):

| Benchmark | Dominio / condición | Clips | CTC greedy WER | CTC beam-6 WER | CER | Conv-RNN-T WER | Métricas extra |
|---|---|---|---|---|---|---|---|
| `google/fleurs` (`mr_in`, test) | Lectura limpia, noticias/wiki | 1.015 | 53,65% | No disponible | 20,79% | No disponible | ≤12 s: 51,88%; >12 s: 54,56% |
| `ARTPARK-IISc/Vaani-Benchmark-V1.0` (maratí, test) | Habla espontánea cotidiana | 860 (99,0 min) | 60,04% (3-ref) | 59,83% (mejor de 3: 55,99%) | 29,23% | 59,93% (CER 34,70%) | T4 RTF=0,0075 (133× RT) |
| `sarvamai/indic-diarbench` (maratí, 36 grabaciones no vistas) | Multihablante bruto de 14 s con solapamiento, 55% inglés | 279 clean win | 63,56% | No disponible | 42,39% | 65,32% (CER 49,96%) | SCD-F1 39,7%; Overlap-F1 62,8% |

Desglose de `DiarBench` por condición acústica con Conv-RNN-T: campo lejano 50,54%, campo cercano 62,95%, in-the-wild 72,55%. No se han publicado resultados de benchmarks en la información disponible para comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- Inferencia en CPU: `model_int8.onnx` ejecuta 16× tiempo real sobre audio de 5 segundos con un hilo (RTF 0,0629) y 253 MB de RAM en PyTorch INT8 dinámico.
- Inferencia en GPU: RTF de 0,0075 (133× tiempo real) en una NVIDIA T4 de Kaggle.
- Cabe en GPU de consumo: el modelo tiene 166 M de parámetros; en FP32 ocupa aproximadamente 664 MB de pesos y en INT8 unos 166 MB, por lo que cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, aunque el autor no publica mediciones en esas tarjetas.
- Opciones de despliegue: ONNX Runtime en CPU o CUDA (Linux, macOS, Windows); también se dispone de un checkpoint PyTorch (`best_grpo_v2_weights_fp32.pt`) que incluye la cabeza Conv-RNN-T. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Recomendación de paralelismo: fijar `threads=1` por worker en CPU y ejecutar un worker por vCPU en servidores multinúcleo para evitar la sobrecarga de sincronización de OpenMP.
- Latencia y throughput: el modelo reporta RTF, no milisegundos por clip; un RTF de 0,0075 implica procesar 10 minutos de audio en aproximadamente 4,5 segundos en T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / trama | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Surn Marathi (este modelo) | 166 M (149,93 M backbone + 16,08 M cola) | 12,5 Hz (80 ms), ventana de audio no disponible | Apache-2.0 | Hugging Face `sngram/surn-marathi`, 0 descargas | Incluye hablante y solapamiento; ONNX int8/fp32 |
| `ai4bharat/indic-conformer-600m-multilingual` | 600 M (backbone original, 24 capas) | No disponible | MIT | Hugging Face | Modelo base del que se poda el backbone; multilingüe índico, sin decodificador de hablante |
| Alternativas ASR para maratí de terceros | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativa con métricas verificadas en la información proporcionada |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Limitaciones y advertencias

- Tasa de error alta: WER de 53,65% en FLEURS y de 60,04% en Vaani-Benchmark-V1.0; el modelo no debe usarse en transcripción de precisión sin revisión humana.
- Rendimiento débil en cambio de hablante: SCD-F1 de 39,7% en `indic-diarbench`, lo que limita su uso como sistema de diarización autónomo.
- Degradación en audio in-the-wild: WER de 72,55% en Conv-RNN-T frente a 50,54% en campo lejano y 62,95% en campo cercano.
- Code-switching imperfecto: en los ejemplos de la model card aparecen tokens corruptos en mezcla maratí-inglés (por ejemplo, fragmentos como "classicिक" o "शिon").
- Riesgo de alucinación léxica en nombres propios y cifras: los ejemplos muestran confusiones en nombres (por ejemplo, "मिळू फुलेले" frente a "निळू फुले") y en numerales en devanagari.
- Sesgos: no se documentan análisis de sesgo demográfico, de género ni dialectal en la información disponible.
- Contexto y duración: hay métricas separadas para clips ≤12 s y >12 s (51,88% frente a 54,56% WER en FLEURS), pero no se especifica una longitud máxima de audio soportada.
- Licencia: Apache-2.0 para el modelo, con backbone MIT; no obstante, los datasets de entrenamiento citados tienen sus propias licencias que el autor remite a la sección de créditos.
- Madurez: es un checkpoint v1 de un autor individual, con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada; no se recomienda para producción sin evaluación propia.
- Idiomas: solo maratí e inglés; no se documenta soporte de otros idiomas índicos ni de variantes dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sngram/surn-marathi
- GitHub del autor: https://github.com/sngraam
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/sangrampatill/
- Modelo base: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset RESPIN: https://huggingface.co/datasets/IISc/RESPIN
- Dataset indic-diarbench: https://huggingface.co/datasets/sarvamai/indic-diarbench
- Dataset SpeechArenaBench: https://huggingface.co/datasets/SpeechArenaBench
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset ARTPARK-IISc/Vaani-Benchmark-V1.0: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-Benchmark-V1.0
