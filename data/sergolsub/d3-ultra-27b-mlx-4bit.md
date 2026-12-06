# sergolsub/d3-ultra-27B-MLX-4bit

## Resumen

d3-ultra-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo vllm-sr/d3-ultra, publicada por el usuario sergolsub para su uso con Apple Silicon a través de la librería `mlx_lm`. El modelo original es un transformer de tipo qwen3_5 con aproximadamente 26.085 millones de parámetros (26,08 B) y un tamaño en bf16 de 52,17 GB. Esta versión 4-bit reduce el peso en disco a 15,34 GB, lo que permite cargarlo en equipos con memoria unificada moderada, como un Mac mini M4 Pro de 48 GB, donde el autor reporta un pico de memoria residente de 16,23 GB y un tiempo de carga de 8,51 s.

La característica más singular del modelo no es la generación de texto libre, sino su modo de decisión: la model card documenta una API `decide()` que resuelve tareas estructuradas de tipo `noul` (sí/no), `choice` (elección entre categorías), `score` (puntuación ordinal) y `box` (localización de objetos en imágenes). Esto sugiere un modelo orientado a clasificación y enrutamiento más que a chat abierto, aunque la información disponible no detalla el entrenamiento ni el comportamiento generativo general.

La relevancia de esta ficha radica en que es una de las pocas conversiones MLX 4-bit con métricas de degradación por cuantización publicadas de forma explícita (KL frente a bf16, precisión en un conjunto de evaluación propio y perplejidad de calibración), lo que permite evaluar con rigor el coste de comprimir a 4 bits. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque con las cautelas habituales sobre datos de entrenamiento no documentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags de Hugging Face), con cabecera de decisión adicional (`decision_config.json`, `joint_config.json`) |
| Parámetros totales | 26.085.330.160 (26,08 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit affine MLX (group size no especificado en la información disponible); existe versión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de vllm-sr/d3-ultra) |
| Formato de pesos | safetensors (8 shards, layout MLX), más `readout.safetensors` de 5 MB |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-ultra es un transformer de la familia qwen3_5, según los tags del repositorio, con 26,08 B de parámetros. Esta conversión no introduce cambios de arquitectura ni reentrenamiento: el autor indica explícitamente que se trata de una cuantización 4-bit para MLX, obtenida por desquantización de su propia conversión 8-bit y requantización afín a 4 bits con el mismo group size. El repositorio incluye código de inferencia propio (`d3_mlx.py`, 46,9 KB) y ficheros de configuración de la cabecera de decisión, lo que confirma que el modelo incorpora una cabeza específica para tareas estructuradas además del cuerpo transformer.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias en el modelo original. Tampoco se documenta ninguna innovación técnica de atención (atención lineal, decodificación especulativa, SSM híbrido, etc.). La información técnica disponible se limita al proceso de cuantización y a las métricas de degradación asociadas, no al entrenamiento.

## Capacidades

- Decisión estructurada de tipo `noul`: responder sí/no a una pregunta sobre un texto de entrada (por ejemplo, si el cliente pide un reembolso).
- Decisión estructurada de tipo `choice`: clasificar la entrada en una de varias categorías definidas con criterios textuales (por ejemplo, asignar un ticket al equipo de facturación o de envíos).
- Decisión estructurada de tipo `score`: puntuar la entrada en una escala ordinal definida por el usuario (por ejemplo, severidad cosmética, molesta o bloqueante).
- Decisión estructurada de tipo `box`: localización de objetos en imágenes mediante cajas delimitadoras (el ejemplo de la model card localiza una señal de stop).
- Procesamiento de entradas multimodales de imagen al menos para la tarea de `box` (se infiere de la presencia de `preprocessor_config.json` y del ejemplo con descripción visual).
- Generación de texto libre: no documentada en la información disponible; la model card se centra en la API de decisión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo thinking: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo puede clasificar cada incidencia entrante en categorías como facturación, envíos o técnico mediante el tipo `choice`, con criterios definidos en el propio prompt. Es adecuado porque la API `decide()` devuelve una decisión estructurada directamente, sin necesidad de parsear texto libre.

- Triaje de severidad en operaciones: con el tipo `score`, se puede puntuar la gravedad de alertas (cosmética, molesta, bloqueante) antes de escalarlas a un humano. La latencia medida de 2.277 ms por decisión permite procesar en tiempo casi real colas de alertas moderadas.

- Verificación de intención en atención al cliente: el tipo `noul` responde preguntas como "¿el cliente pide un reembolso?" sobre el texto del mensaje, lo que sirve como paso previo a la automatización de reembolsos o a la derivación a un agente humano.

- Moderación y filtrado de contenido estructurado: clasificación binaria o multietiqueta de textos (comentarios, reseñas) con criterios explícitos, aprovechando que el modelo devuelve probabilidades de decisión y no solo una etiqueta.

- Anotación asistida de imágenes: el tipo `box` permite localizar objetos descritos en lenguaje natural dentro de una imagen, útil para preetiquetar datasets de visión por computador antes de la revisión humana.

- Procesamiento por lotes en local sobre Apple Silicon: al ocupar 15,34 GB en disco y 16,23 GB de memoria residente pico, el modelo cabe en un Mac mini M4 Pro de 48 GB y permite ejecutar pipelines de clasificación sin depender de la nube, con un throughput sostenido de 0,67 decisiones cortas por segundo según el autor.

- Evaluación de calidad de cuantización en pipelines de ML: el repositorio incluye scripts de auditoría KL (`output_kl.py`, `kl_weight_audit.py`) que permiten reproducir la comparación 4-bit frente a bf16, útil para equipos que necesitan validar compresiones antes de desplegar.

## Benchmarks y rendimiento

Los datos provienen de la evaluación propia del autor de la conversión (no de benchmarks estándar como MMLU o HumanEval, que no se han publicado en la información disponible). Todas las cifras se midieron en un Mac mini M4 Pro de 48 GB con MLX.

| Versión | Precisión | noul | choice | score | PPL calibración | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 87,8 % | 87,5 % | 96,0 % | 80,0 % | 2,534 | referencia | 52,17 GB | 189.774 ms |
| 8-bit MLX | 87,8 % | 87,5 % | 96,0 % | 80,0 % | 2,548 | 4,68e-04 | 28,15 GB | 4.740 ms |
| 4-bit MLX | 84,4 % | 90,0 % | 88,0 % | 72,0 % | 2,618 | 2,83e-02 | 15,34 GB | 2.277 ms |

| Par de comparación | Filas | KL medio | p95 | Máximo |
|---|---|---|---|---|
| original → 8-bit | 100 | 4,68e-04 | 2,16e-03 | 5,74e-03 |
| 8-bit → 4-bit | 100 | 2,86e-02 | 1,24e-01 | 4,18e-01 |
| original → 4-bit | 100 | 2,83e-02 | 1,18e-01 | 4,23e-01 |

El autor reporta además, para la versión 4-bit: 15,34 GB en disco, 8,51 s de carga, 16,23 GB de memoria residente pico y 0,67 decisiones cortas por segundo sostenidas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,23 GB de pico residente medidos por el autor en la versión 4-bit; el peso en disco es de 15,34 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 24 GB para margen operativo; el autor valida en Mac mini M4 Pro de 48 GB. No hay datos de ejecución en GPUs NVIDIA en la información disponible.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: cabe en equipos con 24 GB o más de memoria unificada. Para GPUs NVIDIA de consumo no se ha validado esta conversión MLX (el formato MLX está orientado a Apple Silicon).
- Opciones de despliegue: `mlx_lm` con el cargador propio `d3_mlx.py` incluido en el repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: mediana de 2.277 ms por decisión y 0,67 decisiones cortas por segundo sostenidas en Mac mini M4 Pro de 48 GB, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/d3-ultra-27B-MLX-4bit | 26,08 B | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face, 73 descargas |
| sergolsub/d3-ultra-27B-MLX-8bit | 26,08 B | no disponible | safetensors MLX 8-bit | Apache 2.0 | Hugging Face |
| vllm-sr/d3-ultra (original) | 26,08 B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación estructurada con cabecera de decisión) en la documentación proporcionada. La comparación más directa es interna, entre las tres versiones del mismo modelo, cuyas métricas se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Degradación medible por cuantización: la precisión cae del 87,8 % (bf16) al 84,4 % (4-bit), y la tarea `choice` baja del 96,0 % al 88,0 %. La tarea `score` cae del 80,0 % al 72,0 %. Para aplicaciones sensibles a estas categorías, la versión 8-bit conserva la precisión del original con 28,15 GB en disco.
- Divergencia en probabilidades de decisión: el KL medio frente al original es de 2,83e-02 nats, con un p95 de 1,18e-01 y un máximo de 4,23e-01, lo que indica que algunas filas individuales se desvían notablemente aunque la media sea moderada.
- Sesgos conocidos: no documentados en la información disponible. Al no describirse el dataset de entrenamiento del modelo base, no es posible evaluar sesgos de género, idioma o dominio.
- Riesgo de alucinación: no evaluado en la información proporcionada; la model card no reporta métricas de generación libre ni de fidelidad factual.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otras lenguas distintas del inglés de los ejemplos.
- Contexto: la longitud máxima de contexto no está documentada, lo que limita la planificación de pipelines con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que, en caso de conflicto, prevalece la licencia del repositorio upstream (vllm-sr/d3-ultra).
- Compatibilidad: el formato MLX y el cargador propio limitan el despliegue a Apple Silicon con `mlx_lm`; no hay soporte documentado para GPUs NVIDIA ni para servidores de inferencia estándar.
- Madurez: el repositorio tiene 73 descargas y 0 likes, y fue creado y actualizado el mismo día (22 de noviembre de 2026), lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/d3-ultra-27B-MLX-4bit
- Modelo base original: https://huggingface.co/vllm-sr/d3-ultra
- Versión 8-bit del mismo autor: https://huggingface.co/sergolsub/d3-ultra-27B-MLX-8bit
