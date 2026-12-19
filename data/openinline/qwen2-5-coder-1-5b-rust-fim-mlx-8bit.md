# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit es una cuantización en 8 bits del modelo OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16, un ajuste fino de Qwen2.5-Coder-1.5B especializado en completado de código Rust con relleno de huecos (fill-in-the-middle, FIM). Lo publica el proyecto OpenInline, orientado a autocompletado de código en el editor mediante inferencia local en Apple silicon con el framework MLX.

El modelo está pensado para integrarse en la extensión de VS Code de OpenInline: el usuario escribe código Rust, el modelo recibe el prefijo y el sufijo alrededor del cursor con marcadores FIM propios de Qwen y propone la inserción intermedia. Frente al modelo base Qwen2.5-Coder, el ajuste mejora las decisiones del editor en tareas de inserción natural, hechos soportados, paradas correctas y ediciones parciales, según las métricas publicadas por el autor (OQS de 42,9 a 54,3 sobre 2.256 casos Rust).

La relevancia práctica está en que ofrece una alternativa de autocompletado privada y sin coste de API para desarrolladores de Rust en Mac con chip Apple, con pesos de 1,64 GB en un único fichero safetensors cuantizado de forma afín en grupos de 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder, ajuste LoRA rank-16 fusionado) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del tamaño) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín en grupos de 64 (MLX); el proyecto publica también variantes MLX-4bit, BF16 y GGUF |
| Idiomas soportados | No disponible (orientado a código Rust; idioma natural no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1 fichero `model.safetensors` de 1,64 GB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2. La versión Rust-FIM parte de un checkpoint BF16 y se ajusta mediante LoRA de rango 16 sobre el dataset OpenInline/OpenInline-FIM, con el objetivo de especializar el modelo en relleno de huecos usando los marcadores FIM nativos de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`). La versión publicada aquí es una cuantización MLX de 8 bits con cuantización afín en grupos de 64, pensada para ejecución local en Apple silicon; el adaptador LoRA ya está fusionado en los pesos.

El autor documenta una evaluación con 720 prompts reproducidos por build a través de los filtros del editor OpenInline, y una comparación de desarrollo sobre 2.256 casos Rust con la métrica OQS (OpenInline Quality Score v0.1). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de código Rust con relleno de huecos (FIM) usando marcadores nativos de Qwen.
- Autocompletado inline para editor: inserción tras el cursor, ediciones parciales y de sufijo.
- Detección de información faltante: el modelo puede detenerse en lugar de inventar valores (17 paradas correctas de 432 casos en la evaluación del autor, frente a 0 del modelo base).
- Edición de código existente en proximidad al contexto (94 aciertos de 192 frente a 79 del base).
- Generación de texto conversacional y text-generation según la pipeline declarada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el ajuste está orientado a Rust.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Autocompletado inline en VS Code para Rust: mediante la extensión OpenInline y un servidor local oMLX, el modelo recibe prefijo y sufijo alrededor del cursor y propone la inserción; los pesos quedan en la máquina del desarrollador sin servicio en la nube.
- Servidor de completado local en Apple silicon: desplegado con `mlx-lm` y expuesto en `/v1` con la plantilla `qwen`, permite que varias herramientas del editor consuman completados con baja latencia (el autor reporta OQS-250 igual a OQS, es decir, todas las decisiones correctas dentro de 250 ms en su banco de pruebas).
- Relleno de funciones incompletas en refactorizaciones: el modelo completa cuerpos de función o expresiones a partir del código anterior y posterior, útil en tareas de migración o reescritura en las que se conserva la firma y se regenera el interior.
- Asistente de tests unitarios en Rust: con el contexto de la función y el sufijo del fichero de test, el modelo propone aserciones; el autor advierte de que conviene verificar expectativas con evidencia independiente porque puede repetir expresiones que hagan pasar la aserción sin ser correctas.
- Edición asistida de código existente: para cambios parciales cerca de código ya escrito (cambios de firma, propagación de errores), el modelo aplica ediciones de sufijo y parciales; el autor señala que en algunas pruebas sustituyó rotaciones de bits por desplazamientos o silenció errores en lugar de propagarlos, por lo que debe revisarse el resultado.
- Prototipado y formación en Rust: al ser un modelo de 1,5B cuantizado a 8 bits y con licencia Apache 2.0, puede ejecutarse en portátiles Apple para experimentación docente o para generar ejemplos de código en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero es una comprobación de 720 prompts por build con los filtros del editor OpenInline:

| Run | Natural /240 | Hechos soportados /160 | Paradas intactas /240 | Paradas faltantes /80 |
|---|---:|---:|---:|---:|
| Base | 31 | 103 | 127 | 0 |
| MLX-8bit | 42 | 116 | 183 | 0 |

El autor indica que el decodificador en streaming de MLX omitió en ocasiones un espacio inicial; una repetición separada que preservaba ese espacio sobre los mismos tokens generados elevó los aciertos naturales exactos de 42 a 76 sobre 240.

El segundo es la comparación de desarrollo sobre 2.256 casos Rust con la métrica OQS (0 a 100, mayor es mejor):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Desglose de tareas del banco de desarrollo:

| Medida | Qwen Base | v0.1.0 |
|---|---:|---:|
| Funcional /160 | 111 | 132 |
| Natural exacto /512 | 135 | 194 |
| Hechos soportados /864 | 138 | 225 |
| Ediciones /192 | 79 | 94 |
| Paradas por información faltante /432 | 0 | 17 |
| Paradas intactas /96 | 66 | 86 |

La mejora de OQS es de +11,40 puntos con intervalo de confianza al 95 % de +8,27 a +14,62. El autor advierte de que la selección de checkpoints se hizo sobre este mismo panel de desarrollo, con una única semilla de entrenamiento y un conjunto fijo de tareas, lo que limita la generalización de las cifras.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 1,64 GB en 8 bits; con overhead de ejecución y caché KV, el consumo real será algo superior, pero no se publica una cifra concreta.
- GPU recomendadas: Apple silicon con MLX (el autor probó en un Mac Studio con OpenInline 0.11.0 y oMLX 0.8.5, una petición a la vez y caché desactivada). No se indican GPUs NVIDIA ni AMD para esta variante.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no está pensado para CUDA en esta distribución.
- Opciones de despliegue: `mlx-lm` (con `snapshot_download` y `stream_generate`), servidor oMLX con endpoint `/v1` y plantilla `qwen`, extensión OpenInline para VS Code. El proyecto publica además variantes GGUF y MLX-4bit para otros entornos.
- Latencia y throughput: el autor reporta que OQS-250 coincide con OQS en su banco de pruebas, lo que implica que todas las decisiones correctas se completaron en menos de 250 ms en un Mac Studio con una petición simultánea. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit | No disponible (base 1,5B) | No disponible | OQS 54,3 en banco Rust del autor | Apache 2.0 | HF, MLX |
| Qwen2.5-Coder Base (referencia del autor) | 1,5B | No disponible | OQS 42,9 en el mismo banco | Apache 2.0 | HF |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16 | No disponible (base 1,5B) | No disponible | Variante sin cuantizar del mismo ajuste | Apache 2.0 | HF |
| OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF | No disponible (base 1,5B) | No disponible | Variante GGUF del mismo ajuste | Apache 2.0 | HF |

Las variantes BF16, MLX-4bit y GGUF del mismo ajuste son las alternativas más directas según la información disponible; no se han publicado comparativas frente a otros modelos de autocompletado Rust en los datos proporcionados.

## Limitaciones y advertencias

- El autor advierte de que el modelo ofrece código cuando falta un valor requerido; conviene contrastar las expectativas de los tests con evidencia independiente.
- Riesgo de aserciones engañosas: una expresión repetida puede hacer pasar un test sin que sea correcto.
- En pruebas adicionales, algunas sugerencias sustituyeron rotaciones de bits por desplazamientos o silenciaron errores en lugar de propagarlos; hay que revisar ediciones cerca de código existente y ejecutar los tests.
- El decodificador en streaming de MLX usado en las comprobaciones omitió en ocasiones un espacio inicial; hay que verificar la indentación con el runtime propio y decodificar los IDs generados en conjunto.
- Las métricas OQS se obtuvieron seleccionando checkpoints sobre el mismo panel de desarrollo, con una semilla y un conjunto fijo de tareas; la generalización es limitada.
- La evaluación incluye propietarios de código fuente también presentes en el entrenamiento, lo que puede inflar los resultados.
- El modelo está especializado en Rust y en relleno de huecos; no hay datos sobre su comportamiento multilingüe ni sobre tool calling.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16/tree/v0.1.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit/tree/v0.1.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF/tree/v0.1.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/tree/v0.1.0
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit/blob/main/SHA256SUMS
- Dataset: OpenInline/OpenInline-FIM
- Documentación: https://docs.openinline.dev/
- Guía de oMLX: https://docs.openinline.dev/providers/omlx/
- Inicio rápido: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Métrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
