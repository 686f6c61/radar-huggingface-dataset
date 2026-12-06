# sergolsub/mlx-clef-flash-9B-4bit

## Resumen

`sergolsub/mlx-clef-flash-9B-4bit` es una conversión a 4 bits en formato MLX del modelo `Cloudflare/clef-flash`, un modelo de aproximadamente 8.950 millones de parámetros (8,95 B) publicado por Cloudflare. La conversión la firma el usuario sergolsub y está pensada para ejecutarse en Apple Silicon mediante la librería `mlx_lm`. No se trata de un modelo de chat generalista: la model card describe un modelo orientado a la toma de decisiones estructuradas (cabeceras de decisión con tipos `noul`, `choice` y `score`), es decir, clasificación y puntuación de textos de entrada según criterios definidos por el llamante.

El modelo base pertenece a la familia Qwen 3.5 según la etiqueta `qwen3_5` del repositorio, aunque la model card no detalla la arquitectura interna. La conversión no reentrena ni modifica la arquitectura; únicamente dequantiza los pesos 8-bit de una conversión previa y los recuantiza en 4 bits afines con el mismo tamaño de grupo. El resultado ocupa 6,5 GB en disco y se carga en unos 1,9 s con un pico de memoria residente de 7,48 GB en un Mac mini M4 Pro de 48 GB.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de casi 9 B en hardware de consumo Apple con una latencia de decisión de 734 ms de mediana y 2,15 decisiones cortas por segundo sostenidas; por otro, la model card publica una evaluación comparativa frente a la versión bf16 y a la conversión 8-bit, con métricas de precisión, perplejidad y divergencia KL, lo que facilita evaluar la pérdida de calidad introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín (MLX); existe una conversión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en layout MLX (3 shards) + `joint_head.safetensors` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de la etiqueta `qwen3_5` y del hecho de que el modelo base es `Cloudflare/clef-flash`. El repositorio incluye un conjunto estándar de transformers/MLX (`config.json`, tokenizer, `chat_template.jinja`) junto con componentes específicos de inferencia de decisión: `clef_mlx.py`, `decision_config.json`, `joint_config.json`, `joint_schema_model.py` y `joint_head.safetensors` (244 MB). Esto sugiere que el modelo incorpora una cabeza conjunta (joint head) para tareas de decisión estructurada, separada del cuerpo principal.

El proceso de cuantización está documentado: los pesos 4-bit se obtuvieron dequantizando la conversión 8-bit previa y recuantizando en 4 bits afines con el mismo tamaño de grupo, sin reentrenamiento ni cambios de arquitectura. La model card indica que la evaluación se hizo contra el original bf16 con el mismo conjunto de evaluación y la misma máquina. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones estructuradas mediante una API `decide()` con tres tipos de salida: `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación sobre una escala de criterios).
- Clasificación y enrutamiento de tickets o incidencias según criterios definidos por el usuario.
- Puntuación de severidad o impacto sobre escalas cualitativas.
- Inferencia local en Apple Silicon mediante MLX, con carga rápida y bajo consumo de memoria.
- Soporte de cabecera conjunta (joint head) para tareas de decisión, empaquetada en `joint_head.safetensors`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Generación de texto libre, tool calling, agentes o razonamiento multi-paso: no documentadas en la model card; el modelo parece especializado en decisión más que en generación abierta.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede decidir a qué equipo asignar una incidencia usando el tipo `choice` con criterios como `billing` o `shipping`, tal y como muestra el ejemplo de la model card. Es adecuado porque la salida es una etiqueta cerrada y verificable.
- Detección de intención de reembolso: con el tipo `noul`, el modelo responde si el cliente solicita un reembolso a partir de un texto libre, lo que permite automatizar la primera capa de triaje en atención al cliente.
- Priorización de incidencias técnicas: usando el tipo `score` con criterios como `cosmetic`, `annoying` o `blocks`, se puede asignar severidad a errores de producción y alimentar colas de trabajo.
- Clasificación de errores en pipelines de datos: dado un mensaje de error (por ejemplo, "disk quota exceeded on the worker"), el modelo puede puntuar el impacto y disparar alertas o reintentos automáticos.
- Moderación o filtrado ligero: la salida `noul` permite construir filtros binarios sobre textos cortos con criterios explícitos, ejecutables localmente en un portátil Apple.
- Evaluación de decisiones en local para prototipos: al caber en un Mac mini M4 Pro con 7,48 GB de pico de memoria, sirve para iterar sobre criterios de decisión sin depender de APIs externas ni de GPUs dedicadas.
- Automatización de back office: clasificación de correos o formularios en categorías predefinidas con latencia de 734 ms por decisión, suficiente para flujos asíncronos por lotes.

## Benchmarks y rendimiento

La model card publica una evaluación propia (no benchmarks estándar como MMLU o HumanEval) comparando la versión 4-bit con la 8-bit y con el original bf16, medida en un Mac mini M4 Pro de 48 GB:

| Version | Precision | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 81,8% | 84,6% | 84,0% | 75,0% | 2,341 | referencia | 18,82 GB | 734 ms |
| 8-bit | 83,0% | 87,2% | 84,0% | 75,0% | 2,349 | 2,48e-04 | 10,47 GB | 737 ms |
| 4-bit | 80,7% | 84,6% | 76,0% | 79,2% | 2,385 | 1,92e-02 | 6,5 GB | 734 ms |

Divergencia KL por fila (nats) sobre las 97 filas respondidas por ambas versiones:

| Par | Filas | Media | p95 | Max |
|---|---|---|---|---|
| original → 8-bit | 97 | 2,48e-04 | 1,19e-03 | 3,39e-03 |
| 8-bit → 4-bit | 97 | 1,82e-02 | 8,33e-02 | 2,13e-01 |
| original → 4-bit | 97 | 1,92e-02 | 8,55e-02 | 2,14e-01 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,48 GB de pico residente medidos en Mac mini M4 Pro de 48 GB; 6,5 GB en disco.
- GPU recomendadas: Apple Silicon con al menos 16 GB de memoria unificada (M1/M2/M3/M4 en sus variantes Pro, Max o Ultra); no está pensado para GPUs NVIDIA.
- Cabe en hardware de consumo Apple: sí, con margen en configuraciones de 16 GB o superiores; en 8 GB el margen sería muy ajustado.
- Opciones de despliegue: `mlx_lm` (librería nativa del repositorio) y el cargador propio `clef_mlx.py` incluido en el repo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga de 1,9 s; latencia de decisión mediana de 734 ms; 2,15 decisiones cortas por segundo sostenidas.

## Comparativa con modelos similares

La información disponible no identifica modelos comparables de la misma categoría (decisión estructurada) ni de tamaño similar con los que contrastar. La comparación más directa es con las otras versiones del mismo modelo:

| Modelo | Parametros | Contexto | Precision (eval propia) | Licencia | Formato |
|---|---|---|---|---|---|
| sergolsub/mlx-clef-flash-9B-4bit | 8,95 B | no disponible | 80,7% | Apache 2.0 | safetensors MLX 4-bit |
| sergolsub/clef-flash-9B-MLX-8bit | 8,95 B | no disponible | 83,0% | Apache 2.0 | safetensors MLX 8-bit |
| Cloudflare/clef-flash (original) | 8,95 B | no disponible | 81,8% | Apache 2.0 | bf16 |

No disponible para modelos de otros autores.

## Limitaciones y advertencias

- Modelo especializado en decisión estructurada: no está documentado como generador de texto general ni como asistente conversacional; usarlo fuera de su dominio puede dar resultados pobres.
- Pérdida de calidad por cuantización: la precisión cae del 81,8% (bf16) al 80,7% (4-bit), y el subconjunto `choice` baja del 84,0% al 76,0%, una degradación notable de 8 puntos.
- Divergencia KL frente al original de 1,92e-02 de media, con p95 de 8,55e-02 y máximo de 2,14e-01, lo que indica que algunas decisiones individuales cambian de forma apreciable.
- No se ha ejecutado auditoría de KL a nivel de peso por tensor en este repositorio.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera del inglés de los ejemplos.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas.
- Riesgo de alucinación en las justificaciones o etiquetas si se usa fuera de los criterios cerrados para los que fue evaluado.
- Licencia Apache 2.0 heredada del modelo base; en caso de conflicto prevalece la licencia del repositorio upstream.
- Solo compatible con MLX/Apple Silicon; no hay pesos GGUF ni soporte para ecosistemas CUDA.
- El repositorio tiene muy poca tracción (90 descargas, 0 likes) y una única fecha de publicación; conviene validar el comportamiento antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-clef-flash-9B-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Conversión 8-bit del mismo autor: https://huggingface.co/sergolsub/clef-flash-9B-MLX-8bit
