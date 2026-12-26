# ZolMik2004/Lune-58M-V2-Preview

## Resumen

Lune-58M-V2-Preview es un modelo de lenguaje y visión de pequeño tamaño desarrollado por ZolMik2004, presentado como avance de la segunda iteración de post-entrenamiento de la familia Lune. Se trata de un modelo multimodal de 83,7 millones de parámetros en total: 57,8 millones corresponden al modelo de lenguaje y 25,9 millones a un codificador visual opcional. Está ajustado a partir del checkpoint VLM de etapa 4 de Lune-58M-Base con un pipeline SFT V2 reconstruido.

El modelo emplea la arquitectura `Qwen3_5ForConditionalGeneration` de la librería estándar de transformers, sin código personalizado, con etiquetas que indican atención híbrida y Gated DeltaNet. Su ventana de contexto es de 16 384 tokens y cubre ruso e inglés, con un corte de conocimiento declarado de marzo de 2026 para inglés y septiembre de 2026 para ruso.

Es relevante porque muestra el estado del arte en modelos sub-100M con capacidad multimodal, razonamiento con presupuesto de tokens y uso de herramientas, un terreno donde la mayoría de las alternativas públicas son modelos solo de texto o carecen de flujos de tool calling realistas. La ficha es de tipo preview: el autor indica explícitamente que no incluye tablas de benchmarks ni recuentos finales de tokens, que se añadirán cuando termine el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (atención híbrida, Gated DeltaNet, vision-language) |
| Parámetros totales | 83,7 M (57,8 M de lenguaje + 25,9 M de codificador visual) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantización | no disponible (precisión de referencia: bfloat16) |
| Idiomas soportados | ruso, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; no se confirma en la información disponible) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una familia multimodal con atención híbrida y capas Gated DeltaNet, disponible directamente en transformers sin código propio. Tiene un modo solo texto, que usa únicamente el modelo de lenguaje de 57,8 M de parámetros, y un modo multimodal que añade el codificador visual de 25,9 M. En la versión V2 el soporte de vídeo se elimina y la visión se limita a imágenes.

El entrenamiento parte del checkpoint VLM de etapa 4 de Lune-58M-Base. El pipeline SFT V2 se reconstruyó con datos generados por un profesor `Qwen4-35B-A3B`, sustituyendo íntegramente los datos LLM de la V1, y se organiza en cinco splits: `chat_cot`, `sys_follow`, `json_strict`, `tools_v2` y `vision_detail`, filtrados de forma programática. Los datasets de origen son `HuggingFaceTB/smoltalk`, `Vikhrmodels/GrandMaster-PRO-MAX`, `IlyaGusev/ru_turbo_saiga`, `HuggingFaceM4/FineVision` y `pixparse/cc3m-wds`. El razonamiento pasa de tres niveles (`none / low / high`) a dos modos (`off` y `xhigh`, con `xhigh` por defecto) más un `reasoning_budget` opcional con buckets de 32, 64 y 128 tokens, y un 6 % de las muestras `xhigh` con traza de más de 32 tokens se truncan en frontera de palabra para enseñar corte controlado con etiquetas think cerradas. El chat abierto se reescribe con Micro-CoT telegráfico de 15 a 96 tokens, y el 20 % de los prompts se emite como pares `off` + `xhigh`. El 55 % de las muestras llevan system prompts genéricos con plantillas de longitud neutra, y existe un split `sys_follow` con todas las restricciones de formato comprobadas programáticamente. La parte de herramientas incorpora 13 escenarios, cinco de ellos flujos MCP reales (`search_then_read`, `paginate_offset`, `oneof_strict`, `large_toolset`, `schema_capability`), con nombres de herramienta y de argumentos aleatorizados en aproximadamente el 50 % de los lotes. En visión se añaden 14 000 captions rusos de COCO `train2014` y un split `vision_detail` con un 60 % de descripciones detalladas y un 40 % de CoT de VQA, documentos y gráficos, con un 30 % traducido al ruso; las capturas de móvil se mantienen a 896×896 (`max_pixels` = 802 816) en lugar del escalado a 224×224 de la V1. No se informa del número total de tokens de entrenamiento.

## Capacidades

- Generación de texto en ruso e inglés con ventana de 16 384 tokens.
- Razonamiento con dos modos (`off` y `xhigh`) y presupuesto opcional de tokens de razonamiento (`reasoning_budget` en buckets de 32, 64 y 128), con cierre controlado de etiquetas think.
- Micro-CoT en diálogo abierto: trazas cortas de 15 a 96 tokens en el idioma del usuario.
- Seguimiento de instrucciones de formato: recuento de frases, viñetas, minúsculas, ausencia de comas, palabras clave y preguntas veriﬁcables sobre fecha actual, comprobadas programáticamente en entrenamiento.
- Salida JSON estricta en 14 esquemas de dominio, con objetos anidados, enums y campos required y optional; los campos opcionales no mencionados deben emitirse como `null`.
- Tool calling y function calling con esquemas, descripciones y restricciones `oneOf`; nombres de herramienta y argumentos aleatorizados para evitar el sobreajuste a un nombre concreto.
- Flujos tipo MCP: encadenamiento de búsqueda y lectura con URLs fundamentadas, paginación por offset, selección exclusiva estricta, conjuntos de 5 a 8 herramientas y detección de capacidad del esquema (`read_pages` solo si existe `query`, respuesta directa si solo hay URLs).
- Comprensión de imágenes exclusivamente (sin vídeo en V2): captions, descripciones detalladas, VQA, gráficos, documentos y capturas de móvil a resolución completa de 896×896.
- Conversación multi-turno (etiqueta `conversational`).

## Casos de uso

- Asistente de atención al cliente en ruso e inglés: con 16 384 tokens de contexto puede mantener conversaciones multi-turno con historial extenso, y el modo `off` permite respuestas directas de baja latencia cuando no se requiere razonamiento explícito.
- Extracción de campos a JSON en pipelines de datos: el split `json_strict` con 14 esquemas y la regla de `null` para campos opcionales no mencionados reducen el riesgo de inventar valores, lo que encaja en procesos de enriquecimiento de registros.
- Agentes con múltiples herramientas en entornos MCP: los escenarios `search_then_read`, `paginate_offset` y `large_toolset` (5 a 8 herramientas) permiten orquestar flujos de consulta y lectura de páginas con URLs fundamentadas.
- Automatización de interfaz a partir de capturas de móvil: el procesamiento a 896×896 conserva legible el texto de pantallas de 1080×1920, útil para transcripción de UI o generación de descripciones de pantalla.
- Generación de código y uso de herramientas en integración con CI/CD: el soporte de function calling con nombres y argumentos aleatorizados facilita exponer operaciones de repositorio o de tickets con esquemas estrictos.
- Razonamiento matemático o lógico de propósito acotado: el modo `xhigh` con presupuesto de 32, 64 o 128 tokens de traza ofrece un coste de cómputo predecible en inferencia con 83,7 M de parámetros.
- Clasificación y análisis documental multimodal: VQA sobre documentos y gráficos, con CoT en inglés y ruso, para resúmenes o preguntas sobre imágenes en aplicaciones de bajo presupuesto de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que es una tarjeta de preview sin tablas de benchmarks y que las evaluaciones finales se añadirán al terminar el entrenamiento.

## Requisitos de hardware

- VRAM estimada: con 83,7 M de parámetros en bfloat16, los pesos ocupan aproximadamente 167 MB; sumando KV cache para 16 384 tokens y buffers de activación, la inferencia cabe holgadamente por debajo de 2 GB en GPU y puede ejecutarse en CPU.
- GPU recomendadas: por tamaño, cualquier GPU moderna es suficiente; no se requieren A100 ni H100. Una RTX 4090, RTX 3090 o incluso una RTX 3060 con 12 GB quedan sobredimensionadas; también cabe en GPUs de portátil con 6 GB o menos.
- Inferencia en CPU: viable por tamaño, con cuantizaciones de 4 u 8 bits cuando estén disponibles; el autor no publica todavía versiones GGUF.
- Opciones de despliegue: transformers (librería declarada, sin código personalizado), y los endpoints compatibles indicados en las etiquetas del repositorio. No se confirma disponibilidad de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Visión | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|---|
| Lune-58M-V2-Preview | 83,7 M totales (57,8 M LLM + 25,9 M visión) | 16 384 | ru, en | Sí (solo imagen) | Apache 2.0 | No |
| Lune-58M-Base | 57,8 M de lenguaje + codificador visual (modelo base) | no disponible | ru, en | Sí | Apache 2.0 | No |
| Lune-58M (V1) | no disponible | no disponible | ru, en | Sí (incluía vídeo sintético) | Apache 2.0 | No |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (sub-100 M multimodal con ruso e inglés) con datos verificables; comparativas adicionales: no disponible.

## Limitaciones y advertencias

- Es una tarjeta de preview: no hay benchmarks ni evaluaciones publicadas, por lo que no debe asumirse un rendimiento concreto frente a modelos de mayor tamaño.
- Riesgo de alucinación inherente a un modelo de 57,8 M de parámetros de lenguaje; el entrenamiento con `json_strict` y la regla de `null` mitiga la invención de campos, pero no la elimina.
- Conocimiento limitado a un corte declarado de marzo de 2026 (inglés) y septiembre de 2026 (ruso); cualquier hecho posterior no estará cubierto.
- Idiomas restringidos a ruso e inglés; no se anuncia soporte de castellano ni de otros idiomas.
- Sin soporte de vídeo en V2 (eliminado respecto a la V1); la visión se limita a imágenes.
- El modo multimodal requiere cargar el codificador visual; en modo solo texto el comportamiento no es equivalente.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no declara garantías de aptitud para producción.
- No se publican recuentos finales de tokens de entrenamiento ni resultados de RL V2, por lo que la composición exacta del entrenamiento final puede cambiar.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: no hay validación externa ni reportes de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZolMik2004/Lune-58M-V2-Preview
- Modelo base: https://huggingface.co/ZolMik2004/Lune-58M-Base
- Versión V1: https://huggingface.co/ZolMik2004/Lune-58M
- Datasets citados: `HuggingFaceTB/smoltalk`, `Vikhrmodels/GrandMaster-PRO-MAX`, `IlyaGusev/ru_turbo_saiga`, `HuggingFaceM4/FineVision`, `pixparse/cc3m-wds`
- Papers, blogs, repos adicionales y demos: no disponible
