# trinhnv/LiteResearcher-4B-mlx-4bit

## Resumen

LiteResearcher-4B (MLX, 4-bit) es una conversión cuantizada a 4 bits en formato MLX del modelo simplex-ai-inc/LiteResearcher-4B, orientado a tareas de deep research y agentes de búsqueda. El autor de la conversión es trinhnv, y el modelo está empaquetado específicamente para su ejecución en Apple Silicon mediante la librería MLX de Apple. El modelo original deriva de Qwen/Qwen3-4B-Thinking, un modelo de razonamiento de 4.000 millones de parámetros de la familia Qwen3.

El propósito de esta conversión es facilitar el despliegue local en equipos con chips de Apple (serie M) reduciendo el peso en disco a unos 2,1 GB y el pico de memoria durante la generación a unos 2,4 GB, con una media de 4,5 bits por peso. Al tratarse de un modelo de razonamiento, genera etiquetas think antes de la respuesta final, lo que permite separar el proceso de pensamiento del texto de salida.

Su relevancia radica en que ofrece un agente de investigación y búsqueda de tamaño compacto y licencia Apache-2.0, ejecutable en portátiles Apple sin GPU dedicada, lo que lo hace adecuado para prototipado y despliegue local de flujos de research asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Thinking; detalles internos no disponibles) |
| Parametros totales | 4B (según nombre del modelo y modelo base Qwen3-4B-Thinking) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX, ~4,5 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 4-bit |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a 4 bits del modelo simplex-ai-inc/LiteResearcher-4B, que a su vez se basa en Qwen/Qwen3-4B-Thinking. La arquitectura subyacente es la de un transformer de la familia Qwen3, con 4.000 millones de parámetros, especializado en razonamiento y en tareas de agente de búsqueda e investigación profunda (deep research / search agent).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La conversión realizada por trinhnv se llevó a cabo con la herramienta `mlx_lm.convert` de la librería mlx-lm, aplicando cuantización de 4 bits (`--q-bits 4`), lo que produce pesos de aproximadamente 4,5 bits por peso. No se documentan innovaciones técnicas adicionales más allá de la cuantización MLX y el modo de razonamiento heredado del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think que preceden a la respuesta final.
- Capacidades de agente de búsqueda e investigación profunda (deep research / search agent), según las etiquetas del modelo.
- Generación conversacional (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes: orientado a ello por su naturaleza de search agent, aunque sin detalles documentados.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de razonamiento (thinking) heredado de Qwen3-4B-Thinking.

## Casos de uso

- Investigación asistida local en Apple Silicon: el modelo puede ejecutarse con `mlx_lm.chat` o `mlx_lm.generate` en un Mac con chip de la serie M, gestionando consultas de investigación con un pico de memoria de unos 2,4 GB, lo que permite trabajar sin conexión ni GPU dedicada.
- Prototipado de agentes de búsqueda: gracias a su orientación a search agent, es adecuado para construir y probar flujos de búsqueda y síntesis de información en local antes de escalar a modelos mayores.
- Asistente conversacional de escritorio: el modo chat de mlx-lm permite integrarlo en aplicaciones de escritorio para Mac con respuestas razonadas, separando el bloque de pensamiento del texto final.
- Generación de resúmenes y síntesis de documentos: su naturaleza de deep research lo hace útil para condensar fuentes y producir informes breves en entornos con recursos limitados.
- Evaluación y benchmarking de cuantización: sirve para comparar el rendimiento del modelo original frente a la versión 4-bit en tareas de razonamiento, con una huella de disco de 2,1 GB.
- Educación y experimentación: adecuado para quienes quieren estudiar el comportamiento de un modelo de razonamiento de 4B en local sin infraestructura de servidor.
- Despliegue en portátiles sin GPU: al requerir unos 2,4 GB de memoria en generación, cabe en equipos Apple con 8 GB de RAM unificada o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,4 GB de pico de memoria durante la generación (dato del autor de la conversión); 2,1 GB en disco.
- GPU recomendadas: chips de Apple Silicon (serie M), dado que el formato es MLX; no aplica a GPU NVIDIA/AMD sin reconversión.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 8 GB o más; no está pensado para GPU de consumo NVIDIA en formato MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`, `mlx_lm.chat`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| trinhnv/LiteResearcher-4B-mlx-4bit | 4B | No disponible | MLX 4-bit | Apache-2.0 | Conversión para Apple Silicon |
| simplex-ai-inc/LiteResearcher-4B | 4B | No disponible | No disponible | Apache-2.0 | Modelo original, orientado a deep research |
| Qwen/Qwen3-4B-Thinking | 4B | No disponible | No disponible | No disponible | Modelo base con modo de razonamiento |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la precisión del razonamiento respecto al modelo original en tareas complejas; no se aportan métricas de la pérdida.
- Es un modelo de razonamiento: la salida puede incluir un bloque de etiquetas think antes de la respuesta, que debe eliminarse si solo se necesita el texto final.
- El formato MLX limita su uso a Apple Silicon; no es directamente ejecutable en GPU NVIDIA ni en entornos Linux estándar sin reconversión.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en producción multilingüe o con contextos largos.
- Riesgo de alucinación inherente a modelos de 4B; no hay documentación sobre mitigaciones.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original y del modelo base Qwen3-4B-Thinking.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (conversión MLX 4-bit): https://huggingface.co/trinhnv/LiteResearcher-4B-mlx-4bit
- Modelo original: https://huggingface.co/simplex-ai-inc/LiteResearcher-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking
- Apoyo al autor de la conversión: https://buymeacoffee.com/trinhnv1205
