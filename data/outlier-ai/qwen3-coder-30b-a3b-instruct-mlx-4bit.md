# Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit

## Resumen

Qwen3-Coder-30B-A3B-Instruct-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen3-Coder-30B-A3B-Instruct de Qwen, publicada por Outlier-Ai para ejecución en Apple Silicon (chips M1, M2, M3 y M4) mediante la librería mlx-lm. El modelo original es un transformer de tipo MoE (mixture of experts) con 30B de parámetros totales y aproximadamente 3B activos por token, orientado a generación de código, autocompletado, tool calling y flujos agénticos, con K pila plurilingüe (inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco).

La relevancia de esta conversión concreta radica en que permite desplegar un modelo de código de ~30B en Macs de consumo sin nube, con pesos en safetensors en cuantización MLX de 4 bits (grupo de 64, simétrica), y con la plantilla de chat original. La conversión no modifica los pesos originales ni la licencia: mantiene Apache-2.0 heredada del modelo base y solo reempaqueta el formato en disco para que sea compatible con mlx-lm 0.31.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (según denominación del modelo base; no verificado en la información) |
| Parametros activos | ~3B (según denominación del modelo base; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX safetensors, grupo de 64, simétrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit), shards por modelo |

## Arquitectura y entrenamiento

Se trata de un transformer con bloques de mezcla de expertos (tipo qwen3_moe), según la configuración y la etiqueta de arquitectura del repo. La conversión publicada por Outlier-Ai no aporta detalles sobre los datos de entrenamiento, el número de tokens, la composición del corpus ni el uso de RLHF o DPO del modelo base; esa información corresponde al modelo original y no está detallada en la ficha disponible. La única modificación de esta conversión respecto al modelo upstream es el formato en disco: pesos en safetensors cuantizados a 4 bits para MLX, `config.json`, tokenizer y `chat_template.jinja`, manteniendo intactos los pesos originales y la licencia.

No se describen innovaciones adicionales del modelo base en la información proporcionada, tales como decodificación especulativa o atención lineal, más allá de las que implícitamente corresponden al modelo Qwen3-Coder y su naturaleza MoE.

## Capacidades

- Generación de texto y código en múltiples lenguajes de programación (la ficha incluye etiquetas de code-completion y code-generation).
- Razonamiento y respuesta conversacional multipaso.
- Tool calling y function calling, con soporte para uso agéntico (etiquetas agentic, tool-use, function-calling).
- Generación de código con ejemplos publicados para Python y SQL (ejemplos de la model card: función primalidad en Python, consulta SQL de ranking de usuarios, refactorización y depuración de código).
- Multilingüismo en 15 idiomas listados, con pesos principales en inglés y chino.
- Ejecución local y offline en Apple Silicon (etiquetas no-cloud, on-device, private, offline).
- Modo instruct (compatibilidad con `chat_template.jinja`).

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: con mlx-lm se puede lanzar un servidor local y consultar al modelo para autocompletado y generación de funcionalidades sin depender de APIs externas.
- Revisión y refactorización de código en IDE: el modelo acepta prompts de refactorización y señala bugs, útil en flujos de revisión local con privacidad de código en cumplimiento de políticas de la empresa.
- Generación de consultas SQL a partir de descripciones en lenguaje natural: el modelo ha sido probado con ejemplos de consulta de ranking sobre tablas de usuarios y compras, adecuado para entornos analíticos sin conectividad.
- Agente local con tool calling: gracias a las capacidades agénticas, se puede usar como orquestador en pipelines locales de automatización que invoquen funciones externas y mantengan pasos múltiples.
- Prototipado en notebooks o scripts en Mac: cargar el modelo con `mlx_lm.load` y `mlx_lm.generate` y ejecutar tareas de generación y explicación de código de forma interactiva.
- Procesamiento de documentación técnica multilingüe en organizaciones: los 15 idiomas soportados permiten generar resúmenes y explicaciones técnicas en castellano, francés, alemán, chino y japonés, entre otros.
- Evaluación local de code-completion en entornos de investigación: al ser una conversión 4-bit, permite medir calidad y latencia en hardware Apple Silicon sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye etiquetas genéricas (humaneval) y ejemplos de prompts, pero no tablas con métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, el repo ocupa 17.2 GB en disco en cuantización 4-bit; el consumo de memoria será del orden de esa cifra más overhead de mlx-lm. No se infiere un valor más preciso porque la información no lo verifica.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (etiquetas del repo); no se indican A100, H100 ni RTX 4090 como objetivo, ya que la conversión es específica para MLX.
- Cabe en equipos de consumo Apple: MacBook Air, MacBook Pro, Mac mini y Mac Studio con chip M1–M4 y suficiente memoria unificada. El modelo está etiquetado explícitamente para macOS y Apple Silicon.
- Opciones de despliegue: mlx-lm 0.31.x (CLI y API Python); no se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI porque los pesos están en formato MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B totales / ~3B activos (no verificado) | no disponible | safetensors (pesos originales) | Apache-2.0 | Hugging Face, modelo base |
| Qwen3-Coder-30B-A3B-Instruct-MLX-4bit (este) | 30B totales / ~3B activos (no verificado) | no disponible | safetensors MLX 4-bit | Apache-2.0 | Hugging Face, 1.472 descargas, 2 likes |
| Outlier-Core-27B (MLX 4-bit) | 27B (según nombre) | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face, conversión de Outlier |
| Qwen3-14B (MLX 4-bit) | 14B (según nombre) | no disponible | safetensors MLX 4-bit | no disponible | Hugging Face, conversión de Qwen |

No hay datos de benchmarks para establecer comparaciones de rendimiento entre estas opciones. La comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Al ser una cuantización a 4 bits, puede existir degradación de calidad frente a los pesos originales; la información no cuantifica dicha pérdida.
- Riesgo de alucinación presente, como en cualquier modelo de texto generativo; no se detallan mitigaciones en la información.
- La longitud de contexto no está indicada, por lo que no se puede garantizar el manejo de conversaciones largas extremas.
- La conversión está limitada a Apple Silicon (MLX) y a la librería mlx-lm 0.31.x; no es directamente ejecutable en GPUs NVIDIA ni en entornos CUDA sin reconversión.
- La licencia es Apache-2.0, heredada del modelo base; conviene consultar la model card original para restricciones adicionales, ya que esta ficha no las detalla.
- La model card aclara que la conversión no forma parte de la app Outlier, y que los números internos mencionados no son pruebas oficiales de release.
- No se dispone de información sobre sesgos conocidos, calidad del tokenizador para idiomas minoritarios ni sobre límites de rendimiento en producción.
- La etiqueta de parámetros totales no está verificada en la información; el tamaño de repo (17.2 GB) no debe usarse como inferencia de VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Aplicación Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de modelos Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Conversión relacionada Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversión relacionada Qwen3-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Conversión relacionada Qwen3-32B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit
- Conversión relacionada Outlier-Core-27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversión relacionada Outlier-Nano-4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
