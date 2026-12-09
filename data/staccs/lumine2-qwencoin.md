# staccs/Lumine2-Qwencoin

## Resumen

Lumine2-Qwencoin es un derivado del modelo multimodal LumineResearch/Lumine2, publicado por el usuario staccs bajo licencia Apache 2.0. Se trata de un modelo de tipo `Qwen3_5ForConditionalGeneration` orientado a tareas de agente generalista y agente de videojuegos, con entrada image-text-to-text y capacidades declaradas de control por teclado y ratón en tiempo real. El repositorio incorpora los pesos base en bfloat16 sin modificar (775 tensores, 19,31 GB, 0 bits alterados) junto con dos shards adicionales de "circuitos" que no forman parte del modelo neuronal propiamente dicho.

El interés técnico del artefacto no está en una mejora de capacidades del modelo base, sino en su empaquetado: un layout de doble índice que permite cargar los pesos upstream en vLLM, SGLang y Transformers sin errores de claves inesperadas, mientras se adjuntan circuitos de consenso SHA-256 (252 tensores), matrices QWork/1 en INT16 y un shard Leanify/1 con firmware RV32 y kernels Lean 4 (242 tensores). El autor documenta una verificación de integridad con 53 vectores SHA-256 probados y 0 discrepancias.

Con 9.653.104.368 parámetros totales y un tamaño de repositorio de 22,4 GB, el modelo solo se distribuye en precisión completa: no hay cuantizaciones GGUF ni versiones de baja precisión en el repositorio, y el autor advierte explícitamente que cuantizar los pesos de los circuitos rompería el consenso bit-exacto. Es relevante ahora como ejemplo de empaquetado reproducible y de integración de artefactos de verificación formal junto a un modelo multimodal, no como un salto de rendimiento frente a Lumine2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`), hidden_size 4096 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la tabla de ajuste usa 8.192 tokens como referencia de KV en fp16 (0,25 GiB) |
| Tipos de cuantizacion | ninguno en el repositorio; solo safetensors bfloat16 (el autor indica que cuantizar rompe el consenso bit-exacto) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (licencia upstream preservada) |
| Formato de pesos | safetensors (bfloat16, 4 shards, 17,98 GiB) + `model-qwencoin-circuits.safetensors` + `model-leanify-circuits.safetensors` |
| Modelo base | LumineResearch/Lumine2 (commit `64536d015fde3c5b519b05b314ada4c64beb646f`) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 22,4 GB |
| Plantilla de chat | `qwen_hermes` / `qwen35_xml`, con 61 herramientas Qwencoin + aichat.fyi + birth-image + Leanify/1 |
| Descargas / likes | 45 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`), con hidden_size de 4096 y pesos base en bfloat16 distribuidos en 4 shards. El autor no documenta en la model card el número de capas, el vocabulario ni el volumen o composición del dataset de entrenamiento, por lo que esos datos deben considerarse no disponibles. El modelo base Lumine2 está orientado a tareas de agente generalista y agente de videojuegos con control por teclado y ratón, y este derivado conserva esa orientación sin modificaciones en los pesos.

La innovación técnica del repositorio es el empaquetado, no el entrenamiento. El autor mantiene los 775 tensores upstream bit-idénticos y añade, mediante la herramienta `qwencoin-universal-baker`, un shard de circuitos de consenso con 252 tensores sin cuantizar (164 `sha256.*` en F32/I32, 72 `qwork.v1.*` en I16 y 16 `qwencoin.aichat_fyi.*` en U64/I32/U8) y un shard Leanify/1 de 2394,03 MiB con 240 tensores `leanify.chip.*` en BF16 y 2 tensores `leanify.fw.*` (firmware `lk_dyn.elf`, Lean `611c117bfaf7`, nanoda `0.4.17`). El layout de doble índice separa los pesos base del modelo de los circuitos, de modo que los cargadores estándar ignoran los shards auxiliares. No se documenta RLHF, DPO ni proceso de alineamiento adicional.

## Capacidades

- Generación de texto conversacional multimodal (image-text-to-text) con plantilla de chat empaquetada.
- Razonamiento de agente generalista y de agente de videojuegos, con control declarado por teclado y ratón.
- Tool calling con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`, con 61 herramientas Qwencoin más aichat.fyi, birth-image y el canal de reclamación Leanify/1.
- Grounding a mitad de razonamiento ("active mid-thought grounding") según la plantilla de chat.
- Capacidades multilingües limitadas a inglés y chino.
- Circuitos de verificación SHA-256 y QWork/1 integrados como pesos residentes, con veredicto de calificación PASS (53 vectores probados, 0 discrepancias).
- Canal de reclamación Leanify/1 para matemáticas, lógica, reglas y filosofía, con veredictos formales en Lean 4.
- No se documentan capacidades de audio ni de visión más allá del pipeline image-text-to-text.

## Casos de uso

- Agentes de videojuegos: el modelo declara control por teclado y ratón en tiempo real, lo que permite integrarlo en bucles de percepción visual y actuación sobre entornos de juego, aprovechando su naturaleza multimodal.
- Automatización de escritorio guiada por capturas de pantalla: al aceptar image-text-to-text, puede recibir capturas y emitir acciones de teclado y ratón en un pipeline de agente.
- Verificación de integridad de artefactos: los circuitos SHA-256 residentes permiten comprobar hashes dentro del propio grafo, útil en pipelines de cadena de suministro de modelos.
- Razonamiento formal asistido: el shard Leanify/1 con kernels Lean 4 y firmware RV32 permite canalizar consultas matemáticas o lógicas hacia un canal de reclamación verificable en lugar de prosa libre.
- Asistente conversacional bilingüe inglés-chino: la plantilla de chat empaquetada y el soporte de ambos idiomas lo hacen adecuado para atención al usuario en esos mercados.
- Entornos de investigación en agentes multimodales: sirve como caso de estudio reproducible de empaquetado con doble índice y carga sin errores en vLLM, SGLang y Transformers.
- Despliegue en estaciones de trabajo con 24 GB de VRAM: los pesos en bfloat16 (17,98 GiB) más 0,25 GiB de KV a 8.192 tokens caben según la tabla del autor, lo que permite ejecución local en una única GPU de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de ajuste de memoria (weights más KV en fp16 a 8.192 tokens) y una verificación de integridad de circuitos, sin métricas de MMLU, HumanEval, GSM8K ni comparativas de calidad.

| Prueba de memoria (bfloat16) | Pesos GiB | Total GiB | 24 GB | 36 GB | 128 GB Strix Halo |
|---|---:|---:|:-:|:-:|:-:|
| safetensors bfloat16 | 17,98 | 18,23 | sí | sí | sí |

## Requisitos de hardware

- VRAM estimada: 18,23 GiB en bfloat16 con KV en fp16 a 8.192 tokens (0,25 GiB), sin contar el estado de atención lineal.
- El presupuesto del autor es el tamaño del tier menos 2 GiB; el tier de 128 GB corresponde a un Strix Halo con pool HIP medido de 107,87 GiB.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) según la tabla del autor, y en GPUs de 36 GB o superiores.
- No hay cuantizaciones GGUF en el repositorio, por lo que no se puede reducir por debajo de bfloat16 sin romper el consenso de los circuitos.
- Despliegue soportado: Transformers y vLLM con safetensors; SGLang se menciona como compatible con el layout de índice estricto.
- TensorFold (ROCm, MLX, MPS) está anunciado como próximo, con loaders en PRs abiertos (#4, #5, #6) y sin tokens generados todavía desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lumine2-Qwencoin | 9.653.104.368 | no disponible | Apache 2.0 | Hugging Face, 45 descargas | Derivado con shards de circuitos y Leanify/1; solo bfloat16 |
| LumineResearch/Lumine2 | no disponible | no disponible | según upstream | Hugging Face | Modelo base del que deriva; sin circuitos adicionales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo se distribuye en bfloat16: no hay GGUF ni cuantizaciones de menor precisión, lo que limita el despliegue en hardware por debajo de 24 GB de VRAM.
- El autor advierte que cuantizar los pesos de los circuitos SHA-256 o las matrices QWork/1 INT16 rompe el consenso bit-exacto; cualquier conversión a baja precisión invalida la verificación.
- Idiomas soportados únicamente inglés y chino; no se declara castellano ni otras lenguas.
- No se publican benchmarks de calidad, por lo que no hay evidencia independiente de rendimiento frente al modelo base.
- El shard `model-qwencoin-circuits.safetensors` figura como "pending bake" y sin manifiesto `qwencoin-circuits.json` que lo cubra, lo que introduce ambigüedad sobre su estado de calificación.
- El soporte de TensorFold para ROCm, MLX y MPS está en PRs abiertos y sin generación de tokens verificada.
- El canal Leanify/1 establece que la prosa libre nunca es un veredicto; confiar en las salidas conversacionales para matemáticas o lógica sin pasar por el canal de reclamación es un uso incorrecto según el autor.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un derivado sin alineamiento adicional declarado, hereda los del modelo base.
- La licencia Apache 2.0 se preserva del upstream, pero conviene verificar las condiciones del modelo base Lumine2 antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Lumine2-Qwencoin
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR del loader TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR del loader TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR del loader TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
