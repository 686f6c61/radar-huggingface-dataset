# tdavron/gigaam-v4-onnx

## Resumen

GigaAM-v4 e2e RNN-T — ONNX es una exportación a formato ONNX del cabecero `e2e` del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4, desarrollado originalmente por el equipo GigaAM (Sber). Esta conversión, realizada por el usuario tdavron para su aplicación de dictado MyASR, no modifica los pesos: se limita a transformar el checkpoint original a grafos ONNX listos para inferencia en producción. El modelo transcribe audio en ruso y devuelve texto puntuado y normalizado.

La arquitectura es un sistema RNN-T (transducer) con un encoder de tipo Zapformer, una red de predicción basada en LSTM de una capa con 320 unidades y una red conjunta que produce log-probabilidades sobre un vocabulario de 1024 piezas más el token de blank. La entrada es log-mel a 16 kHz con 64 bins, y el encoder reduce la secuencia temporal en un factor de 4 hasta una dimensión de 768.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar ASR en ruso sin depender de PyTorch, con dos variantes de precisión (fp32 e int8 dinámico) y una verificación cuantitativa del impacto de la cuantización (1,36 % CER adicional en la variante int8). No se trata de un modelo nuevo, sino de un artefacto de despliegue derivado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder Zapformer, decoder LSTM (1 capa, 320) y joint network |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del audio de entrada; sin límite explícito documentado) |
| Tipos de cuantizacion | fp32 e int8 dinámico (QInt8, per-channel, solo pesos MatMul; frontend convolucional en fp32) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados: encoder, decoder y joint) |

## Arquitectura y entrenamiento

El modelo es un sistema RNN-T completo con tres componentes exportados por separado. El encoder es un Zapformer que recibe `audio_signal` [B, 64, T] (log-mel) y `length` [B], y produce `encoded` [B, 768, T/4] junto con `encoded_len` [B]. El decoder es una red de predicción LSTM de una capa con estado oculto y de celda de 320 dimensiones, que recibe el token anterior y el estado, y devuelve la representación `dec` [B, 1, 320] más el nuevo estado. La red conjunta combina `enc` [B, 768, 1] y `dec` [B, 320, 1] para producir log-probabilidades `joint` [B, 1, 1, 1025], correspondientes a 1024 piezas de vocabulario más el token de blank (id 1024).

El preprocesado de audio está fijado: 16 kHz, 64 bins mel HTK, `n_fft = win_length = 320`, `hop_length = 160`, `center = False`, log-mel según el `FeatureExtractor` original. La decodificación es greedy RNN-T: se parte del token de blank con estado LSTM a cero, se emiten hasta 10 símbolos por frame del encoder y el estado solo avanza con tokens no blank. El checkpoint original almacena la mayoría de los pesos del encoder en fp16; los grafos fp32 son esos pesos convertidos a mayor precisión. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en ruso con salida de texto puntuado y normalizado (cabecero `e2e`).
- Transcripción de audio de 16 kHz con preprocesado log-mel específico (64 bins HTK).
- Decodificación greedy RNN-T con emisión de hasta 10 símbolos por frame del encoder.
- Inferencia sin PyTorch mediante grafos ONNX (encoder, decoder y joint independientes).
- Variante int8 dinámica para reducir el coste computacional del encoder manteniendo decoder y joint en fp32.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al ruso; no se documentan otros idiomas.

## Casos de uso

- Aplicaciones de dictado por voz en ruso: integración directa en la app MyASR, para la que fue exportado, con inferencia ONNX sin dependencia de PyTorch y latencia controlada por la decodificación greedy.
- Transcripción de reuniones y notas de voz en ruso: el modelo devuelve texto puntuado y normalizado, adecuado para actas automáticas o indexación de audio.
- Subtitulado y postproducción de vídeo en ruso: la salida `e2e` con puntuación reduce el trabajo de corrección manual frente a transcripciones crudas.
- Servicios de atención al cliente con análisis de llamadas: permite transcribir grabaciones para búsqueda, cumplimiento normativo o análisis de calidad, desplegando la variante int8 en CPU para abaratar costes.
- Investigación en ASR en ruso: al estar en ONNX y con licencia MIT, sirve como baseline reproducible para comparar técnicas de cuantización o decodificación.
- Despliegue en dispositivos con recursos limitados: la variante int8 del encoder (con decoder y joint en fp32) reduce el peso del componente más costoso y facilita ejecución en CPU sin GPU.
- Pipelines de datos a gran escala: la separación en tres grafos permite paralelizar o cachear componentes y procesar lotes de audio en infraestructura sin aceleradores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre FLEURS completo) en la información disponible. La model card sí documenta una verificación de exportación sobre 16 clips (12 utterances de FLEURS ru dev, un clip corto de prueba y tres clips de 25 s de habla espontánea):

| Variante | Diferencia frente a PyTorch | Detalle |
|---|---|---|
| fp32 | Coincidencia exacta | max \|encoder diff\| < 1e-5 |
| int8 | 1,36 % CER adicional global | 0,5 % en FLEURS, 2,4 % en clips espontáneos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB, lo que da una cota superior del peso en disco de ambas precisiones combinadas.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo de ASR de tamaño moderado, es plausible su ejecución en GPU consumer, pero no se documenta.
- ¿Cabe en GPU consumer? No confirmado; la variante int8 está pensada para reducir coste y podría ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GigaAM-v4 e2e RNN-T — ONNX (este) | no disponible | no disponible | ru | MIT | ONNX (fp32/int8) | Exportación del cabecero e2e de GigaAM-v4 |
| ai-sage/GigaAM-v4 (base) | no disponible | no disponible | ru | MIT | PyTorch (safetensors presumiblemente) | Modelo original con cabeceros e2e y raw RNN-T |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | multilingüe | MIT | PyTorch, ONNX, GGUF | Alternativa multilingüe ampliamente desplegada; no se dispone de comparación numérica en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce ruso; no es un modelo multilingüe.
- El preprocesado de audio está fijado (16 kHz, 64 bins mel HTK, parámetros STFT concretos); usar otra configuración degradará la transcripción.
- La cuantización int8 introduce un 1,36 % de CER adicional global, con mayor impacto en habla espontánea (2,4 %) que en lectura (0,5 %).
- La decodificación es greedy, sin beam search ni modelo de lenguaje externo; no se documentan mejoras de precisión por rescoring.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes no cuantificado en la información disponible.
- Sesgos demográficos, dialectales o de género no documentados.
- Licencia MIT permite uso comercial, pero la autoría y copyright pertenecen a los autores de GigaAM; se debe conservar el aviso de licencia.
- Artefacto de conversión, no un modelo entrenado: cualquier mejora debe provenir del modelo base ai-sage/GigaAM-v4.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/tdavron/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio MyASR (app de dictado y script de exportación): https://github.com/tdav/MyASR
