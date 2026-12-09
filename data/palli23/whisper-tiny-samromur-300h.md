# palli23/whisper-tiny-samromur-300h

## Resumen

whisper-tiny-samromur-300h es un ajuste fino del modelo Whisper-Tiny de OpenAI (39 M de parámetros) sobre un subconjunto anidado de 300 horas del corpus islandés samromur-500h. Lo desarrolla Páll Rúnarsson en el laboratorio HUMI (Language and Voice Laboratory) de la Universidad de Reikiavik, y forma parte del conjunto de checkpoints de escalado del artículo «Scaling Smaller ASR Models Against Multilingual ASR Giants for Low-Resource Languages: A Comprehensive Evaluation for Icelandic», en revisión para ICASSP 2027.

El modelo aborda un problema concreto: la transcripción automática de voz (ASR) en islandés, un idioma de bajos recursos donde los modelos multilingües grandes no rinden de forma óptima. La propuesta del trabajo es demostrar que modelos pequeños especializados, entrenados con datos nativos suficientes, pueden competir con sistemas multilingües mucho mayores.

Se trata de un modelo de inferencia exclusivamente (encoder-decoder transformer de Whisper), con 37,7 M de parámetros reales en safetensors, licencia CC-BY-SA-4.0 y un repositorio de 0,3 GB. Su relevancia es principalmente académica y de investigación en ASR de bajos recursos, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-Tiny de OpenAI) |
| Parámetros totales | 37.760.640 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | islandés (is) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper-Tiny, un transformer encoder-decoder con atención estándar diseñado para ASR y traducción de voz. El encoder procesa espectrogramas mel de audio y el decoder genera texto de forma autorregresiva. No incorpora innovaciones arquitectónicas propias: es un ajuste fino del checkpoint original.

El entrenamiento se realizó sobre un subconjunto anidado de 300 horas del pool de escalado Miljón/samromur-500h, en islandés. La model card no detalla el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). Tampoco se especifican hiperparámetros, estrategia de aumentación de datos ni detalles del proceso de ajuste fino. Toda la metodología y los resultados de WER/CER se remiten al artículo asociado.

## Capacidades

- Reconocimiento automático del habla (ASR) en islandés.
- Transcripción de audio a texto en formato monolingüe islandés.
- Procesamiento de segmentos de audio de hasta 30 segundos (ventana nativa de Whisper).
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión ni audio más allá de la transcripción.
- No soporta otros idiomas de forma fiable: el ajuste fino es monolingüe.

## Casos de uso

- Transcripción de reuniones y entrevistas en islandés: el modelo convierte audio en texto para actas y archivos, aprovechando su especialización en el idioma frente a Whisper multilingüe genérico.
- Subtitulado de contenido audiovisual islandés: generación de subtítulos automáticos para vídeos, pódcast o material educativo, con revisión humana posterior.
- Investigación en ASR de bajos recursos: sirve como checkpoint de referencia en experimentos de escalado de datos para comparar curvas de WER frente al tamaño del corpus.
- Preservación lingüística: digitalización de grabaciones orales y corpus de habla islandesa para archivos lingüísticos y estudios académicos.
- Evaluación comparativa de modelos pequeños frente a multilingües grandes: útil en laboratorios que estudian la eficiencia de modelos compactos en idiomas minoritarios.
- Prototipado y docencia: por su tamaño reducido (0,3 GB) se puede desplegar en entornos con recursos limitados para demostraciones de ASR y experimentos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (en revisión para ICASSP 2027) para los resultados de WER/CER.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (37,7 M de parámetros); menos aún con cuantización, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: transformers de Hugging Face, faster-whisper, whisper.cpp, o cualquier runtime compatible con Whisper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-samromur-300h | 37,7 M | ventana de 30 s (Whisper) | islandés | cc-by-sa-4.0 | Hugging Face |
| Whisper-Tiny (OpenAI) | 39 M | ventana de 30 s | multilingüe | MIT | Hugging Face |
| Whisper-Small (OpenAI) | 244 M | ventana de 30 s | multilingüe | MIT | Hugging Face |

La comparación de rendimiento (WER/CER) no está disponible en la información proporcionada; el artículo asociado es la referencia para evaluar la mejora frente a Whisper-Tiny original y frente a modelos multilingües mayores.

## Limitaciones y advertencias

- Modelo monolingüe: solo islandés; no debe usarse para otros idiomas.
- Ventana de audio limitada a 30 segundos por segmento, propia de Whisper.
- Riesgo de alucinación en audio ruidoso o con acentos no representados en el corpus de entrenamiento.
- Sesgos potenciales derivados del corpus samromur (posible sobrerrepresentación de determinados hablantes, edades o registros).
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y obligación de compartir obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- Modelo de investigación con 36 descargas y 0 likes: no hay evidencia de validación en producción.
- No se documentan cuantizaciones ni métricas de latencia, lo que dificulta planificar despliegues con requisitos estrictos.
- Sin soporte de tool calling ni capacidades de agente: no apto para pipelines que requieran razonamiento o funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/whisper-tiny-samromur-300h
- Glóð (financiación): https://glod.ai
- Corpus Miljón/samromur-500h: no disponible como enlace directo en la información proporcionada
- Artículo (ICASSP 2027, en revisión): no disponible como enlace en la información proporcionada
