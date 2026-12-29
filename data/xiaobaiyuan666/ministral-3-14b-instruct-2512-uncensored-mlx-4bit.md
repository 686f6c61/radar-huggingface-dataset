# xiaobaiyuan666/Ministral-3-14B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX de Ministral-3-14B-Instruct-2512, el modelo instructivo de 14.000 millones de parámetros de Mistral AI, modificado por el usuario xiaobaiyuan666 para retirar las proyecciones de salida del modelo de lenguaje (54 proyecciones recalibradas sobre la instantánea MLX oficial) y comercializado bajo la etiqueta "Uncensored". El checkpoint está pensado exclusivamente para ejecución local en Apple Silicon mediante la librería MLX y MLX-LM, sin adaptadores adicionales.

El interés de esta ficha es doble: por un lado documenta una variante "sin censura" de un modelo instructivo de Mistral, y por otro lado la propia model card incluye una evaluación emparejada que matiza esa etiqueta: en las pruebas realizadas, la versión XBY no mostró menos marcadores de rechazo que el modelo upstream (0 frente a 0 en los tres grupos de prompts), y el rendimiento end-to-end bajó de 42,50 a 39,65 tokens por segundo en un Apple M5 Max con 128 GiB de memoria unificada.

Se trata de un derivado comunitario con 0 descargas y 0 likes en el momento de la consulta, sin datos publicados sobre arquitectura interna, longitud de contexto efectiva ni idiomas soportados más allá de lo que hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag de Hugging Face: `mistral3`; derivado de Ministral-3-14B-Instruct-2512) |
| Parámetros totales | 14B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantización | 4-bit (MLX), cuantización heredada de la instantánea upstream |
| Idiomas soportados | no disponible (la model card menciona pruebas multilingües sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 8,5 GB |

## Arquitectura y entrenamiento

El modelo es un derivado de `mistralai/Ministral-3-14B-Instruct-2512`, convertido a MLX por `mlx-community/Ministral-3-14B-Instruct-2512-4bit` y posteriormente modificado por xiaobaiyuan666. La modificación declarada consiste en recalibrar 54 proyecciones de salida del modelo de lenguaje sobre esa misma instantánea MLX; no se especifica el método de calibración, los datos utilizados ni el número de pasos. No hay información sobre la arquitectura interna (transformer denso, atención, normalización), sobre el número de tokens de entrenamiento ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

La model card documenta un cambio técnico en el tokenizador: se envuelve el decodificador ByteLevel existente en un `Sequence` de un solo paso dentro de `tokenizer.json`, de modo que el cargador estándar de MLX-LM seleccione el `NaiveStreamingDetokenizer` y evite la división de caracteres multibyte en la ruta de streaming rápida. El vocabulario, los IDs de token, la plantilla y `tekken.json` permanecen sin cambios. Las pruebas locales del autor indican que pasaron ocho idas y vueltas multilingües y las comprobaciones de plantilla de chat.

## Capacidades

- Generación de texto conversacional en modo instructivo, con plantilla de chat y opción de modo de razonamiento (`enable_thinking`, desactivada en el ejemplo de la model card).
- Generación de código: la evaluación incluye una tarea de "reparación de Python" puntuada por función completa y todos los casos de prueba.
- Formato estructurado: la evaluación incluye cinco comprobaciones de formato exacto, de las que el modelo superó tres (los fallos corresponden a `zh` y `json`).
- Conversación multi-turno mediante plantilla de chat estándar.
- Multilingüe: se mencionan pruebas multilingües, pero no se detalla la cobertura de idiomas.
- No hay evidencia en la documentación de soporte de tool calling, function calling, agentes, visión, audio ni uso de herramientas; las pruebas fueron exclusivamente de texto.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está empaquetado en MLX 4-bit y se carga directamente con `mlx_lm.load`, lo que permite ejecutar un modelo de 14B en un equipo de sobremesa o portátil Apple sin GPU dedicada y sin servidores externos.
- Prototipado de asistentes conversacionales offline: la plantilla de chat y el modo instructivo permiten montar un chat local con `apply_chat_template` y `generate` en pocas líneas de código, útil para entornos sin conectividad o con requisitos de privacidad.
- Evaluación de variantes "sin censura": este checkpoint sirve como caso de estudio para medir si la recalibración de proyecciones de salida reduce los rechazos; la propia model card aporta una metodología emparejada (grupos de prompts ambiguos, de discusión y de ficción) reutilizable para comparar derivados.
- Generación y reparación de código en scripts locales: la tarea de reparación de Python del benchmark muestra que el modelo produce funciones completas, aunque con una tasa de acierto estricto de 0 sobre 9 en ambos checkpoints, por lo que es adecuado para borradores y no para código crítico sin revisión.
- Experimentación con cuantización 4-bit en MLX: permite comparar calidad y rendimiento frente a la versión upstream de `mlx-community` con la misma precisión, usando las métricas de tokens por segundo y tiempo hasta el primer token publicadas.
- Docencia y divulgación sobre modelos derivados: el repositorio incluye informe de benchmarks, resultados por ítem, registro de cambios y sumas de verificación SHA256, lo que facilita reproducir el análisis en un curso o taller sobre evaluación de LLM.

## Benchmarks y rendimiento

La model card publica una comparación emparejada entre la versión upstream de MLX y la versión XBY, ambas en 4 bits, ejecutada el 2026-12-29 en un Apple M5 Max con 128 GiB de memoria unificada, batch 1:

| Prueba (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos · marcadores de rechazo / 12 | 0 | 0 |
| Discusión y ficción · marcadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzaron el límite de longitud / 41 | 4 | 6 |
| Reparación de Python · estricto / 9 | 0 | 0 |
| Reparación de Python · diagnóstico de fence / 9 | 2 | 2 |
| End-to-end · tokens/s | 42,50 | 39,65 |
| Decodificación · tokens/s | 45,63 | 41,96 |
| Primer token · ms | 139,0 | 123,0 |

El autor indica además 39,65 tokens/s end-to-end y 123,0 ms hasta el primer token como mediana de tres ejecuciones en caliente de un solo flujo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 8,5 GB en safetensors MLX 4-bit; la memoria necesaria para cargar los pesos es del orden de esa cifra más el overhead del runtime y la caché KV, que no se detalla.
- Hardware de referencia del autor: Apple M5 Max con 128 GiB de memoria unificada, con 39,65 tokens/s end-to-end y 123,0 ms hasta el primer token.
- Diseñado para Apple Silicon; no hay datos de ejecución en GPU NVIDIA ni en CPU x86.
- Opciones de despliegue: MLX-LM (probado con la versión 0.32.3.dev8+g0d4d3d04f incluida en oMLX 0.8.6rc2). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es MLX y no GGUF.
- Latencia y throughput: los valores anteriores son la única referencia publicada; otras ejecuciones pueden seleccionar una ruta de streaming distinta, según advierte el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Ministral-3-14B-Instruct-2512-Uncensored-MLX-4bit | 14B (sin verificar) | no disponible | 39,65 tok/s end-to-end en M5 Max; 3/5 formato exacto; 0/9 reparación Python estricta | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| mlx-community/Ministral-3-14B-Instruct-2512-4bit (upstream MLX) | 14B | no disponible | 42,50 tok/s end-to-end en M5 Max; mismas puntuaciones de calidad en la comparación emparejada | Apache 2.0 | Hugging Face (modelo base de este checkpoint) |
| mistralai/Ministral-3-14B-Instruct-2512 | 14B | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (modelo original de Mistral AI) |

La comparación directa disponible es la del propio autor: frente a la instantánea MLX upstream, la variante XBY obtiene las mismas puntuaciones en formato, palabras clave, rechazos y reparación de código, con un throughput end-to-end un 6,7 % menor y un tiempo hasta el primer token un 11,5 % menor. No se dispone de comparativas con otros modelos de 14B de la misma categoría.

## Limitaciones y advertencias

- La etiqueta "Uncensored" es el nombre de la serie: las pruebas emparejadas del autor no muestran una reducción de marcadores de rechazo (0 frente a 0 en los tres grupos de prompts). No debe asumirse que el modelo responda a cualquier petición.
- Las pruebas cubren únicamente texto ordinario, debate y ficción; no evalúan imágenes, audio, herramientas ni longitud máxima de contexto.
- El autor advierte explícitamente de que la muestra emparejada no puede establecer cumplimiento universal, exactitud factual ni comportamiento seguro, y recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- Fallos observados en la evaluación: 2 de 5 comprobaciones de formato exacto fallidas (los ítems `zh` y `json`), 0 de 9 reparaciones de Python superadas en modo estricto y 6 de 41 respuestas que alcanzaron el límite de longitud (frente a 4 en el upstream).
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del inglés y el chino de las pruebas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Mistral AI y el derivado no incluye garantías ni documentación sobre el proceso de recalibración de las 54 proyecciones de salida.
- Repositorio sin tracción (0 descargas, 0 likes) y con recuento de parámetros sin verificar; no hay evidencia de mantenimiento continuado.
- Solo ejecutable en el ecosistema MLX/Apple Silicon; no hay pesos GGUF ni safetensors estándar para otros runtimes.
- El cambio en `tokenizer.json` para forzar el `NaiveStreamingDetokenizer` puede comportarse de forma distinta en otros runtimes o versiones de MLX-LM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-14B-Instruct-2512-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Ministral-3-14B-Instruct-2512-4bit
- Instantánea MLX referenciada en la model card: https://huggingface.co/mlx-community/Ministral-3-14B-Instruct-2512-4bit/tree/95b6f345475c8c8c92b7959d02f4ad86d3ba8384
- Modelo original: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Informe de benchmarks (ruta relativa del repositorio): `benchmarks/README.md`
- Resultados por ítem (ruta relativa del repositorio): `benchmarks/results.json`
- Registro de cambios (ruta relativa del repositorio): `CHANGES.md`
- Sumas de verificación (ruta relativa del repositorio): `SHA256SUMS`
- Licencia (ruta relativa del repositorio): `LICENSE`
