# OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B de Alibaba, desarrollado por OpenInline y especializado en generación de código Rust mediante la técnica de fill-in-the-middle (FIM). El modelo está pensado para autocompletado de código en editores como VS Code, donde el usuario proporciona el prefijo y el sufijo del código alrededor del cursor y el modelo genera el fragmento intermedio.

Se distribuye como checkpoint BF16 autónomo con el adaptador LoRA fusionado en FP32 y redondeado una sola vez a BF16, por lo que no requiere cargar un adaptador separado. El repositorio ocupa 15,2 GB y contiene 7.615.616.512 parámetros en cuatro ficheros safetensors. La versión es v0.1.0 y se publica bajo licencia Apache 2.0.

Su relevancia radica en que ofrece una alternativa local y sin dependencia de servicios en la nube para autocompletado de Rust, con variantes adicionales en LoRA, MLX-8bit, MLX-4bit y GGUF para distintos entornos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); variantes MLX-8bit, MLX-4bit y GGUF publicadas aparte |
| Idiomas soportados | No disponible (especializado en codigo Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros: 4,88 GB, 4,93 GB, 4,33 GB y 1,09 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA orientado a fill-in-the-middle en Rust, entrenado con el dataset OpenInline/OpenInline-FIM. El adaptador resultante se fusionó en FP32 y se redondeó una única vez a BF16 para producir este checkpoint autónomo.

El uso previsto requiere prompts FIM con los marcadores nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`), sin formateo de chat. El autor no detalla el número de tokens de entrenamiento ni la composición completa del dataset en la información disponible. Como innovación destacable, el proyecto incluye un conjunto de comprobaciones (720 prompts por build) y una métrica propia, OpenInline Quality Score (OQS), que mide decisiones correctas del editor en una mezcla ponderada de tareas.

## Capacidades

- Generación de código Rust mediante fill-in-the-middle a partir de prefijo y sufijo.
- Autocompletado inline en editores (extensión de VS Code OpenInline).
- Generación de texto y código conversacional (hereda capacidades de Qwen2.5-Coder-7B).
- Razonamiento y matemáticas básicas heredadas del modelo base (no evaluadas específicamente en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Autocompletado de Rust en VS Code: el modelo recibe el código antes y después del cursor con marcadores FIM y devuelve el fragmento intermedio; la extensión OpenInline lo integra contra un servidor local en `/v1/completions` sin servicio en la nube.
- Servidor local de completado para equipos de desarrollo: desplegando el checkpoint BF16 con un servidor compatible (por ejemplo, vLLM o TGI) se ofrece autocompletado Rust en la red interna sin enviar código a terceros.
- Generación de cuerpos de función a partir de firma y bloque de cierre: útil para esqueletos de funciones Rust donde el prefijo define la firma y el sufijo el cierre.
- Relleno de expresiones y condiciones en código existente: el modelo completa expresiones como `find(|&x| ...)` dentro de iteradores, como muestra el ejemplo del autor.
- Integración en pipelines de revisión asistida: el modelo puede proponer fragmentos que luego se validan con tests y revisión humana, dado que el autor advierte de que conviene verificar las ediciones cerca de código existente.
- Prototipado rápido de utilidades Rust: para desarrolladores que quieren sugerencias locales sin suscripción ni conexión a servicios externos.
- Evaluación comparativa de modelos de código: el proyecto publica métricas OQS que permiten comparar el ajuste frente al base en tareas de editor.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios.

Comprobaciones del build BF16 (720 prompts por build, con filtros del editor OpenInline y MLX con precisión equivalente):

| Run | Natural /240 | Supported facts /160 | Intact stops /240 | Missing stops /80 |
|---|---:|---:|---:|---:|
| Base | 41 | 113 | 147 | 0 |
| BF16 | 50 | 129 | 221 | 0 |

El autor señala que el decodificador streaming de MLX a veces omitía un espacio inicial; al preservarlo en una repetición separada, los aciertos exactos naturales pasaron de 50 a 98 sobre 240.

Comparativa de desarrollo 7B MLX 8-bit (2.256 casos Rust evaluados):

| Model | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 57,6 | 51,7 |
| Rust v0.1.0 | 65,7 | 59,5 |

OQS mide decisiones correctas del editor en una mezcla ponderada de tareas (0 a 100); OQS-250 solo cuenta como correcta la decisión completada en menos de 250 ms. El autor advierte de que la selección de checkpoints se hizo sobre este panel de desarrollo y que una sola semilla de entrenamiento limita la generalización.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más (RTX 3090, RTX 4090) para BF16.
- Consumer GPU: cabe en RTX 3090/4090 en BF16; en GPUs de 8-12 GB se recomienda usar las variantes cuantizadas (GGUF, MLX-8bit o MLX-4bit publicadas por el autor).
- Opciones de despliegue: transformers (ejemplo incluido en la model card), endpoints compatibles con text-generation-inference, servidores compatibles con la API `/v1/completions` que acepten prompts FIM sin formateo de chat; para Apple Silicon, las variantes MLX.
- Latencia y throughput: no disponibles de forma general; la métrica OQS-250 del autor implica un objetivo de 250 ms por decisión de editor en un Mac Studio con oMLX 0.8.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16 | 7,6B | No disponible | Rust FIM | Apache 2.0 | Hugging Face (BF16, LoRA, MLX, GGUF) |
| Qwen/Qwen2.5-Coder-7B | 7,6B | No disponible | Codigo general | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA | 7,6B (base + LoRA) | No disponible | Rust FIM | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF | 7,6B | No disponible | Rust FIM | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-Coder-7B obtuvo OQS 57,6 frente a 65,7 del ajuste Rust v0.1.0 en la comparativa de desarrollo del autor (2.256 casos Rust).

## Limitaciones y advertencias

- El autor advierte de que el modelo a menudo ofrece código cuando falta un valor requerido; conviene comprobar las expectativas de los tests contra evidencia independiente.
- Una expresión repetida puede hacer pasar una aserción independientemente de su corrección; hay que revisar las ediciones cerca de código existente y ejecutar los tests.
- Revisar comparaciones booleanas y overrides explícitos, especialmente cuando hay un valor por defecto a la vista.
- El decodificador streaming de MLX usado en las comprobaciones a veces omitía un espacio inicial; conviene verificar la indentación con el runtime propio.
- La generalización está limitada por una sola semilla de entrenamiento y un conjunto fijo de tareas de evaluación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el propio autor recomienda validar con tests.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen2.5-Coder-7B.
- Idiomas soportados no especificados; el ajuste está orientado exclusivamente a Rust.

## Enlaces

- [Hugging Face: OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16)
- [Checksums del repositorio](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-BF16/blob/main/SHA256SUMS)
- [Variante LoRA](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-LoRA)
- [Variante MLX-8bit](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-8bit)
- [Variante MLX-4bit](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-MLX-4bit)
- [Variante GGUF](https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Rust-FIM-GGUF)
- [Documentacion de OpenInline](https://docs.openinline.dev/)
- [Contrato de API para servidores compatibles](https://docs.openinline.dev/providers/compatible/#api-contract)
- [Guia de conexion con VS Code](https://docs.openinline.dev/getting-started/)
- [Configuracion de lenguajes](https://docs.openinline.dev/configuration/languages/)
- [Repositorio GitHub de OpenInline](https://github.com/OpenInline/OpenInline)
- [Documentacion de OpenInline Quality Score](https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md)
- [Extension OpenInline en VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline)
- [Modelo base Qwen/Qwen2.5-Coder-7B](https://huggingface.co/Qwen/Qwen2.5-Coder-7B)
