# ThakiCloud/Thaki-ASR-KO-1.7B

## Resumen

Thaki-ASR-KO-1.7B es un modelo de reconocimiento automático del habla (ASR) en coreano, resultado de un ajuste fino supervisado (SFT) sobre Qwen3-ASR-1.7B, el modelo base multilingüe de Alibaba con licencia Apache-2.0. Lo desarrolla ThakiCloud y está orientado específicamente al habla telefónica y de atención al cliente (상담) en coreano, con especial énfasis en contenido numérico (precios, fechas, identificadores, importes), manteniendo el habla leída general como red de seguridad para evitar regresiones.

El modelo se publica tras una evaluación independiente de dos brazos (base frente a candidato) que superó cinco puertas pre-registradas, con una mejora de 0,80 puntos porcentuales en CER sobre el conjunto telefónico (de 6,88 % a 6,07 %) y de 0,48 puntos en el conjunto numérico. Una auditoría de publicación posterior acota el alcance de esas cifras: la mejora en telefonía se mantiene bajo re-puntuación insensible a notación, pero la ganancia en cobertura numérica refleja en parte un cambio hacia notación con dígitos arábigos, y el conjunto general no constituye una medición realmente fuera de muestra.

Con 2.038.052.480 parámetros reales en safetensors y un repositorio de 8,2 GB, es un modelo compacto que cabe en GPUs de consumo con cuantización. Su relevancia actual reside en la especialización vertical: en lugar de competir en ASR multilingüe general, ataca un nicho concreto (transcripción de llamadas de atención al cliente en coreano) donde los errores en cifras y nombres tienen coste operativo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz), ajuste fino del modelo base Qwen3-ASR-1.7B |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (evaluado únicamente con audio de ≤ 20 segundos por enunciado) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | coreano (ko); el modelo base soporta 30 idiomas, pero este ajuste está especializado en coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un sistema ASR de la familia Qwen3 con 2.038 millones de parámetros y capacidad multilingüe declarada para 30 idiomas. ThakiCloud realizó un único ajuste fino supervisado (denominado internamente R1) inicializado desde los pesos originales del modelo base, sin re-entrenamiento adicional para esta publicación. El checkpoint liberado corresponde a la iteración 1200 del entrenamiento.

Los datos de entrenamiento combinan el corpus Zeroth-Korean (habla leída coreana) y el conjunto Amphion/Emilia-Dataset, con una mezcla que muestreó 30.842 de las 32.567 filas generales sin reemplazo y un total de 22.263 filas del split de entrenamiento de Zeroth. El pipeline de entrenamiento descarta filas cuyo transcript normalizado aparece en un conjunto de evaluación, aunque esa lógica se aplicó solo contra el conjunto de desarrollo telefónico, no contra todos los conjuntos posteriores. La decodificación utilizada en la evaluación es greedy (temperatura 0), con `max_new_tokens=256` y `max_inference_batch_size=16`, en precisión bfloat16. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en coreano, con especialización en habla telefónica y de atención al cliente.
- Reconocimiento robusto de contenido numérico: precios, fechas, identificadores y cantidades, con cobertura de referencia numérica del 88,7 % en la evaluación del candidato.
- Reducción de errores plausibles pero incorrectos: de 12 a 6 casos en los conjuntos evaluados.
- Mantenimiento de habla leída general como guardrail de no regresión (CER de 1,95 % en el conjunto general, aunque con solapamiento con entrenamiento).
- Sin fugas de generación (runaway) en los conjuntos evaluados y tasa de tiempo real (RTF) entre 0,109 y 0,138.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada a coreano; para otros idiomas el autor recomienda recurrir al modelo base.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo convierte grabaciones telefónicas en coreano a texto con un CER del 6,07 % en el conjunto de telefonía, adecuado para generar actas y resúmenes de conversaciones de soporte.
- Extracción de datos numéricos en conversaciones comerciales: la cobertura del 88,7 % en referencias numéricas permite capturar precios, importes y fechas en pedidos telefónicos con menor tasa de error que el modelo base.
- Análisis de calidad de centros de llamadas: la transcripción de llamadas de hasta 20 segundos permite puntuar guiones, detectar incumplimientos y auditar agentes a escala.
- Automatización de posventa y reclamaciones: la reducción de errores plausibles (de 12 a 6) disminuye el riesgo de registrar datos incorrectos en sistemas de ticketing.
- Generación de subtítulos para contenidos de habla leída coreana: el CER del 1,95 % en el conjunto general lo hace útil para subtitulado de vídeos y pódcast en coreano.
- Integración en pipelines de transcripción por lotes: con RTF en torno a 0,11-0,14 y soporte de lotes de hasta 16 en inferencia, es viable procesar volúmenes moderados en una sola GPU.
- Prototipado de asistentes de voz telefónicos: sirve como componente ASR en sistemas de IVR o agentes conversacionales en coreano antes de escalar a soluciones comerciales.

## Benchmarks y rendimiento

Evaluación independiente Step 5b (base frente a candidato), decodificación greedy con 3 repeticiones por enunciado y CER reportado como mediana:

| Puerta | Conjunto (alcance) | Métrica | Base | Candidato | Regla | Resultado |
|---|---|---|---|---|---|---|
| A1 | TEST-D, telefonía/상담 (900 utts) | CER | 6,88 % | 6,07 % | cand ≤ base | Pasa (−0,80 pp, −11,6 % rel.) |
| A1 | TEST-E, numérico/숫자 (250 utts) | CER | 6,83 % | 6,35 % | cand ≤ base | Pasa (−0,48 pp, −7,1 % rel.) |
| B1 | TEST-C, general (456 utts) | CER | 3,46 % | 1,95 % | cand ≤ base + 0,5 pp | Pasa (−1,51 pp, −43,7 % rel.) |
| C1 | TEST-E ∪ TEST-C (327 utts × 3 = 981) | cobertura de referencia numérica (v2) | 66,4 % | 88,7 % | cand ≥ base | Pasa (+22,3 pp) |
| C2 | TEST-E ∪ TEST-C | errores plausibles pero incorrectos | 12 | 6 | cand ≤ base | Pasa |
| C3 | TEST-C / D / E | fugas y RTF | 0 / 0,104-0,134 | 0 / 0,109-0,138 | sin fugas y RTF ≤ base × 1,10 | Pasa |

Advertencias de la auditoría de publicación (2026-11-04): B1 no es una medición fuera de muestra, ya que 455 de las 456 frases de referencia de TEST-C aparecen en el split de entrenamiento de Zeroth-Korean; C1 está sesgado por notación; y la mejora de CER en telefonía se confirma bajo re-puntuación insensible a notación y en evaluación externa independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (2.038 millones de parámetros), se requieren aproximadamente 4-5 GB solo para los pesos, más memoria para activaciones y lotes; con cuantización de 8 bits bajaría a unos 2-3 GB y en 4 bits a 1,5-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para producción con lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y despliegue con lotes moderados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090, RTX 4080 y modelos con 12-16 GB de VRAM o más, en bfloat16 o cuantizado.
- Opciones de despliegue: el paquete `qwen-asr` con la API `Qwen3ASRModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: RTF de 0,109-0,138 en los conjuntos evaluados, es decir, entre 7 y 9 veces más rápido que tiempo real en la configuración de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Thaki-ASR-KO-1.7B | 2.038 M | no disponible (audio ≤ 20 s) | Coreano | Apache-2.0 | Especializado en telefonía y números |
| Qwen3-ASR-1.7B | 1.700 M (nominal) | no disponible | 30 idiomas | Apache-2.0 | Modelo base multilingüe, CER 6,88 % en telefonía coreana |
| Whisper large-v3 | no disponible en la información | no disponible | Multilingüe | MIT (según información pública, no verificada aquí) | No se dispone de datos comparativos en la información proporcionada |
| Otros ASR coreanos | no disponible | no disponible | Coreano | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Alcance de audio limitado: todas las cifras publicadas se miden con audio de 20 segundos o menos por enunciado; no se garantiza rendimiento en audio más largo.
- B1 no mide generalización real: el conjunto TEST-C solapa con el entrenamiento (455 de 456 frases aparecen en Zeroth train), por lo que la mejora de CER general no debe citarse como evidencia fuera de muestra.
- Sesgo de notación en C1: la ganancia de cobertura numérica refleja en parte un cambio hacia notación con dígitos arábigos, no necesariamente una mejor comprensión semántica.
- Especialización estrecha: el modelo espera entrada en coreano; para otros idiomas el autor recomienda el modelo base.
- Riesgo de alucinación en cifras: aunque los errores plausibles se reducen de 12 a 6, siguen existiendo; en producción conviene validar números críticos con reglas posteriores.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio solo contiene pesos y configuración, sin audio, transcripciones ni metadatos; los datos de entrenamiento tienen sus propias licencias.
- Sin datos sobre sesgos demográficos, acentos o ruido de fondo más allá de lo reportado en la evaluación.
- No se documentan mecanismos de tool calling ni integración con frameworks de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-ASR-KO-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Discusión de re-puntuación independiente: https://huggingface.co/ThakiCloud/Thaki-ASR-KO-1.7B/discussions/1
- Tarjeta en coreano: MODEL_CARD.ko.md (en el mismo repositorio)
- Dataset Zeroth-Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Dataset Emilia: https://huggingface.co/datasets/amphion/Emilia-Dataset
- Paquete de inferencia: `qwen-asr` (pip)
