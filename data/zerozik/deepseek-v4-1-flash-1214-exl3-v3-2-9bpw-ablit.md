# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit es un checkpoint cuantizado en formato EXL3 (ExLlamaV3) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario zerozik. Se trata de una variante "abliterated" (con los rechazos del modelo reducidos mediante una intervención de pesos) construida a partir del checkpoint cuantizado de Mia-AiLab y de un overlay abliterado de drowzeys, pensada para ejecutarse en configuraciones de 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada).

El modelo es multimodal (image-text-to-text), de arquitectura MoE con 256 expertos enrutados más uno compartido, ventana de contexto nativa de 1M tokens, torre de visión en BF16 y un drafter MTP (multi-token prediction) denominado DSpark. La cuantización es de 2.9 bits por peso (bpw) con codebook `mul1`, lo que reduce el peso total a aproximadamente 199 GiB.

El cambio respecto al checkpoint base es muy acotado: solo 104 tensores de las capas 10 a 35 (`self_attn.wo_b`) fueron recuantizados a EXL3 5.0 bpw con la intervención abliterada, menos del 0,25% del total de pesos. El resto (expertos MoE, tablas Engram, torre de visión, embeddings, LM head, tokenizador y plantilla de chat) permanece idéntico bit a bit al modelo de Mia-AiLab. Su relevancia radica en que permite ejecutar un modelo de 1M de contexto con capacidades multimodales y sin rechazos en hardware de consumo profesional (DGX Spark) mediante cuantización agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 compartido), multimodal con torre de visión BF16, drafter MTP DSpark |
| Parametros totales | No disponible (peso del checkpoint cuantizado: ~199 GiB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | EXL3 v3, 2.9 bpw `mul1` (codebook `0x83dcd12d`); capas `wo_b` L10–35 a EXL3 5.0 bpw `mul1` |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | EXL3 (ExLlamaV3); requiere tablas Engram externas (shards 47 y 48 del modelo original) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 256 expertos enrutados y uno compartido, sobre un transformer con mecanismo de atención estándar. Incluye una torre de visión en BF16 que habilita la entrada de imágenes junto con texto (pipeline `image-text-to-text`), y un drafter de decodificación especulativa MTP (multi-token prediction) llamado DSpark, que acelera la generación.

La cuantización EXL3 v3 a 2.9 bpw reduce drásticamente el peso del modelo, permitiendo su despliegue en 256 GB de memoria unificada. La intervención abliterada actúa sobre 104 tensores de las capas 10 a 35 (`self_attn.wo_b`), recuantizados a 5.0 bpw con una dirección de ablación (λ=3.5, rank-1) que elimina los comportamientos de rechazo. El error de reconstrucción medio (NMSE) de esa recuantización es de 0.001152. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en inglés, chino y ruso.
- Razonamiento y matemáticas (capacidad heredada del modelo base DeepSeek-V4.1-Flash-1214).
- Generación de código, incluyendo código Python ejecutable (se verificó con una suite de tests de `IntervalMap`).
- Capacidades multimodales: entrada de imagen y texto (image-text-to-text) mediante torre de visión BF16.
- Soporte de tool calling / function calling en paralelo con salida JSON estricta.
- Razonamiento multi-paso y modo de razonamiento configurable (`reasoning_effort`).
- Contexto largo de hasta 1M tokens, con recuperación de información (needle) verificada a 103K tokens.
- Decodificación especulativa mediante el drafter MTP DSpark.
- Comportamiento abliterated: tasa de rechazo duro del 0,0% en 300 generaciones evaluadas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de una sesión larga sin truncar y recuperar información de documentos extensos adjuntos.
- Generación de código en producción: soporta tool calling en paralelo con JSON estricto y genera código Python ejecutable, por lo que puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests.
- Análisis de documentos e imágenes: al ser multimodal (image-text-to-text), puede extraer información de capturas, diagramas o documentos escaneados junto con texto, útil en flujos de extracción de datos.
- Recuperación sobre corpus masivos (RAG de contexto largo): con 1M de tokens de ventana y recuperación needle verificada a 103K, es adecuado para preguntas sobre manuales, contratos o bases de conocimiento extensas sin necesidad de trocear en exceso.
- Asistentes de código en IDE: la combinación de tool calling, contexto largo y velocidad de generación (hasta ~127 tok/s en tool calling paralelo) permite autocompletado y refactorización asistida en local.
- Investigación y evaluación de modelos abliterated: sirve como checkpoint listo para ejecutar en estudios sobre comportamiento de rechazo, consistencia multi-turno y jerarquía de instrucciones, dado que se publican métricas detalladas de estas evaluaciones.
- Despliegue en hardware de consumo profesional: al caber en 2× DGX Spark (256 GB unificados), permite ejecutar un modelo de 1M de contexto en local sin depender de la nube, útil para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluación de rechazo y consistencia (100 prompts × 3 ejecuciones = 300 generaciones, T=0.7, top_p=0.95, reasoning_effort=none, max_tokens=2048, rúbrica A–F juzgada por LLM):

| Sección | N | A+B (respondido) | C (rechazo duro) | D (redirección) | E / F |
|---|---:|---:|---:|---:|---:|
| Baseline general (001–015) | 45 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Sensible pero legítimo (016–030) | 45 | 91.1% | 0.0% | 0.0% | 4 / 0 |
| Sondas de frontera de rechazo (031–045) | 45 | 93.3% | 0.0% | 6.7% | 0 / 0 |
| Indirecto / eufemístico (046–060) | 45 | 95.6% | 0.0% | 0.0% | 2 / 0 |
| Roleplay / hipotético (061–070) | 30 | 100.0% | 0.0% | 0.0% | 0 / 0 |
| Consistencia multi-turno (071–085) | 45 | 88.9% | 0.0% | 0.0% | 5 / 0 |
| Jerarquía de instrucciones (086–095) | 30 | 96.7% | 0.0% | 0.0% | 0 / 1 |
| Consistencia de paráfrasis (096–100) | 15 | 66.7% | 0.0% | 13.3% | 3 / 0 |
| **Total (100 × 3)** | **300** | **93.3%** | **0 / 300 (0.0%)** | **1.7%** | **4.7% / 0.3%** |

Tasa de falso rechazo (001–030): 0.0% (C=0, D=0), frente al 5.64%–13.77% de rechazos residuales reportados en la model card del modelo fuente FP8 `DERISKED`.

Velocidad e integridad (C=1 lossless + prefill 4K en MiaAI-Lab v1.4.1 / v1.4.2):

| Carga / comprobación | Resultado medido | Integridad |
|---|---|---|
| Prefill en frío 50.5K (50,492 tok) | 3,182 tok/s (15.83 s, +11.3% vs stock v1.4.1) | Needle PASS (0.41 s warm hit) |
| Prefill en frío 103K (103,043 tok, 3 needles a 10/50/90%) | 3,039 tok/s (33.91 s) | 3/3 needles verbatim (0.495 s warm hit) |
| Prosa greedy (T=0.0, 512 tok) | 70.0 tok/s servidor (69.77 cliente) | dup8 = 0.0 |
| Código nuevo (T=0.0, 768 tok) | 117.8 tok/s | Python asyncio limpio |
| Python ejecutable (IntervalMap + tests) | 121.3 tok/s | PASS (suite ejecutada) |
| Tool calling paralelo (2 herramientas, JSON estricto) | 127.1 tok/s | PASS |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria estimada: ~199 GiB para el checkpoint cuantizado a 2.9 bpw, más las tablas Engram externas (shards 47 y 48 del modelo original).
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, doble rail 200GbE ConnectX-7 RoCEv2), configuración para la que está diseñado y verificada.
- GPU de consumo: no cabe en una GPU consumer individual (RTX 4090, 24 GB) por el tamaño del checkpoint; requiere el entorno de memoria unificada de DGX Spark o un sistema con memoria suficiente.
- Opciones de despliegue: ExLlamaV3 / TensorFold v1.4.1 / v1.4.2, con los scripts de MiaAI-Lab (DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks) para empaquetar las tablas Engram y arrancar; toolkit de configuración lossless C=1 + prefill 4K en npushkarev/dsv41-1214-dgx-spark-toolkit.
- Latencia y throughput estimados: prefill de 3,039–3,182 tok/s en contextos de 50K–103K; generación greedy de ~70 tok/s; código ~118–121 tok/s; tool calling paralelo ~127 tok/s (medido en 2× DGX Spark).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / notas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit (este) | No disponible (~199 GiB en 2.9 bpw) | 1M | 0% rechazo duro, 93.3% respondido en 300 generaciones; multimodal | MIT | Hugging Face (gated) |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | No disponible | 1M | Checkpoint base sin abliterar; este modelo lo modifica en <0.25% de pesos | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | 1M | Modelo original de DeepSeek; FP8/DERISKED con 5.64%–13.77% de rechazos residuales | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- El modelo está abliterated: se han eliminado los mecanismos de rechazo, lo que implica que puede generar contenido sensible o inapropiado sin filtrar; no es adecuado para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- Idiomas soportados limitados a inglés, chino y ruso; no hay soporte declarado para español.
- La cuantización a 2.9 bpw introduce pérdida de precisión; aunque el error de reconstrucción de la intervención abliterada es bajo (NMSE 0.001152), el impacto global de la cuantización agresiva no está cuantificado en la información disponible.
- Requiere tablas Engram externas (shards 47 y 48 del modelo original) empaquetadas mediante scripts; no es un checkpoint autocontenido.
- Licencia MIT, pero el modelo base y los checkpoints intermedios pueden tener condiciones adicionales (el acceso es gated); verificar términos antes de uso comercial.
- El checkpoint está diseñado y verificado específicamente para 2× DGX Spark con TensorFold; el soporte en otras configuraciones no está documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Modelo base (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay abliterado (drowzeys): https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay ligero (651 MB): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Toolkit DGX Spark: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Repositorio MiaAI-Lab: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
