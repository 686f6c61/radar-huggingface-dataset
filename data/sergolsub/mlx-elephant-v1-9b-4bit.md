# sergolsub/mlx-elephant-v1-9B-4bit

## Resumen

mlx-elephant-v1-9B-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo base `baselabs/elephant-1`, publicada por el usuario sergolsub. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue pensado para ejecutar el modelo original en Apple Silicon mediante la librería `mlx_lm`. El proceso de conversión no implica reentrenamiento ni cambios de arquitectura: se parte de una conversión previa a 8 bits, se desquantiza y se recuantiza a 4 bits afín con el mismo tamaño de grupo.

El modelo subyacente, `baselabs/elephant-1`, tiene 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y está etiquetado con la arquitectura `qwen3_5` en Hugging Face, lo que sugiere una variante de la familia Qwen. La model card describe un modo de funcionamiento orientado a la toma de decisiones estructuradas: el modelo no genera texto libre, sino que responde a tareas tipificadas (`noul`, `choice`, `score`) con cabezas de decisión específicas y probabilidades asociadas.

La relevancia de esta ficha radica en su carácter práctico: ofrece pesos de 7,43 GB en disco que caben en un Mac mini M4 Pro de 48 GB, con una latencia mediana de 1654 ms por decisión y un consumo pico de memoria residente de 8,24 GB. Es, por tanto, una opción para inferencia local en hardware de consumo Apple, a costa de una pérdida de calidad medible frente a los pesos bf16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer con cabezas de decisión |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de una conversión previa a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout MLX), 3 shards |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del tag `qwen3_5`, que apunta a un transformer de la familia Qwen. El repositorio incluye archivos específicos de inferencia (`onejev_mlx.py`, `decision_config.json`, `joint_config.json`, `engine.py`, `readout.json`) que implementan un modo de decisión con cabezas dedicadas. El modelo no genera texto libre de forma convencional: recibe una entrada textual y un esquema de tareas, y devuelve una decisión tipificada con probabilidades.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión a 4 bits se realizó mediante desquantización de la versión 8 bits y recuantización afín con el mismo tamaño de grupo, sin reentrenamiento. La model card indica que la calidad se evaluó contra los pesos originales mediante KL de salida sobre probabilidades de decisión, con un KL medio de 3,28e-02 nats para la versión 4 bits frente a 3,05e-04 de la 8 bits.

## Capacidades

- Toma de decisiones estructuradas: el modelo responde a tareas tipificadas como `noul` (sí/no), `choice` (selección entre criterios) y `score` (puntuación sobre una escala), devolviendo probabilidades asociadas.
- Clasificación y enrutamiento: puede asignar una consulta a un equipo o categoría según criterios definidos en el esquema de la tarea.
- Evaluación de severidad: puntúa la gravedad de un incidente sobre una escala de criterios.
- Procesamiento de texto de entrada en inglés: los ejemplos de la model card están en inglés; no se documentan capacidades multilingües.
- Integración con MLX: compatible con `mlx_lm` y con el runtime propio `onejev_mlx`.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un esquema `choice` con criterios como `billing` o `shipping`, y devuelve la probabilidad de cada equipo. Es adecuado porque su salida es directamente una distribución de probabilidad sobre categorías predefinidas.
- Detección de intención de reembolso: con una tarea `noul` ("¿el cliente quiere un reembolso?"), el modelo devuelve una probabilidad calibrada que puede usarse como señal en un flujo de atención al cliente.
- Priorización de incidencias: mediante una tarea `score` con criterios como `cosmetic`, `annoying` o `blocks`, el modelo asigna severidad a un error reportado, útil para colas de soporte técnico.
- Triaje en pipelines de CI/CD: clasificar fallos de exportación o de ejecución (por ejemplo, "disk quota exceeded") en categorías de severidad para decidir si bloquean el despliegue.
- Moderación o filtrado binario: usar tareas `noul` para decidir si un contenido cumple una política concreta, con umbral sobre la probabilidad devuelta.
- Inferencia local en Apple Silicon: desplegar el modelo en un Mac mini M4 Pro para prototipos de clasificación sin depender de servicios en la nube, gracias a sus 7,43 GB en disco y 8,24 GB de memoria pico.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación propia del autor de la conversión, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como figuran en la model card.

| Version | Accuracy | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 92,2% | 95,0% | 92,0% | 88,0% | 1,771 | referencia | 18,84 GB | 735 ms |
| 8 bits | 92,2% | 95,0% | 92,0% | 88,0% | 1,769 | 3,05e-04 | 11,4 GB | 657 ms |
| 4 bits | 86,7% | 92,5% | 84,0% | 80,0% | 1,897 | 3,28e-02 | 7,43 GB | 1654 ms |

KL de salida sobre probabilidades de decisión (nats):

| Par | Filas | Media | p95 | Máx |
|---|---|---|---|---|
| original → 8 bits | 100 | 3,05e-04 | 1,23e-03 | 2,04e-03 |
| 8 bits → 4 bits | 100 | 3,28e-02 | 1,25e-01 | 4,64e-01 |
| original → 4 bits | 100 | 3,28e-02 | 1,15e-01 | 4,82e-01 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,24 GB de memoria residente pico medida en un Mac mini M4 Pro de 48 GB.
- GPU recomendadas: Apple Silicon (M-series); las medidas se tomaron en un M4 Pro. No se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en hardware de consumo Apple: sí, con al menos 16 GB de memoria unificada según el pico de 8,24 GB medido.
- Opciones de despliegue: `mlx_lm` y el runtime propio `onejev_mlx` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de decisión de 1654 ms y 0,89 decisiones cortas por segundo sostenidas; carga del modelo en 4,98 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento (eval propia) |
|---|---|---|---|---|---|
| sergolsub/mlx-elephant-v1-9B-4bit | 9,41 B | no disponible | MIT | safetensors MLX 4 bits | 86,7% accuracy; PPL 1,897 |
| sergolsub/elephant-v1-9B-MLX-8bit | 9,41 B | no disponible | MIT | safetensors MLX 8 bits | 92,2% accuracy; PPL 1,769 |
| baselabs/elephant-1 (bf16) | 9,41 B | no disponible | MIT | safetensors bf16 | 92,2% accuracy; PPL 1,771 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible frente al original: la accuracy cae del 92,2% al 86,7% y la tarea `choice` del 92,0% al 84,0% tras la cuantización a 4 bits.
- El KL de salida frente al original es de 3,28e-02 nats, dos órdenes de magnitud superior al de la versión 8 bits (3,05e-04).
- La latencia mediana se multiplica por más de dos respecto al original (1654 ms frente a 735 ms) y por más de dos respecto a la versión 8 bits (657 ms).
- El modelo está diseñado para tareas de decisión estructurada, no para generación de texto libre; usarlo fuera de ese esquema no está documentado.
- No se documentan sesgos conocidos, riesgos de alucinación en generación libre ni limitaciones idiomáticas, pero tampoco se garantiza cobertura multilingüe.
- La licencia MIT se hereda del repositorio original; en caso de conflicto, prevalece la licencia del repositorio upstream.
- No se ha realizado auditoría de KL a nivel de peso (per-tensor) en este repositorio.
- El soporte se limita a Apple Silicon y MLX; no hay evidencia de funcionamiento en CUDA ni en otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/mlx-elephant-v1-9B-4bit
- Modelo base: https://huggingface.co/baselabs/elephant-1
- Conversión 8 bits: https://huggingface.co/sergolsub/elephant-v1-9B-MLX-8bit
