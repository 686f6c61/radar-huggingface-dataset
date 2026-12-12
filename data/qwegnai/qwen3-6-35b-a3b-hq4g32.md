# qwegnai/Qwen3.6-35B-A3B-hq4g32

## Resumen

Qwen3.6-35B-A3B-hq4g32 es un paquete de pesos cuantizados del modelo Qwen3.6-35B-A3B, publicado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn, un runtime escrito en Swift y Metal 4 orientado a Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo base de Qwen (35.950 millones de parámetros totales, 3.000 millones activos) a un contenedor propietario denominado QWP1, con cuantización de 5,30 bits por parámetro.

El modelo base es un transformer híbrido tipo MoE con 40 capas: 30 capas Gated-DeltaNet y 10 capas de atención completa, 256 expertos (8 enrutados más uno compartido), atención GQA con 16 cabezas de consulta y 2 de clave-valor, cabeza MTP (multi-token prediction) y una torre de visión. Su contexto nativo es de 262.144 tokens, ampliable en inferencia hasta cerca de 1 millón mediante YaRN y Latent Sparse Attention (LSA), una técnica propia del motor Qwegn que restringe cada consulta de atención completa a tokens sumidero, los bloques de 4 tokens más similares y una ventana local de 512 tokens.

La relevancia de este paquete es doble: por un lado, demuestra que es posible ejecutar un MoE de 35.000 millones de parámetros con contexto de un millón de tokens en hardware de consumo Apple Silicon (M5 Max, 128 GB de memoria unificada) manteniendo velocidades de decodificación por encima de 100 tok/s; por otro, su naturaleza cerrada al motor Qwegn lo hace inútil fuera de ese ecosistema, lo que limita seriamente su adopción frente a formatos estándar como GGUF, MLX o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated-DeltaNet + 10 atención completa), 256 expertos (8 enrutados + 1 compartido), GQA 16Q/2KV, cabeza MTP, torre de visión |
| Parametros totales | 35,95 mil millones (35.950 M) |
| Parametros activos | 3 mil millones (3.000 M) |
| Longitud de contexto | 262.144 tokens nativos; extensión en inferencia probada hasta ~1.000.000 tokens con YaRN + LSA |
| Tipos de cuantizacion | HQ4_G32_M5 (4 bits con escala y sesgo FP16 por grupo de 32, rotación Walsh-Hadamard), BF16 para embedding y torre de visión; 5,30 bits/parámetro global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal (Gated-DeltaNet) con capas de atención completa en una proporción de 30 a 10, lo que reduce el coste computacional del contexto largo manteniendo la capacidad de recuperación de información. El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más uno compartido por token, dando lugar a los 3.000 millones de parámetros activos. Incluye además una cabeza de predicción multi-token (MTP) que el motor Qwegn aprovecha para decodificación especulativa, y una torre de visión que permanece en BF16 en este paquete.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card del paquete cuantizado no los detalla. La innovación técnica destacable de este paquete concreto es el sidecar `model.qlsa`, que contiene proyecciones obtenidas mediante SVD offline de la porción libre de RoPE de las cabezas `wq`/`wk` cuantizadas (dimensiones 64 a 255), con dimensión de índice 64 y agrupamiento en 64 buckets de Ward sobre superbloques de 512 tokens. Este sidecar permite aplicar Latent Sparse Attention sin recalcular proyecciones en tiempo de carga.

## Capacidades

- Generación de texto y conversación multi-turno con contexto nativo de 262.144 tokens y extensión hasta ~1 millón en inferencia.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think en el modelo base).
- Generación de código: la model card reporta 72/100 en una evaluación combinada de 50 tareas HumanEval y 50 MBPP con razonamiento desactivado.
- Procesamiento de visión gracias a la torre de visión incluida en BF16.
- Recuperación de información en contextos largos: 3/3 en la prueba de tres agujas a 64K, 160K, 262K, 524K y 1M tokens con LSA activada.
- Decodificación especulativa mediante la cabeza MTP (Variational MTP-3 y DFlash 2 en el motor Qwegn).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque es una capacidad habitual del linaje Qwen.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 262.144 tokens nativos y extensión a 1 millón, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias o bugs sin fragmentar el contexto.
- Asistentes de documentación técnica: la ventana de contexto permite mantener manuales, especificaciones y conversación previa simultáneamente, con TTFT en caché caliente de 5 a 7 ms en M5 Max.
- Procesamiento de contratos y expedientes largos: la recuperación 3/3 en pruebas de tres agujas a 524K y 1M tokens lo hace adecuado para localizar cláusulas o datos concretos en documentos extensos.
- Desarrollo local en Mac: el paquete de 22,18 GiB cabe en equipos Apple Silicon con 32 GB o más de memoria unificada, permitiendo inferencia privada sin conexión a servicios en la nube.
- Generación de código asistida en editor: los 72/100 en HumanEval+MBPP y la decodificación especulativa de 175 a 233 tok/s permiten completaciones interactivas en local.
- Transcripción y análisis de imágenes técnicas: la torre de visión permite describir diagramas, capturas o esquemas dentro de flujos de documentación.
- Evaluación de modelos en investigación: útil para estudiar el comportamiento de MoE con atención lineal y LSA en contextos de un millón de tokens sobre hardware de consumo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del motor Qwegn sobre Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s, macOS 26 o superior) con `llmprobe v0.6.16–v0.6.17`, `--kv-mode q4 --temperature 0`.

| Metrica | Resultado |
|---|---|
| Prefill 4K / 16K / 64K | 6.419 / 6.307 / 6.142 tok/s |
| TTFT en frío / con caché caliente | 45–71 ms / 5–7 ms |
| TTFT con `.qwcache` (32,7K) | 0,12 s (54,4× frente a 6,53 s en frío) |
| Decodificación serial | 148,3–155,1 tok/s |
| Decodificación especulativa (MTP-3) | 175,5–233,4 tok/s |
| Prefill / decode a 1M tokens | 2.317 / 105,6 tok/s |
| HumanEval + MBPP (50 + 50) | 72 / 100 |

| Contexto | Denso prefill/decode | LSA Ward-512 | LSA e-means-4096 | Recall (off/Ward/e-means) |
|---|---|---|---|---|
| 64K | 2.538 / 99,2 | 6.141,7 / 126,2 | 5.716,5 / 136,8 | 0/3 · 3/3 · 3/3 |
| 160K | 1.128,6 / 67,2 | 4.913,8 / 131,1 | 4.283,0 / 122,5 | 2/3 · 3/3 · 3/3 |
| 262K | 581 / 50,1 | 3.805,2 / 118,3 | 3.526,3 / 102,1 | 0/3 · 3/3 · 3/3 |
| 524K | 231 / 23,2 | 3.207,1 / 103,9 | 3.126,1 / 93,4 | 0/3 · 3/3 · 3/3 |
| 1M | — | 2.317,0 / 105,6 | 2.315,1 / 88,5 | — · 3/3 · 3/3 |

No se han publicado resultados de benchmarks del modelo base (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: el paquete ocupa 22,18 GiB; se recomienda un equipo Apple Silicon con al menos 32 GB de memoria unificada para dejar margen a la caché KV en modo q4.
- GPU: exclusivamente Apple Silicon con soporte de Metal 4 (M1 o posterior); las mediciones publicadas corresponden a M5 Max con GPU de 40 núcleos.
- No es compatible con GPU NVIDIA, AMD ni con CPU x86: el contenedor QWP1 solo carga en el motor Qwegn.
- Despliegue: únicamente mediante el motor Qwegn (Swift + Metal 4); no funciona con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Rendimiento observado en M5 Max: 6.419 tok/s de prefill a 4K, 148–155 tok/s de decodificación serial, 175–233 tok/s en especulativa, y 105,6 tok/s de decodificación a 1M tokens.
- A 1M tokens el TTFT es de 448,8 s y la caché KV en modo e-means consume 30,53 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35,95 B | 3 B | 262.144 | Apache 2.0 | safetensors | Referencia original; requiere motor compatible con la arquitectura híbrida |
| Qwen3.6-35B-A3B-hq4g32 | 35,95 B | 3 B | 262.144 (ext. ~1M) | Apache 2.0 | QWP1 | Solo Qwegn; LSA y MTP integrados en el motor |
| Alternativas GGUF/MLX del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información sobre conversiones alternativas del mismo modelo base ni de comparativas de rendimiento con otros formatos.

## Limitaciones y advertencias

- El paquete solo carga en el motor Qwegn; no es utilizable en ecosistemas estándar como llama.cpp, vLLM, Ollama, TGI o MLX, lo que limita su portabilidad y su uso en producción fuera de Apple Silicon.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el formato propietario QWP1 y la dependencia del motor Qwegn pueden introducir restricciones prácticas adicionales no detalladas.
- La extensión de contexto más allá de 262.144 tokens es una extensión en tiempo de inferencia, no un entrenamiento adicional; la fidelidad en tareas distintas a la recuperación de agujas no está garantizada.
- El resultado 3/3 en recuperación de agujas es un único ejercicio de tres agujas y no constituye una garantía general de precisión.
- La decodificación especulativa variacional puede alterar la salida respecto a una decodificación greedy exacta.
- Los resultados de rendimiento dependen de la carga de trabajo y de la temperatura del equipo; no se han publicado mediciones en otros modelos de Apple Silicon.
- Riesgo de alucinación y sesgos: no disponible información específica en la model card.
- Idiomas soportados: no disponible, lo que impide evaluar su idoneidad para producción multilingüe.
- El número de descargas (31) y de likes (0) indica una adopción muy temprana y escasa validación por parte de la comunidad.

## Enlaces

- [Hugging Face: qwegnai/Qwen3.6-35B-A3B-hq4g32](https://huggingface.co/qwegnai/Qwen3.6-35B-A3B-hq4g32)
- [Modelo base: Qwen/Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- [Repositorio del motor Qwegn](https://github.com/qwegnai/qwegn)
