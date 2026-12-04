# sakurasui/Haas-ja-v1.0-sherpa-onnx-int8

## Resumen

Haas-ja-v1.0-sherpa-onnx-int8 es una exportación comunitaria a ONNX con cuantización INT8 del modelo de reconocimiento automático del habla Haas-ja-v1.0, desarrollado originalmente por Third Intelligence. Se trata de un transductor Parakeet-TDT offline para japonés que opera sobre audio mono a 16 kHz y cuya red de predicción sustituye la LSTM habitual por Kimi Delta Attention. Esta conversión, publicada por el usuario sakurasui, no está avalada por Third Intelligence y tiene como objetivo facilitar la inferencia en CPU x86_64 con sherpa-onnx sin modificar.

El paquete aplica cuantización MatMul INT8 de un solo archivo únicamente al encoder, mientras que el decoder y el joiner permanecen en float32. Según la model card, esta variante resulta aproximadamente cuatro veces más rápida que la versión cuantizada a 4 bits en CPU x86_64, con un CER comparable. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite desplegar un ASR japonés de calidad en entornos sin GPU, algo poco habitual en modelos de este tipo, y en que documenta con precisión las diferencias de comportamiento respecto al modelo original en NeMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Parakeet-TDT (FastConformer encoder + Kimi Delta Attention prediction network + joint network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline de utterance completa; segmentar por silencios con VAD) |
| Tipos de cuantizacion | INT8 (MatMul, solo encoder); decoder y joiner en float32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo base es un transductor TDT (Token-and-Duration Transducer) de la familia Parakeet, con encoder FastConformer y una red de predicción que emplea Kimi Delta Attention en lugar de LSTM. La exportación mantiene esa topología en tres grafos ONNX separados: encoder (839 MB, INT8), decoder (15 MB, float32) y joiner (12 MB, float32). El vocabulario consta de 3.072 tokens más el token `<blk>`. La conversión sigue el pipeline de oboroge0 y es compatible con sherpa-onnx 1.13.4 o superior mediante la ruta de metadatos `nemo_transducer` / `#tdt`, con estado aplanado de forma `(2, B, 20480)`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación o ajuste del modelo original en la información proporcionada. La model card remite a la ficha del modelo base de Third Intelligence para esos detalles, e indica que las características log-mel se calculan con kaldi-native-fbank en sherpa-onnx, lo que puede producir transcripciones ligeramente distintas a las del modelo PyTorch/NeMo original aun con CER comparable.

## Capacidades

- Reconocimiento automático del habla en japonés sobre audio mono a 16 kHz.
- Decodificación offline de utterance completa (no streaming).
- Salida de transcripción en texto plano con vocabulario de 3.072 tokens.
- Inferencia en CPU x86_64 mediante sherpa-onnx, sin dependencia de GPU.
- Compatibilidad con la API `OfflineRecognizer.from_transducer` de sherpa-onnx.
- No incluye phrase boosting ni vocabulario personalizado en esta exportación.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: se segmenta el audio por silencios con un VAD y se decodifica cada segmento con sherpa-onnx en CPU, lo que permite procesar horas de audio en servidores sin GPU.
- Subtitulado por lotes de archivos multimedia japoneses: el pipeline offline encaja en tareas de postproducción donde la latencia no es crítica y se prioriza el rendimiento por hora de audio.
- Indexación y búsqueda de contenido hablado: transcripción masiva de archivos de audio para alimentar motores de búsqueda o sistemas de recuperación de información en japonés.
- Asistentes de voz en dispositivos edge: al ejecutarse en CPU x86_64 con un encoder INT8 de 839 MB, puede desplegarse en mini-PC o portátiles sin GPU dedicada.
- Accesibilidad y documentación: generación de transcripciones para personas con discapacidad auditiva en contenidos en japonés, con procesamiento local que evita enviar audio a servicios externos.
- Investigación en ASR japonés: sirve como referencia cuantizada para comparar CER frente al modelo NeMo original y evaluar el impacto de la cuantización INT8 en la precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente afirma que la variante INT8 es aproximadamente cuatro veces más rápida que la cuantizada a 4 bits en CPU x86_64, con CER comparable, pero no proporciona cifras absolutas de CER ni de latencia.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU. El paquete completo ocupa 0,9 GB en disco.
- GPU recomendadas: no disponibles; el modelo se distribuye como exportación ONNX para sherpa-onnx en CPU.
- CPU: probado en Windows x86_64 con sherpa-onnx 1.13.4; se recomienda un procesador con soporte de instrucciones vectoriales para aprovechar la cuantización MatMul INT8.
- Memoria RAM: no disponible de forma explícita; el encoder INT8 de 839 MB más los grafos float32 requieren un margen modesto, aunque la cifra exacta no se documenta.
- Despliegue: sherpa-onnx (versión 1.13.4 o superior) con `model_type="nemo_transducer"` y `feature_dim=128`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de aproximadamente 4x frente a la variante de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-sherpa-onnx-int8 | no disponible | offline (utterance completa) | ~4x más rápido que la variante 4-bit en CPU x86_64, CER comparable (sin cifras) | Apache 2.0 | Hugging Face, sherpa-onnx |
| third-intelligence/Haas-ja-v1.0 | no disponible | offline (utterance completa) | modelo original en PyTorch/NeMo, requiere GPU | Apache 2.0 | Hugging Face |
| oboroge0/Haas-ja-v1.0-onnx-quantized | no disponible | offline (utterance completa) | variante ONNX cuantizada de referencia, base del pipeline de conversión | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico con otras alternativas de ASR japonés.

## Limitaciones y advertencias

- Modelo exclusivamente offline: no soporta streaming y requiere segmentar el audio largo por silencios con un VAD antes de decodificar.
- Las características log-mel se calculan con kaldi-native-fbank en sherpa-onnx, por lo que las transcripciones pueden diferir de las del modelo PyTorch/NeMo original aunque el CER global sea comparable.
- No incluye phrase boosting ni vocabulario personalizado presentes en el modelo original.
- Solo soporta japonés; no hay capacidades multilingües.
- Es una conversión no oficial de la comunidad: Third Intelligence no avala este paquete.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero se debe conservar el aviso de atribución a Third Intelligence y citar el trabajo original.
- Aplican también todas las limitaciones recogidas en la model card del modelo base.

## Enlaces

- [sakurasui/Haas-ja-v1.0-sherpa-onnx-int8 en Hugging Face](https://huggingface.co/sakurasui/Haas-ja-v1.0-sherpa-onnx-int8)
- [third-intelligence/Haas-ja-v1.0 (modelo base)](https://huggingface.co/third-intelligence/Haas-ja-v1.0)
- [oboroge0/Haas-ja-v1.0-onnx-quantized (pipeline de conversión)](https://huggingface.co/oboroge0/Haas-ja-v1.0-onnx-quantized)
- [sherpa-onnx (repositorio oficial)](https://github.com/k2-fsa/sherpa-onnx)
