# sergolsub/valen-decision-1.5-9B-MLX-8bit

## Resumen

Valen-Decision-1.5-9B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Valen-Team/Valen-Decision-1.5-9B, publicada por el usuario sergolsub. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada para Apple Silicon que permite ejecutar los pesos originales en `mlx_lm` con una huella en disco de 9,35 GB frente a los 16,79 GB de los pesos bf16 de referencia.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 8.392.695.024 parámetros totales. Su rasgo diferencial es que incorpora una "cabeza de decisión" (decision head) además del modelo de lenguaje: expone una API `model.decide()` que resuelve tareas estructuradas como clasificación binaria (tipo `noul`), elección entre categorías (tipo `choice`), puntuación ordinal (tipo `score`) y localización de objetos con cajas delimitadoras (tipo `box`). Esto lo orienta a tareas de enrutamiento y triaje más que a generación de texto libre.

La relevancia de esta ficha reside en que la conversión cuantizada conserva prácticamente intacta la calidad del original: la precisión medida es idéntica (86,7 %) y la divergencia KL de las probabilidades de decisión frente a bf16 es de 3,02e-04 de media. La licencia Apache 2.0 heredada del modelo upstream facilita su uso comercial, aunque con las cautelas habituales sobre datos de entrenamiento no documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 con cabeza de decisión adicional (tag `qwen3_5`); incluye atención lineal (`linear_attn`) en las capas |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe una versión hermana en 4 bits (5,38 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors en layout MLX, más `heads.safetensors` para las cabezas de decisión |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo deriva de Qwen3.5 y que su implementación incluye capas con atención lineal, tal como revela el tensor con mayor error de cuantización (`language_model.model.layers.0.linear_attn.in_proj_a.weight`). Sobre esa base se añaden cabezas de decisión cuyo comportamiento se configura mediante `decision_config.json` y `joint_config.json`, con un fichero de pesos separado (`heads.safetensors`, 46 MB). La inferencia se realiza a través del módulo `d3_mlx.py` y de un cargador `valen_mlx` incluido en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo upstream. Tampoco se documentan innovaciones de decodificación especulativa. La aportación técnica de esta publicación concreta es la cuantización a 8 bits en MLX sin reentrenamiento ni cambios de arquitectura, acompañada de una auditoría de calidad poco habitual: un análisis KL por tensor (810 tensores comparados, KL medio 1,98e-04, máximo 4,93e-03) y un análisis de divergencia en las probabilidades de salida de la cabeza de decisión.

## Capacidades

- Clasificación binaria de consultas mediante el tipo `noul`, orientado a preguntas del estilo "¿el cliente quiere un reembolso?".
- Elección entre categorías definidas por el usuario mediante el tipo `choice`, con criterios y descripciones configurables en cada llamada.
- Puntuación ordinal sobre una escala de criterios mediante el tipo `score` (por ejemplo, severidad cosmética, molesta o bloqueante).
- Localización de objetos con cajas delimitadoras mediante el tipo `box`; la model card reporta un IoU medio de 0,7933 y 4 aciertos de 4 con umbral IoU >= 0,5.
- Enrutamiento y triaje de tickets o incidencias, que es el caso de uso explícito en los ejemplos de la model card.
- Capacidad de generación de lenguaje subyacente por su base Qwen3.5, aunque no se documenta su comportamiento conversacional.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de la incidencia y devuelve, mediante el tipo `choice`, a qué equipo corresponde (facturación, envío, etc.). La latencia medida de 522 ms mediana lo hace viable en un pipeline de atención al cliente en tiempo real.
- Detección de intención de reembolso: con el tipo `noul` se responde a preguntas booleanas sobre la consulta del cliente, lo que permite enrutar automáticamente a un flujo de devolución sin intervención humana.
- Priorización de incidencias: el tipo `score` asigna severidad sobre una escala definida (cosmética, molesta, bloqueante), útil para ordenar colas de trabajo de soporte técnico.
- Grounding visual ligero: el tipo `box` localiza objetos descritos en texto (por ejemplo, una señal de stop parcialmente oculta), con IoU medio de 0,7933, adecuado para preprocesado de imágenes en Mac.
- Enrutamiento en aplicaciones de escritorio para macOS: al ejecutarse en MLX sobre Apple Silicon con 10,69 GB de memoria pico, puede integrarse en herramientas locales sin depender de la nube.
- Clasificación por lotes en entornos con recursos limitados: el rendimiento sostenido de 2,57 decisiones cortas por segundo en un Mac mini M4 Pro permite procesar colas moderadas de forma local.
- Evaluación comparativa de cuantizaciones: la auditoría KL incluida (por tensor y por salida) sirve como referencia para equipos que quieran medir el impacto de cuantizar sus propios modelos.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor de la conversión, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la información disponible.

| Metrica | Original (bf16) | 8 bits (este repo) | 4 bits |
|---|---|---|---|
| Precision | 86,7 % | 86,7 % | 83,3 % |
| noul | 92,5 % | 92,5 % | 92,5 % |
| choice | 84,0 % | 84,0 % | 80,0 % |
| score | 80,0 % | 80,0 % | 72,0 % |
| Perplejidad de calibración | 1,766 | 1,764 | 1,822 |
| KL de salida vs original | referencia | 3,02e-04 | 2,86e-02 |
| Tamano en disco | 16,79 GB | 9,35 GB | 5,38 GB |
| Latencia mediana | 492 ms | 522 ms | 528 ms |

Mediciones en Mac mini M4 Pro de 48 GB: carga de 0,73 s, memoria residente pico de 10,69 GB y 2,57 decisiones cortas por segundo en la versión de 8 bits. El IoU medio de la cabeza de grounding es de 0,7933 (frente a 0,7892 en torch bf16), con un IoU mínimo frente a torch de 0,9783.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,69 GB de memoria residente pico medida en la versión de 8 bits; en disco ocupa 9,35 GB.
- Hardware validado: Mac mini M4 Pro con 48 GB de memoria unificada.
- GPU: al ser un formato MLX, está pensado para Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090).
- ¿Cabe en hardware de consumo? Sí, en equipos Apple Silicon con al menos 16 GB de memoria unificada; la versión de 4 bits (5,38 GB en disco) reduce aún más el requisito.
- Opciones de despliegue: `mlx_lm` mediante el cargador `valen_mlx` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 522 ms de mediana por decisión y 2,57 decisiones cortas por segundo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B-MLX-8bit (este) | 8,39 B | no disponible | 86,7 % (eval interna) | Apache 2.0 | Hugging Face, formato MLX |
| Valen-Decision-1.5-9B (bf16, upstream) | 8,39 B | no disponible | 86,7 % (eval interna) | Apache 2.0 | Hugging Face, safetensors bf16 |
| Valen-Decision-1.5-9B-MLX-4bit | 8,39 B | no disponible | 83,3 % (eval interna) | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificadores con cabeza de decisión y grounding) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat generalista: su interfaz principal es `decide()`, orientada a tareas estructuradas; no se documenta su calidad en generación libre.
- No se declaran idiomas soportados; los ejemplos de la model card están en inglés y no hay evidencia de rendimiento en castellano.
- La longitud de contexto no está documentada, lo que impide planificar su uso con entradas largas.
- Los benchmarks son evaluaciones internas del autor de la conversión, no resultados de suites estándar; la comparación con otros modelos es limitada.
- Riesgo de alucinación en las respuestas de la cabeza de decisión: no se documentan métricas de calibración más allá de la perplejidad (1,764).
- Sesgos conocidos: no disponible; al no documentarse la composición del dataset de entrenamiento, no es posible evaluar sesgos.
- La licencia Apache 2.0 se hereda del modelo upstream; si hubiera conflicto, prevalece la licencia del repositorio original. Aun así, conviene revisar las condiciones del modelo base antes de un uso comercial.
- Formato MLX exclusivo: no es directamente portable a ecosistemas CUDA sin reconversión.
- La cuantización a 4 bits degrada la precisión de 86,7 % a 83,3 %; si se necesita fidelidad, usar la versión de 8 bits o bf16.
- El repositorio tiene 53 descargas y 0 likes, con muy poca validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/valen-decision-1.5-9B-MLX-8bit
- Modelo base (upstream): https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Versión de 4 bits: https://huggingface.co/sergolsub/valen-decision-1.5-9B-MLX-4bit
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
