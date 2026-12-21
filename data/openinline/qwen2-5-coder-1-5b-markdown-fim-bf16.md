# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-1.5B de Alibaba, desarrollado por OpenInline. Está especializado en la generación de inserciones cortas de texto en inglés dentro de documentos Markdown, mediante la técnica fill-in-the-middle (FIM): el modelo recibe el texto anterior y posterior al cursor y propone la inserción más plausible.

El modelo resuelve un problema muy concreto: la autocompletación en línea en editores como VS Code para documentación, notas y reportes escritos en Markdown. Con 1.543.714.304 parámetros en precisión BF16, es lo suficientemente pequeño para ejecutarse en local sin depender de servicios en la nube. Se distribuye bajo licencia Apache 2.0 y la versión BF16 sirve como checkpoint padre para las variantes cuantizadas (LoRA, MLX-8bit, MLX-4bit y GGUF).

La relevancia actual reside en que permite completar documentación técnica de forma privada y sin suscripciones, integrándose mediante un servidor local compatible con la API de OpenAI (`/v1/completions`) y la extensión de VS Code de OpenInline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint base); variantes MLX-8bit, MLX-4bit y GGUF disponibles en el repositorio del autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `model.safetensors`, 3.09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros. Sobre esa base, OpenInline aplicó un ajuste fino con LoRA orientado a la tarea de fill-in-the-middle en Markdown, empleando tres datasets propios: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. El checkpoint publicado en BF16 se obtiene fusionando el adaptador en FP32 y redondeando el resultado a BF16.

El modelo utiliza el formato FIM nativo de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), con decodificación greedy y un límite típico de 24 tokens nuevos. La evaluación del autor se centró exclusivamente en inserciones cortas en inglés; la generación larga, otros idiomas y el modo chat quedaron fuera del alcance evaluado.

## Capacidades

- Generación de texto mediante fill-in-the-middle: completa huecos entre texto anterior y posterior al cursor.
- Autocompletación de documentación Markdown en inglés: listas, tablas, bloques de código, encabezados y texto narrativo.
- Aplicación de correcciones indicadas tras el cursor (el modelo reconoce instrucciones correctivas en el sufijo).
- Detención temprana mediante EOS (stop inmediato) cuando no hay sugerencia útil.
- Integración con tooling de editor: funciona con la extensión de VS Code de OpenInline mediante un servidor local compatible con `/v1/completions`.
- No soporta, según la información disponible: tool calling, función calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés; otros idiomas no fueron evaluados.

## Casos de uso

- Autocompletación en VS Code para documentación Markdown: el modelo recibe el texto antes y después del cursor y propone una inserción de hasta 24 tokens; la extensión OpenInline la muestra y el usuario la acepta con Tab.
- Completado de campos en plantillas y reportes: en escenarios con evidencia a ambos lados del cursor (por ejemplo, valores de configuración, rutas o versiones), el modelo rellena el hueco con texto coherente con el contexto.
- Redacción asistida de notas técnicas y runbooks: al escribir procedimientos paso a paso, el modelo sugiere la continuación de la frase o el siguiente elemento de la lista.
- Generación de tablas y estructuras Markdown: el modelo puede completar separadores, celdas y bloques de código, aunque el autor advierte de que v0.2.0 deja más huecos de formato vacíos que versiones anteriores.
- Corrección guiada por instrucciones: si el sufijo contiene una indicación correctiva (por ejemplo, "sort the files by date"), el modelo adapta la inserción en consecuencia.
- Despliegue local con privacidad: con un servidor local (vLLM, llama.cpp u otro compatible), las peticiones de completado no salen de la máquina, lo que resulta adecuado para documentación interna o sensible.
- Prototipado de asistentes de escritura especializados: al ser un checkpoint BF16 pequeño y con licencia Apache 2.0, sirve como base para experimentos de FIM en dominios concretos.

## Benchmarks y rendimiento

El autor publica una evaluación local de 600 prompts (72 huecos naturales de escritura evaluados por un revisor de IA, 144 tareas de formato creadas por el autor y 384 peticiones de 24 escenarios ficticios). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Comprobación | Base BF16 | v0.1.0-rc1 LoRA | v0.2.0 BF16 |
|---|---:|---:|---:|
| Escritura útil | 27 / 72 | 37 / 72 | 35 / 72 |
| Formato exacto | 77 / 132 | 73 / 132 | 69 / 132 |
| Paradas intactas | 1 / 12 | 10 / 12 | 12 / 12 |
| Campos exactos | 66 / 192 | 133 / 192 | 185 / 192 |
| Sugerencias no soportadas (menor es mejor) | 190 / 192 | 192 / 192 | 118 / 192 |
| Correcciones tras el cursor | 7 / 24 | 17 / 24 | 22 / 24 |
| Paradas parciales | 0 / 48 | 0 / 48 | 12 / 48 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,1 GB solo para los pesos, más el overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 6 GB o más; también se han publicado variantes MLX-8bit y MLX-4bit para Apple Silicon y GGUF para CPU/GPU mixta.
- Opciones de despliegue: Transformers (ejemplo oficial en la model card), servidores compatibles con `/v1/completions` (el autor menciona un "compatible local server" y oMLX para Apple Silicon), llama.cpp/Ollama mediante la variante GGUF, y TGI por el tag `text-generation-inference`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | 1,54 B | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,54 B | No disponible | Código y texto general | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA | 1,54 B (adaptador LoRA) | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF | 1,54 B (cuantizado) | No disponible | FIM en Markdown (inglés) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación en valores: el modelo puede completar números, enlaces, comandos, nombres o fechas de forma incorrecta; el autor recomienda revisar siempre esos elementos y nunca usar una sugerencia para establecer un hecho.
- Puede ignorar correcciones, repetir texto cercano o detenerse demasiado pronto (paradas parciales: 12 de 48 en la evaluación).
- Puede suprimir una inserción útil cuando el valor parece incierto; en la comparativa de desarrollo ofreció menos sugerencias soportadas que la versión anterior.
- Huecos de formato: v0.2.0 dejó más huecos de formato vacíos que v0.1.0-rc1; conviene revisar separadores de tabla, vallas de código e indentación.
- Los clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Evaluación limitada a inserciones cortas en inglés con un tope de 24 tokens; la generación larga, otros idiomas y el modo chat no fueron evaluados.
- El modelo está orientado a FIM y no a conversación; se debe desactivar el formato de chat al servirlo.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda mantener la revisión humana activada en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentación: https://docs.openinline.dev/
- Contrato de API compatible: https://docs.openinline.dev/providers/compatible/#api-contract
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio en GitHub: https://github.com/OpenInline/OpenInline
- Extensión de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16/blob/main/SHA256SUMS
