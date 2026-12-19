# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B de Alibaba, especializado en generación de código Rust mediante la tarea de fill-in-the-middle (FIM), es decir, completar código insertando el fragmento que falta entre un prefijo y un sufijo dados. Lo desarrolla OpenInline, un proyecto que también mantiene una extensión de VS Code para autocompletado en línea y un conjunto de herramientas de evaluación propios (OpenInline Quality Score, OQS). Esta versión concreta es un checkpoint BF16 autónomo en el que el adaptador LoRA se ha fusionado en FP32 y se ha redondeado una sola vez a BF16, de modo que no requiere cargar un adaptador separado.

El modelo tiene 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y ocupa 15,2 GB en el repositorio del Hub, repartidos en cuatro ficheros safetensors. Hereda la arquitectura Qwen2 del modelo base, con licencia Apache 2.0, y se distribuye también en variantes LoRA, MLX (8 bits y 4 bits) y GGUF dentro del mismo proyecto. Su relevancia radica en que está optimizado para un caso de uso muy concreto y exigente en latencia: la finalización de código Rust dentro de un editor, con marcas FIM crudas y sin formato de chat.

El modelo se entrenó sobre el dataset OpenInline/OpenInline-FIM y se evalúa con métricas propias orientadas a la calidad de las inserciones en el editor, incluyendo una métrica sensible a latencia (OQS-250, que solo cuenta aciertos completados en menos de 250 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (Qwen2ForCausalLM), decoder-only |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (este checkpoint); el proyecto publica ademas LoRA, MLX 8-bit, MLX 4-bit y GGUF |
| Idiomas soportados | No disponible (orientado a codigo; el modelo base Qwen2.5-Coder es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA orientado a la tarea de fill-in-the-middle en Rust, entrenado con el dataset OpenInline/OpenInline-FIM. En esta versión BF16, el adaptador se fusionó en FP32 y se redondeó una única vez a BF16, lo que evita la pérdida de precisión de fusionar directamente en BF16 y permite servir el modelo sin cargar un adaptador adicional.

El prompt esperado utiliza las marcas FIM crudas de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`), con el código previo al cursor como prefijo y el código posterior como sufijo. No se debe aplicar formato de chat: el modelo está pensado para peticiones de completado en `/v1/completions`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la model card solo indica el dataset utilizado y el procedimiento de fusión del adaptador.

## Capacidades

- Generación de código Rust mediante fill-in-the-middle: completa la inserción entre un prefijo y un sufijo usando las marcas FIM de Qwen.
- Autocompletado en línea para editores: diseñado específicamente para la extensión OpenInline de VS Code, con peticiones servidas localmente.
- Finalización de expresiones y fragmentos: el ejemplo de la model card completa `a +` con ` b` en una función de suma de dos argumentos.
- Paradas controladas: el modelo aprende a detener la generación cuando no hay información suficiente, en lugar de inventar código (la model card reporta 23 paradas correctas por información faltante frente a 0 del modelo base en su panel de evaluación).
- Ediciones parciales y de sufijo: el panel de evaluación incluye tareas de edición parcial y de sufijo, con 118 aciertos frente a 102 del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento ni multilingüismo específico en la información proporcionada.

## Casos de uso

- Autocompletado de Rust en VS Code: el modelo se sirve en un endpoint local compatible con `/v1/completions` y la extensión OpenInline lo consulta para insertar código en la posición del cursor. Es su caso de uso principal y está optimizado para latencia de editor (métrica OQS-250).
- Asistentes de código con privacidad local: al ejecutarse en un servidor local, las peticiones de completado no salen de la máquina, lo que encaja en entornos con requisitos de confidencialidad del código fuente.
- Relleno de funciones incompletas en refactorizaciones: dado un prefijo y un sufijo de una función Rust, el modelo genera el cuerpo intermedio, útil para rellenar stubs o huecos marcados durante una migración de código.
- Generación de líneas de inicialización y expresiones: el ejemplo de la model card (completar `a +` con ` b`) ilustra el uso para finalizar expresiones aritméticas o llamadas a funciones en mitad de una línea.
- Integración en pipelines de revisión de código: el modelo puede proponer inserciones que luego se validan con tests; la model card advierte explícitamente de revisar comparaciones booleanas y valores por defecto.
- Evaluación comparativa de calidad de autocompletado: el proyecto publica el OpenInline Quality Score (OQS) y scripts de evaluación, por lo que el modelo sirve como referencia reproducible para medir calidad de FIM en Rust frente al modelo base.
- Experimentación con cuantizaciones: al existir variantes MLX 8-bit, MLX 4-bit y GGUF, el modelo permite comparar precisión y latencia en distintos runtimes (MLX en Apple Silicon, llama.cpp con GGUF).

## Benchmarks y rendimiento

La model card incluye dos evaluaciones propias. La primera es una comprobación de este checkpoint (720 prompts por build, filtros del editor OpenInline, MLX con precisión equivalente):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
| --- | ---: | ---: | ---: | ---: |
| Base | 41 | 113 | 147 | 0 |
| BF16 | 50 | 129 | 221 | 0 |

La model card señala que el decodificador en streaming de MLX omitía a veces un espacio inicial; una repetición separada que preservaba ese espacio cambió los aciertos exactos naturales de 50 a 98 sobre 240.

La segunda es la comparación de desarrollo con el build MLX 8-bit (2.256 casos Rust puntuados), usando OpenInline Quality Score (OQS, de 0 a 100) y OQS-250 (solo cuenta aciertos en menos de 250 ms):

| Modelo | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

Desglose de tareas del panel de desarrollo:

| Medida | Qwen Base | v0.1.0 |
| --- | ---: | ---: |
| Functional /160 | 131 | 148 |
| Natural exact /512 | 194 | 240 |
| Supported facts /864 | 432 | 438 |
| Edits /192 | 102 | 118 |
| Missing information stops /432 | 0 | 23 |
| Intact stops /96 | 77 | 87 |

La model card advierte de que estos resultados se obtuvieron con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una petición a la vez y caché desactivada, con un único seed de entrenamiento y un conjunto fijo de tareas, lo que limita su generalización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se necesita una GPU con al menos 16-24 GB de VRAM para servir el checkpoint BF16 sin cuantizar.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; para GPUs consumer con menos VRAM, usar las variantes cuantizadas del proyecto (MLX 8-bit, MLX 4-bit o GGUF).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 8-16 GB conviene recurrir a GGUF o MLX 4-bit.
- Opciones de despliegue: transformers (ejemplo oficial con `Qwen2ForCausalLM` y `torch.bfloat16`), servidores compatibles con `/v1/completions` que acepten prompts FIM crudos, llama.cpp/Ollama mediante la variante GGUF, y MLX en Apple Silicon mediante las variantes MLX 8-bit y 4-bit. El Hub etiqueta el modelo como compatible con text-generation-inference y endpoints.
- Latencia y throughput: la model card reporta la métrica OQS-250 (aciertos en menos de 250 ms) medida en un Mac Studio con oMLX 0.8.5, una petición a la vez y caché desactivada; no se proporcionan cifras de throughput (tokens/s) ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM Rust | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM 7B BF16 | ~7,6 B | No disponible | OQS 65,7 / OQS-250 59,5 (MLX 8-bit) | Apache 2.0 | Hugging Face (BF16, LoRA, MLX, GGUF) |
| Qwen2.5-Coder-7B (base) | ~7,6 B | No disponible | OQS 57,6 / OQS-250 51,7 (MLX 8-bit) | Apache 2.0 | Hugging Face |
| Otras variantes OpenInline Rust FIM (LoRA, MLX 8-bit, MLX 4-bit, GGUF) | ~7,6 B | No disponible | No disponible por variante | Apache 2.0 | Hugging Face |

La comparación directa disponible es contra el modelo base Qwen2.5-Coder-7B, que obtiene 8,1 puntos menos de OQS y 7,8 puntos menos de OQS-250 en el panel de desarrollo del proyecto. No se dispone de comparativas con otros modelos de autocompletado de código en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en código: la model card advierte de que el modelo a menudo ofrece código cuando falta un valor requerido; hay que contrastar las expectativas de los tests con evidencia independiente.
- Expresiones repetidas en tests: una expresión repetida puede hacer que una aserción pase independientemente de la corrección del código generado.
- Revisión obligatoria de ediciones: conviene verificar las ediciones cerca de código existente y ejecutar los tests; prestar atención especial a comparaciones booleanas y sobrescrituras explícitas cuando hay un valor por defecto a la vista.
- Espaciado e indentación: la model card documenta que el decodificador en streaming de MLX omitía a veces un espacio inicial; hay que comprobar la indentación con el runtime propio.
- Formato de prompt estricto: requiere las marcas FIM crudas de Qwen y no debe usarse con formato de chat; un prompt mal formateado degrada la calidad.
- Evaluación limitada: los resultados provienen de un único seed de entrenamiento, un conjunto fijo de tareas y un Mac Studio con caché desactivada, por lo que la generalización a otros entornos y tareas no está garantizada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B tiene su propia licencia Apache 2.0; conviene revisar las condiciones de ambos.
- Idiomas: no se documentan idiomas soportados; el modelo está orientado a código Rust y el comportamiento fuera de ese dominio no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA/tree/v0.1.0
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit/tree/v0.1.0
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF/tree/v0.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documentación: https://docs.openinline.dev/
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Proveedores compatibles: https://docs.openinline.dev/providers/compatible/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/
- OpenInline Quality Score v0.1: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
