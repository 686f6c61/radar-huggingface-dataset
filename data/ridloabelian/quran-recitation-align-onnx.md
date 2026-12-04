# ridloabelian/quran-recitation-align-onnx

## Resumen

Quran Recitation Aligner v1 es un modelo compacto de alineamiento forzado (forced alignment) para recitación coránica en árabe, desarrollado por el usuario ridloabelian y publicado bajo licencia Apache 2.0. Se trata de una adaptación del encoder de openai/whisper-base (6 capas, d_model=512, stride de 20 ms por frame) al que se le ha sustituido la cabeza de decodificación por una cabeza lineal CTC de 32 tokens (blank, espacio y 30 letras árabes canónicas), orientada a verificar la secuencia léxica y fonética de una recitación contra un texto de referencia. El modelo totaliza 20.607.008 parámetros y se distribuye en formato ONNX (INT8, 24,87 MB) y safetensors (FP16, 39,31 MB).

El modelo resuelve un problema muy concreto: la autoevaluación de la memorización (Hifz/Muraja'ah) del Juz 30 en el navegador, sin que el audio salga del dispositivo del usuario (cumplimiento UU PDP). Detecta omisiones de palabras, localiza límites de palabra y desambigua versículos mutasyabihat (similares entre sí) mediante verificación por pares. Su relevancia actual radica en que demuestra que un encoder Whisper-Base destilado a una tarea CTC específica puede ejecutarse íntegramente en cliente vía ONNX Runtime Web con backends WebGPU/WASM, con latencias de milisegundos y una precisión que se mantiene prácticamente idéntica tras la cuantización INT8.

La arquitectura es un encoder transformer estándar (no MoE, no SSM) con cabeza CTC, entrenado sobre 6.195 utterances de 11 recitadores y evaluado con separación estricta de hablante (3 qaris no vistos, 1.687 utterances). El modelo está pensado como componente de un pipeline mayor (quran.uno) y no como un transcriptor ASR general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Whisper-Base, 6 capas, d_model=512) + cabeza lineal CTC |
| Parametros totales | 20.607.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | T_mel <= 3000 frames de mel (stride 20 ms, aprox. 60 s de audio por segmento) |
| Tipos de cuantizacion | INT8 (qint8 per-channel, cabeza FP32) y FP16 |
| Idiomas soportados | Árabe (recitación coránica, registro MSA/Quranic) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) y safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de openai/whisper-base: 6 capas eager, dimensión de modelo 512, frontend mel de 80 canales a 16 kHz (n_fft=400, hop=160), con un stride de 20 ms por frame de salida. Sobre la salida del encoder se aplica una cabeza lineal CTC de proyección a 32 tokens: token blank, espacio y 30 letras árabes canónicas. La entrada es log_mel float32[B, 80, T_mel] con máscara mel_mask int64[B, T_mel], y la salida ctc_logits float32[B, (T_mel+1)//2, 32]. El frontend mel replica WhisperFeatureExtractor con una diferencia máxima de 8,76e-06, y la paridad entre PyTorch FP32 y ONNX FP32 es de 6,01e-05 de diferencia absoluta máxima; la invariancia frente a padding en ONNX es de 1,50e-05.

El entrenamiento se realizó en dispositivo MPS durante 12 épocas, alcanzando un CER de validación mínimo de 0,0494. El conjunto de entrenamiento consta de 6.195 utterances de 11 recitadores; la validación usa 2 qaris no vistos (1.122 utterances) y el test 3 qaris no vistos (1.687 utterances, sin solapamiento de hablante). No se detalla en la información disponible la composición exacta del dataset, el número de tokens de audio ni si hubo etapas de RLHF/DPO (no aplicables a un modelo CTC de alineamiento). La innovación técnica principal es la exportación a ONNX INT8 con cuantización per-channel que preserva la precisión del FP32 (CER 0,0398 frente a 0,0400) y permite ejecución en navegador.

## Capacidades

- Alineamiento forzado (forced alignment) de recitación árabe contra un texto de referencia coránico, con salida CTC a nivel de carácter.
- Localización de límites de palabra con un error absoluto medio de 106,7 ms (sobre el qari Sudais, referencia QUL).
- Detección de omisión de palabras (word-omission) con AUROC de 0,9997 y Recall@1 de 0,96 en localización.
- Verificación de versículos mutasyabihat (pares similares) con AUROC de 0,9971 y precisión top-1 por pares de 0,99.
- Reconocimiento de voz restringido al inventario de 30 letras árabes canónicas más espacio y blank (no es un ASR de vocabulario abierto).
- Ejecución 100% en cliente: ONNX Runtime con backends WebGPU y WASM, sin envío de audio a servidores.
- No soporta tool calling, function calling, agentes, visión ni audio más allá del alineamiento CTC; no dispone de modo thinking.

## Casos de uso

- Autoevaluación de memorización (Hifz) en navegador: el modelo alinea la recitación del usuario contra el texto del Juz 30 y devuelve errores a nivel de carácter y palabra, permitiendo al estudiante corregirse sin conexión ni subida de audio.
- Alertas de palabras omitidas: gracias al AUROC de 0,9997 y al Recall@1 de 0,96, el pipeline puede señalar qué palabra concreta se ha saltado el recitador y en qué instante, útil en sesiones de Muraja'ah.
- Desambiguación de mutasyabihat: en pasajes donde dos versículos comparten estructura fónica, la verificación por pares (top-1 0,99) permite confirmar qué versículo se está recitando y evitar confusiones.
- Verificación de límites de palabra para sincronización de UI: con un MAE de 106,7 ms, el modelo puede alimentar resaltados de palabra en tiempo real sobre el texto coránico mientras se recita.
- Control de calidad en aplicaciones de aprendizaje: integrado en una app móvil o web, permite validar automáticamente recitaciones enviadas por alumnos y priorizar las que requieren revisión de un muqri'.
- Despliegue edge/offline en dispositivos de bajo consumo: el artefacto INT8 de 24,87 MB y una latencia p50 de 7,46 ms en CPU (RTF 0,0022) permiten ejecutarlo en portátiles y navegadores sin GPU dedicada.
- Componente de pipeline ASR especializado: puede usarse como etapa de alineamiento previa a un corrector de tajweed o a un sistema de puntuación de recitación, aportando timestamps por palabra.

## Benchmarks y rendimiento

Evaluación con separación de hablante sobre 3 qaris no vistos (Juz 30, suras 78–114):

| Métrica (test, qaris no vistos) | PyTorch / ONNX FP32 | ONNX INT8 |
|---|---:|---:|
| Character Error Rate (CER ↓) | 0,0400 | 0,0398 |
| Word Error Rate (WER ↓) | 0,1777 | 0,1767 |
| MAE de límite de palabra Sudais QUL (ms ↓) | 106,8 | 106,7 |
| AUROC detección de omisión de palabra (↑) | 0,9997 | 0,9997 |
| Recall@1 localización de omisión (↑) | 0,9700 | 0,9600 |
| AUROC verificación mutasyabihat (↑) | 0,9969 | 0,9971 |
| Precisión top-1 por pares mutasyabihat (↑) | 0,9900 | 0,9900 |

Desglose por recitador no visto (INT8 ONNX):

| Qari no visto | Utterances | CER | WER |
|---|---:|---:|---:|
| Abdurrahmaan_As-Sudais_192kbps | 564 | 0,0376 | 0,1703 |
| Husary_128kbps | 561 | 0,0608 | 0,2788 |
| Yasser_Ad-Dussary_128kbps | 562 | 0,0213 | 0,0818 |

Latencia en CPU con ONNX Runtime (muestra de 1 aleya): p50 = 7,46 ms, p95 = 9,44 ms, RTF = 0,0022. Paridad de exportación: diferencia máxima mel vs WhisperFeatureExtractor 8,76e-06; PyTorch FP32 vs ONNX FP32 6,01e-05; invariancia a padding 1,50e-05. Mejor CER de validación durante entrenamiento: 0,0494 (12 épocas, MPS).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el artefacto INT8 ocupa 24,87 MB y el FP16 39,31 MB; la huella en memoria es inferior a 100 MB en la práctica, por lo que cabe en cualquier dispositivo con unos pocos cientos de MB libres.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para despliegue en navegador se recomienda WebGPU cuando esté disponible y WASM como fallback.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) e incluso en CPU y móvil, dado su tamaño.
- Opciones de despliegue: ONNX Runtime (CPU, WebGPU, WASM), onnxruntime-web para navegador; el ejemplo de inferencia se ejecuta con onnxruntime + numpy mediante inference_example.py.
- Latencia y throughput: p50 de 7,46 ms y p95 de 9,44 ms por aleya en CPU con ONNX Runtime (RTF 0,0022), lo que permite alineamiento en tiempo real con amplio margen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| quran-recitation-align-v1 (este) | 20,6 M | hasta 3000 frames mel (~60 s) | Alineamiento CTC árabe coránico | Apache 2.0 | ONNX + safetensors en HF |
| openai/whisper-base (modelo base) | 74 M | 30 s por ventana | ASR multilingüe de vocabulario abierto | MIT | HF, múltiples formatos |
| Whisper-small | 244 M | 30 s por ventana | ASR multilingüe | MIT | HF |
| Wav2Vec2 / MMS para árabe | variable (aprox. 300 M) | variable | ASR árabe general | variable (a menudo Apache 2.0/CC) | HF |

No se dispone en la información proporcionada de comparativas directas con otros alineadores CTC específicos para recitación coránica; los datos de la tabla para los modelos alternativos son de conocimiento general y no provienen de una evaluación conjunta con este modelo.

## Limitaciones y advertencias

- Ámbito restringido al Juz 30 (suras 78–114) en su versión MVP; el rendimiento fuera de ese subconjunto no está documentado.
- Solo reconoce 30 letras árabes canónicas más espacio y blank; no es un ASR de vocabulario abierto ni transcribe texto libre.
- El WER es sensible al recitador: varía de 0,0818 (Yasser Ad-Dussary) a 0,2788 (Husary) en el test con qaris no vistos, por lo que la precisión puede degradarse con recitadores alejados de la distribución de entrenamiento.
- No sustituye la evaluación de tajweed: el modelo verifica presencia léxica/fonética y límites de palabra, pero no evalúa makharij, ghunnah ni qalqalah; la model card excluye explícitamente su uso como sustituto de la talaqqi/musyafahah con un muqri' certificado.
- Riesgo de alucinación limitado por la naturaleza CTC (salida restringida al inventario de caracteres), pero puede producir alineamientos incorrectos en audio ruidoso o con recitación muy divergente del texto de referencia.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales de gobernanza más allá de las indicadas por el autor.
- Entrenado únicamente en árabe coránico; no soporta otros idiomas ni diálogo.
- Para producción conviene validar la paridad del frontend mel en el entorno de despliegue concreto (WebGPU/WASM) y monitorizar el CER por recitador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/quran-recitation-align-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Aplicación de referencia: https://quran.uno
- Repositorio de ejemplo de inferencia: inference_example.py incluido en el repositorio del modelo (no se proporciona URL directa en la información disponible)
- Paper o blog técnico: no disponible en la información proporcionada
