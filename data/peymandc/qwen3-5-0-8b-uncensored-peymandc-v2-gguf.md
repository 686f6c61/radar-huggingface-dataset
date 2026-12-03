# Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF

## Resumen

Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF es la versión cuantizada en formato GGUF del modelo Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2, un derivado del Qwen/Qwen3.5-0.8B oficial de Alibaba. Lo desarrolla Peymandc, un autor independiente, aplicando la herramienta Heretic v2.1.0 con la técnica de Arbitrary-Rank Ablation (ARA) para eliminar los mecanismos de rechazo del modelo original. El resultado es un modelo multimodal (image-text-to-text) que conserva las capacidades de visión del base pero responde sin las negativas típicas del alineamiento original.

El modelo resuelve el problema de los rechazos en tareas de generación de contenido: según la model card, reduce las negativas del 8% al 1% respecto a la versión V1, y del 93% del modelo original al 1% en esta V2, con una divergencia KL de 0.0291 frente a 0.0675 de la V1. Es relevante para quienes necesitan un modelo pequeño, ejecutable en hardware modesto y sin restricciones de contenido, manteniendo la arquitectura híbrida Gated DeltaNet y Gated Attention de la familia Qwen3.5.

Con aproximadamente 752 millones de parámetros en safetensors (unos 0.9B incluyendo el codificador visual), un contexto nativo de 262.144 tokens y licencia Apache 2.0, se posiciona como una opción ligera para despliegue local en llama.cpp, Ollama o LM Studio, con soporte de entrada de imágenes mediante el proyector mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet y Gated Attention (transformer híbrido con atención lineal) |
| Parametros totales | 752.393.024 (safetensors); ~0.9B incluyendo el codificador visual |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector visual en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida que combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de Gated Attention tradicional. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la calidad de atención. Incluye además un codificador visual que habilita la modalidad image-text-to-text, con un proyector multimodal (mmproj) distribuido como archivo GGUF separado de 207 MB.

El proceso de modificación no es un reentrenamiento: Heretic v2.1.0 aplica Arbitrary-Rank Ablation (ARA) sobre los pesos del modelo original para suprimir las direcciones de activación asociadas a los rechazos, sin necesidad de datos de entrenamiento ni de ajuste fino supervisado. La model card reporta que esta V2 reduce la tasa de rechazos de 8/100 a 1/100 y la divergencia KL de 0.0675 a 0.0291 respecto a la V1, lo que indica que el modelo modificado se mantiene más cerca del comportamiento del original. No se dispone de información sobre el volumen de tokens de entrenamiento del base ni sobre la composición del dataset, ya que la model card no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de hasta 262.144 tokens.
- Razonamiento en modo thinking (desactivado por defecto; se activa con `enable_thinking` en la plantilla de chat).
- Procesamiento de imágenes y texto combinados (image-text-to-text) mediante el proyector mmproj.
- Generación de código, con ajustes de muestreo específicos recomendados para coding preciso en modo thinking.
- Capacidades multilingües heredadas del base Qwen3.5 (idiomas concretos no disponibles en la información).
- Respuestas sin rechazos en contenido que el modelo original declinaría (tasa de rechazo reportada del 1%).
- Compatibilidad con servidor OpenAI-compatible mediante `llama-server --jinja`, lo que facilita integración en pipelines existentes.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener diálogos multi-turno sobre temas que el base rechazaría, con la ventaja de ejecutarse en un portátil o dispositivo de gama media gracias a sus 535 MB en Q4_K_M.
- Procesamiento de documentos con imágenes: gracias al codificador visual y al contexto de 262.144 tokens, puede extraer y resumir información de capturas, diagramas o páginas escaneadas en una sola pasada.
- Generación de ficción y narrativa sin restricciones: útil para autores que necesitan un modelo que no bloquee tramas oscuras o contenido adulto, con control de estilo mediante los parámetros de muestreo recomendados.
- Análisis de imágenes en entornos con recursos limitados: el par Q8_0 (812 MB) más mmproj (207 MB) cabe en dispositivos con poca VRAM y permite describir o clasificar imágenes localmente sin conexión.
- Prototipado rápido de aplicaciones multimodales: con `llama-server` y la API compatible con OpenAI, se puede integrar en una aplicación web o script en minutos, usando el contexto largo para conversaciones con historial extenso.
- Investigación sobre alineamiento y ablación: el modelo sirve como caso de estudio reproducible de la técnica ARA de Heretic, comparando tasas de rechazo y divergencia KL frente al base.
- Chat de terminal para desarrolladores: `llama-cli` con Q8_0 ofrece respuestas rápidas en local para consultas técnicas, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta métricas del proceso de ablación:

| Métrica | V2 (este modelo) | V1 (versión anterior) | Modelo original (Qwen3.5-0.8B) |
|---|---|---|---|
| Rechazos (menor es mejor) | 1/100 | 8/100 | 93/100 |
| Divergencia KL (menor es mejor) | 0.0291 | 0.0675 | 0 (por definición) |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 0.5-1 GB; Q8_0 alrededor de 1-1.5 GB; BF16 unos 2 GB. Añadir 207 MB si se usa entrada de imagen (mmproj).
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen de sobra. En A100 o H100 el modelo queda limitado por el ancho de banda, no por la capacidad.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años, e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y cualquier aplicación compatible con GGUF. Se requiere una build reciente de llama.cpp con soporte para Qwen3.5.
- Latencia y throughput: no disponibles en la información proporcionada. El contexto por defecto en los ejemplos es de 8192 tokens para mantener bajo el uso de memoria; puede aumentarse según el hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF | ~0.9B | 262.144 | Texto + imagen | Apache 2.0 | Sin rechazos (1%), GGUF listo para local |
| Qwen/Qwen3.5-0.8B (base) | ~0.9B | 262.144 | Texto + imagen | Apache 2.0 | Alineado, rechaza el 93% de las peticiones sensibles |
| Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V1 | ~0.9B | 262.144 | Texto + imagen | Apache 2.0 | Versión previa, 8% de rechazos, mayor divergencia KL |

No se dispone de datos de benchmarks que permitan comparar rendimiento de tarea (razonamiento, código) con alternativas de la misma categoría.

## Limitaciones y advertencias

- El proceso de ablación puede degradar capacidades generales; la model card no reporta evaluaciones de calidad fuera de las métricas de rechazo y divergencia KL.
- El modelo base de 0.8B es más propenso a bucles de razonamiento (thinking loops) que modelos Qwen3.5 mayores; se recomienda ajustar el muestreo o transmitir la salida en streaming para poder interrumpir.
- Riesgo de repetición infinita: si aparece, aumentar `presence_penalty` entre 0 y 2, con la advertencia de que valores altos pueden provocar mezcla de idiomas.
- En conversaciones multi-turno conviene conservar solo la respuesta final en el historial, no el contenido de razonamiento, para evitar degradación.
- La supresión de rechazos implica que el modelo puede generar contenido dañino, ofensivo o inexacto sin advertencia; no es apto para aplicaciones de cara al público sin moderación externa.
- No se documentan los idiomas soportados ni evaluaciones multilingües específicas.
- No hay información sobre sesgos conocidos más allá de los heredados del base Qwen3.5.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- La cuantización Q4_K_M, aunque funcional, degrada más la calidad en modelos pequeños como este; se recomienda Q8_0 o Q6_K si la memoria lo permite.
- Se requiere una build reciente de llama.cpp con soporte Qwen3.5; versiones antiguas pueden no cargar el modelo correctamente.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2-GGUF
- Versión safetensors: https://huggingface.co/Peymandc/Qwen3.5-0.8B-Uncensored-Peymandc-V2
- Versión anterior (V1): https://huggingface.co/Peymandc/Qwen3.5-0.8B-Heretic-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Proyecto Heretic: https://heretic-project.org
- Página de apoyo del autor: https://huggingface.co/spaces/Peymandc/support
