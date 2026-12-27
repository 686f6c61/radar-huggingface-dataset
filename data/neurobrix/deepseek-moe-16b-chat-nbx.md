# Neurobrix/deepseek-moe-16b-chat-nbx

## Resumen

DeepSeek-MoE-16B-Chat-NBX es una conversión empaquetada del modelo DeepSeek-MoE-16B-Chat (desarrollado originalmente por DeepSeek-AI) realizada por Neurobrix, centrada en su despliegue como inferencia local sobre backend Triton a través de la librería propietaria `neurobrix` (formato `nbx`). Se trata de un transformer de arquitectura MoE con 16.400 millones de parámetros totales y aproximadamente 2.800 millones activos por token, lo que le permite alcanzar una eficiencia de cómputo comparable a un modelo denso de ~3B pese a su capacidad representacional de 16B. El contexto nativo del modelo base es de 4096 tokens y usa atención multi-cabeza estándar con normalización RMSNorm y rotary embeddings (RoPE).

La relevancia de esta variante concreta radica en su formato de distribución: no es un LLM genérico en safetensors o GGUF, sino un paquete optimizado específicamente para el runtime de Neurobrix con kernels Triton, orientado a despliegues locales controlados que no quieran depender de PyTorch estándar. El modelo base fue entrenado con 2 billones (2T) de tokens y ajustado mediante SFT y RLHF, con soporte de tool calling y razonamiento de varios pasos. Esta ficha describe el modelo en su forma NBX, señalando explícitamente las limitaciones de información disponible (no hay datos de benchmarks específicos de la versión NBX, ni de idiomas soportados en los metadatos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parámetros totales | 16.400 millones (~16B) |
| Parámetros activos | ~2.800 millones (~2.8B) por token |
| Longitud de contexto | 4096 tokens (base) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | DeepSeek License (etiquetada como `other` en HF) |
| Formato de pesos | `nbx` (formato Neurobrix, pesos de 32.8 GB en repo) |
| Librería / runtime | `neurobrix` (backend Triton) |
| Modelo base | `deepseek-ai/deepseek-moe-16b-chat` |
| Acceso | Restringido (gated) en Hugging Face |
| Descargas registradas | 860 |
| Likes | 0 |
| Fecha creación | 2026-11-13 |
| Fecha actualización | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-MoE-16B-Chat emplea una arquitectura MoE con un total de 64 expertos enrutados por capa y un número pequeño de expertos activos por token (habitualmente 6), más varios expertos compartidos que se activan siempre. Este diseño reduce el coste de inferencia manteniendo una capacidad de representación equivalente a un modelo denso mucho mayor. Los parámetros activos estimados rondan los 2.8B por token. La normalización utiliza RMSNorm, con atención multi-cabeza estándar y RoPE para las posiciones. No hay innovaciones tipo decodificación especulativa documentadas en los metadatos proporcionados.

El entrenamiento del modelo base, según la documentación pública de DeepSeek, se realizó sobre ~2 billones de tokens en una mezcla de inglés y chino, seguido de un ajuste supervisado (SFT) y una etapa de RLHF para alinear el comportamiento conversacional. El modelo está optimizado para chat, con soporte de tool calling y razonamiento multi-paso. La versión NBX no documenta si mantiene el mismo pipeline de entrenamiento o si fue cuantizada o recompilada por Neurobrix; la información disponible solo indica que es un empaquetado para el runtime `neurobrix`. No se especifican hiperparámetros adicionales, y no hay detalles publicados sobre el dataset exacto de SFT/RLHF.

## Capacidades

- Generación de texto conversacional multi-turno (chat).
- Razonamiento de varios pasos (multi-step reasoning).
- Tool calling / function calling (heredado del modelo base `deepseek-moe-16b-chat`).
- Generación de código en Python y otros lenguajes (según documentación del modelo base).
- Capacidad matemática moderada (sin benchmarks publicados para esta ficha).
- Multilingüe limitado a inglés y chino (según documentación del base; no consta en los metadatos de esta versión).
- Inferencia local con backend Triton a través de la librería `neurobrix`.

No se documentan en la información proporcionada capacidades de visión, audio, thinking mode explícito ni mecanismos de detección de intención especiales.

## Casos de uso

- Asistencia en programación integrada en IDE local: el modelo puede generar código, explicar fragmentos y sugerir refactorizaciones, beneficiándose de los 4K tokens de contexto para mantener el archivo actual y las dependencias principales en la ventana.
- Razonamiento multi-paso para resolución de problemas matemáticos o de lógica: el modelo base tiene capacidad de cadena de pensamiento; con tool calling puede invocar una calculadora externa y verificar resultados, siendo útil en pipelines de evaluación automática.
- Chat conversacional multi-turno en entornos con restricciones de privacidad: al ejecutarse localmente con `neurobrix` sobre Triton, los datos no salen del host, lo que lo hace adecuado para atención interna o soporte a empleados.
- Generación controlada de documentación técnica: el modelo puede redactar descripciones de funciones, docstrings y documentación de módulos a partir de código fuente, usando su contexto de 4K tokens para procesar archivos grandes por partes.
- Automatización de agentes con tool calling: el modelo puede invocar APIs externas y orquestar flujos de varios pasos (por ejemplo, consultar bases de datos y sintetizar respuestas) en pipelines donde se requiera un modelo 16B MoE eficiente en cómputo.
- Evaluación de anonimización y moderación: por su tamaño y coste de inferencia reducido (2.8B activos), puede servir como clasificador de contenido o filtro previo en una cadena donde el modelo grande final solo se invoque en casos complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los datos públicos del modelo base `deepseek-ai/deepseek-moe-16b-chat` (MMLU ~38-42, HumanEval ~26-30 en distintas versiones del paper) no han sido validados para esta variante NBX por Neurobrix y no deben extrapolarse sin confirmación. Esta ficha no inventa números.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32.8 GB; en el formato original safetensors en fp16 el modelo base ocupa ~32 GB, por lo que se necesita al menos 40 GB de VRAM en fp16 para cargarlo completo. En cuantizaciones de 8 bits se reduce a ~16-17 GB; en 4 bits, ~8-9 GB (aunque en la información proporcionada no se confirman cuantizaciones disponibles para el formato NBX).
- GPU recomendadas para fp16: A100 40/80 GB, H100 80 GB, L40S, RTX A6000 48 GB, RTX 6000 Ada.
- GPU consumer: con cuantización 4-bit el modelo podría caber en RTX 4090 (24 GB) y RTX 3090 (24 GB); con 8-bit, en RTX 4090 pero con margen ajustado. En RTX 3080 10 GB o RTX 3070 8 GB solo sería viable con cuantizaciones agresivas (no confirmadas para NBX).
- Despliegue: el formato `nbx` y la librería `neurobrix` indican un runtime propio con kernels Triton; no se documenta compatibilidad con vLLM, TGI, llama.cpp/Ollama ni LM Studio (estas opciones requieren pesos en safetensors o GGUF, no en `nbx`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-MoE-16B-Chat (base) | 16B totales / 2.8B activos | 4096 | DeepSeek License | Abierto, Hugging Face |
| Mixtral-8x7B-Instruct | 46.7B totales / 12.9B activos | 32K | Apache 2.0 | Abierto |
| Qwen1.5-MoE-A2.7B | 14.3B totales / 2.7B activos | 32K | Apache 2.0 | Abierto |
| DeepSeek-MoE-16B-Chat-NBX | 16B totales / 2.8B activos | 4096 | DeepSeek License (etiquetada como other) | Gated, Hugging Face |

La versión NBX no tiene datos comparativos de rendimiento publicados; las comparaciones con Mixtral o Qwen1.5-MoE solo son válidas en cuanto a parámetros y arquitectura, no a calidad de salida.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base fue entrenado predominantemente en inglés y chino, con sesgos culturales y de dominio derivados de fuentes web sin filtrar completamente; no hay auditoría publicada para la versión NBX.
- Riesgo de alucinación: como todo LLM, puede inventar hechos, APIs y referencias; los casos de uso con tool calling y verificación externa son más seguros.
- Limitación de contexto: 4096 tokens, inferior a los 32K de competidores como Mixtral o Qwen1.5-MoE, lo que limita tareas de lectura larga.
- Idiomas: no hay información de idiomas soportados en los metadatos de esta versión; por el base se espera buen rendimiento en inglés y chino, y limitado en español.
- Licencia: la licencia DeepSeek License permite uso comercial con condiciones (registro y atribución), pero debe revisarse el texto exacto antes de producción; la etiqueta `other` en HF y el acceso `gated` implican restricciones adicionales de redistribución y aceptación de términos.
- Formato propietario: `nbx` y la librería `neurobrix` (backend Triton) no son estándar, lo que ata el despliegue a ese ecosistema y limita la portabilidad a vLLM/llama.cpp.
- Falta de benchmarks: no hay métricas de calidad publicadas para esta conversión, por lo que no se puede garantizar paridad con el modelo base.
- No se documenta si la conversión NBX aplica alguna cuantización, y el tamaño del repo (32.8 GB) sugiere pesos en fp16 sin compresión.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/deepseek-moe-16b-chat-nbx
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/deepseek-moe-16b-chat
- Paper de DeepSeek-MoE: https://arxiv.org/abs/2401.06066 (referencia pública del modelo base)
- Repositorio DeepSeek-AI (GitHub): https://github.com/deepseek-ai/DeepSeek-MoE
