# palli23/whisper-tiny-samromur-10h

## Resumen

Whisper-tiny-samromur-10h es un modelo de reconocimiento automático del habla (ASR) desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del modelo Whisper-Tiny de OpenAI (39M de parámetros) sobre un subconjunto anidado de 10 horas del corpus islandés samromur-500h, con el objetivo de evaluar el rendimiento de modelos ASR pequeños en una lengua de bajos recursos como el islandés.

El modelo forma parte del conjunto de checkpoints de escalado del artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic", actualmente en revisión para ICASSP 2027. La propuesta central del trabajo es comprobar hasta qué punto un modelo pequeño especializado puede competir con modelos multilingües de gran tamaño en una lengua con pocos datos.

Su relevancia radica en que documenta una curva de escalado controlada (10h) sobre una base de 500 horas, lo que permite estudiar el efecto del volumen de datos de entrenamiento en el WER/CER para islandés. El modelo tiene un uso fundamentalmente de investigación y experimentación, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-Tiny) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-Tiny usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper-Tiny de OpenAI, un transformer encoder-decoder con 39M de parámetros diseñado originalmente para ASR multilingüe sobre ventanas de audio de 30 segundos y espectrogramas mel de 80 canales. El ajuste fino se realizó sobre un subconjunto anidado de 10 horas extraído del pool de escalado principal Miljón/samromur-500h, un corpus de habla islandesa.

No se dispone en la información proporcionada de detalles sobre hiperparámetros de entrenamiento, número de épocas, composición exacta del subconjunto de 10 horas ni si se aplicaron técnicas de aumento de datos o regularización. El artículo asociado (en revisión para ICASSP 2027) contiene la metodología completa y los resultados de WER/CER, pero no se han incluido en la model card.

## Capacidades

- Reconocimiento automático del habla en islandés sobre audio de hasta 30 segundos por ventana.
- Transcripción de voz a texto monolingüe (islandés).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, visión ni audio más allá de la entrada ASR estándar.
- Capacidad multilingüe limitada: el ajuste fino sobre islandés puede degradar el rendimiento en otros idiomas respecto al Whisper-Tiny original.

## Casos de uso

- Investigación sobre escalado de datos ASR: sirve como punto de la curva 10h para comparar WER/CER frente a checkpoints con más horas de entrenamiento en islandés.
- Transcripción de audio islandés de dominio general en entornos de experimentación, aceptando la precisión limitada de un modelo de 39M de parámetros.
- Baseline para experimentos de ajuste fino: punto de partida reproducible para probar técnicas de aumento de datos o destilación en islandés.
- Evaluación comparativa frente a modelos multilingües grandes (Whisper large, MMS, etc.) en el contexto del artículo asociado.
- Prototipado rápido de pipelines ASR en islandés con requisitos de cómputo muy bajos, gracias al tamaño reducido del modelo.
- Generación de transcripciones preliminares para anotación humana en corpus islandeses, con revisión posterior obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo en revisión para ICASSP 2027 para los resultados de WER/CER.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 150 MB de pesos, más overhead de activaciones; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para inferencia por lotes pequeños.
- Cabe holgadamente en GPU consumer e integradas; también es viable en CPU.
- Opciones de despliegue: transformers (PyTorch), faster-whisper, whisper.cpp, Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-10h | 37,7M | ventanas de 30 s | islandés | CC-BY-SA-4.0 | Hugging Face |
| Whisper-Tiny (OpenAI) | 39M | ventanas de 30 s | multilingüe (99 idiomas) | MIT | Hugging Face, OpenAI |
| Whisper-Small (OpenAI) | 244M | ventanas de 30 s | multilingüe | MIT | Hugging Face, OpenAI |
| MMS (Meta) | ~1B (ASR) | variable | 1000+ idiomas | CC-BY-NC-4.0 | Hugging Face |

No se dispone de datos de WER comparativos en la información proporcionada para cuantificar la mejora del ajuste fino frente a Whisper-Tiny original en islandés.

## Limitaciones y advertencias

- Modelo de 39M de parámetros: precisión limitada en comparación con modelos ASR grandes, especialmente en audio ruidoso o con acentos marcados.
- Entrenado únicamente sobre 10 horas de audio islandés: cobertura limitada de dominios, hablantes y condiciones acústicas.
- Riesgo de alucinación en transcripciones, comportamiento conocido en la familia Whisper, especialmente en silencios o audio de baja calidad.
- El ajuste fino monolingüe puede degradar el rendimiento en otros idiomas respecto al Whisper-Tiny original.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución, pero obliga a compartir las obras derivadas bajo la misma licencia (copyleft).
- No apto para producción sin evaluación previa sobre el dominio objetivo; su finalidad declarada es la investigación en escalado de datos ASR.
- No se documentan sesgos específicos ni composición demográfica del corpus de entrenamiento en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-10h
- Corpus samromur-500h (Miljón): https://huggingface.co/datasets/miljon/samromur-500h (referencia citada en la model card)
- Glóð (financiador): https://glod.ai
- Whisper-Tiny original (OpenAI): https://huggingface.co/openai/whisper-tiny
- Artículo asociado (ICASSP 2027, en revisión): no disponible enlace público en la información proporcionada.
