# sergolsub/d3-v3.1.0-27B-MLX-4bit

## Resumen

d3-v3.1.0-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo vllm-sr/d3, publicada por el usuario sergolsub. El modelo base es un transformer de tipo qwen3_5 con 26.085.330.160 parámetros (aproximadamente 27B) y licencia Apache 2.0. La conversión no implica reentrenamiento ni cambios de arquitectura: parte de la conversión previa a 8 bits del mismo autor, se desquantiza y se recuantiza con cuantización afín de 4 bits manteniendo el mismo tamaño de grupo.

Lo relevante de esta ficha no es un modelo conversacional al uso, sino un modelo orientado a la toma de decisiones estructuradas. Su interfaz principal es `decide(texto, especificación)`, que devuelve decisiones tipadas (noul, choice, score) sobre una entrada y un conjunto de criterios. La model card incluye métricas de calidad tras la cuantización (accuracy 87,8 % frente a 88,9 % en bf16, perplejidad 1,959 frente a 1,977) y una divergencia KL media de 7,18e-03 nats respecto a los pesos originales, lo que permite evaluar con rigor el coste de comprimir a 4 bits.

El modelo está pensado para ejecutarse en Apple Silicon mediante `mlx_lm`, con un tamaño en disco de 14,87 GB y un pico de memoria residente de 15,52 GB medido en un Mac mini M4 Pro de 48 GB. Esto lo sitúa en el rango de equipos de consumo de gama alta con memoria unificada, no en GPUs discretas de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tag de Hugging Face) |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín MLX (grupo del mismo tamaño que la conversión a 8 bits); existe también versión 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base vllm-sr/d3) |
| Formato de pesos | safetensors en layout MLX (25 shards), más `readout.safetensors` y ficheros de configuración de decisión |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del tag `qwen3_5` y del uso de `custom_code` con un cargador propio (`d3_mlx.py`, 40 KB). El modelo incorpora una cabeza de decisión (`decision_config.json`, `joint_config.json`, `readout.safetensors`) que permite formular tareas como objetos tipados: `noul` (sí/no/no sabe), `choice` (selección entre criterios etiquetados) y `score` (puntuación ordinal sobre una lista de criterios). La inferencia se realiza mediante la clase `D3` expuesta por el módulo del repositorio.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a 4 bits se documenta como puramente de cuantización: desquantización desde la versión 8 bits y recuantización afín a 4 bits con el mismo tamaño de grupo, sin reentrenamiento ni cambios de arquitectura. El autor aporta un script (`kl_weight_audit.py`) para reproducir la auditoría de pesos, aunque el KL por tensor no se registró en este repositorio.

## Capacidades

- Toma de decisiones estructuradas sobre texto: clasificación binaria con opción de abstención (`noul`), elección entre categorías con criterios descriptivos (`choice`) y puntuación ordinal (`score`).
- Interfaz programática `decide(texto, especificación)` que devuelve decisiones tipadas, adecuada para integrarse en pipelines.
- Procesamiento de tickets y mensajes de usuario en lenguaje natural (los ejemplos de la model card son incidencias de pedidos y errores de exportación).
- Razonamiento de clasificación con criterios explícitos proporcionados por el llamante.
- No se documentan capacidades de generación libre, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y una especificación `choice` con equipos (facturación, envíos, técnico) y devuelve el equipo asignado, tal como muestra el ejemplo de la model card con el pedido #7821.
- Detección de intención de reembolso: usando el tipo `noul`, se pregunta si el cliente solicita un reembolso; útil como primer filtro en flujos de atención al cliente antes de derivar a un agente humano.
- Triaje de severidad de incidencias: con el tipo `score` y criterios ordinales (cosmético, molesto, bloqueante), se priorizan errores técnicos como el fallo de exportación por cuota de disco del ejemplo.
- Clasificación de correos o mensajes entrantes en bandejas compartidas: asignación a colas o etiquetas mediante `choice` con criterios descriptivos, aprovechando la latencia de ~2,1 s por decisión en M4 Pro.
- Moderación o etiquetado ligero en local: al ejecutarse en Apple Silicon con 15,5 GB de pico de memoria, permite clasificar contenido sin enviar datos a la nube, relevante para datos personales.
- Enriquecimiento de datasets: aplicar decisiones tipadas de forma masiva sobre registros para generar etiquetas estructuradas (equipo, severidad, intención) que alimenten otros sistemas.
- Automatización de back-office: puntuar solicitudes según criterios de negocio definidos en la especificación, con la ventaja de que los criterios se declaran en cada llamada y no requieren reentrenamiento.

## Benchmarks y rendimiento

La model card incluye una evaluación propia del autor (no benchmarks estándar como MMLU o HumanEval) sobre un conjunto de evaluación no especificado, comparando las versiones bf16, 8 bits y 4 bits en el mismo equipo (Mac mini M4 Pro 48 GB):

| Version | Accuracy | noul | choice | score | PPL | KL vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 88,9 % | 87,5 % | 96,0 % | 84,0 % | 1,977 | referencia | 52,17 GB | 212.108 ms |
| 8 bits | 88,9 % | 87,5 % | 96,0 % | 84,0 % | 1,981 | 1,81e-04 | 28,15 GB | 2.141 ms |
| 4 bits | 87,8 % | 85,0 % | 96,0 % | 84,0 % | 1,959 | 7,18e-03 | 14,87 GB | 2.114 ms |

Divergencia KL por fila (nats) sobre las filas respondidas por ambas versiones:

| Par | Filas | Media | p95 | Máx |
|---|---|---|---|---|
| original → 8 bits | 100 | 1,81e-04 | 5,51e-04 | 6,26e-03 |
| 8 bits → 4 bits | 100 | 7,16e-03 | 3,36e-02 | 9,07e-02 |
| original → 4 bits | 100 | 7,18e-03 | 3,42e-02 | 9,45e-02 |

En la máquina de medida: carga en 7,42 s, pico de memoria residente 15,52 GB, latencia mediana de decisión 2.114 ms y throughput sostenido de 0,71 decisiones cortas por segundo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,5 GB de pico residente medido en MLX 4 bits; el repo ocupa 14,87 GB en disco.
- Plataforma objetivo: Apple Silicon con `mlx_lm`; la model card mide en un Mac mini M4 Pro con 48 GB de memoria unificada.
- GPU discretas (A100, H100, RTX 4090): no se documenta soporte; el formato MLX y el cargador `d3_mlx.py` están orientados a Apple Silicon. En GPUs NVIDIA habría que recurrir a los pesos originales bf16 o a la conversión de 8 bits, no a este repo.
- Cabe en equipos de consumo Apple con memoria unificada suficiente (16 GB justos serían muy ajustados dado el pico de 15,52 GB; se recomienda 24 GB o más).
- Opciones de despliegue: `mlx_lm` con la clase `D3` del propio repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: mediana 2.114 ms por decisión y 0,71 decisiones cortas/s sostenidas en M4 Pro 48 GB.
- Descarga: `snapshot_download` de `huggingface_hub`, que trae pesos y el cargador `.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sergolsub/d3-v3.1.0-27B-MLX-4bit | 26,09 B | no disponible | MLX 4 bits | apache-2.0 | 14,87 GB, 87,8 % accuracy, KL 7,18e-03 |
| sergolsub/d3-v3.1.0-27B-MLX-8bit | 26,09 B | no disponible | MLX 8 bits | apache-2.0 | 28,15 GB, 88,9 % accuracy, KL 1,81e-04 |
| vllm-sr/d3 (original bf16) | 26,09 B | no disponible | safetensors bf16 | apache-2.0 | 52,17 GB, referencia de calidad |
| Modelos conversacionales de ~27B (p. ej. familia Qwen) | ~27 B | variable | safetensors/GGUF | variable | No comparables directamente: d3 está especializado en decisiones tipadas, no en generación abierta |

La comparación más informativa es interna a la familia d3: la versión de 4 bits reduce el tamaño a menos de la mitad respecto a la de 8 bits con una pérdida de 1,1 puntos de accuracy y un aumento de KL de dos órdenes de magnitud, manteniendo idénticos `choice` y `score`. No se dispone de comparaciones con modelos de decisión de otros autores.

## Limitaciones y advertencias

- Modelo especializado en decisiones tipadas; no debe esperarse generación de texto libre de calidad a partir de esta conversión.
- La cuantización a 4 bits degrada `noul` de 87,5 % a 85,0 % y la accuracy global de 88,9 % a 87,8 %; en aplicaciones sensibles a la abstención conviene valorar la versión de 8 bits.
- El conjunto de evaluación no está descrito (tamaño, dominio, procedencia), por lo que las métricas no son comparables con benchmarks públicos.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de los ejemplos (tickets y errores técnicos).
- Riesgo de alucinación no evaluado; al ser un modelo de decisión, el modo de fallo esperable es una clasificación errónea, no una invención de texto.
- Longitud de contexto no documentada; no se debe asumir una ventana grande para documentos largos.
- Licencia Apache 2.0 heredada: permite uso comercial, pero prevalece el LICENSE del repositorio upstream en caso de conflicto.
- Dependencia de código personalizado (`d3_mlx.py`, `custom_code`): requiere confiar en el script del autor y revisarlo antes de producción.
- El soporte está limitado a MLX/Apple Silicon; no hay garantías de funcionamiento en GPUs NVIDIA ni en otros runtimes.
- El número de descargas (104) y de likes (0) es bajo; no hay validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/d3-v3.1.0-27B-MLX-4bit
- Modelo base original: https://huggingface.co/vllm-sr/d3
- Conversión a 8 bits del mismo autor: https://huggingface.co/sergolsub/d3-v3.1.0-27B-MLX-8bit
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
