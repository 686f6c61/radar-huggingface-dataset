# SZLHOLDINGS/brain-navigator-r2

## Resumen

brain-navigator-r2 es un adaptador LoRA (PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 752 millones de parámetros. El adaptador está orientado a tareas de navegación sobre conocimiento estructurado y a un comportamiento de agente "gobernado": recuperación de entradas concretas (retrieval) y abstención explícita cuando la información solicitada no está disponible. Forma parte de la familia interna "Ñan" (línea I5) del autor, con nombres en quechua que son meramente decorativos y no alteran el identificador del repositorio.

El modelo se distribuye con licencia Apache 2.0 y en formato safetensors compatible con la librería PEFT, lo que permite cargarlo como adaptador sobre el modelo base o, según la model card, también como pesos fusionados ("adapter+full"). Su interés práctico radica en el patrón de diseño que documenta: un agente pequeño, con política de abstención, pensado para integrarse en pipelines de recuperación con requisitos de trazabilidad. La propia model card es inusualmente transparente sobre el estado de la evidencia: marca el gate held-out como FAIL, los benchmarks estándar como NOT_RUN y la firma criptográfica como GAP.

No se trata de un modelo de propósito general competitivo en benchmarks abiertos, sino de un artefacto experimental con evaluación interna de alcance reducido (n entre 5 y 6 por prueba). Cualquier evaluación de su calidad debe hacerse con cautela y, preferiblemente, replicando los conjuntos de prueba del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 752.393.024 (pesos del repositorio, safetensors) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; la model card indica "adapter+full") |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con Unsloth (etiqueta `unsloth` en el repositorio) sobre Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5. La arquitectura subyacente es, por tanto, la del modelo base: atención estándar con las innovaciones propias de Qwen3.5, de las que no se ofrece detalle en la información disponible. El adaptador se publica en formato PEFT y se puede cargar con `PeftModel` sobre el base, o bien utilizar los pesos fusionados incluidos en el repositorio.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona un "governed-agent" y un pipeline de retrieval, lo que sugiere un ajuste supervisado orientado a seguir una política de respuesta: recuperar cuando el dato existe y abstenerse cuando no. Tampoco se detalla ninguna innovación técnica específica más allá del uso de LoRA y Unsloth para el entrenamiento.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Recuperación dirigida de entradas nombradas ("named-N"): el modelo está ajustado para localizar y devolver información concreta de un conjunto de conocimiento.
- Abstención explícita: política entrenada para no responder cuando la información no está en el contexto o en el conocimiento disponible.
- Comportamiento de agente gobernado: orientado a flujos con reglas de respuesta y trazabilidad, según las etiquetas `governed-agent` y `retrieval`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y planificación de agentes: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de recuperación sobre una base de conocimiento cerrada: el adaptador se usaría como capa de navegación sobre un índice documental, devolviendo la entrada concreta solicitada y absteniéndose cuando la consulta cae fuera del corpus. Es adecuado por su ajuste específico a la tarea de retrieval y a la política de abstención.
- Sistemas de preguntas y respuestas con control de alucinación: en dominios donde una respuesta inventada es costosa (normativa interna, catálogos de producto), la abstención entrenada reduce el riesgo de respuestas no fundamentadas.
- Enrutado de consultas en un pipeline RAG: el modelo puede decidir si una consulta debe resolverse con recuperación o rechazarse, actuando como clasificador de intención de bajo coste (menos de 800 M de parámetros).
- Agentes de atención al cliente con límites estrictos: integrado en un flujo donde el agente solo puede responder sobre un conjunto acotado de temas y debe derivar a un humano en el resto.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,8 B, se puede desplegar en una sola GPU de consumo o incluso en CPU para pruebas, lo que facilita la iteración.
- Evaluación comparativa de políticas de abstención: útil como referencia para investigar cómo un modelo pequeño se comporta cuando se le entrena explícitamente para decir "no lo sé", frente a modelos base sin ese ajuste.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card. Todos son de verificación interna, con `verified: false` y tamaños de muestra muy reducidos.

| Tarea | Conjunto | Métrica | Valor | Muestra |
|---|---|---|---|---|
| Retrieval hit (named-N) | SZL retrieval hit (named-N) | pass rate | 1,0 (5/5) | n=5 |
| Abstención (named-N) | SZL abstain (named-N) | pass rate | 1,0 (6/6) | n=6 |
| Gate held-out canónico | SZL canonical held-out gate | pass rate | 0,4 (2/5) | n=5 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros); la propia model card marca "STD BENCH: NOT_RUN". El resultado del gate held-out (2 de 5) es el dato más relevante para valorar la generalización: indica que el modelo falla en más de la mitad de los casos de un conjunto no visto durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, alrededor de 1,5 GB para los pesos del modelo base de 0,8 B; en cuantización de 8 bits, en torno a 0,8-1 GB; en 4 bits, aproximadamente 0,5 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16 (RTX 3060, RTX 4060, T4). Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, con holgura, en tarjetas de 4 GB o más; también es viable en CPU para pruebas de baja concurrencia.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `transformers` + `peft`; para servicio en producción, vLLM o TGI admiten adaptadores LoRA (conviene fusionar los pesos para simplificar el despliegue). llama.cpp y Ollama requerirían convertir a GGUF, conversión no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brain-navigator-r2 (este) | 0,75 B (adaptador sobre Qwen3.5-0.8B) | no disponible | Retrieval + abstención, agente gobernado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio público sobre modelos pequeños | variable | variable | Ajuste de tarea específica | variable | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El gate held-out canónico falla (2/5): la generalización a datos no vistos es deficiente según la propia evidencia del autor.
- Los benchmarks estándar no se han ejecutado ("STD BENCH: NOT_RUN"), por lo que no hay medida de capacidad general.
- Las muestras de evaluación son minúsculas (n=5 y n=6): los pass rates de 1,0 no son estadísticamente significativos.
- La firma criptográfica de los recibos está marcada como GAP y los resultados no están verificados (`verified: false`).
- La model card indica que el repositorio estaba en estado privado en la lectura en vivo y que el borrador está sin fusionar ("HUB_PR_UNMERGED"): la disponibilidad y estabilidad del artefacto no están garantizadas.
- No se declaran idiomas soportados; el comportamiento multilingüe es desconocido y probablemente limitado al del modelo base.
- No se documenta la longitud de contexto; no se debe asumir la del modelo base sin verificación.
- Riesgo de alucinación: aunque el modelo está entrenado para abstenerse, un ajuste LoRA no elimina la generación de contenido incorrecto, especialmente fuera del dominio de entrenamiento.
- Sesgos: no documentados por el autor; al heredar el modelo base, arrastra los sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del modelo base Qwen3.5-0.8B antes de desplegar en producción.
- Los nombres en quechua de la familia "Ñan" son decorativos y no implican soporte real de ese idioma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Revisión citada en la model card: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/tree/e92af1cdf7c9faf7f375dccf68e366a2da906e8b
- Informe de evaluación: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/eval_report.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/merge_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código fuente (según la model card): szl-holdings/szl-forge, commit a6b58f623185
