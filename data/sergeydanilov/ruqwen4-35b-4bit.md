# SergeyDanilov/ruqwen4-35B-4bit

## Resumen

ruqwen4-35B-4bit es una adaptación en ruso del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario SergeyDanilov en Hugging Face. Se trata de una cuantización GGUF de 4 bits (Q4_K_M) del modelo base, acompañada de una poda del vocabulario: se han eliminado los tokens no pertenecientes al ruso o al inglés y se han puesto a cero sus pesos de salida. El resultado es un modelo que ocupa 36 GB en disco frente a los 114 GB del original, diseñado para ejecutarse en hardware de consumo e incluso solo con CPU.

El modelo conserva la arquitectura MoE del Qwen4 original (con 56.376.690.560 parámetros totales según los safetensors del repo, aunque el nombre comercial indica 35B totales y A3B de activación) y mantiene intacto el formato de chat y los números de token, de modo que los embeddings n-gram del modelo original siguen funcionando. No ha habido entrenamiento adicional: solo poda de vocabulario y cuantización.

Es relevante para desarrolladores que necesiten un modelo bilingüe ruso-inglés con requisitos de memoria moderados y despliegue local vía llama.cpp. No obstante, el autor advierte que no se han verificado el modo de razonamiento, el tool calling ni el contexto largo, y que el modelo sigue respondiendo "soy Qwen de Alibaba" al preguntarle por su identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4, soporte `qwen4exp` en llama.cpp) |
| Parametros totales | 56.376.690.560 (según safetensors del repo; nombre comercial 35B) |
| Parametros activos | A3B según el nombre del modelo base (dato exacto no disponible) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa 8192 y 32768 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ruso (ru) e inglés (en); lectura de otros idiomas a nivel de bytes, respuesta solo en ru/en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `.gguf`); repo de 36,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), del que esta versión hereda la arquitectura sin modificaciones estructurales. La intervención del autor se limita a dos operaciones: (1) poda del vocabulario, eliminando tokens de chino, japonés, coreano, árabe, otras lenguas cirílicas, latín con diacríticos y emojis, y poniendo a cero sus pesos de salida; y (2) cuantización a Q4_K_M en formato GGUF. No se realizó ningún tipo de fine-tuning, RLHF ni DPO sobre el modelo resultante.

Se conservan la latinización básica, el alfabeto ruso completo (А–Я, а–я, Ё, ё), dígitos, puntuación, símbolos de código y signos habituales (№, comillas angulares, guiones, €, ₽, flechas, símbolos matemáticos). Los números de token no se han reasignado, por lo que los embeddings n-gram internos del modelo original permanecen operativos. El autor indica que el encoder visual no está incluido en esta release: es un modelo solo de texto.

## Capacidades

- Generación de texto en ruso e inglés, con respuestas que terminan correctamente según las pruebas del autor.
- Generación de código, verificada con Python.
- Lectura de texto en otros idiomas a nivel de bytes (puede procesarlo), aunque responde únicamente en ruso o inglés.
- Formato de chat preservado del modelo original.
- Modo de razonamiento (thinking): no verificado por el autor.
- Tool calling / function calling: no verificado por el autor.
- Contexto largo: no verificado por el autor.
- Capacidades de visión: no incluidas en esta release.
- Traducción a otros idiomas: limitada; el autor confirma que el modelo no puede emitir caracteres chinos.

## Casos de uso

- Asistencia conversacional en ruso: el modelo mantiene el formato de chat del Qwen4 original y puede gestionar diálogos multi-turno en ruso e inglés, adecuado para atención al usuario en mercados rusoparlantes con despliegue local.
- Generación de código en entornos con recursos limitados: con Q4_K_M y 36 GB en disco, puede ejecutarse en un servidor CPU o en una workstation con GPU de 12–16 GB, generando código Python verificado por el autor.
- Despliegue en hardware de consumo: el ejemplo del autor con `--n-cpu-moe 30` permite mantener parte de los expertos MoE en RAM y el resto en una GPU de 12–16 GB, habilitando inferencia local sin clúster.
- Procesamiento por lotes solo con CPU: a 10–12 tokens/s con 16 hilos y 31 GB de RAM, resulta viable para tareas de generación no interactivas (resúmenes, clasificación, extracción) en servidores sin GPU.
- Entornos con requisitos estrictos de idioma: la poda de vocabulario más el archivo opcional `logit_bias.json` permiten forzar que la salida sea exclusivamente rusa o inglesa, útil en productos donde no se admite mezcla de idiomas.
- Investigación sobre poda de vocabulario y cuantización: el repo incluye `pruned_token_ids.json` como referencia, lo que facilita reproducir o analizar el efecto de la poda en modelos MoE multilingües.
- Chat local bilingüe para desarrolladores: integrable vía llama-server con una interfaz web en `http://127.0.0.1:8080`, útil como asistente personal de código y documentación en ruso/inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una medición de velocidad: aproximadamente 10–12 tokens por segundo en CPU (16 hilos, 31 GB de RAM, sin GPU).

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el autor propone GPU de 12–16 GB manteniendo parte de los expertos MoE en RAM (`--n-cpu-moe 30`).
- RAM: 31 GB reportados en la prueba solo-CPU; el archivo GGUF ocupa 36,1 GB en disco.
- GPU recomendadas: no especificadas por el autor; el ejemplo apunta a GPUs de consumo de 12–16 GB. Para carga completa en GPU haría falta bastante más memoria, no cuantificada en la información disponible.
- Cabe en GPU de consumo: sí, parcialmente, con offload de expertos a CPU (`--n-cpu-moe`).
- Opciones de despliegue: llama.cpp (`llama-server`), y Ollama o LM Studio solo en versiones con soporte para la arquitectura Qwen4 (`qwen4exp`).
- Latencia y throughput: ~10–12 tokens/s en CPU con 16 hilos; sin datos para configuraciones con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia |
|---|---|---|---|---|---|
| ruqwen4-35B-4bit | 56,4B totales (MoE, A3B) | no disponible | GGUF Q4_K_M | ru, en | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | safetensors originales | multilingüe | Apache 2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE bilingüe ruso-inglés cuantizado) en la documentación proporcionada.

## Limitaciones y advertencias

- No se ha realizado fine-tuning: el modelo sigue identificándose como "Qwen de Alibaba" y no como una adaptación rusa.
- El modo de razonamiento (thinking), el tool calling y el contexto largo no han sido verificados por el autor.
- La poda de vocabulario reduce la probabilidad de tokens eliminados, pero no la garantiza al 100 %; para un bloqueo absoluto hay que enviar `logit_bias.json` en cada petición.
- El modelo puede leer texto en otros idiomas pero no responder en ellos; la traducción a terceras lenguas está limitada.
- No incluye capacidades de visión.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Requiere una versión reciente de llama.cpp con soporte `qwen4exp`; Ollama y LM Studio solo funcionan en versiones que ya lo incorporen.
- Licencia Apache 2.0, que permite uso comercial, pero se recomienda revisar los archivos `LICENSE` y `NOTICE` del repo.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SergeyDanilov/ruqwen4-35B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (soporte `qwen4exp`): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
