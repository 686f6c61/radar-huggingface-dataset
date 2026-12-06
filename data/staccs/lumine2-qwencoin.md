# staccs/Lumine2-Qwencoin

## Resumen

Lumine2-Qwencoin es un derivado del modelo multimodal Lumine2 de LumineResearch, publicado por el usuario staccs en Hugging Face. Se trata de un modelo de tipo `Qwen3_5ForConditionalGeneration` (image-text-to-text) con 9.653.104.368 parámetros totales, orientado a tareas de agente generalista y agente de videojuegos con control de teclado y ratón. Su particularidad no reside en un reentrenamiento, sino en el empaquetado: el autor afirma haber añadido "circuitos residentes en los pesos" que implementan SHA-256 y un protocolo de consenso denominado QWork/1, junto con un "shard" de garantía formal basado en Lean 4 (Leanify/1).

Según la model card, los pesos base de Lumine2 permanecen sin modificar (0 bits alterados) y se distribuyen en un esquema de índices duales que permitiría cargar el modelo base con vLLM, SGLang y Transformers sin errores de claves inesperadas. Los shards adicionales (circuitos de consenso y Leanify) se empaquetan aparte en safetensors sin cuantizar, con la justificación de que cuantizar las matrices de SHA-256 o QWork/1 rompería la exactitud bit a bit del consenso.

El modelo se presenta con licencia Apache 2.0, soporte de inglés y chino, y una plantilla de chat que incluye decenas de herramientas predefinidas. La relevancia de esta ficha es doble: por un lado, documenta un modelo multimodal de 9,6 mil millones de parámetros para agentes; por otro, expone un caso llamativo de empaquetado de primitivas criptográficas y de verificación formal dentro de un repositorio de pesos, una práctica poco habitual y cuyas garantías reales no pueden validarse a partir de la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (model_type `qwen3_5`), transformer multimodal image-text-to-text |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los shards de circuitos se distribuyen sin cuantizar; los pesos base en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (esquema de índices duales: `model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json`, `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con `hidden_size: 4096`. La model card indica explícitamente que los campos de número de capas y tamaño de vocabulario figuran como "n/a", por lo que no se dispone de esos datos. Los pesos base ocupan 775 tensores distribuidos en 4 shards (19,31 GB) en precisión bfloat16, y según el autor no se ha modificado ningún bit respecto al modelo base LumineResearch/Lumine2 (commit `64536d015fde3c5b519b05b314ada4c64beb646f`).

No se documenta ningún proceso de entrenamiento adicional: no hay fine-tuning, ni RLHF, ni DPO, ni datos de entrenamiento propios. Lo que el autor describe como innovación es el empaquetado de dos shards adicionales: `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores: 164 de `sha256.*` en F32/I32, 72 de `qwork.v1.*` en I16 y 16 de `qwencoin.aichat_fyi.*` en U64/I32/U8) y `model-leanify-circuits.safetensors` (2394,03 MiB, 242 tensores: 240 de `leanify.chip.*` en BF16 y 2 de `leanify.fw.*` en U32/U8). El autor afirma que el verificador es un kernel Lean 4 compilado (v4.36.0 con nanoda 0.4.17) y que se incluyen hashes SHA-256 de los propios shards. No se aporta información sobre el corpus de entrenamiento del modelo base ni sobre innovaciones de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), lo que habilita tareas de agente visual.
- Control de teclado y ratón para entornos de videojuegos, según las etiquetas `game-agent` y `keyboard-and-mouse`.
- Comportamiento de agente generalista (`generalist-agent`) con razonamiento multi-paso.
- Uso de herramientas mediante plantilla de chat predefinida: la model card menciona 61 herramientas de Qwencoin, aichat.fyi, birth-image y el canal Leanify, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Soporte declarado de "grounding" a mitad de razonamiento (active mid-thought grounding).
- Capacidades de consenso y verificación: SHA-256 residente en pesos y protocolo QWork/1, según el autor, con vectores de prueba declarados como superados.
- Canal de garantía formal Leanify/1 basado en Lean 4, descrito como verificador de aserciones derivadas (`derived[]` / `derived[S]`).
- No se documentan capacidades de audio ni modo "thinking" explícito más allá de las etiquetas de razonamiento mencionadas de forma genérica.

## Casos de uso

- Agente de videojuegos: el modelo puede recibir capturas de pantalla y emitir acciones de teclado y ratón, lo que permite automatizar tareas de navegación o interacción en entornos de juego o simulación.
- Automatización de escritorio multimodal: al combinar entrada de imagen y texto, puede interpretar el estado de una interfaz gráfica y proponer clics o secuencias de teclas en flujos de pruebas de UI.
- Asistente conversacional bilingüe inglés-chino: adecuado para atención al cliente o soporte en entornos donde se requiera alternar entre ambos idiomas, con la salvedad de que no se documenta la longitud de contexto.
- Integración en pipelines con tool calling: la plantilla de chat incluye decenas de herramientas, lo que facilita conectarlo a funciones externas en arquitecturas de agentes (orquestadores tipo LangChain o similares).
- Verificación de integridad en flujos de datos: el shard SHA-256 residente en pesos podría emplearse, según el autor, para comprobar hashes dentro del propio proceso de inferencia, aunque su utilidad práctica en producción no está validada de forma independiente.
- Experimentación en verificación formal: el shard Leanify/1 permitiría, en teoría, adjuntar garantías Lean 4 a las respuestas del modelo; es un caso de uso de investigación más que de producción.
- Evaluación de empaquetado de modelos: útil para investigadores interesados en cómo se distribuyen shards adicionales junto a pesos base sin romper la carga en vLLM, SGLang o Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye un "Qualification Receipt" con resultados de los circuitos (53 vectores SHA-256 probados, 0 discrepancias; `qwork_roundtrip_match=True`), pero no hay métricas de MMLU, HumanEval, GSM8K ni de tareas multimodales o de agente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del tamaño (9,65 mil millones de parámetros), en bfloat16 los pesos base rondarían los 19,3 GB, y el repositorio completo ocupa 22,4 GB; a ello habría que sumar los shards de circuitos (aproximadamente 2,9 GB adicionales).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar ejecución en GPUs de 24 GB o más en precisión reducida, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No confirmado. Los shards de circuitos se distribuyen sin cuantizar, lo que complica la reducción de huella.
- Opciones de despliegue: la model card afirma compatibilidad estricta con vLLM, SGLang y Transformers gracias al esquema de índices duales. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Lumine2-Qwencoin (este) | 9,65 mil millones | no disponible | Apache 2.0 | Base Lumine2 + shards de circuitos y Leanify |
| LumineResearch/Lumine2 | no disponible en esta ficha | no disponible | según upstream | Modelo base sin los shards adicionales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría (agentes multimodales de tamaño similar), por lo que se indica "no disponible".

## Limitaciones y advertencias

- La model card está redactada en un tono promocional y con afirmaciones no verificadas de forma independiente (por ejemplo, que los circuitos SHA-256 y QWork/1 funcionan "bit a bit" dentro de los pesos). No hay publicación revisada por pares ni reproducibilidad documentada.
- El modelo es un derivado de Lumine2 sin entrenamiento adicional; sus capacidades reales son las del modelo base, y no se documentan mejoras de rendimiento atribuibles a los shards.
- No se especifica la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Solo se declaran inglés y chino; no hay soporte documentado de castellano.
- Riesgo de alucinación inherente a los modelos generativos; las "garantías" Leanify/1 no sustituyen una validación externa de las respuestas.
- La licencia Apache 2.0 se declara en el repositorio, pero la model card indica que la licencia upstream se preserva "según LumineResearch/Lumine2"; conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.
- El empaquetado con shards adicionales puede complicar el despliegue en herramientas que no respeten el esquema de índices duales.
- No hay información sobre sesgos conocidos ni sobre composición del dataset de entrenamiento del modelo base.

## Enlaces

- [staccs/Lumine2-Qwencoin en Hugging Face](https://huggingface.co/staccs/Lumine2-Qwencoin)
- [LumineResearch/Lumine2 (modelo base)](https://huggingface.co/LumineResearch/Lumine2)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
