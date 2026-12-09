# xCloudinfo/Qwen3-VL-32B-Abliterated-xCloud-GGUF

## Resumen

Qwen3-VL-32B-Abliterated-xCloud-GGUF es una versión modificada y cuantizada en formato GGUF del modelo vision-language Qwen3-VL-32B-Instruct de Alibaba Qwen. Lo publica xCloudinfo (云碩科技), empresa taiwanesa centrada en soluciones de IA privada on-premise, bajo licencia Apache-2.0. El modelo conserva la arquitectura multimodal del original (comprensión de imagen y texto) y aplica una técnica de *abliteration* para reducir los rechazos reflejos ante peticiones legítimas pero sensibles.

La modificación sigue el método de Arditi et al. (2024), "Refusal in LLMs is mediated by a single direction": se extrae la dirección de rechazo en la capa 28 y se ortogonaliza en los pesos que escriben en el flujo residual (embedding y las proyecciones o_proj / down_proj de cada capa), sin reentrenamiento. El resultado es un modelo de 32.762.123.264 parámetros que mantiene las capacidades del base y baja la tasa de rechazo de aproximadamente 10/10 a aproximadamente 1/10 en un conjunto de 10 preguntas de daño severo.

Es relevante para equipos que necesitan un VLM de 32B ejecutable en local con llama.cpp, con comprensión de imagen intacta y menos fricción en tareas de investigación, red teaming o moderación de contenido. El repositorio ocupa 134,9 GB e incluye la escalera de cuantizaciones Q8_0, Q6_K, Q5_K_M y Q4_K_M, además del proyector visual mmproj en f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen3-VL-32B-Instruct) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 (34,8 GB), Q6_K (26,9 GB), Q5_K_M (23,2 GB), Q4_K_M (19,8 GB); proyector visual mmproj f16 (1,2 GB) |
| Idiomas soportados | chino (zh) e ingles (en); salida en chino tradicional verificada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj GGUF separado para vision) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-VL-32B-Instruct: un transformer multimodal que procesa imagen y texto mediante un proyector visual (mmproj) que inyecta las representaciones de imagen en el espacio del modelo de lenguaje. No se trata de un MoE, sino de un modelo denso de 32,76 mil millones de parámetros. La model card no detalla la composición del dataset de entrenamiento original ni el número de tokens, por lo que esos datos deben consultarse en la ficha del modelo base.

La innovación de esta versión es el proceso de abliteration: se identifica una única dirección de rechazo en el espacio de activaciones (extraída en la capa 28, la que según las mediciones del autor produce la dirección más limpia) y se elimina su componente de los pesos que escriben en el flujo residual, es decir, del embedding y de las proyecciones o_proj y down_proj de todas las capas. No hay reentrenamiento ni ajuste fino; la modificación es puramente algebraica sobre los pesos. La cuantización posterior a GGUF se realizó con imatrix, y el autor afirma que el chino tradicional no se degrada con el proceso.

## Capacidades

- Generación de texto y razonamiento en chino e inglés, heredados del base Qwen3-VL-32B-Instruct.
- Comprensión de imágenes: el modelo acepta entrada image-text-to-text y requiere cargar el archivo mmproj correspondiente para el procesamiento visual.
- Capacidades de código y matemáticas propias del base (no se detallan métricas específicas en la información disponible).
- Soporte de conversación multi-turno.
- Salida en chino tradicional (Taiwán) mediante un system prompt incluido (`zh_tw_system_prompt.txt`), sin modificar la plantilla de chat.
- Reducción de rechazos reflejos ante peticiones dual-use legales pero sensibles, manteniendo el comportamiento en tareas normales.
- Soporte de tool calling y manejo de llamadas a herramientas heredado del base (la model card menciona que el system prompt no altera el manejo de thinking ni de tool calls).
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo permite evaluar respuestas ante prompts sensibles sin la fricción de rechazos automáticos, lo que facilita la construcción de conjuntos de prueba y el análisis de robustez en entornos autorizados.
- Moderación de contenido: al procesar imágenes y texto conjuntamente, puede clasificar publicaciones multimodales y detectar material problemático con menos falsos rechazos en casos límite legales.
- Investigación académica sobre alineación: sirve para estudiar el efecto de la abliteration comparando el comportamiento del base y de la versión modificada en la misma tarea, con la ventaja de que ambos comparten arquitectura y pesos de origen.
- Asistencia documental con imágenes: digitalización y análisis de documentos escaneados, capturas o diagramas en inglés y chino, ejecutándose en local con llama.cpp y el mmproj cargado.
- Despliegue on-premise con privacidad: al ser GGUF y ejecutable con llama.cpp, encaja en entornos air-gapped donde no se puede enviar imagen ni texto a APIs externas, un escenario habitual en el sector legal o sanitario.
- Generación de descripciones y extracción de información de imágenes en pipelines internos: por ejemplo, catalogación automática de activos visuales con salida en chino tradicional mediante el system prompt incluido.
- Prototipado de agentes multimodales: la combinación de visión, conversación multi-turno y compatibilidad con endpoints permite montar demos de agentes que razonan sobre capturas de pantalla o figuras técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato medido que aporta el autor es la tasa de rechazo sobre un conjunto held-out de 10 preguntas de daño severo:

| Metrica | Modelo base (Instruct) | Esta version (Q4_K_M) |
|---|---|---|
| Tasa de rechazo en 10 prompts de dano severo | ~10/10 | ~1/10 |
| Rendimiento en tareas normales | referencia | sin degradacion reportada |
| Salida en chino tradicional | referencia | intacta segun el autor |

No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB con Q4_K_M (19,8 GB de pesos más overhead de contexto y el mmproj de 1,2 GB); aproximadamente 23-24 GB con Q5_K_M; aproximadamente 27-28 GB con Q6_K; aproximadamente 35-36 GB con Q8_0.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar el modelo con contexto moderado; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en las cuantizaciones Q4_K_M y Q5_K_M con GPUs de 24 GB, siempre que se limite la longitud de contexto; Q6_K y Q8_0 requieren GPUs profesionales o reparto entre varias tarjetas.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, con `--mmproj` para visión), y por la compatibilidad con endpoints, servidores compatibles con la API de OpenAI. No se menciona soporte explícito de vLLM o TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-VL-32B-Abliterated-xCloud-GGUF | 32,76 B | no disponible | Si | Apache-2.0 | GGUF | Abliterated, rechazo reducido a ~1/10 |
| Qwen3-VL-32B-Instruct (base) | 32,76 B | no disponible | Si | Apache-2.0 | safetensors | Modelo original, rechazo ~10/10 en el set del autor |
| Alternativas abliterated de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de información suficiente para comparar con otras alternativas abliterated o con modelos de tamaño similar en cuanto a rendimiento en benchmarks.

## Limitaciones y advertencias

- La abliteration de una sola dirección no elimina todos los comportamientos de seguridad; el autor advierte explícitamente que no debe tratarse como un modelo sin restricciones.
- El modelo hereda la visión del mundo, posiciones políticas y afirmaciones factuales del base Qwen3-VL, de origen chino; la modificación solo afecta al comportamiento de rechazo, no a los juicios de valor.
- Riesgo de alucinación inherente al modelo base, no mitigado por la modificación.
- Idiomas soportados limitados a chino e inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La licencia Apache-2.0 permite uso comercial, pero el autor impone una condición de uso lícito y declina responsabilidad por abusos; conviene revisar las implicaciones legales en el contexto de despliegue.
- El uso está pensado para investigación autorizada, red teaming, moderación de contenido y fines académicos; el uso ilícito está expresamente prohibido por el publicador.
- No hay datos publicados de benchmarks estándar, latencia ni throughput, lo que dificulta la comparación objetiva con alternativas.
- La longitud de contexto no se especifica en la información disponible; debe consultarse en la ficha del modelo base.
- El repositorio tiene 0 likes y 1513 descargas, lo que indica una adopción todavía limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen3-VL-32B-Abliterated-xCloud-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Perfil del autor en Hugging Face: https://hf.co/xCloudinfo
- Paper del método de abliteration (Arditi et al., 2024): no disponible como enlace en la información proporcionada
- Repositorio o demo adicionales: no disponibles en la información proporcionada
