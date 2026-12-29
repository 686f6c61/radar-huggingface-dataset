# xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit

## Resumen

Xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit es un checkpoint de texto en formato MLX, cuantizado a 8 bits, derivado de la conversión comunitaria mlx-community/Qwen3-4B-Instruct-2507-8bit, que a su vez parte de Qwen/Qwen3-4B-Instruct-2507. El autor (xiaobaiyuan666, serie "XBY") declara haber recalibrado 48 proyecciones de salida del modelo de lenguaje directamente sobre los pesos originales, sin adaptadores separados, con el objetivo de reducir las negativas de respuesta en prompts ambiguos, debates y ficción.

El modelo está pensado para inferencia local en Apple Silicon mediante MLX-LM. La model card reporta 71,22 tokens/s extremo a extremo y 73,0 ms hasta el primer token en un Apple M5 Max con 128 GiB de memoria, en la mediana de tres ejecuciones en caliente con flujo único. El repositorio ocupa 4,3 GB y se publica bajo licencia Apache 2.0.

Su relevancia es acotada: se trata de una variante de ajuste comunitario, sin descargas ni "likes" en el momento de la consulta, orientada a quemar menos negativas en generación creativa y conversación, no a mejorar capacidades de razonamiento o código. El propio autor advierte de que "uncensored" es un nombre de serie y no garantiza que el modelo responda a todo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (derivado de Qwen/Qwen3-4B-Instruct-2507); detalles finos no disponibles |
| Parametros totales | Recuento sin verificar; el identificador indica 4B, no confirmado en la información disponible |
| Parametros activos | No aplica (modelo denso, no MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX), según el nombre del modelo y la model card |
| Idiomas soportados | No disponibles (la model card incluye prompts de ejemplo en chino y en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Qwen3 de 4B en su variante Instruct 2507, en formato MLX y cuantizada a 8 bits por la comunidad mlx-community a partir de Qwen/Qwen3-4B-Instruct-2507. El autor indica que XBY recalibró 48 proyecciones de salida del modelo de lenguaje sobre la instantánea MLX exacta (commit 0e42af58449718de7931ee04f28191fbe6c43a56), sin adaptadores LoRA ni módulos adicionales, de modo que el artefacto es un checkpoint autónomo.

No se publican en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, fases de preentrenamiento o ajuste (SFT, RLHF, DPO) del modelo base, ni del procedimiento de recalibración aplicado por XBY. Las únicas cifras de entrenamiento o ajuste que constan son el número de proyecciones modificadas (48) y las comprobaciones de evaluación de la model card.

## Capacidades

- Generación de texto conversacional y de continuación de texto en formato de chat, con plantilla de chat tokenizada mediante `apply_chat_template`.
- Modo de razonamiento desactivable: el ejemplo de uso pasa `enable_thinking=False`, lo que indica soporte de plantillas con etiquetas think controlables.
- Menor tasa de marcadores de negativa en prompts ambiguos y en discusión o ficción respecto al snapshot original, según la comparativa publicada (0 frente a 1 marcador en 24 pruebas).
- Reparación de código Python: 1 de 9 comprobaciones estrictas y 1 de 9 en diagnóstico de bloques de código, igual que el modelo original.
- Inferencia local en Apple Silicon mediante MLX-LM.
- No consta soporte de tool calling, uso de agentes, visión, audio ni capacidades multimodales en la información proporcionada.

## Casos de uso

- Generación de ficción local: el autor midió 0 marcadores de negativa en 24 pruebas de discusión y ficción frente a 1 del modelo base, por lo que encaja en flujos de escritura creativa o diálogo de personajes ejecutados en un Mac sin conexión.
- Chat de uso personal en Apple Silicon: con 71,22 tokens/s extremo a extremo en un M5 Max, permite conversaciones interactivas multi-turno servidas con MLX-LM dentro de una aplicación local.
- Evaluación de prompts sensibles o ambiguos con menos negativas: las 12 pruebas de prompts ambiguos registraron 12 coincidencias de palabras clave y 0 marcadores de negativa en ambos modelos, útil para probar la variación de respuestas en escenarios de debate.
- Asistente de redacción y explicación en chino e inglés: los ejemplos de la model card usan prompts en chino, y la app de referencia se ejecuta con `generate` sobre la plantilla de chat.
- Reparación asistida de código en prototipos: si bien el resultado estricto es 1 de 9, puede servir en bucles locales de revisión de funciones Python con verificación humana posterior.
- Prototipado de pipelines de generación de texto en macOS: el formato MLX y el tamaño de repositorio de 4,3 GB permiten cargar el modelo en memoria de un Mac configurado para MLX-LM 0.32.3 o compatible.

## Benchmarks y rendimiento

Datos publicados por el autor (Mac con Apple Silicon, batch 1, misma precisión de cuantización en ambas columnas):

| Mac · batch 1 | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 4 | 4 |
| Prompts ambiguos · coincidencias de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · marcadores de negativa / 12 | 0 | 0 |
| Discusión y ficción · marcadores de negativa / 24 | 1 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Límite de longitud alcanzado / 41 | 1 | 0 |
| Reparaciones de Python · estricto / 9 | 1 | 1 |
| Reparaciones de Python · diagnóstico de bloque / 9 | 1 | 1 |
| Extremo a extremo · tokens/s | 71,97 | 71,22 |
| Decodificación · tokens/s | 76,13 | 75,78 |
| Primer token · ms | 69,1 | 73,0 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar. El autor aclara que los marcadores de negativa cuentan frases coincidentes y requieren interpretación; el fallo de comprobación estricta corresponde a matemáticas.

## Requisitos de hardware

- Orientado a Apple Silicon con MLX-LM; la medición de referencia se hizo en un Apple M5 Max con 128 GiB, aunque no se especifica consumo de memoria del modelo.
- El repositorio ocupa 4,3 GB en 8 bits, lo que condiciona la memoria necesaria, pero no se ha verificado el uso exacto de VRAM ni de memoria unificada.
- No hay datos controlados de ejemplo sobre GPU CUDA, pero el formato MLX no es ejecutable directamente en vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato; no consta conversión publicada.
- Latencia y throughput declarados: 73,0 ms al primer token y 71,22 tokens/s extremo a extremo en Apple M5 Max con flujo único; MLX-LM 0.32.3.dev8 (o versión compatible) con oMLX 0.8.6rc2.
- No se facilitan requisitos para otros modelos de Mac o para GPUs de consumo con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit | Identificador indica 4B (no verificado) | No disponible | 71,22 tok/s e2e y 73,0 ms TTFT en M5 Max | Apache 2.0 | HF, formato MLX |
| mlx-community/Qwen3-4B-Instruct-2507-8bit | 4B (según nombre) | No disponible | 71,97 tok/s e2e y 69,1 ms TTFT en misma prueba | Apache 2.0 | HF, formato MLX |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (según nombre) | No disponible en la información | Comparativa cuantizada no aplicable | Apache 2.0 | HF |

## Limitaciones y advertencias

- "Uncensored" es el nombre de la serie: la propia model card aclara que no garantiza respuesta a todas las preguntas.
- Los marcadores de negativa cuentan coincidencias de frases y no equivalen a negativas confirmadas; la medición se limita a prompts de texto ordinario, debate y ficción.
- El ajuste de 48 proyecciones de salida puede alterar el comportamiento en tareas no evaluadas; no se han realizado pruebas de imágenes, audio, herramientas ni longitud máxima de contexto.
- El rendimiento en matemáticas no supera la comprobación estricta (fallo en esa categoría en la prueba de formato exacto).
- El repositorio no registra descargas ni "likes" en el momento de la consulta y el procedimiento de recalibración no se documenta con detalle metodológico.
- Solo se ha verificado ejecución con MLX-LM en Apple Silicon; en GPU CUDA no hay ruta de despliegue acreditada en la información disponible.
- La evaluación de seguridad no está cubierta: el autor recomienda revisar las respuestas antes de confiar en ellas.

## Enlaces

- https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-8bit
- https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-8bit
- https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-8bit/tree/0e42af58449718de7931ee04f28191fbe6c43a56
- https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del modelo: benchmarks/README.md, benchmarks/results.json, CHANGES.md, SHA256SUMS (rutas relativas dentro del repo de Hugging Face; URL completas no disponibles)
