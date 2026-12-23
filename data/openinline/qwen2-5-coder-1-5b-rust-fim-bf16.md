# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 es un modelo de generación de código especializado en Rust para tareas de *fill-in-the-middle* (FIM), desarrollado por OpenInline como un ajuste fino del modelo base Qwen/Qwen2.5-Coder-1.5B. El modelo integra un adaptador LoRA entrenado sobre el modelo base, fusionado en FP32 y redondeado a BF16, por lo que se distribuye como un checkpoint autónomo que no requiere adaptadores separados. Su propósito es servir como motor de autocompletado de código en el editor (extensión de VS Code OpenInline), con peticiones de FIM procesadas localmente sin depender de servicios en la nube.

Con 1.543.714.304 parámetros (aproximadamente 1,5B) y un tamaño de repositorio de 3,1 GB, el modelo está pensado para ejecutarse en hardware de consumo. La arquitectura subyacente es Qwen2 (transformer causal decoder-only) y el modelo se publica bajo licencia Apache 2.0. Es relevante ahora porque demuestra un flujo de trabajo de especialización vertical: un modelo pequeño generalista de código, ajustado con datos FIM propios (dataset OpenInline/OpenInline-FIM) para una tarea concreta y un lenguaje concreto, con variantes cuantizadas (LoRA, MLX 8-bit, MLX 4-bit y GGUF) para distintos entornos de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal decoder-only) |
| Parámetros totales | 1.543.714.304 (~1,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoint principal); variantes MLX 8-bit, MLX 4-bit y GGUF publicadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF y MLX disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer causal decoder-only de la familia Qwen2. Sobre esa base se ha aplicado un ajuste fino con LoRA orientado a tareas de *fill-in-the-middle* en Rust, entrenado con el dataset OpenInline/OpenInline-FIM. El adaptador resultante se ha fusionado en precisión FP32 con los pesos base y posteriormente se ha redondeado una sola vez a BF16, de modo que el checkpoint final es un modelo autónomo sin adaptadores externos.

El entrenamiento se centra en la tarea FIM: el modelo recibe código Rust antes y después de la posición del cursor mediante los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`) y genera la inserción intermedia. La model card indica que el modelo debe usarse con prompts FIM sin formato de chat y a través de endpoints `/v1/completions`. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de código Rust en modo *fill-in-the-middle*: completa fragmentos de código entre un prefijo y un sufijo proporcionados con marcadores FIM nativos.
- Autocompletado inline para editores: diseñado específicamente para la extensión de VS Code OpenInline, con soporte de filtros de edición del editor.
- Generación de texto y código conversacional: los tags del modelo incluyen `conversational` y `text-generation`, si bien el uso recomendado es FIM sin formato de chat.
- Finalización de expresiones y fragmentos cortos: el ejemplo de la model card muestra la generación de `' b'` para completar una suma de dos argumentos.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI.
- Capacidades multilingües: no disponibles (no se documenta el conjunto de idiomas soportados).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Autocompletado de código Rust en VS Code: el modelo se conecta a un servidor local compatible con `/v1/completions` y la extensión OpenInline lo usa para sugerir inserciones inline mientras se escribe, manteniendo las peticiones en la máquina del desarrollador.
- Asistencia de edición en proyectos Rust locales: al ejecutarse en hardware de consumo con variantes cuantizadas (GGUF, MLX 4-bit), permite autocompletado sin conexión a servicios en la nube ni suscripciones.
- Relleno de bloques de código entre dos fragmentos existentes: el formato FIM permite completar el cuerpo de funciones o expresiones a partir del prefijo y sufijo, útil en refactorizaciones guiadas por cursor.
- Integración en pipelines de edición automatizada: el modelo puede servirse con text-generation-inference o servidores compatibles y consumirse desde herramientas internas que envíen prompts FIM con marcadores de Qwen.
- Prototipado de asistentes de código especializados en un lenguaje: sirve como referencia para equipos que quieran replicar el flujo LoRA + fusión + cuantización para otros lenguajes o dominios.
- Evaluación de modelos pequeños de código en entornos con recursos limitados: con 1,5B de parámetros y BF16 de 3,09 GB, es adecuado para pruebas de calidad de autocompletado en estaciones de trabajo sin GPU de datacenter.
- Generación de tests o fragmentos cortos de Rust bajo demanda: aunque no es su tarea principal, el modelo puede completar fragmentos breves de código Rust con prompts FIM bien formados.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados propios del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K no aparecen).

Checks de este download (720 prompts por build, filtros del editor OpenInline, MLX con precisión equivalente):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 30 | 102 | 125 | 0 |
| BF16 | 43 | 117 | 185 | 0 |

Nota de la model card: el decodificador MLX usado en streaming omitió a veces un espacio inicial; una repetición separada que preservaba ese espacio cambió los aciertos exactos naturales de 43 a 77 de 240.

Comparativa de desarrollo (1.5B MLX 8-bit, 2.256 casos Rust puntuados, OQS de 0 a 100; OQS-250 exige decisión correcta en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42.9 | 42.9 |
| Rust v0.1.0 | 54.3 | 54.3 |

Resultados por tarea (parcial, según la model card):

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Functional /160 | 111 | 132 |
| Natural exact /512 | 135 | 194 |
| Supported facts /864 | (no disponible en el extracto) | (no disponible en el extracto) |

Condiciones de medida: OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una petición cada vez y caché desactivada. La model card advierte que los checkpoints se seleccionaron sobre este panel de desarrollo y que una sola semilla de entrenamiento y un conjunto fijo de tareas limitan la generalización.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,1 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB en BF16.
- Variantes cuantizadas publicadas por el autor: MLX 8-bit (menor huella, alrededor de la mitad) y MLX 4-bit (aún menor), además de GGUF para llama.cpp/Ollama.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; las variantes 8-bit y 4-bit permiten ejecución en GPUs de consumo como RTX 3060/4060 o superiores.
- Cabe en GPU de consumo: sí, en BF16 en GPUs con 6-8 GB o más, y con más margen en las variantes cuantizadas.
- Opciones de despliegue: transformers (ejemplo oficial con `Qwen2ForCausalLM`), text-generation-inference (tag `text-generation-inference`), servidores compatibles con `/v1/completions` (contrato de API de OpenInline), llama.cpp/Ollama mediante la variante GGUF y MLX en Apple Silicon mediante las variantes MLX.
- Latencia y throughput: no se publican cifras de throughput; la model card indica que la métrica OQS-250 se cumplió con un umbral de 250 ms por decisión en un Mac Studio con oMLX, una petición cada vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 | ~1,5B | no disponible | Apache 2.0 | FIM especializado en Rust | Hugging Face (BF16, LoRA, MLX 8/4-bit, GGUF) |
| Qwen/Qwen2.5-Coder-1.5B (base) | ~1,5B | no disponible | Apache 2.0 | Código generalista multilingüe | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA | ~1,5B | no disponible | Apache 2.0 | Mismo ajuste, distribuido como adaptador LoRA | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF | ~1,5B | no disponible | Apache 2.0 | Mismo ajuste en formato GGUF | Hugging Face |

Frente al modelo base, el ajuste Rust FIM mejora el OQS de 42,9 a 54,3 en la comparativa de desarrollo del autor (2.256 casos Rust, MLX 8-bit). Las variantes LoRA, MLX y GGUF son el mismo ajuste en distintos formatos de despliegue, no modelos alternativos.

## Limitaciones y advertencias

- El modelo a menudo propone código cuando falta un valor requerido; la model card recomienda verificar las expectativas de los tests contra evidencia independiente.
- Una expresión repetida puede hacer que una aserción pase independientemente de su corrección; hay que revisar las ediciones cerca de código existente y ejecutar los tests.
- En pruebas adicionales, algunas sugerencias sustituyeron una rotación de bits por un desplazamiento o se tragaron errores en lugar de propagarlos.
- El decodificador MLX en streaming usado en las comprobaciones omitió a veces un espacio inicial; hay que verificar la indentación con el runtime propio.
- Los resultados de evaluación se obtuvieron con una sola semilla de entrenamiento, un conjunto fijo de tareas y checkpoints seleccionados sobre el panel de desarrollo; la generalización es limitada.
- El uso previsto es FIM con marcadores nativos de Qwen y sin formato de chat; usar plantillas de chat puede degradar el comportamiento.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües ni ventanas largas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Documentación de OpenInline: https://docs.openinline.dev/
- Contrato de API de proveedores compatibles: https://docs.openinline.dev/providers/compatible/#api-contract
- Guía de inicio de OpenInline: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes adicionales: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentación de OQS v0.1: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
