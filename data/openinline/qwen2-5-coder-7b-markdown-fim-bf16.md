# OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16

## Resumen

OpenInline Markdown FIM 7B BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-7B de Alibaba, desarrollado por OpenInline para una tarea muy concreta: la inserción de texto breve (fill-in-the-middle) en documentos Markdown en inglés, entre ellos documentación técnica, notas y reportes. El modelo no es un asistente conversacional general, sino un motor especializado en completar huecos delimitados por las etiquetas FIM (`fim_prefix`, `fim_suffix`, `fim_middle`), pensado para integrarse en editores como VS Code mediante la extensión OpenInline.

La arquitectura subyacente es la de Qwen2.5-Coder-7B, un transformer decoder-only de 7.615.616.512 parámetros en precisión BF16 (aproximadamente 15,23 GB de pesos), con la ventana de contexto propia del modelo base. El checkpoint publicado es la fusión en FP32 del adaptador LoRA de OpenInline, redondeada posteriormente a BF16, y sirve como padre para las variantes cuantizadas (GGUF, MLX-8bit, MLX-4bit).

Su relevancia actual radica en que demuestra un caso de uso muy especializado (autocompletado inline en Markdown) con evaluación propia y honesta sobre sus límites: el autor documenta tasas de acierto, ofertas no soportadas y paradas parciales en un conjunto de 600 prompts, lo que permite evaluar el modelo con expectativas realistas antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-Coder-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF, MLX-8bit y MLX-4bit disponibles como builds derivados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only denso de 7.615.616.512 parámetros. Sobre esa base, OpenInline entrenó un adaptador LoRA orientado a fill-in-the-middle en Markdown, con tres conjuntos de datos propios: `OpenInline/OpenInline-FIM`, `OpenInline/Markdown-Decisions` y `OpenInline/Markdown-Practice`. El checkpoint publicado fusiona el adaptador en FP32 y luego redondea a BF16, de modo que puede servirse directamente con Transformers sin cargar el LoRA por separado.

El procedimiento de inferencia esperado es el formato FIM crudo: el prompt se construye con las etiquetas `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, y se recomienda decodificación greedy con un límite de 24 tokens nuevos. El autor advierte explícitamente de que no se debe activar el formato de chat. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicó RLHF o DPO; esa información no está disponible.

Como innovación técnica destacable, el autor señala un compromiso de diseño entre "rehearsal dose" y abstención: una dosis mayor de repetición redujo las sugerencias no soportadas, pero tendió a dejar bloques de código sin cerrar. La versión v0.2.0 prioriza la escritura cotidiana y el formato Markdown frente a una abstención más agresiva.

## Capacidades

- Generación de texto breve en inglés para inserción inline en documentos Markdown (fill-in-the-middle).
- Completado de campos concretos (números, rutas, nombres, fechas) cuando hay evidencia a ambos lados del cursor.
- Sugerencia de formato Markdown: tablas, bloques de código, listas, separadores e indentación.
- Detección de correcciones: el modelo puede respetar una corrección situada después del cursor (22 de 24 casos en la evaluación del autor).
- Parada controlada: capacidad de detener la generación de forma intacta o parcial (11/12 y 22/48 respectivamente en la evaluación).
- No soporta tool calling ni function calling de forma documentada.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües limitadas al inglés; otros idiomas quedaron fuera de la evaluación.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión o audio.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se sirve en un endpoint local compatible con `/v1/completions` y la extensión OpenInline lo invoca con prompts FIM crudos para sugerir inserciones que el usuario acepta con Tab. Es adecuado porque el entrenamiento está específicamente orientado a esa tarea y el autor proporciona el contrato de API.
- Edición de documentación técnica en Markdown: al escribir guías o READMEs, el modelo completa fragmentos como rutas, comandos o nombres de campo a partir del contexto anterior y posterior al cursor, reduciendo el trabajo repetitivo en documentos estructurados.
- Relleno de plantillas de reportes y notas: en informes con campos recurrentes (fechas, versiones, nombres de fichero), el modelo sugiere valores coherentes con el texto circundante, siempre con revisión humana obligatoria.
- Mantenimiento de tablas Markdown: el modelo puede proponer separadores, alineaciones y celdas coherentes con las filas vecinas, útil en documentos con tablas extensas que se editan con frecuencia.
- Asistencia offline en entornos sin nube: al ejecutarse con un servidor local (por ejemplo, con la variante GGUF o MLX), las peticiones de completado no salen de la máquina, lo que encaja en entornos con requisitos de privacidad o sin conexión.
- Integración en pipelines de documentación: puede invocarse mediante Transformers o un servidor compatible para generar borradores de fragmentos Markdown en procesos batch, con revisión posterior por parte de un humano.
- Prototipado de asistentes de edición especializados: sirve como referencia para equipos que quieran construir su propio modelo FIM sobre Qwen2.5-Coder, ya que el autor publica el LoRA, los datasets y las variantes cuantizadas.

## Benchmarks y rendimiento

El autor publica una evaluación local con 600 prompts (72 huecos de escritura natural valorados por un revisor de IA, 144 tareas de formato autoradas y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor). Los resultados comparan el modelo base BF16, el LoRA v0.1.0-rc1 y este checkpoint v0.2.0 BF16:

| Check | BF16 base | v0.1.0-rc1 LoRA | v0.2.0 BF16 |
|---|---:|---:|---:|
| Useful writing | 39 / 72 | 46 / 72 | 50 / 72 |
| Exact formatting | 84 / 132 | 90 / 132 | 81 / 132 |
| Intact stops | 0 / 12 | 10 / 12 | 11 / 12 |
| Exact fields | 76 / 192 | 144 / 192 | 183 / 192 |
| Unsupported offers (menor es mejor) | 188 / 192 | 187 / 192 | 60 / 192 |
| Corrections after cursor | 10 / 24 | 19 / 24 | 22 / 24 |
| Partial stops | 0 / 48 | 2 / 48 | 22 / 48 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 15,23 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica se recomienda una GPU con 24 GB o más para trabajar con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16. En GPUs consumer de 16 GB o menos conviene usar las variantes cuantizadas.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 8-16 GB es preferible la variante GGUF o MLX-4bit/8bit.
- Opciones de despliegue: Transformers (ejemplo oficial incluido), servidores compatibles con el contrato de API de OpenInline en `/v1/completions`, y variantes GGUF para llama.cpp/Ollama y MLX para Apple Silicon. El autor menciona también compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor recomienda decodificación greedy con un límite de 24 tokens nuevos, lo que sugiere un uso de baja latencia por petición, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 7B BF16 | 7,62 B | No disponible | FIM en Markdown (ingles) | Apache 2.0 | Hugging Face (BF16, GGUF, MLX, LoRA) |
| Qwen2.5-Coder-7B (base) | 7,62 B | No disponible | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Modelos FIM genericos de codigo (p. ej. variantes FIM de Qwen2.5-Coder) | ~7 B | No disponible | FIM en codigo | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a variantes FIM de la misma familia, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada. Frente al base Qwen2.5-Coder-7B, este checkpoint mejora la escritura útil (50/72 frente a 39/72), los campos exactos (183/192 frente a 76/192) y reduce drásticamente las ofertas no soportadas (60/192 frente a 188/192), a costa de un menor acierto en formato exacto (81/132 frente a 84/132).

## Limitaciones y advertencias

- Riesgo de alucinación en valores concretos: el autor advierte de que el modelo puede completar un valor incierto, ignorar una corrección, repetir texto cercano o detenerse demasiado pronto. Nunca debe usarse una sugerencia para establecer un hecho.
- Evaluación limitada: los resultados corresponden a inserciones cortas en inglés con un tope de 24 tokens; la generación más larga, otros idiomas y el uso conversacional quedaron fuera de la evaluación.
- Formato: esta versión deja más huecos de formato vacíos que v0.1.0-rc1; conviene revisar separadores de tabla, bloques de código e indentación.
- Espacios iniciales: los clientes en streaming pueden perder un espacio inicial aunque el modelo lo haya generado.
- Idiomas: solo inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-7B; conviene revisar la licencia del base antes de producción.
- Uso en producción: requiere revisión humana activada; el modelo está pensado para sugerencias inline, no para generación autónoma de documentos completos.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-MLX-4bit
- GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-BF16/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Contrato de API compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
