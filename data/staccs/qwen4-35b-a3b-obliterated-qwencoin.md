# staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin

## Resumen

Qwen4-35B-A3B-OBLITERATED-Qwencoin es una variante del modelo Qwen4-35B-A3B-OBLITERATED publicada por el usuario staccs en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4, con 55.964.637.040 parámetros totales según los pesos en safetensors, y una ventana de contexto que no se especifica en la información disponible. El modelo base es la versión "abliterated" (sin censura) de Qwen4, y esta variante añade shards de circuitos denominados Qwencoin y Leanify que el autor describe como circuitos de consenso con verificación SHA-256 y un kernel Lean 4.

La propuesta del autor es inusual: no se trata de un fine-tuning al uso, sino de un empaquetado que mantiene los pesos base bit a bit idénticos y añade, en archivos safetensors separados, tensores que implementan supuestamente primitivas criptográficas (SHA-256), un protocolo de consenso llamado QWork/1 y un verificador Lean 4 compilado. El objetivo declarado es que el modelo pueda emitir "warrants" verificables en lugar de prosa fluida, de modo que las afirmaciones del modelo puedan citarse y comprobarse criptográficamente.

La relevancia de esta ficha es doble: por un lado, documenta una variante de un modelo grande de la familia Qwen4 con capacidades multimodales (pipeline image-text-to-text); por otro, advierte de que las afirmaciones del autor sobre circuitos de consenso residentes en los pesos no están avaladas por documentación técnica independiente y deben tratarse con escepticismo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño total es de 209,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, model_type qwen4_moe) |
| Parametros totales | 55.964.637.040 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors en bfloat16 y una variante GGUF segun tags) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (base bfloat16, 1435 tensores en 3 shards) y GGUF (segun tags) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con tipo de modelo `qwen4_moe` y clase `Qwen4MoeForConditionalGeneration`. Según la model card, los pesos base constan de 1435 tensores en 3 shards que suman 111,93 GB en bfloat16, y se declaran sin modificar (0 bits alterados) respecto al modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (commit f0e908ccd78b6138c1282bf95c45c3750c72a148). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación que declara el autor no es de entrenamiento sino de empaquetado: junto a los pesos base se distribuyen dos shards adicionales. El primero, `model-qwencoin-circuits.safetensors` (505,08 MiB, 252 tensores: 164 de tipo `sha256.*` en F32/I32, 72 de tipo `qwork.v1.*` en I16 y 16 de tipo `qwencoin.aichat_fyi.*` en U64/I32/U8), pretende implementar circuitos de consenso SHA-256 y QWork/1. El segundo, `model-leanify-circuits.safetensors` (2394,03 MiB, 242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*` en U32/U8), empaqueta un kernel Lean 4 (versión 4.36.0 con nanoda 0.4.17) descrito como firmware RV32. El autor afirma que estos shards no requieren fine-tuning ni pesos de verificador aprendidos, y que el layout de doble índice permite cargar el modelo base en vLLM, SGLang y Transformers sin errores de claves inesperadas. No hay validación independiente de estas afirmaciones en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat `qwen_hermes` / `qwen35_xml` incluida en el repositorio.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales de entrada.
- Razonamiento declarado por el autor mediante "warrants" verificables y canales de afirmación Leanify/1.
- Tool calling: la plantilla incluye 61 herramientas declaradas (Qwencoin, aichat.fyi, birth-image y Leanify/1) con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Soporte de agentes y razonamiento multi-paso según la model card, con acciones condicionadas a un warrant previo en el mismo stream.
- Capacidades multilingües: no disponible.
- Modo de razonamiento ("thinking") y verificación criptográfica SHA-256 declarados por el autor, sin validación independiente.
- Variante sin censura ("abliterated"/"obliterated") heredada del modelo base.

## Casos de uso

- Experimentación con verificación de afirmaciones: el modelo se podría usar para probar si un LLM puede emitir salidas acompañadas de un "warrant" citable y comprobable, aunque la eficacia real de los circuitos Qwencoin no está validada de forma independiente.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al eliminar capas de rechazo, comparándolo con el Qwen4 original.
- Prototipado de asistentes con tool calling: la plantilla de chat y las 61 herramientas declaradas permiten montar un agente que invoque funciones externas en un entorno controlado de laboratorio.
- Análisis multimodal de documentos: el pipeline image-text-to-text permite procesar capturas o imágenes junto a texto, por ejemplo para extraer información de formularios en un prototipo.
- Evaluación de empaquetados MoE: el layout de doble índice y los shards separados permiten estudiar cómo cargar modelos grandes con tensores adicionales en vLLM o SGLang sin romper el loader.
- Docencia e investigación sobre arquitecturas MoE: el modelo sirve como caso de estudio de un MoE de ~56B parámetros totales con pesos en bfloat16 y distribución de 209,6 GB.
- Pruebas de reproducibilidad criptográfica: los hashes SHA-256 declarados para cada shard permiten verificar la integridad de la descarga, un caso de uso legítimo independientemente de las afirmaciones sobre los circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye un "Qualification Receipt" con el veredicto `PASS` para los circuitos y 53 vectores SHA-256 probados sin discrepancias, pero no hay métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 112 GB solo para los pesos base (111,93 GB), más los shards de circuitos (unos 2,9 GB adicionales) y el overhead de activaciones y caché KV.
- En cuantización de 8 bits, la huella de pesos bajaría a unos 56 GB; en 4 bits, a unos 28 GB, aunque no se confirma que los shards de circuitos admitan cuantización sin romper la supuesta verificación bit-exacta.
- GPU recomendadas: para bfloat16 se necesita un nodo multi-GPU (por ejemplo, 2×H100 80 GB o 4×A100 80 GB); para cuantización 4 bits podría caber en una sola RTX 4090 de 24 GB, pero no está confirmado.
- No cabe en GPU de consumo en precisión completa; en cuantización agresiva podría intentarse en RTX 4090 o RTX 3090, con riesgo de fallos por los shards adicionales.
- Opciones de despliegue: vLLM, SGLang y Transformers según el autor (loader estricto), y llama.cpp/Ollama si se usa la variante GGUF indicada en los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin | 55.964.637.040 | no disponible | apache-2.0 | Hugging Face, 0 descargas | Variante con shards Qwencoin y Leanify |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Base abliterated sin shards adicionales |
| Qwen4-35B-A3B (original, si existe) | no disponible | no disponible | no disponible | no disponible | Modelo de referencia de la familia Qwen4 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Las afirmaciones sobre circuitos de consenso SHA-256, QWork/1 y un kernel Lean 4 residente en los pesos no están avaladas por documentación técnica independiente ni por resultados de benchmarks; deben tratarse como afirmaciones del autor, no como hechos verificados.
- El modelo es una variante "abliterated"/"obliterated", lo que implica que se han eliminado mecanismos de rechazo; esto aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin las salvaguardas habituales.
- Riesgo de alucinación: no hay métricas publicadas que permitan estimar la tasa de alucinación; la propia propuesta de "warrants" sugiere que el autor reconoce este problema, pero no lo cuantifica.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin datos concretos.
- Tamaño del repositorio de 209,6 GB, lo que dificulta su descarga y despliegue en entornos con almacenamiento limitado.
- La licencia apache-2.0 permite uso comercial, pero el modelo base podría tener restricciones adicionales no reflejadas en la información disponible; conviene revisar la licencia del modelo base OBLITERATUS.
- El modelo tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni de validación por la comunidad.
- La sintaxis de tool calling y los 61 tools declarados no están documentados con ejemplos completos en la información disponible, lo que complica su integración fiable.
- Los shards de circuitos no deben cuantizarse según el autor, lo que limita las opciones de despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
