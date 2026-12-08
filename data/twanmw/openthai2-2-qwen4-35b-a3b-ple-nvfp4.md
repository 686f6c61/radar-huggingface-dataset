# twanmw/OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4

## Resumen

OpenThai2.2-Qwen4-35b-a3b es un ajuste fino del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo OpenThai (iApp Technology en colaboración con AIEAT, la asociación tailandesa de empresas de inteligencia artificial). Su objetivo es corregir un problema concreto del modelo base: la aparición de caracteres de otros alfabetos (principalmente chino) y de palabras en inglés intercaladas dentro de respuestas en tailandés. Sobre 4.060 indicaciones en tailandés e inglés, el modelo original introducía caracteres ajenos al tailandés y al inglés en el 30% de las respuestas con el modo de razonamiento desactivado y en el 59% con él activado; esta versión reduce esas cifras al 0,15% y al 0,25% respectivamente.

La versión 2.2.1, publicada el 7 de diciembre de 2026, añade una corrección específica sobre las palabras en inglés que se colaban en mitad de frases tailandesas, reduciéndolas del 39% al 1,3% (modo sin razonamiento) y del 79% al 7% (modo con razonamiento). El modelo conserva la arquitectura, el tokenizador, la plantilla de chat, la torre de visión y la cabeza MTP del modelo base, por lo que se ejecuta con los mismos comandos y herramientas que Qwen4-35B-A3B. El repositorio corresponde a una cuantización NVFP4 (8 bits, formato compressed-tensors) del ajuste, con 46.583.032.467 parámetros reales en safetensors y un tamaño de 37,9 GB.

La relevancia de este modelo radica en que aborda un fallo de calidad lingüística muy específico del dominio tailandés mediante entrenamiento real (no solo mediante parcheo de la capa de salida), manteniendo el rendimiento del modelo original en benchmarks y ofreciendo pesos completos compatibles con vLLM, además de variantes GGUF, MLX y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con torre de visión y cabeza MTP; ajuste fino del base Qwen4-35B-A3B |
| Parametros totales | 46.583.032.467 (según safetensors del repo); el modelo base se describe como 35B |
| Parametros activos | 3B (según model card del base: "35B parameters, 3B activated") |
| Longitud de contexto | 1.000.000 tokens (modelo base); servido y probado a 65.536 tokens |
| Tipos de cuantizacion | NVFP4 (esta build, 8 bits, compressed-tensors); el proyecto publica además GGUF, MLX 4-bit y NVFP4; pesos completos en BF16 |
| Idiomas soportados | Tailandés (th) e inglés (en); escribe chino cuando se le solicita explícitamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (esta build NVFP4, 8 bits, compressed-tensors); el repo principal del autor ofrece BF16 safetensors en 33 shards (114 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos, torre de visión para entrada image-text-to-text y cabeza MTP (multi-token prediction). El ajuste fino no modifica la arquitectura, el tokenizador, la plantilla de chat, la torre de visión ni la cabeza MTP, de modo que es compatible con el mismo stack de inferencia que el modelo base. El entrenamiento consistió en una compuerta (gate) sobre 100.525 tokens de salida, seguida de un entrenamiento LoRA de rango 64 fusionado en los pesos; en la versión 2.2.1 se añadió además una edición de 90.954 filas de la capa de salida que reduce la probabilidad de palabras en inglés mientras se está generando tailandés. En total, 250 tensores difieren del modelo base.

Los datos de entrenamiento comprenden 60.084 conversaciones: 31.794 chats ordinarios respondidos por el propio modelo y conservados solo si superaban comprobaciones programáticas, 22.936 preguntas de conocimiento tailandés procedentes de los datos de entrenamiento de OpenThai 2.0, y 5.354 peticiones en otro idioma respondidas por el modelo original. El razonamiento está activado por defecto y puede desactivarse mediante `chat_template_kwargs={"enable_thinking": false}`. Existe una revisión `strict` en la que los tokens de otros alfabetos están desactivados por completo, de modo que el modelo no puede escribir otros sistemas de escritura en absoluto.

## Capacidades

- Generación de texto en tailandés e inglés con control explícito del idioma de salida y sin contaminación de caracteres de otros alfabetos (0,15% con razonamiento desactivado, 0,25% con razonamiento activado sobre 4.060 indicaciones).
- Modo de razonamiento (thinking) activado por defecto, desactivable por parámetro de plantilla de chat.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre de visión heredada del base.
- Escritura en chino cuando el usuario lo solicita expresamente (207 de 240 solicitudes en la revisión principal; 230 de 240 en la revisión v2.2.0).
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Capacidades de razonamiento multi-paso y uso como agente, heredadas del modelo base.
- Predicción multi-token (cabeza MTP) para decodificación especulativa en el stack de inferencia compatible.
- Contexto largo de hasta 1M tokens en el modelo base, probado a 65.536 tokens en el servicio.

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno con contexto largo (probado a 65.536 tokens) y evita mezclar caracteres chinos o palabras inglesas en las respuestas, un fallo frecuente del base que degrada la confianza del usuario final.
- Generación de contenido editorial en tailandés: redacción de artículos, resúmenes y respuestas de FAQ donde la pureza del idioma es un requisito de calidad medible (1,3% de respuestas con palabras inglesas intercaladas en modo sin razonamiento).
- Asistentes multimodales con imágenes: al conservar la torre de visión del base, puede procesar capturas, documentos escaneados o fotografías junto con instrucciones en tailandés o inglés, por ejemplo para extracción de datos de formularios.
- Pipelines de agentes con tool calling: integrable en flujos de razonamiento multi-paso donde el modelo invoca funciones externas y mantiene el idioma de la conversación, con la cabeza MTP disponible para acelerar la decodificación.
- Despliegue en producción con vLLM: la revisión principal incluye pesos completos compatibles con vLLM y esta build NVFP4 de 8 bits reduce el requisito de memoria, lo que facilita el servicio en GPUs con menos VRAM que un BF16 de 114 GB.
- Educación y tutoría en tailandés: respuestas de conocimiento tailandés entrenadas con 22.936 preguntas específicas del dataset de OpenThai 2.0, adecuadas para asistentes de estudio que deben responder en tailandés sin deriva idiomática.
- Procesamiento de documentación bilingüe tailandés-inglés: clasificación, resumen y extracción sobre corpus mixtos donde el modelo puede alternar entre ambos idiomas según se le indique, y reservar el chino solo a peticiones explícitas.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks estándar (MMLU, HumanEval, GSM8K) con puntuaciones absolutas. Sí reporta métricas de calidad lingüística y de velocidad sobre conjuntos de evaluación propios:

| Metrica | Modelo original | OpenThai 2.2.0 | OpenThai 2.2.1 (esta version) |
|---|---|---|---|
| Respuestas con caracteres ajenos a th/en, sin razonamiento (sobre 4.060) | 30% | no disponible | 0,15% |
| Respuestas con caracteres ajenos a th/en, con razonamiento | 59% | no disponible | 0,25% |
| Respuestas en tailandés con palabra inglesa intercalada, sin razonamiento | 39% | 22% | 1,3% |
| Respuestas en tailandés con palabra inglesa intercalada, con razonamiento | 79% | 63% | 7% |
| Respuestas con caracteres ajenos, comparativa Q4_K_M sin razonamiento (4.060) | no disponible | no disponible | 3 (frente a 249 de Wisp) |
| Respuestas tailandesas con palabra inglesa, Q4_K_M sin razonamiento | no disponible | no disponible | 1,2% (Wisp: 5,7%) |
| Respuestas tailandesas con palabra inglesa, Q4_K_M con razonamiento | no disponible | no disponible | 7,2% (Wisp: 12,2%) |
| Velocidad en H100 (tokens/s) | OpenThai 2.0: 50 | no disponible | 161 (3,2x) |
| Solicitudes en chino atendidas (de 240) | no disponible | 230 | 207 |
| Respuestas que se repiten hasta la longitud máxima (de 4.698) | no disponible | no disponible | 118 (Wisp: 63) |

La model card indica que ninguna puntuación de benchmark medida queda por debajo de la del original en más de dos veces su error estándar, salvo en indicaciones que exigen una respuesta completa en otro idioma.

## Requisitos de hardware

- Esta build NVFP4 de 8 bits ocupa 37,9 GB en el repositorio, por lo que la inferencia requiere al menos ~40 GB de VRAM para pesos, más overhead de contexto y caché KV.
- Los pesos completos BF16 del proyecto principal suman 114 GB en 33 shards, lo que exige múltiples GPUs de 80 GB (A100/H100) o una configuración con offload.
- GPU recomendadas: H100 (la model card reporta 161 tokens/s en una H100), A100 80 GB, y GPUs profesionales con 48 GB o más para la variante NVFP4.
- En GPU de consumo: la variante GGUF Q4_K_M (publicada en el repo del proyecto) es la opción práctica para GPUs de 24 GB como la RTX 4090; la build NVFP4 de este repo no cabe en 24 GB.
- Opciones de despliegue: vLLM (soporte explícito de pesos completos), llama.cpp (GGUF), MLX 4-bit para Mac, y transformers con compressed-tensors para esta build NVFP4.
- Latencia y throughput: 161 tokens/s en H100 según la model card, 3,2 veces la velocidad de OpenThai 2.0 (50 tokens/s) en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b (esta ficha) | 35B totales / 3B activos (46,58B en safetensors) | 1M (probado a 65.536) | Ajuste fino con LoRA + edición de capa de salida para pureza lingüística th/en | Apache 2.0 | HF: BF16, GGUF, MLX 4-bit, NVFP4; revisiones main, v2.2.0 y strict |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | MoE multimodal con torre de visión y cabeza MTP | Apache 2.0 (según base) | HF |
| Wisp de Centillex | no disponible | no disponible | Parche sin entrenamiento de la capa final; GGUF 4 bits; conserva caracteres chinos entre paréntesis | no disponible | GGUF 4 bits |
| OpenThai 2.0 | no disponible | no disponible | Generación anterior del equipo OpenThai | no disponible | HF |

Frente a Wisp, la model card reporta ventaja en contaminación de caracteres (3 respuestas de 4.060 frente a 249) y en palabras inglesas intercaladas (1,2% frente a 5,7% sin razonamiento; 7,2% frente a 12,2% con razonamiento), pero desventaja en respuestas que se repiten hasta la longitud máxima (118 frente a 63 de 4.698) y en solicitudes en chino atendidas (207 frente a 240 de 240).

## Limitaciones y advertencias

- El ajuste se centra en tailandés e inglés; el rendimiento en otros idiomas distintos del chino solicitado explícitamente no está documentado.
- La revisión `strict` desactiva por completo los tokens de otros alfabetos, lo que impide escribir en cualquier otro sistema de escritura, incluido el chino bajo petición.
- La model card reconoce un mayor número de respuestas que se repiten hasta la longitud máxima en comparación con Wisp (118 frente a 63 sobre 4.698), lo que puede requerir control de repetición en producción.
- En la revisión principal se atienden menos solicitudes en chino que en la v2.2.0 (207 frente a 230 de 240), por lo que si el caso de uso incluye chino frecuente conviene evaluar esa revisión.
- No se publican puntuaciones absolutas de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, solo comparativas relativas al modelo base y a Wisp.
- El modelo es un ajuste fino de un base con 35B parámetros totales; los riesgos de alucinación y sesgos del base no se eliminan con este entrenamiento y no se documentan evaluaciones específicas de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datasets de entrenamiento utilizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- Esta build concreta es una cuantización NVFP4 de 8 bits; puede presentar diferencias de calidad respecto a los pesos BF16 del proyecto principal.

## Enlaces

- Repositorio de esta build NVFP4: https://huggingface.co/twanmw/OpenThai2.2-Qwen4-35b-a3b-ple-nvfp4
- Repositorio principal del proyecto: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Variante GGUF: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-MLX-4bit
- Variante NVFP4 del proyecto: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recursos gráficos de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
