# Xylolabs/Qwen3-1.7B-MLX-6bit

## Resumen

Qwen3-1.7B-MLX-6bit es una cuantización de 6 bits del modelo Qwen3-1.7B de Alibaba Qwen, publicada por Xylolabs en formato MLX para su ejecución nativa en Apple Silicon. El modelo base es un transformer causal denso de 1.700 millones de parámetros (1.400 millones sin embeddings) con 28 capas, atención GQA (16 cabezas de consulta y 8 de clave-valor) y una ventana de contexto de 32.768 tokens.

La aportación de esta release no es el modelo en sí, sino la cuantización: Xylolabs publica métricas de divergencia KL frente a la referencia BF16, con valores de 0,0054 en WikiText-2 y un 96,82 % de acuerdo top-1, lo que sitúa esta variante de 6 bits muy cerca de la precisión completa con un tamaño de solo 1,50 GB. Es relevante para desarrolladores que despliegan modelos en Macs con memoria unificada y necesitan un equilibrio entre calidad y huella de memoria mejor que el de las cuantizaciones de 4 bits.

El modelo hereda las capacidades del Qwen3 original: conmutación entre modo de razonamiento (thinking) y modo directo, soporte de tool calling, agentes y más de 100 idiomas. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 1,7 mil millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun Qwen3); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer causal denso con 28 capas, normalización RMSNorm, activación SwiGLU y atención con grouped-query attention (16 cabezas de consulta, 8 de clave-valor). Incorpora un mecanismo de conmutación entre modo thinking y non-thinking dentro del mismo modelo, controlado mediante la plantilla de chat (parámetro `enable_thinking`). El entrenamiento del modelo original comprende fases de preentrenamiento y postentrenamiento con alineación de preferencias humanas; el número exacto de tokens de entrenamiento no está disponible en la información proporcionada.

Esta release concreta no reentrena el modelo: aplica cuantización de 6 bits sobre los pesos BF16 originales (commit `70d244cc86cc`) y los empaqueta en el formato de MLX. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL de 0,005406 en WikiText-2, 0,006347 en el conjunto de chat y 0,005015 en held-out, con acuerdos top-1 del 96,82 %, 96,69 % y 95,92 % respectivamente. La verificación de respuesta ("answer check") es de 6 sobre 7. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación a preferencias humanas.
- Razonamiento complejo en modo thinking (matemáticas, lógica, código) y respuestas directas en modo non-thinking, conmutables en el mismo modelo.
- Generación y comprensión de código, con soporte para tareas de programación.
- Tool calling y function calling para integración con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, tanto en modo thinking como directo.
- Soporte multilingüe de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Etiquetas think para delimitar el razonamiento interno; el contenido de razonamiento puede separarse de la respuesta final.
- No dispone de visión ni audio (modelo exclusivamente de texto).

## Casos de uso

- **Asistente local en Mac**: ejecución con `mlx_lm.generate` sobre Apple Silicon aprovechando la memoria unificada; los 1,50 GB de pesos permiten mantener el modelo residente junto a otras aplicaciones sin presión de memoria significativa.
- **Atención al cliente automatizada**: conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para hilos largos con historial e instrucciones de sistema extensas, en modo non-thinking para minimizar latencia.
- **Generación de código en pipelines locales**: integración en herramientas de desarrollo sobre macOS para autocompletado y refactorización, con tool calling para consultar APIs o ejecutar comandos de forma controlada.
- **Agentes de automatización**: orquestación de tareas multi-paso con llamadas a herramientas en modo thinking cuando la tarea requiere planificación, y en modo directo cuando prima la velocidad.
- **Procesamiento de documentos largos en local**: resumen y extracción de información de documentos de hasta decenas de miles de tokens sin enviar datos a la nube, relevante por privacidad.
- **Traducción y asistencia multilingüe**: traducción entre idiomas europeos y asiáticos aprovechando el soporte de más de 100 idiomas del modelo base.
- **Prototipado e investigación**: evaluación de estrategias de prompting y agentes con un modelo pequeño y de licencia permisiva antes de escalar a variantes mayores de la familia Qwen3.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 1,50 GB | 0,005406 | 96,82 % | 0,006347 | 96,69 % | 0,005015 | 95,92 % | 6/7 |
| MLX 8-bit | 1,83 GB | 0,003834 | 97,25 % | 0,004314 | 97,22 % | 0,004460 | 96,55 % | no disponible |
| MLX 4-bit | 0,99 GB | 0,096942 | 86,67 % | 0,104359 | 87,96 % | 0,095403 | 85,04 % | no disponible |

La comparación muestra que el salto de 4 a 6 bits reduce la divergencia KL en más de un orden de magnitud a cambio de 0,51 GB adicionales, mientras que pasar de 6 a 8 bits aporta una mejora marginal. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta release cuantizada.

## Requisitos de hardware

- **VRAM/memoria**: aproximadamente 1,5 GB solo para los pesos en 6 bits; con caché KV y overhead del runtime, prever entre 2 y 3 GB para contexto moderado y más si se agotan los 32.768 tokens.
- **Hardware objetivo**: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPU NVIDIA.
- **Consumer GPU**: no aplica en su formato MLX; para GPUs NVIDIA sería necesario reconvertir o usar la versión original en transformers/GGUF.
- **Despliegue**: `mlx_lm.generate` o `mlx_lm.server` de la librería MLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI en este formato.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Qwen3-1.7B-MLX-6bit | 1,7 B | 32.768 | MLX safetensors | Apache 2.0 | 1,50 GB, KL 0,0054 |
| Xylolabs Qwen3-1.7B-MLX-8bit | 1,7 B | 32.768 | MLX safetensors | Apache 2.0 | 1,83 GB, KL 0,0038 |
| Xylolabs Qwen3-1.7B-MLX-4bit | 1,7 B | 32.768 | MLX safetensors | Apache 2.0 | 0,99 GB, KL 0,0969 |
| Qwen/Qwen3-1.7B (BF16) | 1,7 B | 32.768 | safetensors | Apache 2.0 | Referencia sin cuantizar |

La comparación natural es entre las variantes de cuantización del mismo modelo base: la de 6 bits ofrece el mejor compromiso calidad/tamaño de las tres publicadas por el autor. Frente a modelos de tamaño similar de otras familias (Llama 3.2 1B, Gemma 3 1B), no se dispone de comparaciones directas en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: hereda los sesgos del corpus de entrenamiento de Qwen3; no se documentan evaluaciones de sesgo específicas para esta cuantización.
- **Alucinación**: como todo modelo de 1,7 B, tiene mayor propensión a inventar hechos que modelos mayores; conviene verificar salidas en dominios factuales.
- **Repeticiones**: la model card original advierte de repeticiones interminables en algunos casos y recomienda `presence_penalty` de 1,5 y parámetros de muestreo adecuados.
- **Cuantización**: la pérdida de fidelidad es medible (KL 0,0054, top-1 96,82 %); para tareas sensibles a la precisión numérica o al razonamiento fino, valorar la variante de 8 bits.
- **Compatibilidad**: el formato MLX solo funciona en Apple Silicon con la librería `mlx`; no es portable a otros runtimes sin conversión.
- **Contexto**: aunque soporta 32.768 tokens, el rendimiento en contextos muy largos con un modelo de 1,7 B puede degradarse; no hay datos publicados al respecto.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3 por si hubiera condiciones adicionales de atribución.
- **Idiomas**: el soporte de más de 100 idiomas es una afirmación del modelo base; la calidad por idioma no está verificada para esta cuantización.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-6bit)
- [Modelo base Qwen/Qwen3-1.7B](https://huggingface.co/Qwen/Qwen3-1.7B)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-8bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3-1.7B-MLX-4bit)
- [Blog de Qwen3](https://qwenlm.github.io/blog/qwen3/)
- [Repositorio GitHub de Qwen3](https://github.com/QwenLM/Qwen3)
- [Documentación de Qwen](https://qwen.readthedocs.io/en/latest/)
- [Qwen Chat](https://chat.qwen.ai/)
- [Repositorio de Xylolabs (tensix-bfp-gptq)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Paper de Qwen3 (arXiv:2505.09388)](https://arxiv.org/abs/2505.09388)
