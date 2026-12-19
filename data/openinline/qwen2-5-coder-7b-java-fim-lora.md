# OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA es un adaptador LoRA de 161,5 MB publicado por OpenInline sobre el modelo base Qwen/Qwen2.5-Coder-7B, especializado en generación de código Java mediante la tarea de fill-in-the-middle (FIM): completar el hueco entre un prefijo y un sufijo de código fuente. El adaptador se carga con PEFT sobre la revisión sin modificar del modelo base y se activa o desactiva según el lenguaje activo en el editor.

El modelo está pensado para autocompletado inline en editores como VS Code, mediante la extensión OpenInline, con la promesa de que las peticiones de completado pueden quedarse en la máquina local si se usa un servidor local. La versión v0.2.0 se entrenó sobre el dataset OpenInline/OpenInline-FIM y se distribuye bajo licencia Apache 2.0, con variantes adicionales en BF16, MLX-8bit, MLX-4bit y GGUF.

Su relevancia actual reside en que ofrece un adaptador pequeño y ligero (0,2 GB de repositorio) que mejora el comportamiento del modelo base en FIM para Java sin requerir reentrenar ni redistribuir los pesos completos del modelo de 7B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-Coder-7B (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-Coder-7B tiene 7B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 161,5 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-7B sin modificar. El modelo base es un transformer decoder-only de 7B parámetros de la familia Qwen2.5-Coder. El adaptador se entrenó sobre el dataset OpenInline/OpenInline-FIM para la tarea de fill-in-the-middle en Java, usando los tokens especiales crudos `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>` sin plantillas de chat.

La model card indica que la versión v0.2.0 se evaluó con una base MLX de 8 bits mediante generación greedy serial con un límite de 128 tokens, sobre 1.099 casos históricos de Java. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de código Java mediante fill-in-the-middle: completa el hueco entre prefijo y sufijo usando los tokens FIM crudos.
- Autocompletado inline en editores: diseñado para la extensión OpenInline de VS Code, con soporte de template `qwen`.
- Razonamiento sobre código Java: la model card menciona evaluación de decisiones de completado, huecos naturales, hechos soportados, paradas intactas y comprobaciones de tipos con el type checker de Java.
- Capacidad de detenerse cuando falta información: la model card reporta métricas específicas de "missing information stops" (3/72 en v0.2.0).
- Multilingüe: no disponible; el adaptador está orientado a Java y la model card indica desactivarlo al cambiar de lenguaje.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocompletado inline en VS Code: el adaptador se conecta a la extensión OpenInline mediante un servidor local con endpoint `/v1` y template `qwen`; al abrir un archivo Java y seleccionar el modelo base, el adaptador sugiere inserciones que se aceptan con Tab. Es adecuado porque está entrenado específicamente para FIM en Java y mantiene las peticiones en local.
- Servidor local con oMLX en Apple silicon: se adjunta el adaptador a Qwen2.5-Coder-7B Base en oMLX y se recarga; el adaptador se aplica a todas las peticiones de ese modelo base. Útil para desarrolladores en macOS que quieren completado sin nube.
- Completado de expresiones y métodos Java en pipelines de desarrollo: el ejemplo de la model card muestra cómo completar `return a +` en una función `sum(int a, int b)` devolviendo `' b'`; sirve para huecos cortos en expresiones y argumentos.
- Evaluación de calidad de autocompletado en entornos de investigación: la model card documenta métricas reproducibles (decisiones exitosas, huecos naturales, hechos soportados, paradas intactas, comprobaciones de tipos) sobre 1.099 casos, lo que permite comparar versiones del adaptador.
- Integración en flujos de revisión de código asistida: el adaptador puede usarse para proponer inserciones en archivos Java existentes, con la advertencia de revisar suposiciones, literales, argumentos repetidos y cambios en código ya completo antes de aplicar cambios.
- Despliegue con cuantización ligera: al existir variantes MLX-8bit, MLX-4bit y GGUF, el adaptador puede ejecutarse en equipos con recursos limitados para completado local de Java, aunque la model card no detalla requisitos de VRAM.

## Benchmarks y rendimiento

La model card incluye una comparación de la versión v0.2.0 frente a v0.1.0 sobre 1.099 casos históricos de Java, con base MLX de 8 bits y generación greedy serial con límite de 128 tokens:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones exitosas | 707 / 1.099 | 734 / 1.099 | +27 |
| Huecos naturales | 92 / 210 | 90 / 210 | −2 |
| Hechos soportados | 76 / 144 | 100 / 144 | +24 |
| Paradas intactas | 64 / 68 | 66 / 68 | +2 |
| Paradas por información faltante | 1 / 72 | 3 / 72 | +2 |
| Comprobaciones de tipos | 36 / 36 | 36 / 36 | 0 |

La model card también menciona una comparación de desarrollo con 2.256 casos Java puntuados en 7B MLX 8-bit, pero el contenido de esa comparación no está incluido en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador pesa 161,5 MB y requiere cargar el modelo base Qwen2.5-Coder-7B (7B parámetros), cuyo consumo depende de la cuantización elegida.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; la model card menciona ejecución en Apple silicon con oMLX y una base de 8 bits, pero no detalla GPU concretas.
- Opciones de despliegue: PEFT con `transformers` (ejemplo con `Qwen2ForCausalLM` y `PeftModel` en BF16), oMLX en Apple silicon, y variantes publicadas en MLX-8bit, MLX-4bit y GGUF; la model card también menciona un servidor local con endpoint `/v1` y template `qwen` para VS Code.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA | Adaptador LoRA sobre 7B | No disponible | 734/1.099 decisiones exitosas en su suite Java (v0.2.0) | Apache 2.0 | Hugging Face, variantes BF16, MLX-8bit, MLX-4bit y GGUF |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA v0.1.0 | Adaptador LoRA sobre 7B | No disponible | 707/1.099 decisiones exitosas en la misma suite | Apache 2.0 | Hugging Face (versión anterior) |

No se dispone de datos comparativos con otros modelos FIM de Java en la información proporcionada.

## Limitaciones y advertencias

- El modelo a menudo adivina cuando falta información: en la comparación de desarrollo ofreció texto en 422 de 432 prompts de ese tipo; hay que revisar suposiciones, literales, argumentos repetidos y cambios sobre código ya completo.
- En 432 grupos relacionados, ambas variantes soportadas fueron exactas en 225 grupos, y solo dos de esos grupos también se detuvieron al eliminar el hecho decisivo.
- La versión v0.2.0 ganó hechos soportados pero perdió algunos emparejamientos naturales exactos respecto a v0.1.0 (huecos naturales: 90/210 frente a 92/210).
- El adaptador está orientado a Java; la model card indica desactivarlo al cambiar de lenguaje.
- Hay que usar los tokens FIM crudos, conservar el espacio en blanco de la inserción devuelta y omitir plantillas de chat.
- Licencia Apache 2.0, sin restricciones comerciales adicionales indicadas en la información proporcionada.
- No se dispone de información sobre sesgos, idiomas soportados ni límites de contexto.
- Las métricas de la model card se obtuvieron con base MLX de 8 bits y generación greedy serial con límite de 128 tokens; el ejemplo de uso emplea PEFT con pesos BF16, por lo que los resultados pueden variar.
- Recomendación explícita de la model card: ejecutar el build y las pruebas habituales antes de aceptar completados.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA/blob/main/SHA256SUMS
- Árbol de la versión v0.2.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA/tree/v0.2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentación: https://docs.openinline.dev/
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/
- Uso del LoRA con oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- GitHub: https://github.com/OpenInline/OpenInline
