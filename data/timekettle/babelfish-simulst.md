# timekettle/Babelfish-SimulST

## Resumen

Babelfish-30B-A3B es un modelo de interpretación simultánea voz a texto para los pares inglés→chino y chino→inglés, desarrollado por Timekettle. El modelo recibe audio en streaming, traduce mientras escucha y nunca revisa el texto ya emitido, lo que lo hace apto para escenarios de traducción en tiempo real. Es un ajuste fino de Qwen3-Omni-30B-A3B-Instruct, una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 30.500 millones.

El modelo se distribuye con pesos en FP16, FP8 (para vLLM) y GGUF (para llama.cpp), junto con código de inferencia y despliegue: interfaz web con micrófono y subida de ficheros, API WebSocket en tiempo real, API de subida de ficheros, cliente de línea de comandos y script de despliegue en un solo comando. También se publican scripts de inferencia por lotes offline y de evaluación. El código de entrenamiento y la construcción del dataset no se han liberado.

Su relevancia radica en que combina calidad de traducción (el mejor COMET en 10 de 11 conjuntos de evaluación frente a servicios comerciales y al modelo abierto Hy-SimulMT-30B-A3B) con latencias de primera palabra de 1,74 s de media en inglés→chino y 2,08 s en chino→inglés. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen3-Omni-30B-A3B-Instruct; audio-text-to-text |
| Parametros totales | 30.532.646.912 (~30,5 mil millones) |
| Parametros activos | ~3 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, FP8 (vLLM), GGUF (llama.cpp) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer de mezcla de expertos con unos 30.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Timekettle lo ha ajustado específicamente para traducción simultánea en streaming: la entrada es audio que llega de forma continua y la salida es texto traducido que se emite de forma incremental, sin revisión posterior de lo ya generado. El informe técnico (arXiv 2611.37088) describe el método y los detalles de entrenamiento, pero el repositorio no incluye el código de entrenamiento ni la construcción del dataset.

El pipeline de demostración combina este modelo con módulos externos de ASR y TTS (con clonación de voz del hablante) que no forman parte de esta release. La latencia de primera palabra reportada en las demos es de 1,52 s (inglés→chino) y 1,88 s (chino→inglés) con beam size 2, mientras que la latencia de primer audio es de 4,51 s y 5,05 s respectivamente; la diferencia de unos 3 s proviene del pipeline TTS externo, que espera a una frase o cláusula completa antes de sintetizar.

## Capacidades

- Traducción simultánea de voz a texto en streaming para inglés→chino y chino→inglés.
- Emisión incremental de texto sin revisión de lo ya generado (salida monotónica).
- Procesamiento de audio de frases sueltas y de audio de formato largo.
- Inferencia por lotes offline además del modo streaming.
- Despliegue mediante API WebSocket en tiempo real, API de subida de ficheros y cliente CLI.
- Compatibilidad con vLLM (FP8) y llama.cpp (GGUF).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio beyond la traducción de voz.

## Casos de uso

- Interpretación en reuniones internacionales: el modelo recibe el audio de los participantes por WebSocket y emite la traducción en texto con latencias de primera palabra en torno a 1,7-2,1 s, lo que permite subtitulado casi en vivo en reuniones entre equipos angloparlantes y sinohablantes.
- Subtitulado en directo de conferencias y eventos: con la API de streaming y la ventana de emisión incremental, el texto traducido puede mostrarse a medida que se habla, sin esperar al final de la intervención.
- Atención al cliente bilingüe: integrado en un pipeline de ASR + Babelfish + TTS, permite atender llamadas o chats de voz entre clientes y agentes que hablan idiomas distintos, con la ventaja de que el texto emitido no se corrige y evita parpadeos en pantalla.
- Traducción de contenido audiovisual: los scripts de inferencia por lotes permiten procesar ficheros de audio de formato largo (entrevistas, pódcast, vídeos) y generar transcripciones traducidas de forma offline.
- Investigación en traducción simultánea: al publicarse pesos, scripts de evaluación y el informe técnico, sirve como base reproducible para comparar políticas de streaming y métricas como COMET, CometKiwi y LAAL.
- Despliegue en infraestructura propia: las versiones FP8 y GGUF permiten servir el modelo con vLLM o llama.cpp en entornos con requisitos de soberanía de datos, sin depender de servicios comerciales de traducción.
- Prototipado de asistentes de viaje o atención presencial: con el script de despliegue en un solo comando y la interfaz web con micrófono, se puede montar una demo funcional de traducción cara a cara en inglés-chino.

## Benchmarks y rendimiento

Evaluación sobre 11 conjuntos de traducción de voz (FLEURS, CoVoST 2, ACL 60/60, RealSI sentences, RealSI long-form y MCIF long-form). COMET y CometKiwi en escala 0-100.

Inglés → chino (COMET):

| Sistema | MCIF | RealSI long-form | RealSI sentences | FLEURS | CoVoST 2 | ACL 60/60 dev | ACL 60/60 eval |
|---|---|---|---|---|---|---|---|
| Babelfish-30B-A3B | 86,8 | 82,8 | 82,9 | 88,3 | 87,1 | 85,7 | 85,2 |
| Hy-SimulMT-30B-A3B | 85,2 | 79,4 | 77,7 | 86,7 | 83,9 | 83,3 | 82,5 |
| Qwen3.8-LiveTranslate (comercial) | 86,6 | 82,2 | 80,4 | 86,9 | 85,6 | 84,3 | 84,0 |

Resumen de resultados reportados por el autor:

- Mayor COMET en 10 de 11 conjuntos de prueba y mayor CometKiwi en 9.
- COMET medio de 85,5 en inglés→chino y 80,9 en chino→inglés; el siguiente mejor, Qwen3.8-LiveTranslate, obtiene 84,3 y 79,7.
- El único conjunto sin el mayor COMET es chino→inglés RealSI long-form, 0,2 por debajo de Seed LiveInterpret 2.0.
- LAAL (latencia media ajustada) de 1,50-1,92 s en inglés→chino y 1,97-2,15 s en chino→inglés; medias de 1,74 s y 2,08 s.
- Las latencias de los servicios comerciales (marcados con †) se miden de forma distinta, según las notas del informe.

No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K, que no aplican al propósito del modelo.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 147,2 GB. En FP16, los ~30,5 mil millones de parámetros requieren del orden de 61 GB solo para pesos, más overhead de activaciones y caché; en FP8, unos 30-31 GB de pesos.
- GPU recomendadas: para FP16, GPUs de 80 GB (A100 80GB, H100 80GB) o múltiples GPUs; para FP8 con vLLM, una GPU de 40-48 GB (A100 40GB, L40S, A6000) puede ser suficiente para los pesos, con margen para el resto del pipeline.
- GPU de consumo: las versiones GGUF permiten ejecución en llama.cpp, pero un modelo de 30,5 mil millones de parámetros requiere cuantizaciones agresivas y, previsiblemente, más de 24 GB de VRAM en las cuantizaciones habituales; no se dispone de cifras oficiales de VRAM por cuantización en la información proporcionada.
- Opciones de despliegue: vLLM (FP8), llama.cpp (GGUF), API WebSocket, API de subida de ficheros, cliente CLI y script de despliegue en un solo comando.
- Latencia: primera palabra de 1,52 s (en→zh) y 1,88 s (zh→en) en las demos con beam size 2; LAAL de 1,50-1,92 s y 1,97-2,15 s según el conjunto. No se publican cifras de throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (COMET medio en→zh / zh→en) | Latencia (LAAL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Babelfish-30B-A3B | 30,5B totales, ~3B activos | no disponible | 85,5 / 80,9 | 1,74 s / 2,08 s | Apache 2.0 | Pesos abiertos (FP16, FP8, GGUF) |
| Hy-SimulMT-30B-A3B | 30B-A3B (MoE) | no disponible | Inferior en todos los conjuntos reportados (p. ej. 85,2 en MCIF en→zh) | no disponible | no disponible | Abierto |
| Qwen3.8-LiveTranslate | no disponible | no disponible | 84,3 / 79,7 | Medición distinta (servicio comercial) | Comercial | Servicio |
| Seed LiveInterpret 2.0 | no disponible | no disponible | Segundo mejor en zh→en RealSI long-form (0,2 por encima de Babelfish) | Medición distinta (servicio comercial) | Comercial | Servicio |
| GPT-Realtime-Translate | no disponible | no disponible | no disponible en la información | Medición distinta (servicio comercial) | Comercial | Servicio |
| Gemini 3.5 Live Translate | no disponible | no disponible | no disponible en la información | Medición distinta (servicio comercial) | Comercial | Servicio |

## Limitaciones y advertencias

- Solo cubre inglés↔chino; no se documenta soporte para otros pares de idiomas.
- El modelo traduce voz a texto: la salida de audio requiere un módulo TTS externo, que añade unos 3 s de latencia adicional en el pipeline de demostración.
- El texto emitido no se revisa nunca; errores tempranos en la traducción persisten en la salida.
- Riesgo de alucinación y de errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan evaluaciones específicas en estas condiciones.
- No se han liberado el código de entrenamiento ni la construcción del dataset, lo que limita la reproducibilidad del ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Las latencias de los servicios comerciales comparados se miden de forma distinta a las del modelo, por lo que la comparación de latencia no es directamente equivalente.
- No se dispone de datos sobre sesgos demográficos o lingüísticos específicos del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timekettle/Babelfish-SimulST
- Repositorio GitHub: https://github.com/timekettle/Babelfish-SimulST
- Informe técnico (arXiv): https://arxiv.org/abs/2611.37088
- Demo en Hugging Face Space: https://huggingface.co/spaces/timekettle/babelfish-simulst
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
