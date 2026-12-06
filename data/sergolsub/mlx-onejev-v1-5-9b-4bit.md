# sergolsub/mlx-onejev-v1.5-9B-4bit

## Resumen

OneJev1.5 9B (MLX 4-bit) es una conversión cuantizada a 4 bits del modelo OmniJev/OneJev1.5-9B, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería MLX. No se trata de un modelo nuevo ni de un reentrenamiento: el autor indica explícitamente que no hay cambios de arquitectura ni ajuste adicional, sino una requantización afín de 4 bits derivada de su propia conversión a 8 bits. El resultado son 9.409.813.744 parámetros empaquetados en 7,43 GB en disco, lo que permite cargar el modelo en memoria unificada de un Mac con 48 GB.

El modelo base pertenece a la familia Qwen3.5 (según el tag `qwen3_5` de Hugging Face) y está orientado a la toma de decisiones estructuradas más que a la generación de texto libre. La model card describe una interfaz `decide()` que recibe un texto y un esquema de tareas con tipos `noul`, `choice` y `score`, devolviendo una decisión por cada cuestión planteada. Esa orientación explica que las métricas publicadas sean de precisión en decisiones y perplejidad de calibración, no benchmarks generativos clásicos.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantización reproducible con auditoría de divergencia KL frente a los pesos bf16 originales; por otro, ofrece un punto de despliegue local en hardware de consumo Apple para un modelo de 9B con cabezas de decisión específicas. La licencia Apache 2.0 heredada del repositorio upstream facilita su uso comercial, aunque con las cautelas habituales sobre datos de entrenamiento no documentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5`); sin cambios respecto al modelo base |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín (MLX), derivada de una conversión previa a 8 bits; existen también versiones bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de OmniJev/OneJev1.5-9B; prevalece la del repositorio upstream en caso de conflicto) |
| Formato de pesos | safetensors en layout MLX (3 shards), más `config.json`, tokenizer, `chat_template.jinja` y scripts `*_mlx.py` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y de la afirmación del autor de que la conversión no altera la arquitectura. Se sabe que el modelo incorpora una "decision mode" con cabezas específicas, reflejada en los ficheros `decision_config.json` y `joint_config.json` y en el script `onejev_mlx.py`, que actúa como glue de inferencia. El pipeline de Hugging Face no está declarado, lo que impide confirmar la tarea principal desde los metadatos.

Sobre el entrenamiento no hay datos: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. Lo que sí está documentado es el proceso de cuantización: se parte de los pesos bf16 originales, se genera una conversión a 8 bits y de ahí se requantiza a 4 bits afín con el mismo tamaño de grupo. El autor publica una auditoría de divergencia mediante KL por fila sobre las probabilidades de decisión, con 100 filas evaluadas, lo que constituye una innovación metodológica destacable frente a conversiones que solo reportan perplejidad agregada.

## Capacidades

- Toma de decisiones estructuradas mediante la API `decide()`, con tres tipos de tarea: `noul` (pregunta binaria sí/no), `choice` (selección entre criterios con etiqueta y descripción) y `score` (puntuación ordinal sobre una lista de criterios).
- Procesamiento de texto de entrada en lenguaje natural (el ejemplo de la model card es un mensaje de soporte técnico sobre un pedido).
- Salida de probabilidades de decisión, lo que permite umbrales y calibración posterior.
- Soporte de múltiples cuestiones por llamada, cada una como objeto independiente dentro del esquema.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada mensaje entrante con `choice` para enrutarlo al equipo adecuado (facturación, envíos, etc.) usando descripciones de criterios; la latencia medida de 1591 ms mediana por decisión encaja en un pipeline asíncrono de triaje.
- Detección de intención de reembolso: con la tarea `noul` se responde a preguntas binarias como "¿el cliente pide un reembolso?", lo que permite activar flujos automáticos antes de la intervención humana.
- Priorización de incidencias: la tarea `score` con criterios ordinales (cosmético, molesto, bloqueante) sirve para asignar severidad a errores de plataforma o de exportación y ordenar la cola de resolución.
- Enrutamiento en atención al cliente multi-canal: al ejecutarse localmente en un Mac mini M4 Pro con 8,24 GB de memoria pico, puede desplegarse en oficina o edge sin depender de la nube, útil cuando hay requisitos de residencia de datos.
- Moderación o clasificación de contenido con etiquetas definidas por el operador: el esquema `choice` admite criterios personalizados, de modo que el mismo modelo sirve para taxonomías distintas sin reentrenar.
- Evaluación de calidad en pipelines de anotación: la salida probabilística permite comparar decisiones del modelo con las de anotadores humanos y medir acuerdo, apoyándose en la calibración reportada (PPL 2,055 frente a 1,988 en bf16).
- Prototipado en investigación sobre Apple Silicon: la conversión MLX con scripts de carga incluidos facilita experimentar con cabezas de decisión en un portátil o mini sin GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks generativos estándar, sino una evaluación propia del autor sobre un conjunto de decisiones. Se presentan tal cual, comparando las tres versiones medidas en la misma máquina (Mac mini M4 Pro, 48 GB).

| Versión | Precisión | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| Original (bf16) | 84,4 % | 87,5 % | 80,0 % | 84,0 % | 1,988 | referencia | 18,84 GB | 747 ms |
| 8 bits (MLX) | 83,3 % | 87,5 % | 80,0 % | 80,0 % | 1,985 | 2,06e-04 | 11,4 GB | 1650 ms |
| 4 bits (MLX) | 84,4 % | 90,0 % | 80,0 % | 80,0 % | 2,055 | 1,34e-02 | 7,43 GB | 1591 ms |

Divergencia KL por fila sobre las probabilidades de decisión (100 filas):

| Par | Media | p95 | Máximo |
|---|---|---|---|
| original → 8 bits | 2,06e-04 | 7,38e-04 | 2,25e-03 |
| 8 bits → 4 bits | 1,37e-02 | 4,69e-02 | 1,04e-01 |
| original → 4 bits | 1,34e-02 | 5,16e-02 | 9,30e-02 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La KL a nivel de peso por tensor no fue registrada para este repositorio, según el propio autor.

## Requisitos de hardware

- Memoria pico medida: 8,24 GB de memoria residente en Mac mini M4 Pro de 48 GB con MLX 4 bits; el modelo ocupa 7,43 GB en disco.
- Tiempo de carga medido: 5,14 s en ese mismo equipo.
- Latencia: mediana de 1591 ms por decisión y 1,1 decisiones cortas sostenidas por segundo.
- GPU recomendadas: hardware Apple Silicon con memoria unificada; el autor no documenta requisitos mínimos, pero por el pico de 8,24 GB un Mac con 16 GB de memoria unificada debería ser suficiente en teoría (no verificado en la información disponible).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este repositorio, que es específico de MLX.
- Opciones de despliegue: `mlx_lm` y el cargador propio `onejev_mlx.py` incluido en el repositorio; vLLM, llama.cpp, Ollama y TGI no están contemplados en la información disponible.
- Comparativa de latencia: la versión bf16 es más rápida (747 ms) que las cuantizadas (1591-1650 ms) en la misma máquina, un dato relevante para elegir variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| OneJev1.5 9B MLX 4 bits (este) | 9,41 B | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, MLX | 7,43 GB, 1591 ms mediana |
| OneJev1.5 9B MLX 8 bits | 9,41 B | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, MLX | 11,4 GB, 1650 ms mediana |
| OneJev1.5 9B bf16 (upstream) | 9,41 B | no disponible | bf16 | Apache 2.0 | Hugging Face | 18,84 GB, 747 ms mediana |

No se dispone de información sobre modelos comparables de otros autores con la misma orientación a decisiones estructuradas y el mismo tamaño; la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, composición del dataset ni evaluación de seguridad; cualquier despliegue en producción debería añadir sus propias pruebas.
- Riesgo de alucinación no cuantificado: el modelo está orientado a decisiones cerradas, pero la entrada es texto libre y no se han publicado métricas de robustez ante entradas adversariales.
- La longitud de contexto no está disponible, lo que impide planificar casos con documentos largos.
- Los idiomas soportados no están declarados; los ejemplos de la model card están en inglés y no hay evidencia de calidad en castellano.
- La licencia Apache 2.0 se hereda del repositorio upstream y el autor advierte que, en caso de conflicto, prevalece la del repositorio original; conviene verificar los términos allí antes de un uso comercial.
- El repositorio es específico de MLX: no sirve para CUDA ni para servidores x86 con GPU NVIDIA.
- La cuantización a 4 bits introduce una divergencia KL media de 1,34e-02 frente a bf16, con p95 de 5,16e-02; en decisiones sensibles a la calibración puede ser preferible la versión de 8 bits o la bf16.
- El autor no realizó auditoría de KL a nivel de peso por tensor en este repositorio.
- El modelo es una conversión de terceros, no una publicación oficial del creador de OneJev1.5; la responsabilidad sobre el modelo base recae en OmniJev.
- El número de descargas (95) y de likes (0) en el momento de la consulta sugiere una adopción muy limitada, sin validación independiente conocida.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/sergolsub/mlx-onejev-v1.5-9B-4bit
- Modelo base upstream: https://huggingface.co/OmniJev/OneJev1.5-9B
- Conversión a 8 bits del mismo autor: https://huggingface.co/sergolsub/onejev-v1.5-9B-MLX-8bit
- Conversión a 4 bits (repositorio alternativo citado en la tabla de versiones): https://huggingface.co/sergolsub/onejev-v1.5-9B-MLX-4bit
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
