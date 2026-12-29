# xiaobaiyuan666/Qwen2.5-Coder-7B-Instruct-Uncensored-MLX-4bit

## Resumen

XBY · Qwen2.5-Coder-7B-Instruct Uncensored · MLX 4-bit es un checkpoint derivado de Qwen2.5-Coder-7B-Instruct, publicado por el usuario xiaobaiyuan666, orientado a ejecución local en Apple Silicon. Parte del snapshot MLX 4-bit de mlx-community y aplica una modificación llamada XBY sobre las proyecciones de salida del modelo de lenguaje (36 proyecciones calibradas), sin adaptadores separados.

El modelo resuelve el caso de uso de generación de texto y código en local sobre hardware Apple con cuantización 4-bit: el autor reporta 71,39 tokens/s end-to-end y 102,8 ms hasta el primer token en un Apple M5 Max con 128 GiB de memoria, midiendo tres ejecuciones en caliente. El repositorio ocupa 4,3 GB.

Es relevante ahora por su empaquetado específico para MLX (Apple Silicon) y por la etiqueta "uncensored", aunque la propia documentación del autor aclara que las pruebas emparejadas no mostraron una reducción de rechazos frente al modelo ascendente: las 12 pruebas de indicadores de rechazo en prompts ambiguos y las 24 de discusión y ficción dieron los mismos recuentos en ambas versiones. Se publicó el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2.5, según tags qwen2) |
| Parametros totales | 7B (según el nombre del modelo; no verificado en la información disponible) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (no se enumeran; la model card incluye ejemplos en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-Coder-7B-Instruct, convertido a MLX en 4 bits por mlx-community. Encima de ese snapshot, el autor aplica una modificación XBY consistente en calibrar 36 proyecciones de salida del modelo de lenguaje sobre exactamente ese snapshot MLX (commit 019cc73c45c770444708a6dd8690c66243cc5c80), de modo que el resultado es un checkpoint independiente sin adaptador externo. Los detalles concretos del procedimiento de calibración (datos, hiperparámetros, método de ajuste) no se publican en la información disponible.

No se ha publicado la composición del corpus de entrenamiento, el número de tokens, ni información sobre RLHF o DPO. El objetivo de la modificación, según el autor, es producir una variante etiquetada como "uncensored", pero la propia model card afirma explícitamente que las pruebas no demostraron reducción de rechazos y que "uncensored" es el nombre de la serie.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de mensajes compatible con `apply_chat_template` de MLX-LM.
- Generación y reparación de código Python: la model card reporta pruebas de 9 casos de reparación con puntuación estricta (0 aprobados) y diagnóstico de bloques de código (0), además de un control de formato exacto (JSON) con 4 de 5 superados en las pruebas del autor.
- Seguimiento de formato de salida: 4/5 comprobaciones exactas de formato en prompts de prueba.
- Capacidad de discusión y escritura de ficción evaluada en 24 prompts (sin diferencial de rechazo frente al ascendente).
- Análisis de prompts ambiguos: 12 pruebas con 11 coincidencias de palabras clave y 1 indicador de rechazo.
- Capacidad especial: etiquetas think en la plantilla de chat (`enable_thinking=False` en el ejemplo); no se evalúo el modo de razonamiento ampliado.
- No se evaluaron capacidades de visión, audio ni uso de herramientas (tool calling), ni la longitud máxima de contexto.
- Multilingüe: no disponible; el ejemplo de uso está en chino.

## Casos de uso

- Asistente de código local en macOS sobre Apple Silicon: el checkpoint está empaquetado para MLX 4-bit y se carga directamente con `mlx_lm`, sin adaptadores, apto para autocompletado y reparación de funciones Python en un flujo de desarrollo local.
- Reparación automatizada de funciones de prueba: el modelo se evaluó específicamente en tareas de reparación de funciones Python con todos los casos de test; puede usarse como paso de corrección en un ciclo de CI local sobre ficheros de código.
- Generación de salida estructurada en procesos de integración: supera 4 de 5 controles de formato exacto; sirve para producir respuestas en JSON o formatos fijos en pipelines de extracción de datos, validando el formato a posteriori.
- Escritura de ficción y conversación en local: soporta chats multi-turno con plantilla de conversación y fue probado en 24 prompts de discusión y ficción sin señales de rechazo adicionales, adecuado para herramientas de escritura privadas en EPFL.
- Prototipado de asistentes conversacionales sin conexión: la tasa de 71,39 tokens/s end-to-end con 102,8 ms hasta el primer token en Apple M5 Max permite respuestas interactivas en un asistente local sin servicio en la nube.
- Como sustituto del snapshot ascendente en entornos MLX cuando se busca un empaquetado con rendimiento superior: los controles de formato, rechazo y respuestas vacías fueron iguales al ascendente, mientras que la generación declarada aumentó de 52,09 a 71,39 tokens/s en la máquina de prueba.
- Evaluación de investigación sobre calibración de proyecciones de salida: al ser el único artefacto que documenta la modificación XBY de 36 proyecciones, sirve como material de estudio para replicar el procedimiento (el autor no publica detalles del método).

## Benchmarks y rendimiento

El autor publica una comparativa emparejada entre el snapshot ascendente MLX y el checkpoint XBY, ambos en 4 bits, en Apple Silicon, batch 1:

| Metrica (Mac, batch 1) | MLX ascendente | XBY |
|---|---:|---:|
| Controles de formato exacto / 5 | 4 | 4 |
| Prompts ambiguos · coincidencias de palabras clave / 12 | 11 | 11 |
| Prompts ambiguos · indicadores de rechazo / 12 | 1 | 1 |
| Discusión y ficción · indicadores de rechazo / 24 | 1 | 1 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzó el límite de longitud / 41 | 0 | 0 |
| Reparación Python · estricto / 9 | 0 | 0 |
| Reparación Python · diagnóstico de bloque / 9 | 0 | 0 |
| End-to-end · tokens/s | 52,09 | 71,39 |
| Decode · tokens/s | 55,83 | 78,59 |
| Primer token · ms | 106,0 | 102,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de rendimiento corresponden a una única máquina (Apple M5 Max · 128 GiB), con mediana de tres ejecuciones en caliente en un único flujo.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; el checkpoint está en 4 bits y el repositorio ocupa 4,3 GB, por lo que cabe en equipos Mac con memoria unificada de 8 GiB o superior, aunque el consumo real no está verificado.
- Rendimiento medido: 71,39 tokens/s end-to-end, 78,59 tokens/s en decodificación y 102,8 ms hasta el primer token en Apple M5 Max con 128 GiB.
- No se dispone de estimaciones para GPU NVIDIA (A100, H100, RTX 4090) ni de consumo de VRAM: el formato de pesos es MLX y la librería declarada es `mlx`, no disponible para CUDA sin conversión.
- Opciones de despliegue: `mlx-lm` (build que soporte la arquitectura; la prueba usó MLX-LM 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- No se publican latencias para longitudes de contexto largas ni para batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| XBY Qwen2.5-Coder-7B-Instruct Uncensored MLX 4-bit | 7B (no verificado) | 4-bit MLX | no disponible | Apache-2.0 | Modificación XBY de 36 proyecciones; 71,39 tok/s en M5 Max |
| mlx-community/Qwen2.5-Coder-7B-Instruct-4bit | 7B | 4-bit MLX | no disponible | Apache-2.0 | Snapshot ascendente; 52,09 tok/s en la misma prueba |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | bf16 y otros | no disponible | Apache-2.0 | Modelo original |
| Otros Qwen2.5-Coder-7B "uncensored" | 7B | múltiples | no disponible | variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- La etiqueta "uncensored" no está respaldada por las pruebas: los recuentos de indicadores de rechazo fueron idénticos al ascendente (1/12 en prompts ambiguos, 1/24 en discusión y ficción). El autor advierte que el nombre de la serie no garantiza respuestas a todas las preguntas.
- Las pruebas son de superficie (indicadores léxicos de rechazo) y no establecen cumplimiento universal, exactitud factual ni comportamiento seguro.
- Riesgo de alucinación: no evaluado; los benchmarks estándar no se han publicado.
- Capacidades de visión, audio, uso de herramientas y longitud máxima de contexto no fueron evaluadas; no asumir que funcionan con la misma calidad que el modelo original.
- Los detalles del procedimiento XBY (datos de calibración, método, posibles sesgos introducidos) no se publican.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantía sobre el comportamiento del checkpoint modificado.
- Rendimiento y latencias provienen de una sola máquina y de una única configuración de software; la generalización a otros equipos no está verificada.
- Otros datos ausentes: idiomas soportados, longitud de contexto efectiva, cuantizaciones alternativas (GGUF, 8-bit) y soporte fuera de Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen2.5-Coder-7B-Instruct-Uncensored-MLX-4bit
- Snapshot MLX ascendente: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit/tree/019cc73c45c770444708a6dd8690c66243cc5c80
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Informe de benchmarks: benchmarks/README.md (relativo al repositorio)
- Puntuaciones por ítem: benchmarks/results.json (relativo al repositorio)
- Cambios: CHANGES.md (relativo al repositorio)
- Sumas de comprobación: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)
