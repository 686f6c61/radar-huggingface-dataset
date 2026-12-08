# richardyoung/Qwen2.5-7B-Instruct-SOM-heretic-MLX-4bit

## Resumen

Qwen2.5-7B-Instruct-SOM-heretic-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo richardyoung/Qwen2.5-7B-Instruct-SOM-heretic, que a su vez deriva del Qwen2.5-7B-Instruct de Alibaba. La variante "heretic" indica que el modelo ha sido sometido a un proceso de abliteration o decensoring, orientado a eliminar los mecanismos de rechazo y las restricciones de contenido del modelo instruct original. El resultado es un modelo conversacional sin filtros de seguridad en las respuestas.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parametros totales (aproximadamente 7,6 mil millones) y una ventana de contexto de 32.768 tokens, caracteristica de la familia Qwen2.5. La cuantizacion a 4 bits reduce el peso del repositorio a 4,3 GB, lo que permite su ejecucion en hardware Apple Silicon mediante el framework MLX.

Es relevante para desarrolladores que trabajan en entornos macOS con chips M-series y necesitan un modelo conversacional ligero, sin restricciones de contenido y con buen rendimiento en tareas de generacion de texto. Su acceso esta restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga. El numero de descargas (29) y likes (0) indica una adopcion muy limitada en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5) |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-7B-Instruct, un transformer decoder-only denso con 7,6 mil millones de parametros, entrenado por Alibaba sobre un corpus multilingue de varios billones de tokens. Qwen2.5 incorpora mejoras sobre Qwen2 respecto a la calidad de los datos de entrenamiento, el soporte de tool calling y la longitud de contexto. Sobre esta base, el autor richardyoung aplico un proceso de abliteration (denominado "heretic") que modifica los pesos para eliminar la direccion de rechazo en el espacio de activaciones, dando lugar al modelo Qwen2.5-7B-Instruct-SOM-heretic.

Posteriormente, ese modelo fue cuantizado a 4 bits en formato MLX, una representacion optimizada para inferencia en Apple Silicon. No se dispone de informacion detallada sobre el dataset adicional, el numero de tokens de entrenamiento del proceso de abliteration ni sobre si se aplicaron tecnicas de RLHF o DPO adicionales mas alla del modelo instruct original. La etiqueta arxiv:2611.17846 aparece en los metadatos, pero no se ha verificado el contenido del paper asociado en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento general y respuesta a instrucciones.
- Generacion de codigo y explicaciones tecnicas.
- Matematicas basicas e intermedias.
- Respuestas sin filtros de seguridad (decensored/abliterated), lo que implica ausencia de rechazos ante contenido sensible.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no confirmado tras la abliteration).
- Capacidades multilingues heredadas del modelo base (idiomas exactos no disponibles).
- Sin soporte de vision ni audio (modelo exclusivamente de texto).

## Casos de uso

- Prototipado local en macOS: ejecucion de un modelo conversacional de 7B en chips Apple M-series mediante MLX, con 4,3 GB de pesos, ideal para desarrollo sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: estudio del efecto de la abliteration comparando respuestas con el modelo original, util para analizar mecanismos de rechazo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde los filtros del modelo instruct resultan limitantes.
- Asistente personal offline: conversaciones multi-turno con contexto de 32.768 tokens en un portatil Apple, sin dependencia de servicios en la nube.
- Generacion de codigo en local: autocompletado y explicacion de fragmentos en entornos de desarrollo sobre macOS, con privacidad total de los datos.
- Experimentacion academica: base para estudios de cuantizacion 4-bit y su impacto en la calidad de modelos abliterated.
- Chatbot de proposito general en demos: respuestas rapidas en entornos de prueba donde no se requiere moderacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 4,5-5 GB para los pesos en 4 bits mas overhead de contexto; se recomienda un minimo de 8 GB de memoria unificada.
- Hardware compatible: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX.
- No compatible con GPU NVIDIA o AMD de forma nativa; requeriria conversion a otro formato (GGUF, safetensors estandar).
- Cabe en cualquier Mac con 8 GB o mas de memoria unificada; 16 GB recomendado para contextos largos.
- Despliegue: framework MLX (mlx-lm), con soporte de generacion en Python. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-SOM-heretic-MLX-4bit | 7,6B | 32.768 | 4-bit MLX | Apache 2.0 | Gated |
| Qwen2.5-7B-Instruct (original) | 7,6B | 32.768 | Multiples | Apache 2.0 | Abierto |
| richardyoung/Qwen2.5-7B-Instruct-SOM-heretic (sin cuantizar) | 7,6B | 32.768 | FP16/BF16 | Apache 2.0 | No disponible |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. Frente al Qwen2.5-7B-Instruct original, este modelo se diferencia por la abliteration y la cuantizacion MLX, a costa de perder los filtros de seguridad y de limitar el hardware compatible a Apple Silicon.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazos de seguridad, lo que puede generar contenido ofensivo, peligroso o ilegal sin advertencia.
- Riesgo elevado de alucinacion, agravado por la cuantizacion a 4 bits y la modificacion de pesos.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo sin cuantizar, especialmente en tareas de razonamiento complejo.
- Idiomas soportados no documentados; el rendimiento multilingue puede diferir del Qwen2.5 original.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Compatibilidad limitada a Apple Silicon; no usable en GPUs NVIDIA sin conversion.
- Uso comercial permitido por la licencia Apache 2.0, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Adopcion muy baja (29 descargas, 0 likes): sin validacion comunitaria significativa.
- No apto para produccion en entornos donde se exija moderacion de contenido o cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-SOM-heretic-MLX-4bit
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-SOM-heretic
- Paper referenciado en tags: arxiv:2611.17846 (no verificado)
- Repositorio MLX: https://github.com/ml-explore/mlx
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
