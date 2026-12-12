# nokkela-ai/Nanbeige4.3-3B-FP8

## Resumen

Nanbeige4.3-3B-FP8 es la versión cuantizada en FP8 del modelo Nanbeige4.3-3B, publicado por nokkela-ai a partir de los pesos oficiales de Nanbeige. Se trata de un transformer decoder-only de aproximadamente 4.170 millones de parámetros totales (3B no-embedding según la model card) con una ventana de contexto de hasta 524.288 tokens (512K). La cuantización emplea FP8 E4M3 con bloques de pesos de 128×128 y cuantización dinámica de activaciones, junto con caché KV en `fp8_e4m3`.

El modelo está pensado para servir en GPUs NVIDIA con Tensor Cores FP8 nativos (Hopper, Ada Lovelace y Blackwell) mediante SGLang o vLLM, lo que reduce el peso del checkpoint a 4,84 GiB y permite despliegues con un solo tensor-parallel de tamaño 1. Su relevancia radica en combinar un contexto muy largo con modo de razonamiento explícito (thinking mode), soporte de tool calling y una licencia Apache 2.0 permisiva.

La model card declara soporte para inglés y chino, y está orientada a tareas de agente, tool use y razonamiento multi-turno. Al ser una cuantización, hereda las capacidades del modelo base, pero las métricas de rendimiento de esta variante FP8 no se han publicado de forma específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | Hasta 524.288 tokens (512K) |
| Tipos de cuantizacion | FP8 E4M3 con bloques 128×128 y activaciones dinamicas; KV cache `fp8_e4m3` |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (custom_code), checkpoint de 4,84 GiB |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base más allá de identificarlo como un transformer decoder-only de 3B parámetros no-embedding. Esta variante FP8 no reentrena el modelo: aplica cuantización de pesos por bloques de 128×128 en formato E4M3 con cuantización dinámica de activaciones, y emplea caché KV en `fp8_e4m3` para el servicio. El checkpoint resultante ocupa 4,84 GiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La model card sí describe un modo de razonamiento configurable mediante `enable_thinking` y la preservación de trazas de razonamiento entre turnos mediante `preserve_thinking`.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (`enable_thinking`, activado por defecto).
- Modo no-thinking para respuestas rápidas cuando se desactiva el razonamiento explícito.
- Tool calling y function calling, con formatos `xml` (recomendado) y `json` mediante `tool_call_format`.
- Soporte de agentes y razonamiento multi-step, con `preserve_thinking=True` para conservar trazas entre turnos en uso de herramientas, tareas de oficina y agentes de código.
- Contexto largo de hasta 512K tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Integración con SGLang y vLLM mediante parsers de razonamiento y tool calling (`nanbeige` en SGLang, `qwen3`/`qwen3_coder` en vLLM).

## Casos de uso

- Agentes de código en producción: el modelo puede encadenar llamadas a herramientas con `preserve_thinking=True` y un máximo de 65.536 tokens nuevos, integrándose en pipelines de CI/CD para tareas de refactorización o revisión asistida.
- Atención al cliente automatizada: la ventana de 512K tokens permite mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar contexto.
- Análisis de documentos largos: informes, contratos o expedientes que superan los 100K tokens pueden procesarse en una sola pasada gracias al contexto de 512K.
- Asistentes de oficina con tool use: la configuración recomendada para tareas de oficina (`preserve_thinking=True`, temperatura 1.0, top_p 0.95, top_k 20) está orientada a flujos con múltiples herramientas.
- Razonamiento matemático y lógico: con modo thinking activo y temperatura 0.6, el modelo genera trazas de razonamiento antes de responder, útil en tareas de verificación y cálculo.
- Despliegue en infraestructura FP8: al caber en una sola GPU Hopper o Ada Lovelace con tensor-parallel 1, es adecuado para servicios de inferencia con requisitos moderados de VRAM y baja latencia.
- Procesamiento bilingüe inglés-chino: útil en entornos empresariales que requieren interacción en ambos idiomas con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 4,84 GiB; con caché KV en `fp8_e4m3` y `mem-fraction-static`/`gpu-memory-utilization` al 0,8, se recomienda un mínimo de 8-12 GB de VRAM para contextos moderados; contextos cercanos a 512K requieren mucha más memoria por el caché KV.
- GPUs recomendadas: NVIDIA Hopper (H100, H800, H20), Ada Lovelace (L40S, RTX 4090) y Blackwell (SM89+), todas con Tensor Cores FP8 nativos.
- Cabe en GPU de consumo: sí, en RTX 4090 (Ada Lovelace) gracias al soporte FP8; en GPUs sin Tensor Cores FP8 no se garantiza el rendimiento esperado.
- Opciones de despliegue: SGLang (`--kv-cache-dtype fp8_e4m3`, `--reasoning-parser nanbeige`, `--tool-call-parser nanbeige`) y vLLM (`--kv-cache-dtype fp8`, `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder`), ambos con `--trust-remote-code`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-FP8 | 4,17B totales | 512K | Apache 2.0 | FP8, safetensors | Variante cuantizada FP8 con KV cache fp8_e4m3 |
| Nanbeige4.3-3B (BF16) | 3B no-embedding | 512K | Apache 2.0 | BF16 | Modelo base sin cuantizar |
| Nanbeige4.3-3B-INT8 | No disponible | 512K | Apache 2.0 | INT8 | Cuantización INT8 del mismo base |
| Nanbeige4.3-3B-INT4 | No disponible | 512K | Apache 2.0 | INT4 | Cuantización INT4 del mismo base |
| Nanbeige4.3-3B-GGUF | No disponible | 512K | Apache 2.0 | GGUF | Formato para llama.cpp y Ollama |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos de esos corpus.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo no-thinking.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los componentes de `custom_code` requeridos con `--trust-remote-code`.
- Requiere GPUs con Tensor Cores FP8 para aprovechar la cuantización; en hardware sin soporte FP8 el rendimiento puede degradarse o no funcionar correctamente.
- La cuantización FP8 puede introducir pérdida de precisión frente al modelo BF16, especialmente en tareas de razonamiento sensible.
- El contexto de 512K implica un consumo elevado de memoria de caché KV; en producción conviene limitar la longitud efectiva según la VRAM disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/nokkela-ai/Nanbeige4.3-3B-FP8
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante INT8: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT8
- Variante INT4: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Variante GGUF: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Variante DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
