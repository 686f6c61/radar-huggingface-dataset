# Sporer/sherpa-onnx-kb-whisper-small-int8

## Resumen

sherpa-onnx-kb-whisper-small-int8 es una conversión a ONNX con cuantización int8 del modelo KBLab/kb-whisper-small, un ajuste fino de Whisper small especializado en reconocimiento automático del habla (ASR) en sueco. Lo publica el usuario Sporer en Hugging Face y está pensado exclusivamente para su uso con el runtime sherpa-onnx, una biblioteca de inferencia de k2-fsa orientada a despliegue en CPU y dispositivos de borde.

El modelo resuelve el problema de ejecutar ASR en sueco con un consumo de recursos reducido: parte de un checkpoint de aproximadamente 244 millones de parámetros (Whisper small) y lo convierte a formato ONNX cuantizando dinámicamente encoder y decoder a int8 con onnxruntime, sin reentrenamiento. El resultado ocupa unos 0,4 GB en el repositorio, lo que facilita su distribución e integración en aplicaciones locales.

Su relevancia es práctica: permite transcribir audio en sueco en CPU con un WER del 7,9 % sobre un subconjunto de FLEURS, sin necesidad de GPU ni de infraestructura de servidores. La licencia Apache 2.0 del modelo base se mantiene, lo que habilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a ONNX |
| Parametros totales | aproximadamente 244 M (heredados de Whisper small; no confirmado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | int8 dinamica en encoder y decoder (onnxruntime) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: un transformer encoder-decoder con atención completa, entrenado originalmente por OpenAI para transcripción multilingüe y ajustado después por KBLab para sueco. Esta conversión no introduce cambios arquitectónicos ni reentrenamiento: se parte del checkpoint en safetensors de transformers y se transforma con `convert_hf_whisper.py` al formato ONNX de sherpa-onnx, aplicando cuantización dinámica int8 con onnxruntime sobre encoder y decoder.

Un detalle técnico relevante es el tratamiento de `tokens.txt`: contiene únicamente los 50 257 tokens BPE (ids 0-50 256) y excluye deliberadamente los tokens especiales como el de inicio de transcripción. El autor documenta que sherpa-onnx omite los tokens ausentes de la tabla y que incluirlos provocaba que los tokens especiales se filtraran en la transcripción. No hay información sobre el volumen de datos de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Transcripción de audio a texto en sueco (ASR offline).
- Decodificación autoregresiva propia de Whisper small sobre ventanas de audio de 30 segundos.
- Ejecución en CPU mediante sherpa-onnx, sin dependencia de GPU.
- Integración con el pipeline `OfflineRecognizer.from_whisper` de sherpa-onnx.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.
- Multilingüismo limitado: solo sueco según la model card, aunque el modelo base Whisper small es multilingüe.

## Casos de uso

- Subtitulado automático de vídeo en sueco: el modelo transcribe audio de hasta 30 segundos por ventana y puede encadenarse en un pipeline de segmentación para generar subtítulos sin infraestructura GPU.
- Actas y notas de reuniones: transcripción local de grabaciones en sueco en portátiles o servidores modestos, con RTF de 0,841 en CPU de 4 hilos, adecuado para procesamiento por lotes.
- Atención al cliente con voz: integración en sistemas telefónicos o de IVR que necesiten transcribir la intervención del usuario en sueco antes de pasarla a un sistema de comprensión.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en dispositivos de borde, gracias al bajo peso (0,4 GB) y a la ejecución en CPU.
- Archivística y preservación digital: transcripción masiva de fondos audiovisuales en sueco con un modelo de licencia permisiva que permite uso comercial.
- Investigación en ASR de bajos recursos: línea base reproducible para comparar técnicas de cuantización o de adaptación al sueco, con métricas publicadas sobre FLEURS.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto de test de FLEURS (120 enunciados, subconjunto puntuado sin dígitos; n = 96 enunciados puntuados), normalización NFKC + minúsculas + conversión tradicional-simplificado + eliminación de puntuación, sherpa-onnx 1.13.8, CPU con 4 hilos. La puntuación es 100 x (1 - métrica principal); para estos idiomas la métrica principal es el WER.

| Modelo | Puntuación | WER | CER | RTF |
|---|---:|---:|---:|---:|
| Este modelo (int8) | 92,1 | 7,9 % | 2,7 % | 0,841 |
| Omnilingual 1B (línea base) | 82,1 | 17,9 % | no disponible | no disponible |

El autor advierte de que los datos de entrenamiento originales podrían incluir FLEURS, por lo que conviene verificar el rendimiento sobre audio fuera de dominio. La salida del modelo no incluye puntuación.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, al tratarse de un modelo de unos 244 M de parámetros cuantizado a int8, la huella de pesos ronda los 0,25 GB, más activaciones y caché de atención.
- GPU recomendadas: no son necesarias; cualquier GPU con suficiente memoria podría ejecutarlo, pero el destino del modelo es CPU.
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,4 GB y la inferencia está pensada para CPU.
- Opciones de despliegue: sherpa-onnx (versión de referencia 1.13.8) mediante `OfflineRecognizer.from_whisper`; no se documentan otros runtimes en la información disponible.
- Latencia y throughput: RTF de 0,841 con 4 hilos en CPU, es decir, aproximadamente 0,84 segundos de cómputo por segundo de audio. El autor señala que es más lento que los modelos transducer porque Whisper small decodifica de forma autoregresiva en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS sv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-kb-whisper-small-int8 | ~244 M | no disponible (ventanas de 30 s) | 7,9 % | Apache 2.0 | Hugging Face, ONNX |
| Omnilingual 1B (línea base del autor) | 1 000 M | no disponible | 17,9 % | no disponible | no disponible |
| KBLab/kb-whisper-small (modelo base) | ~244 M | no disponible (ventanas de 30 s) | no disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors |

La comparación con el modelo base no incluye métricas propias porque la información proporcionada no las recoge; la conversión int8 no reentrena, por lo que la calidad debería ser cercana a la del original, con posibles pérdidas menores por cuantización.

## Limitaciones y advertencias

- Solo soporta sueco; no debe esperarse un rendimiento aceptable en otros idiomas.
- La salida no incluye puntuación, lo que limita su uso directo en subtitulado o documentos formales sin postprocesado.
- Riesgo de alucinación y de filtrado de tokens especiales si se modifica `tokens.txt`: el autor documenta que incluir tokens especiales degradaba la transcripción.
- Posible contaminación de la evaluación: los datos de entrenamiento originales podrían incluir FLEURS, por lo que el WER de 7,9 % podría no reflejar el rendimiento en audio real fuera de dominio.
- Pensado exclusivamente para sherpa-onnx; no es directamente utilizable con transformers, vLLM u otros runtimes sin conversión adicional.
- Decodificación autoregresiva en CPU con RTF de 0,841, más lenta que alternativas transducer para aplicaciones de tiempo real estricto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sporer/sherpa-onnx-kb-whisper-small-int8
- Modelo base: https://huggingface.co/KBLab/kb-whisper-small
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
