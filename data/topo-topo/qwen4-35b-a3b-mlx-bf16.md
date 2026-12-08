# ToPo-ToPo/Qwen4-35B-A3B-mlx-bf16

## Resumen

Qwen4-35B-A3B-mlx-bf16 es una conversión no cuantizada (bf16) del modelo multimodal Qwen/Qwen4-35B-A3B, empaquetada en formato MLX para su ejecución nativa en Apple Silicon mediante la librería mlx-vlm. La conversión la firma el usuario ToPo-ToPo y mantiene intacta la torre de visión del modelo original, de modo que conserva la capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text). El modelo base, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, según la nomenclatura del identificador.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de Apple sin depender de CUDA, algo poco habitual en el ecosistema. El precio a pagar es el espacio en disco y la memoria: los pesos en bf16 ocupan aproximadamente 104 GB, por lo que se requiere un Mac con unos 128 GB de memoria unificada o más. Para equipos con menos RAM, el autor publica variantes cuantizadas de 8 bits (56 GB) y 4 bits (31 GB).

El recuento real de parámetros en los ficheros safetensors es de 55.964.637.075, superior al nominal de 35B, lo que sugiere que ese total incluye la torre de visión y posiblemente otros componentes además de los expertos del MoE. La conversión se generó con mlx-vlm 0.8.3 y mlx 0.32.5, y excluye los pesos de predicción multi-token (MTP) del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal con torre de visión (identificador `qwen4_moe`) |
| Parametros totales | 55.964.637.075 (recuento real en safetensors); nominal 35B-A3B segun el modelo base |
| Parametros activos | Aproximadamente 3B por token (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar (esta version); variantes 8 bits y 4 bits (e4o8) publicadas por el mismo autor |
| Idiomas soportados | no disponible de forma oficial; validado por el autor en japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm >= 0.8.3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que activa en torno a 3.000 millones de parámetros por token sobre un total nominal de 35.000 millones, e incorpora una torre de visión para el procesamiento conjunto de imagen y texto. Esta conversión conserva la arquitectura completa, incluida la torre de visión, y transforma los pesos al formato MLX en precisión bfloat16 sin cuantización. Los pesos de predicción multi-token (MTP) del modelo original no se incluyen en esta conversión.

En cuanto al entrenamiento, no se dispone de información detallada en la documentación proporcionada sobre el número de tokens, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo base. La model card de la conversión se centra en el proceso de conversión y validación, no en el entrenamiento. Un detalle técnico relevante es que el tokenizador original (`tokenization_qwen4.py`) es código personalizado que requiere `trust_remote_code`, `tiktoken` y `xgrammar`; esta conversión sustituye ese tokenizador por el tokenizador estándar de Hugging Face y la plantilla de chat Jinja que el modelo original incluye en `tokenizer-compat/`, con el mismo vocabulario, de modo que el modelo carga sin `trust_remote_code`.

## Capacidades

- Generación de texto conversacional en múltiples turnos.
- Procesamiento de imágenes y texto combinados (image-text-to-text), validado por el autor con una imagen sintética que el modelo describió correctamente.
- Razonamiento con modo de pensamiento (thinking) activable y desactivable.
- Llamada a herramientas (tool calling / function calling), validada en japones e ingles.
- Generación de texto en japones e ingles, con soporte de otros idiomas no confirmado oficialmente.
- Capacidades de agente y razonamiento multi-paso, implícitas en el soporte de tool calling y modo thinking.
- Arquitectura MoE que activa solo una fracción de los parámetros por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.

## Casos de uso

- Asistente conversacional multimodal en local para Mac: el modelo puede mantener conversaciones multi-turno recibiendo imágenes y texto, aprovechando la torre de visión conservada y la ejecución nativa en Apple Silicon mediante mlx-vlm.
- Automatización de atención al cliente con soporte de imágenes: un usuario puede enviar una captura de pantalla o una foto de un producto y el modelo la describe y responde en el mismo hilo, con tool calling para consultar sistemas internos.
- Agente de escritorio con acceso a herramientas: el modelo puede orquestar llamadas a funciones (por ejemplo, consultar una base de datos o ejecutar una búsqueda) en flujos multi-paso, con el modo thinking activado para tareas que requieren planificación.
- Procesamiento de documentos escaneados o capturas: al aceptar entrada de imagen, puede extraer y describir contenido visual, útil para triaje de tickets o clasificación de imágenes en pipelines locales.
- Desarrollo y prototipado en Apple Silicon: investigadores que trabajan en Mac pueden evaluar un MoE multimodal de gran tamaño sin infraestructura CUDA, usando la variante bf16 para máxima fidelidad o las variantes 4/8 bits para equipos con menos memoria.
- Generación de texto en japones e ingles: el autor valida ambos idiomas, incluido tool calling, por lo que es adecuado para asistentes bilingües en esos idiomas.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de las tres variantes (4 bits, 8 bits, bf16), lo que permite estudiar el impacto de la cuantización en calidad y velocidad sobre el mismo modelo.

## Benchmarks y rendimiento

La model card incluye una evaluación interna del autor sobre las tres conversiones (4 bits, 8 bits, bf16), ejecutada en un Mac con Apple Silicon mediante `mlx_vlm.server`, con 3 muestras por caso: 34 pruebas cortas en japones/ingles y 20 escenarios de tool calling por idioma. Cada celda de tool calling equivale a 60 respuestas.

| Metrica | 4 bits (e4o8) | 8 bits | bf16 |
|---|---|---|---|
| Tamano en disco | 31 GB | 56 GB | 104 GB |
| Precision en pruebas (thinking off) | 92,8% | 91,3% | 95,7% |
| Tool calling en japones, thinking off | 91,7% | 98,3% | 100% |
| Tool calling en ingles, thinking off | 90,0% | 93,3% | 91,7% |
| Tool calling en japones, thinking on | 96,7% | 96,7% | 96,7% |
| Tool calling en ingles, thinking on | 100% | 96,7% | 96,7% |
| Prosa japonesa con otros idiomas mezclados (thinking off, temperatura 0,7) | 27/32 | 28/32 | 27/32 |
| Velocidad de generacion (mediana, respuestas de mas de 500 tokens) | 56,8 tok/s | 53,4 tok/s | 45,8 tok/s |

El autor advierte que la suite es pequeña y no cubre tareas agénticas largas. La mezcla de palabras en ingles y caracteres chinos en prosa japonesa aparece en la misma proporción en bf16, por lo que se atribuye al modelo base y no a la cuantización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: la variante bf16 ocupa unos 104 GB en disco y necesita un Mac con aproximadamente 128 GB de memoria unificada o más. La variante 8 bits ocupa 56 GB y la de 4 bits 31 GB, con requisitos de memoria proporcionalmente menores.
- GPU recomendadas: hardware Apple Silicon (M-series) con memoria unificada suficiente; no está pensada para GPU NVIDIA, ya que el formato es MLX. No se especifican modelos concretos de chip en la información disponible.
- Cabe en GPU de consumo: no en el sentido habitual de GPU dedicada; en Apple Silicon, solo los equipos con 128 GB o más de memoria unificada pueden ejecutar la variante bf16. Las variantes cuantizadas amplían el rango de equipos compatibles.
- Opciones de despliegue: mlx-vlm (requiere versión >= 0.8.3, la primera con soporte `qwen4_moe`), con servidor mediante `mlx_vlm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: mediana de 45,8 tok/s en bf16, 53,4 tok/s en 8 bits y 56,8 tok/s en 4 bits, medidas sobre respuestas de más de 500 tokens en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToPo-ToPo/Qwen4-35B-A3B-mlx-bf16 (esta ficha) | 55.964.637.075 reales; nominal 35B-A3B | no disponible | MLX safetensors bf16 | Apache 2.0 | Hugging Face |
| ToPo-ToPo/Qwen4-35B-A3B-mlx-8bit | mismo modelo base | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face |
| ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit | mismo modelo base | no disponible | MLX safetensors 4 bits (e4o8) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B nominal | no disponible | safetensors (Hugging Face) | Apache 2.0 | Hugging Face |

Las tres conversiones comparten el mismo modelo base y se diferencian en precisión, tamaño en disco y velocidad. No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal en formato MLX) en la documentación proporcionada.

## Limitaciones y advertencias

- La variante bf16 exige un Mac con unos 128 GB de memoria unificada; en equipos con menos RAM hay que recurrir a las variantes 8 o 4 bits.
- El autor reconoce que la mezcla de palabras en ingles y caracteres chinos en prosa japonesa ocurre también en bf16, por lo que es un defecto del modelo base, no de la cuantización; conviene revisar la salida en produccion para japones.
- La suite de evaluación es pequeña (34 pruebas y 20 escenarios por idioma) y no cubre tareas agénticas largas, por lo que las cifras de tool calling no garantizan comportamiento en flujos complejos.
- No se incluyen los pesos de predicción multi-token (MTP) del modelo original, lo que puede afectar a técnicas de decodificación especulativa.
- El tokenizador se ha sustituido por el estándar de Hugging Face con el mismo vocabulario; aunque el autor lo valida, conviene verificar la paridad exacta con el tokenizador original en casos límite.
- No hay información oficial sobre idiomas soportados más allá de japones e ingles, ni sobre longitud de contexto, sesgos conocidos o tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de los datos de entrenamiento, no detalladas aquí.
- El modelo está pensado exclusivamente para el ecosistema MLX/Apple Silicon; no es directamente desplegable en infraestructura CUDA sin otra conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4 bits: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-4bit
- Variante 8 bits: https://huggingface.co/ToPo-ToPo/Qwen4-35B-A3B-mlx-8bit
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Discusion sobre mezcla de idiomas: https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/45
- Issue sobre mezcla de idiomas: https://github.com/QwenLM/Qwen4/issues/15
