# zhagaramlabs/tharunam-v1

## Resumen

Tharunam v1 (தருணம், "el momento justo") es un detector semántico de turn-taking y de pausas intra-cláusula para audio hablado, desarrollado por Zhagaram Labs. Su función es decidir si un hablante ha terminado su turno o si ha hecho una pausa a mitad de frase, un problema crítico en agentes de voz: los sistemas basados solo en VAD (detección de actividad de voz) cortan al usuario cuando este respira o duda antes del verbo final. El modelo está especializado en tamil y en tanglish (código mezclado tamil-inglés), y mantiene adicionalmente el rendimiento en 23 idiomas del Smart Turn original.

Se trata de un modelo de 8 millones de parámetros derivado de `pipecat-ai/smart-turn-v3` (concretamente `smart-turn-v3.2`), con arquitectura WhisperEncoder de 4 capas más pooling por atención y clasificador de 3 capas. Opera sobre los últimos 8 segundos de audio a 16 kHz convertidos a características log-mel (`[B, 80, 800]`) y devuelve una probabilidad sigmoide de finalización de turno. Es relevante porque mejora la precisión en tamil/tanglish del 51,74 % al 90,45 % respecto al modelo base, con una reducción de falsos cortes del 31,13 % al 9,12 %, y se distribuye en ONNX INT8 (8,27 MB) para inferencia en CPU por debajo de 15 ms, lo que lo hace desplegable como reemplazo directo en Pipecat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperEncoder (4 capas) + attention pooling + clasificador LayerNorm/GELU de 3 capas (audio-classification) |
| Parametros totales | 8.000.386 (8,0 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; ventana de audio de 8 segundos (16 kHz, 128.000 muestras), características `[B, 80, 800]` |
| Tipos de cuantizacion | INT8 (`tharunam-v1-int8-cpu.onnx`, 8,27 MB) y FP32 (`tharunam-v1-fp32.onnx`, 30,59 MB) |
| Idiomas soportados | Tamil (ta), inglés (en), tanglish (código mezclado) y 23 idiomas en la evaluación de retención multilingüe |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (INT8 y FP32), safetensors (FP32), con `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento

El modelo parte de los pesos exactos de `pipecat-ai/smart-turn-v3`: se reconstruyeron los 92 tensores de parámetros FP32 a partir de `smart-turn-v3.2-gpu.onnx` en la clase `SmartTurnV3Model` (WhisperEncoder de 4 capas, pooling por atención y clasificador de 3 capas con LayerNorm/GELU), verificándose la paridad numérica con una diferencia máxima absoluta de 5,96e-8 antes del primer paso. La entrada es la misma que en Smart Turn v3: una ventana alineada a la derecha de 8 segundos a 16 kHz, convertida con `WhisperFeatureExtractor` a log-mel de 80 bins y 800 frames, y la salida es un único logit (`[B, 1]`) que se interpreta como probabilidad sigmoide de fin de turno.

El ajuste se realizó sobre turnos en tamil y tanglish con código mezclado, con particiones sin solapamiento de conversación: 5.554 ejemplos de entrenamiento, 540 de validación y 1.387 de test. Los datos provienen de conversaciones de estudio con varios hablantes del conjunto `zhagaramlabs/tamil-conversational-speech` (tamil y tanglish), con un 25 % de aumento de datos consistente en limitación de banda telefónica a 8 kHz (segmentación de la descripción original, pero suficiente para caracterizar el pipeline). La evaluación de test combina 1.121 turnos de tamil/tanglish con 266 turnos de replay multilingüe de Smart Turn v3.1, todos sin solapamiento de `conversation_id` con el entrenamiento.

## Capacidades

- Detección de finalización de turno: clasifica si el hablante ha completado la frase (verbo final SOV y cadencia descendente) o ha hecho una pausa a mitad de cláusula antes del verbo.
- Detección de pausas intra-cláusula en tamil y tanglish, diferenciando pausas de continuación de finales reales de turno.
- Robustez en audio telefónico de banda estrecha (8 kHz), con un 88,97 % de precisión en la partición `C2.phone_8khz_ta`.
- Retención multilingüe: mantiene el comportamiento de Smart Turn v3 en 23 idiomas (93,98 % de precisión en `C2.multilingual_replay`).
- Compatibilidad directa con Pipecat: misma interfaz que `smart-turn-v3` (`input_features` → `logits`), utilizándose con `LocalSmartTurnAnalyzerV3(smart_turn_model_path=...)`.
- Inferencia en CPU con ONNX Runtime mediante el modelo INT8, con una diferencia máxima absoluta de 0,0001 frente a PyTorch.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multietapa; es un clasificador de audio binario.

## Casos de uso

- Atención al cliente telefónica en tamil: el modelo decide en menos de 15 ms si el usuario ha terminado de hablar antes de que el agente de voz responda, evitando cortes en pausas antes del verbo final, frecuentes por el orden SOV del tamil. El formato INT8 en CPU lo hace viable en centralitas y pasarelas VoIP sin GPU.
- Agentes de voz con Pipecat: sustitución directa de `smart-turn-v3` pasando la ruta del ONNX a `LocalSmartTurnAnalyzerV3`, de forma que los pipelines existentes ganan precisión en tamil y tanglish sin cambios de código.
- Telefonía de banda estrecha (8 kHz): centralitas y call centers con audio telefónico degradado, donde el modelo mantiene un 88,97 % de precisión y un 11,51 % de falsos cortes frente al 48,40 % y 35,25 % del modelo base.
- Asistentes de voz para banca o administración pública en tamil: conversaciones multi-turno con código mezclado tamil-inglés, donde el hablante alterna idiomas a mitad de frase; el modelo distingue las pausas reales de continuación de los finales de turno.
- Endpointing en entornos de borde: con 8,27 MB en INT8, el modelo cabe en dispositivos con recursos limitados (Raspberry Pi, ARM, dispositivos de sala) para detección de fin de turno local sin nube.
- Investigación en procesamiento de habla tamil: los pesos FP32 en safetensors permiten seguir ajustando el modelo o utilizarlo como base para estudios de prosodia y estructura sintáctica del tamil.

## Benchmarks y rendimiento

Resultados de Uraikal Track C2 sobre 1.387 ejemplos de test estrictamente no vistos (1.121 turnos de tamil/tanglish sin solapamiento de `conversation_id` con entrenamiento + 266 turnos de replay multilingüe de Smart Turn v3.1):

| Partición | Ejemplos | Precisión smart-turn-v3.2 | Precisión Tharunam v1 | F1 base | F1 Tharunam v1 | Falso corte base | Falso corte Tharunam v1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamil y tanglish (global) | 1.121 | 51,74 % | 90,45 % | 0,4189 | 0,9044 | 31,13 % | 9,12 % |
| `C2.complete_ta` (turnos terminados) | 420 | 35,48 % | 90,24 % | 0,5237 | 0,9487 | — | — |
| `C2.incomplete_pause_ta` (pausas intra-cláusula) | 420 | 70,24 % | 91,67 % | — | — | 29,76 % | 8,33 % |
| `C2.phone_8khz_ta` (telefonía 8 kHz) | 281 | 48,40 % | 88,97 % | 0,3882 | 0,8912 | 35,25 % | 11,51 % |
| `C2.multilingual_replay` (23 idiomas) | 266 | 97,74 % | 93,98 % | 0,9797 | 0,9470 | 2,54 % | 9,32 % |
| Todas las particiones combinadas | 1.387 | 60,56 % | 91,13 % | 0,5542 | 0,9134 | 26,14 % | 9,16 % |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni similares en la información disponible; al ser un clasificador de audio binario, esos benchmarks no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modelo INT8, que está pensado para CPU; el modelo FP32 son 30,59 MB de pesos y puede ejecutarse en CPU con ONNX Runtime o en GPU para mayor concurrencia.
- GPU recomendadas: no hay requisitos específicos publicados; cualquier GPU con soporte de ONNX Runtime es suficiente por el tamaño de 8 M de parámetros.
- Cabe en GPU de consumo: sí, con holgura, en cualquier GPU de consumo; también en CPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Pipecat con `LocalSmartTurnAnalyzerV3`, y PyTorch para los pesos safetensors.
- Latencia y throughput: el modelo INT8 se describe para agentes de voz en CPU/edge con latencia inferior a 15 ms; no se publican cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Ventana de audio | Precisión tamil/tanglish | Precisión multilingüe | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tharunam v1 | 8,0 M | 8 s a 16 kHz | 90,45 % | 93,98 % | BSD-2-Clause | ONNX INT8/FP32, safetensors |
| `pipecat-ai/smart-turn-v3` (`smart-turn-v3.2`) | 8,0 M | 8 s a 16 kHz | 51,74 % | 97,74 % | No disponible en la información proporcionada | ONNX |
| Smart Turn v3.1 (usado en el replay) | No disponible | 8 s a 16 kHz | No disponible | Evaluado como referencia multilingüe | No disponible | No disponible |
| VAD por energía (p. ej. silero VAD, categoría general) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En la misma categoría de turn-taking semántico, la única alternativa con datos comparables en la información disponible es el propio modelo base de Pipecat: Tharunam v1 gana 38,71 puntos en tamil/tanglish y reduce el falso corte 3,4 veces, a costa de una caída de 3,76 puntos en la retención multilingüe (de 97,74 % a 93,98 %). Las alternativas de VAD por energía no tienen datos comparables publicados aquí.

## Limitaciones y advertencias

- El modelo es un clasificador binario de fin de turno; no genera texto, no entiende el contenido semántico y no debe usarse como ASR ni como LLM.
- La mejora se obtiene en tamil y tanglish; en los 23 idiomas de la evaluación multilingüe retrocede del 97,74 % al 93,98 % y el falso corte sube del 2,54 % al 9,32 %, por lo que para uso no tamil es preferible el modelo base.
- Ventana fija de 8 segundos: las pausas o turnos más largos quedan truncados a los últimos 8 segundos, lo que puede afectar a frases muy largas.
- El umbral de decisión por defecto es 0,5; conviene calibrarlo según la aplicación porque los falsos cortes (11,51 % en telefonía 8 kHz) tienen impacto distinto según el caso.
- La licencia BSD-2-Clause permite uso comercial con atribución; revisar las condiciones de la licencia del modelo base `pipecat-ai/smart-turn-v3`, no detalladas en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- Riesgo de sesgo hacia el dominio de entrenamiento (conversaciones de estudio con varios hablantes en tamil/tanglish); el rendimiento con acentos regionales, ruido o micrófonos distintos no está documentado.
- La descripción del pipeline de datos en la model card está truncada; no se detalla la composición completa del conjunto de entrenamiento ni si hubo ajuste fino por RLHF/DPO (no aplicable en un clasificador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhagaramlabs/tharunam-v1
- Modelo base: https://huggingface.co/pipecat-ai/smart-turn-v3
- Código de entrenamiento y reconstrucción ONNX: https://github.com/zhagaramlabs/lab/blob/main/scripts/train_tharunam_v1.py
- Página del modelo: https://zhagaramlabs.com/models/tharunam/
- Benchmarks Uraikal Track C2: https://github.com/zhagaramlabs/uraikal
- Datos de voz tamil conversacional: `zhagaramlabs/tamil-conversational-speech`
- Laboratorio: https://zhagaramlabs.com
