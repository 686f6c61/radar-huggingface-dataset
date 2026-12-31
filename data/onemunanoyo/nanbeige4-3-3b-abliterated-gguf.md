# onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-GGUF es una versión "abliterada" y cuantizada a GGUF del modelo Nanbeige4.3-3B, publicada por el usuario onemunanoyo sobre el modelo base de Nanbeige. La variante elimina (ablaciona) la dirección de rechazo de un subconjunto de tensores, de modo que el modelo responde a peticiones que el original tendería a declinar. El modelo base es un Transformer en bucle (*looped Transformer*) con `num_loops=2`: 22 capas físicas que se ejecutan dos veces, lo que da una profundidad efectiva de 44 pasos, y 4.169.800.704 parámetros totales (etiquetado como "3B" en el nombre).

La edición se aplicó en BF16 sobre las capas físicas 9 a 20 de 22, modificando únicamente los tensores `o_proj` y `down_proj` con un peso pico de 2,50 (configuración `l2o12_9_20_w2.5`). El resto de tensores —embeddings, `lm_head`, normas, proyecciones Q/K/V, gate/up y las capas fuera del rango 9–20— permanecen intactos. Las direcciones de ablación se extrajeron de los datasets `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful`.

Es relevante ahora porque ofrece un modelo de razonamiento y agentes de ~4,17 B en formato GGUF listo para `llama.cpp`, con licencia Apache-2.0 y variantes desde Q4_K_M (2,57 GB) hasta BF16 (8,34 GB). El repositorio acumula 10.082 descargas y 10 likes, con última actualización el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped Transformer), `num_loops=2`, 22 capas físicas / 44 pasos de profundidad efectiva |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL (Q6_K + imatrix), Q4_K_M (K-quant + imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un Transformer en bucle: 22 capas físicas aplicadas dos veces (`num_loops=2`), lo que da 44 pasos efectivos de profundidad y 4,17 B de parámetros totales. Esta variante no reentrena el modelo; aplica una edición in-place sobre los pesos BF16 para eliminar la dirección de rechazo. Concretamente, se modifican los tensores `o_proj` y `down_proj` de las capas físicas 9 a 20 (de 22), con un factor de peso pico de 2,50 (protocolo `l2o12_9_20_w2.5`). Los embeddings, `lm_head`, normas, proyecciones Q/K/V, gate/up y las capas 0–8 y 21 quedan sin cambios.

Las direcciones de ablación se derivaron de los datasets `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful`. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si se aplicó RLHF o DPO. Los archivos GGUF se generaron a partir de los pesos BF16 editados; las variantes Q6_K_XL y Q4_K_M usan `imatrix` para la cuantización. La model card indica que la evaluación se realizó con `llama.cpp` (`llama-cli` / `llama-server`), pero no registra la build exacta.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y modo agente, según las etiquetas `reasoning` y `agent` del repositorio.
- Soporte conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Variante abliterada: responde a peticiones que el modelo base tendería a rechazar.
- No se documentan tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés o chino: con 2,57 GB en Q4_K_M puede ejecutarse en un portátil con GPU de 4–6 GB y servir respuestas multi-turno en un entorno privado sin conexión.
- Generación de texto y resúmenes en despliegues embebidos: la variante Q4_K_M (2,57 GB) permite ejecutar el modelo en dispositivos con poca memoria mediante `llama.cpp`.
- Investigación sobre alineamiento y rechazo: el protocolo de ablación (`o_proj`/`down_proj` en capas 9–20, peso 2,50) sirve para estudiar cómo la eliminación selectiva de la dirección de rechazo afecta al comportamiento y a las capacidades del modelo.
- Base para evaluación comparativa: el repositorio incluye `EVALUATION.md` con condiciones y registros, útil para replicar comparaciones entre el modelo abliterado y el original.
- Integración en pipelines de agentes con `llama-server`: compatibilidad con endpoints permite exponer el modelo como API HTTP local para tareas de razonamiento.
- Adaptación por fine-tuning: al ser Apache-2.0 y estar en GGUF/BF16, puede servir como punto de partida para ajustes en inglés o chino, con la advertencia de que la abliteración puede afectar a la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `EVALUATION.md` para las tablas completas, pero no se han incluido cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (el propio autor advierte de que los tamaños de archivo no equivalen a requisitos de RAM/VRAM):
  - Q4_K_M: 2,57 GB de pesos; previsiblemente encaja en GPU consumer de 4–6 GB con margen para contexto y KV cache (estimación orientativa, no medida).
  - Q6_K_XL: 3,79 GB; GPU de 6–8 GB.
  - Q8_0: 4,43 GB; GPU de 8 GB o superior.
  - BF16: 8,34 GB; GPU de 12–16 GB o CPU con 12+ GB de RAM.
- GPU recomendadas: cualquier GPU consumer con suficiente VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para las variantes cuantizadas; A100/H100 no son necesarias dado el tamaño de 4,17 B.
- Cabe en GPU consumer: sí, en las variantes Q4_K_M, Q6_K_XL y Q8_0.
- Opciones de despliegue: `llama.cpp` (`llama-cli` / `llama-server`), con una build que incluya soporte para la arquitectura `nanbeige`. La build exacta usada no está registrada. No se documenta compatibilidad con vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Al ser un modelo abliterado, puede producir contenido que el modelo base rechazaría; no se dispone de evaluaciones de seguridad en la información proporcionada.
- La ablación se aplicó con un peso pico alto (2,50) sobre 12 de las 22 capas; es previsible cierto deterioro de calidad o coherencia, aunque no hay métricas publicadas que lo cuantifiquen.
- Riesgo de alucinación: inherente a modelos de ~4 B; no hay benchmarks que midan su fiabilidad factual.
- Idiomas: solo inglés y chino; no se documenta soporte de español.
- Longitud de contexto desconocida: limita las decisiones de despliegue en aplicaciones de contexto largo.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el estado de los datasets de ablación.
- Requiere una build de `llama.cpp` con soporte para la arquitectura `nanbeige`; no consta compatibilidad con otros runtimes.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas.
- Los tamaños de archivo publicados no equivalen a requisitos de memoria; deben presupuestarse KV cache y overhead.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante BF16: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/Nanbeige4.3-Abliterated-BF16.gguf
- Variante Q8_0: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/Nanbeige4.3-Abliterated-Q8_0.gguf
- Variante Q6_K_XL: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/Nanbeige4.3-Abliterated-Q6_K_XL.gguf
- Variante Q4_K_M: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/Nanbeige4.3-Abliterated-Q4_K_M.gguf
- Checksums SHA-256: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/SHA256SUMS
- Manifiesto de artefactos: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/MANIFEST.json
- Evaluación: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/EVALUATION.md
- Guía de uso: https://huggingface.co/onemunanoyo/Nanbeige4.3-3B-Abliterated-GGUF/blob/main/USAGE.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets de extracción de direcciones: `heretic-org/Semantic-Harmless` y `heretic-org/Semantic-Harmful` (referenciados en la model card sin URL directa)
- Apoyo al autor: https://ko-fi.com/onemunanoyo
