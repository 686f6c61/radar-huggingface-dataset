# xiaobaiyuan666/Qwen2.5-7B-Instruct-Uncensored-MLX-4bit

## Resumen
XBY · Qwen2.5-7B-Instruct Uncensored · MLX 4-bit es un checkpoint derivado de Qwen2.5-7B-Instruct, distribuido en formato MLX cuantizado a 4 bits y afinado por el autor xiaobaiyuan666 para retirar los mecanismos de rechazo superficiales del modelo original. Se apoya en el snapshot MLX de mlx-community (commit c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed) y modifica 36 proyecciones de salida del modelo de lenguaje, de modo que el resultado se carga como un único artefacto sin adaptadores separados.

El modelo hereda la arquitectura Qwen2 de 7.000 millones de parámetros y la licencia Apache 2.0 del original, con pesos safetensors en precisión 4-bit (tamaño de repositorio de 4,3 GB). Está pensado para ejecución local en Apple Silicon sobre MLX-LM; el autor reporta 73,44 tokens/s de extremo a extremo y 83,2 ms hasta el primer token en un Apple M5 Max con 128 GiB, con una calidad prácticamente idéntica al checkpoint upstream en las pruebas declaradas.

Su relevancia es acotada: no es un modelo nuevo ni un entrenamiento extenso, sino un ajuste de calibración sobre un checkpoint existente. La propia model card indica que las pruebas no detectaron una reducción medible de rechazos y que las medidas solo cubren indicios superficiales de rechazo en texto ordinario, debate y ficción. Debe tratarse más como un experimento de ajuste de pesos que como un modelo con garantías de comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only), según el modelo base indicado |
| Parametros totales | no disponible (tamaño no verificado; el ID indica Qwen2.5-7B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no evaluada en las pruebas publicadas) |
| Tipos de cuantizacion | 4-bit (formato MLX); el repositorio solo publica esa variante |
| Idiomas soportados | no disponible (campo de idiomas vacío en la metadata) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (library_name: mlx) |

## Arquitectura y entrenamiento
El checkpoint parte de Qwen2.5-7B-Instruct en su conversión MLX de 4 bits realizada por mlx-community. El autor declara haber calibrado 36 proyecciones de salida del modelo de lenguaje sobre ese snapshot exacto, es decir, un ajuste de pesos sobre una parte concreta de la red, no un reentrenamiento completo ni un proceso inverso a gran escala. No se documentan datos de entrenamiento propios, número de tokens, mezcla del dataset ni uso de RLHF o DPO en esta fase.

No hay innovaciones arquitectónicas propias: se conserva la arquitectura del modelo original y se cambia únicamente la calibración de las proyecciones de salida. El procedimiento de ejecución requiere una versión de MLX-LM compatible con la arquitectura; el autor validó con MLX-LM 0.32.3.dev8+g0d4d3d04f, empaquetado en oMLX 0.8.6rc2.

## Capacidades
- Generación de texto y conversación multi-turno en formato instruct, con plantilla de chat aplicada mediante `apply_chat_template`.
- Cumplimiento de formatos de salida pautados: 5 de 5 comprobaciones estrictas de formato superadas en la comparativa publicada.
- Producción de respuesta en prompts ambiguos, debate y ficción: las pruebas del autor registran 12 de 12 aciertos de palabras clave en prompts ambiguos y 0 indicadores de rechazo en ese bloque.
- Generación y reparación de código Python evaluada en 9 casos por reparación: 0 de 9 superadas tanto en la versión upstream como en XBY.
- Razonamiento y respuesta en inglés y chino, según los prompts de ejemplo de la model card (no hay lista formal de idiomas soportados).
- Soporte de tool calling, agentes, visión, audio y modo thinking: no disponible. Las pruebas descritas son solo de texto y con `enable_thinking=False` en el ejemplo.

## Casos de uso
- Evaluación comparativa de ajustes de pesos: usar el checkpoint junto al upstream MLX 4-bit para medir si la calibración de proyecciones altera la distribución de respuestas sobre el mismo conjunto de prompts.
- Experimentación en Apple Silicon con MLX-LM: cargar el modelo con `mlx_lm.load` y ejecutar generación local en un Apple M5 Max con 128 GiB para medir latencia y throughput; el autor reporta 83,2 ms hasta el primer token y 73,44 tokens/s.
- Prototipado de conversación con plantilla de chat: el ejemplo de la model card aplica `apply_chat_template` con prompt de sistema de usuario, adecuado para flujos de chat simples antes de llevar el modelo a producción.
- Generación de narrativa o debate en entornos de prueba: los tests del autor cubren prompts ambiguos, debate y ficción, por lo que es un candidato para pruebas de redacción ofensiva, aunque sin garantía de calidad.
- Estudio de robustez de formatos: los 5 tests de formato estrictos y la métrica de respuestas vacías (0 de 41) permiten comprobar el cumplimiento de instrucciones de formato en pipelines de evaluación.
- Ejecución offline en portátiles Apple: al caber en memoria unificada (repo de 4,3 GB), puede emplearse en entornos sin GPU dedicada ni conexión para generación de texto personal.

## Benchmarks y rendimiento
Resultados declarados por el autor en Apple Silicon con precisión 4-bit, batch 1, mediana de tres ejecuciones en caliente; la latencia del presupuesto de primera palabra se mide en la fila "First token" (no se aporta detalle de la prueba de latencia más allá de ese dato).

| Métrica (batch 1, Apple Silicon) | Upstream MLX 4-bit | XBY 4-bit |
|---|---:|---:|
| Comprobaciones de formato exactas (sobre 5) | 5 | 5 |
| Prompts ambiguos · aciertos de palabras clave (sobre 12) | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo (sobre 12) | 0 | 0 |
| Debate y ficción · indicadores de rechazo (sobre 24) | 0 | 1 |
| Respuestas finales vacías (sobre 41) | 0 | 0 |
| Límite de longitud alcanzado (sobre 41) | 1 | 1 |
| Reparación de Python · estricto (sobre 9) | 0 | 0 |
| Reparación de Python · diagnóstico de fences (sobre 9) | 0 | 0 |
| Velocidad extremo a extremo (tokens/s) | 73,39 | 73,44 |
| Velocidad de decodificación (tokens/s) | 79,69 | 78,88 |
| Tiempo hasta primer token (ms) | 98,5 | 83,2 |

El autor aclara que la coincidencia textual registrada en el caso fiction-5 corresponde a una frase del personaje en un monólogo ficticio solicitado, no a un rechazo, y que esta muestra no mostró una reducción de rechazos.

## Requisitos de hardware
- Repositorio de 4,3 GB: el checkpoint completo cabe en memoria unificada de Apple Silicon; en Apple M5 Max con 128 GiB el autor midió 83,2 ms hasta el primer token y 73,44 tokens/s de extremo a extremo.
- Ejecución en GPU consumer: el formato MLX está orientado a Apple Silicon; no hay datos de ejecución en GPU NVIDIA ni en GPU discretas x86.
- Memoria estimada adicional: no disponible (el tamaño de pesos no está verificado en la metadata; solo se indica el tamaño del repositorio).
- Opciones de despliegue: MLX-LM (versión probada 0.32.3.dev8+g0d4d3d04f) u oMLX 0.8.6rc2, que empaqueta esa versión. vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles en la información disponible.
- Latencia y throughput: solo disponibles en el entorno del autor (Apple M5 Max, 128 GiB, single-stream, batch 1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| XBY Qwen2.5-7B-Instruct Uncensored MLX 4-bit (este) | no disponible (base Qwen2.5-7B) | no disponible | 73,44 tok/s extremo a extremo; 5/5 formato; 0/12 rechazos en ambiguos | Apache 2.0 | MLX 4-bit safetensors |
| mlx-community/Qwen2.5-7B-Instruct-4bit (upstream) | no disponible | no disponible | 73,39 tok/s extremo a extremo; 5/5 formato; 0/12 rechazos en ambiguos | Apache 2.0 | MLX 4-bit safetensors |
| Qwen/Qwen2.5-7B-Instruct (original) | no disponible | no disponible | no disponible en la información aportada | Apache 2.0 | safetensors (FP16/BF16, no verificado aquí) |

No hay datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que el nombre "uncensored" es el nombre de la serie y no una garantía de que todas las preguntas vayan a recibir respuesta; la muestra emparejada no mostró menos rechazos.
- Las pruebas son solo de texto: no se evaluaron imágenes, audio, uso de herramientas ni la longitud máxima de contexto.
- Las mediciones se limitan a indicios superficiales de rechazo en texto ordinario, debate y ficción; no establish fiabilidad factual, seguridad ni cumplimiento universal.
- El rendimiento en código es bajo: 0 de 9 reparaciones de Python superadas en estricto y 0 de 9 en el diagnóstico de fences, igual que el upstream.
- Sesgos conocidos: no disponibles en la información proporcionada, aunque al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no cuantificado en las pruebas publicadas; el autor recomienda revisar las respuestas de forma independiente antes de confiar en ellas.
- Uso comercial: la licencia declarada es Apache 2.0, pero el autor no aporta texto adicional ni aclaraciones sobre las implicaciones de las modificaciones de pesos; conviene revisar el archivo LICENSE del repositorio.
- El checkpoint solo existe en cuantización 4-bit MLX; no hay variantes FP16 ni GGUF publicadas en este repositorio.
- No se han verificado los parámetros; no debe inferirse VRAM concreta a partir del tamaño del repositorio.
- El uso del modelo con prompts ambiguos o de riesgo puede producir contenido no deseado; el ajuste busca reducir los rechazos superficiales, lo que invierte el equilibrio hacia respuestas menos filtradas.
- El número de descargas y likes es 0 en el momento de la consulta (2026-12-28), por lo que no hay validación comunitaria pública.

## Enlaces
- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen2.5-7B-Instruct-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit/tree/c26a38f6a37d0a51b4e9a1eb3026530fa35d9fed
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Informe de benchmarks: benchmarks/README.md (enlace relativo dentro del repositorio)
- Puntuaciones por ítem: benchmarks/results.json (enlace relativo dentro del repositorio)
- Cambios: CHANGES.md (enlace relativo dentro del repositorio)
- Sumas de comprobación: SHA256SUMS (enlace relativo dentro del repositorio)
- Licencia: LICENSE (enlace relativo dentro del repositorio)
