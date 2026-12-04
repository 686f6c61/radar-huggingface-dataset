# wesjos/DecisionFairy-4B-GGUF

## Resumen

DecisionFairy-4B-GGUF es la distribucion en formato GGUF de DecisionFairy-4B, un modelo de 4.237.797.892 parametros desarrollado por el usuario wesjos sobre el backbone Qwen3.5-4B. A diferencia de un modelo generativo convencional, se trata de un modelo de decision puro: no produce texto, sino que responde a preguntas tipadas (si/no, eleccion entre opciones, puntuacion ordinal) sobre un estado descrito en lenguaje natural, devolviendo probabilidades calibradas en una unica pasada forward.

La relevancia de esta publicacion radica en que empaqueta en un solo fichero GGUF tanto el backbone Qwen3.5-4B como la cabeza de decision, mediante una arquitectura GGUF propia denominada `clef`, de modo que un unico proceso `llama-server` expone el endpoint `/v1/systemone`. Esto elimina la necesidad de infraestructura Python y facilita el despliegue en entornos con llama.cpp.

El modelo esta pensado para sistemas de clasificacion y triaje estructurado (por ejemplo, asignar severidad a incidentes, decidir si escalar a guardia o puntuar urgencia), con una ventana de entrenamiento de 1024 tokens que limita la longitud del estado y de las preguntas. La licencia es Apache-2.0, heredada del backbone Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B como backbone mas cabeza de decision; contenedor GGUF con arquitectura `clef` (`clef.decision.block_count`, `routing_block_count`, `head_count`) |
| Parametros totales | 4.237.797.892 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el lanzador por defecto (`-c 4096`); presupuesto de entrenamiento de 1024 tokens para estado mas preguntas |
| Tipos de cuantizacion | Q8_0 (4,21 GiB) y Q4_K_M (2,55 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo incluye `config.json`, tokenizer y `chat_template.jinja` como copias de referencia |

## Arquitectura y entrenamiento

El modelo combina un transformer Qwen3.5-4B con una cabeza de decision que se evalua en la misma pasada forward que el backbone. La arquitectura GGUF `clef` incorpora parametros especificos de la cabeza (`clef.decision.block_count`, `clef.decision.routing_block_count`, `clef.decision.head_count`), lo que permite que llama.cpp cargue backbone y cabeza desde un unico fichero. La evaluacion del prompt se realiza en un solo batch, por lo que el estado y las preguntas deben caber en `--ubatch-size` (512 por defecto).

Los datos de entrenamiento citados en la model card son los datasets `LocalLLaMA/typed-decisions` y `SargeDev/jev-distill-corpus-v3`, con un presupuesto de 1024 tokens por ejemplo. El modelo base se genero con Unsloth segun las etiquetas del repositorio. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO. Las probabilidades de salida se escalan con las temperaturas almacenadas en el fichero, pero el autor advierte que no estan garantizadas como calibradas para datos de terceros.

## Capacidades

- Decision tipada sobre un estado textual: preguntas de tipo `noul` (probabilidad si/no), `choice` (una opcion entre hasta 255) y `score` (2 a 10 niveles ordenados).
- Respuesta conjunta de todas las preguntas en una sola pasada forward, con probabilidades por opcion y campo `confidence`.
- Salida estructurada JSON con bloques `answers` y `usage` (`input_tokens`, `output_tokens`).
- Endpoint dedicado `/v1/systemone`; `GET /v1/models` declara `"output_modalities": ["decisions"]`.
- Solo entrada de texto: no se publica `mmproj`, por lo que los campos `images` y `files` del endpoint no estan disponibles en este repositorio.
- No genera texto: es un modelo de decision puro, sin capacidad conversacional ni de generacion.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Triaje de incidentes en produccion: enviar el estado del sistema (por ejemplo, "la API devuelve 502 y la latencia p99 es de 15 s") y obtener en una sola llamada la severidad (P0/P1/P2), la decision de avisar al guardia y una puntuacion de urgencia, con probabilidades por opcion para umbralizar.
- Enrutamiento de tickets de soporte: definir preguntas `choice` con categorias y `score` con niveles de prioridad para clasificar automaticamente cada ticket y dirigirlo al equipo adecuado.
- Moderacion y policy checks: formular preguntas `noul` sobre si un contenido cumple una politica concreta y usar la probabilidad devuelta como señal para un umbral configurable.
- Control de calidad en pipelines de CI/CD: evaluar estados de build o resultados de tests y decidir de forma tipada si se bloquea el despliegue, se requiere revision manual o se continua.
- Sistemas de alerta y on-call: sustituir reglas heurísticas por decisiones probabilísticas sobre si escalar una alerta, con la ventaja de obtener la distribucion completa de opciones en lugar de un unico veredicto.
- Clasificacion ordinal en encuestas o evaluaciones: usar preguntas `score` de 2 a 10 niveles para asignar puntuaciones ordenadas con leyenda explicita en la respuesta.
- Despliegue en entornos con recursos limitados: con Q4_K_M (2,55 GiB) el modelo cabe en GPUs de consumo y puede servirse con llama.cpp sin pila Python, lo que simplifica el empaquetado en contenedores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,21 GiB para Q8_0 y 2,55 GiB para Q4_K_M, mas overhead de contexto y de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0; para Q4_K_M basta con alrededor de 4 GB. El lanzador usa `-ngl 99`, es decir, descarga todas las capas en GPU.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4070 o superiores con Q4_K_M; Q8_0 requiere modelos con 8 GB o mas.
- Opciones de despliegue: `llama-server` de llama.cpp con soporte de la arquitectura `clef` (presente en `ggml-org/llama.cpp` master, fichero `src/models/clef.cpp`, `LLM_ARCH_CLEF`); builds antiguos abortan con error de arquitectura desconocida. Se incluye un proxy opcional FastAPI (`serve_systemone.py`) que anade `timings`.
- Parametros de servicio: `-c 4096` por defecto; para estados largos y muchas opciones, subir `--ubatch-size` (por ejemplo 2048) y el contexto (por ejemplo 8192), ya que `clef` evalua el prompt completo en un unico batch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecisionFairy-4B-GGUF | 4,24 B | 4096 (entrenamiento 1024) | Decisiones tipadas (noul, choice, score) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-4B (backbone) | 4 B | no disponible | Generacion de texto | Apache-2.0 (segun el autor) | safetensors y GGUF |
| Modelos de clasificacion genericos (p. ej. clasificadores BERT) | variable | limitado | Etiqueta unica | variable | amplia |

La comparacion directa con modelos de decision tipada con endpoint `/v1/systemone` no esta disponible en la informacion proporcionada. Frente al backbone Qwen3.5-4B, la diferencia clave es que DecisionFairy no genera texto y devuelve probabilidades estructuradas en una sola pasada, lo que lo hace adecuado para triaje pero inutil para tareas generativas.

## Limitaciones y advertencias

- Modelo de decision puro: no genera texto; no debe usarse como sustituto de un LLM conversacional.
- Solo texto: no hay `mmproj` publicado, por lo que no admite imagenes ni ficheros en este repositorio.
- Presupuesto de entrenamiento de 1024 tokens: el estado y las preguntas deben mantenerse cortos; estados largos pueden degradar la calidad de la decision.
- El prompt completo se evalua en un unico batch: si supera `--ubatch-size`, la peticion falla o se trunca; es necesario ajustar `--ubatch-size` y `-c`.
- Probabilidades escaladas con temperaturas almacenadas, sin garantia de calibracion para datos propios; el autor recomienda umbralizar sobre probabilidades por opcion y no sobre `confidence`.
- Q4_K_M introduce cierta perdida de precision en la cabeza de decision respecto a Q8_0.
- Requiere un build de llama.cpp con la arquitectura `clef`; builds antiguos no cargan el modelo.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un clasificador, el riesgo se manifiesta como decisiones erroneas con alta confianza.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del backbone Qwen3.5-4B y de los datasets de entrenamiento citados.
- El repositorio tiene 957 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (creada el 2026-10-28) con poca validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/DecisionFairy-4B-GGUF
- Modelo base safetensors: https://huggingface.co/wesjos/DecisionFairy-4B
- Dataset de decisiones tipadas: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- llama.cpp (arquitectura `clef`): https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
