# Xylolabs/Raon-1-nano-MLX-8bit

## Resumen

Raon-1-nano MLX 8-bit es una cuantización de 8 bits del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs y empaquetada en formato MLX para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer de 3.130.797.136 parámetros (aproximadamente 3,13 mil millones) orientado a generación de texto y conversación, con soporte declarado para coreano e inglés. Esta versión concreta pesa 3,4 GB en el repositorio y está pensada para ejecutarse de forma local en equipos Mac con memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B en un Mac sin GPU dedicada, manteniendo una fidelidad muy alta respecto al modelo original en BF16: la model card reporta una divergencia KL de 0,001343 y un acuerdo top-1 del 97,14% en WikiText-2, y valores similares en el conjunto de chat (KL 0,001630, top-1 97,75%) y en un conjunto held-out (KL 0,001125, top-1 97,43%). Frente a la variante de 4 bits del mismo autor, la diferencia de calidad es notable: el 4-bit baja a un top-1 del 93,5% en WikiText-2 y un 92,9% en chat, con KL dos órdenes de magnitud mayor.

El modelo conserva el modo de razonamiento (thinking) activado por defecto, según indica la model card, y puede desactivarse mediante configuración de la plantilla de chat. La conversión elimina el bloque MTP (multi-token prediction) del modelo original, un detalle relevante para quien espere las capacidades de decodificación especulativa del base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles del base no disponibles en la informacion proporcionada) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit MLX (esta version); existe variante 4-bit del mismo autor |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 3,4 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base KRAFTON/Raon-1-nano más allá de que se trata de un transformer de aproximadamente 3,13 mil millones de parámetros. La model card de esta cuantización no describe la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones; de hecho, la conversión a MLX elimina explícitamente el bloque MTP del modelo original, por lo que cualquier capacidad de predicción multi-token del base no está presente en esta versión.

Lo que sí está documentado es el proceso de cuantización: Xylolabs convierte los pesos a 8 bits en formato MLX manteniendo el código del modelo (`raon_mlx_model.py`) de KRAFTON, con los avisos legales en `NOTICE` y `LICENSES/`. La model card incluye métricas de fidelidad frente a BF16 en tres conjuntos (WikiText-2, chat y held-out), lo que permite evaluar la pérdida de calidad de forma cuantitativa. El modelo conserva el comportamiento de razonamiento por defecto del base, con etiquetas think activadas salvo que se desactiven mediante `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado `text-generation` y `conversational`.
- Modo de razonamiento (thinking) activado por defecto, desactivable por configuración de plantilla de chat.
- Soporte bilingüe coreano-inglés según los metadatos del modelo.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Contexto largo de hasta 256K tokens según la tabla de hardware de la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno directamente en un Mac Studio o MacBook con memoria unificada suficiente, usando `mlx_lm.chat`, sin depender de servicios en la nube y con contexto de hasta 256K tokens para conversaciones largas.
- Procesamiento de documentos extensos en coreano e inglés: gracias a la ventana de 256K, se pueden resumir o extraer información de contratos, informes o transcripciones largas en una sola pasada, siempre que el hardware disponga de memoria unificada suficiente.
- Generación de texto asistida en flujos editoriales: integrable mediante `mlx_lm.generate` en scripts de línea de comandos para borradores, reescritura o traducción coreano-inglés en entornos de desarrollo con Mac.
- Prototipado rápido de aplicaciones de IA: al ser un repo de 3,4 GB con licencia Apache 2.0, es adecuado para experimentar con un modelo de 3B cuantizado sin necesidad de GPUs dedicadas ni aprovisionamiento cloud.
- Evaluación comparativa de cuantizaciones: útil para equipos que quieran medir el impacto de 8 bits frente a 4 bits en sus propias tareas, ya que el autor publica métricas KL y top-1 frente a BF16 en tres conjuntos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, permite procesar texto sensible sin enviarlo a APIs externas, con la salvedad de que la licencia Apache 2.0 facilita el uso comercial.
- Investigación sobre razonamiento: el modo thinking por defecto permite estudiar cadenas de razonamiento en un modelo pequeño, con la opción de desactivarlo para comparar respuestas directas frente a respuestas razonadas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,36 GB | 0,001343 | 97,14% | 0,001630 | 97,75% | 0,001125 | 97,43% |
| Xylolabs MLX 4-bit | 2,175078 GB | 0,011911 | 93,529% | 0,025136 | 92,882% | 0,010451 | 94,059% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 3,4 GB, por lo que la inferencia requiere al menos esa cantidad más el espacio para el contexto; para 256K de contexto se necesita bastante más memoria.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos GPU, 36-128 GB de memoria unificada) y Mac Studio M5 Ultra (96-512 GB de memoria unificada), todos con contexto de 256K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, ya que el formato MLX está pensado para Apple Silicon; no se documenta soporte para CUDA en la información disponible.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual; cabe en equipos Apple Silicon con memoria unificada, que es el requisito real de esta cuantización.
- Opciones de despliegue: `mlx-lm` (versiones indicadas: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.2`), con `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Raon-1-nano-MLX-8bit | 3,13B | 256K | MLX safetensors 8-bit | Apache 2.0 | Esta ficha; top-1 97,14% vs BF16 en WikiText-2 |
| Xylolabs/Raon-1-nano-MLX-4bit | 3,13B (base) | 256K | MLX safetensors 4-bit | Apache 2.0 | Mismo autor; 2,18 GB; top-1 93,53% en WikiText-2 |
| KRAFTON/Raon-1-nano | 3,13B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base original, incluye bloque MTP |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e inglés de forma declarada; el rendimiento en castellano no está documentado y probablemente sea limitado.
- El bloque MTP del modelo base se ha eliminado en esta conversión, por lo que no se beneficia de las capacidades de predicción multi-token del original.
- El modo thinking está activado por defecto; en producción conviene desactivarlo si se prioriza latencia o respuestas directas.
- Riesgo de alucinación inherente a un modelo de 3B: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Sesgos conocidos: no documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de KRAFTON en `NOTICE` y `LICENSES/`.
- Dependencia de versiones concretas de `mlx`, `mlx-lm` y `transformers`; cambios de versión pueden romper la compatibilidad.
- El contexto de 256K requiere hardware con memoria unificada abundante; en configuraciones pequeñas habrá que reducirlo.
- No hay soporte documentado para GPUs CUDA ni para backends distintos de MLX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Raon-1-nano-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
