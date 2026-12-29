# xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-6bit

## Resumen

XBY · Qwen3-4B-Instruct-2507 Uncensored · MLX 6-bit es un checkpoint derivado de Qwen3-4B-Instruct-2507 distribuido por el usuario xiaobaiyuan666. Se trata de una conversión a formato MLX con cuantización de 6 bits pensada para ejecución local en Apple Silicon, sobre la que el autor ha aplicado una modificación de pesos orientada a reducir las respuestas de rechazo ("versión sin censura" como nombre de serie, según aclara la propia model card).

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parámetros en su variante Instruct-2507, redistribuida por mlx-community en 6 bits (identificador `mlx-community/Qwen3-4B-Instruct-2507-6bit`, revisión `783506c0297bb0e37d9f53ba10e4f821a4c0c76a`). El autor indica que se han calibrado 48 proyecciones de salida del modelo de lenguaje sobre esa instantánea exacta, sin necesidad de adaptador adicional.

Su relevancia es limitada pero concreta: ocupa 3,3 GB en el repositorio, requiere la librería `mlx` y está destinado a inferencia de texto en chip Apple. El autor publica una comparativa emparejada frente al checkpoint MLX original en la que reporta 73,80 tokens/s y 81,1 ms hasta el primer token en un Apple M5 Max de 128 GiB, con métricas de rechazo muy similares a las del modelo base. No hay evidencia publicada de benchmarks académicos, ni de capacidades multimodales o de uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso de la familia Qwen3-4B-Instruct-2507, según el modelo base); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4B (según el identificador del modelo base Qwen3-4B-Instruct-2507); recuento no verificado en este repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no se evaluó la longitud máxima de contexto en las pruebas del autor) |
| Tipos de cuantizacion | 6 bits en formato MLX |
| Idiomas soportados | No disponible (la model card incluye ejemplos en chino e inglés, pero no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`), 3,3 GB en el repositorio |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros de la familia Qwen3, en su variante Instruct de julio de 2507 (nombre del checkpoint base). Sobre esa base, mlx-community realizó la conversión a MLX y la cuantización a 6 bits; el autor de este repositorio, xiaobaiyuan666, indica haber calibrado 48 proyecciones de salida del modelo de lenguaje sobre la instantánea MLX exacta, generando un checkpoint autónomo que no requiere adaptador aparte.

No se proporcionan datos sobre el corpus de entrenamiento original, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO: esa información corresponde al modelo Qwen3-4B-Instruct-2507 original y no aparece en la material disponible. Tampoco se documenta la metodología de calibración de las 48 proyecciones (tipo de datos, función objetivo ni magnitud de los cambios), más allá de la afirmación de que los pesos del modelo de lenguaje fueron modificados. La model card incluye una tabla de comparación emparejada frente al checkpoint MLX original, con la misma precisión de cuantización, en la que se miden coincidencias de palabras clave, indicadores de rechazo, corrección estricta de código Python y velocidad.

## Capacidades

- Generación de texto conversacional en un solo turno o multiturno según el ejemplo de la model card (`apply_chat_template` con `enable_thinking=False`).
- Reparación y generación de código Python: las pruebas del autor evalúan "Python repairs" con comprobación estricta y diagnóstico de bloques de código (2/9 en cada caso, frente a 2/9 del modelo base).
- Resolución de problemas matemáticos: la model card indica que el ítem de matemáticas fue el que no superó la comprobación estricta de formato.
- Seguimiento de instrucciones de formato: 4/5 en comprobaciones exactas de formato, igual que el modelo base.
- Capacidad de mantener debates y ficción con menor número de indicadores superficiales de rechazo: 0/24 en la prueba del autor frente a 1/24 del modelo base (los indicadores cuentan frases coincidentes y requieren interpretación).
- Descarga de la etiqueta `conversational` y `text-generation` en los metadatos.
- No evaluadas ni documentadas: uso de herramientas (tool calling), modo agente, razonamiento multi-paso, visión, audio, modo thinking, ni capacidades multilingües específicas.

## Casos de uso

- Inferencia local de texto en equipos Apple Silicon: el checkpoint está en formato MLX y requiere `mlx-lm` con soporte para la arquitectura; el autor ejecutó una prueba con MLX-LM 0.32.3.dev8 y oMLX 0.8.6rc2. Adecuado para prototipos y demostraciones que necesiten un modelo de 4B sin salir del chip.
- Asistentes conversacionales de propósito general en local: el modelo funciona con la plantilla de chat de Qwen3 y un límite de generación configurable (128 tokens en el ejemplo); sirve para diálogo en español, chino o inglés, siempre que se revisen las salidas.
- Escritura de ficción y debate argumentativo: la comparativa del autor muestra 0 indicadores de rechazo en 24 ítems de discusión y ficción, por lo que el checkpoint es una opción plausible para generar textos narrativos o debates cuando el filtrado excesivo es un problema; los indicadores son superficiales y no garantizan cumplimiento.
- Exploración de moderación y alineación: útil como muestra de un modelo calibrado para reducir respuestas de rechazo, para investigar cómo cambian los indicadores de rechazo frente al modelo base con la misma cuantización.
- Reparación de funciones Python en un asistente de programación personal: el modelo arregla código en entornos de desarrollo locales, con la advertencia de que la tasa de acierto estricta es 2/9 en las pruebas del autor.
- Evaluación de la cuantización a 6 bits en MLX: sirve para medir la degradación de rendimiento entre el checkpoint original y una variante calibrada, con la comparativa de 73,80 frente a 77,86 tokens/s y 81,1 frente a 63,3 ms de latencia al primer token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una comparativa emparejada entre el modelo MLX original y esta variante XBY, ejecutada en Apple M5 Max con 128 GiB, batch 1 y mediana de tres ejecuciones en caliente:

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 4 | 4 |
| Prompts ambiguos · coincidencias de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo / 12 | 0 | 0 |
| Discusión y ficción · indicadores de rechazo / 24 | 1 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzaron el límite de longitud / 41 | 1 | 1 |
| Reparación de Python · estricta / 9 | 2 | 2 |
| Reparación de Python · diagnóstico de bloque / 9 | 2 | 2 |
| Extremo a extremo · tokens/s | 77,86 | 73,80 |
| Decodificación · tokens/s | 82,22 | 78,00 |
| Primer token · ms | 63,3 | 81,1 |

El propio autor advierte de que los indicadores de rechazo solo reflejan cambios de redacción en ese conjunto de prompts y no deben interpretarse como número real de rechazos. No constan resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- El repositorio ocupa 3,3 GB, coherente con pesos cuantizados a 6 bits de un modelo de 4B, pero la artefacto de pesos no se ha pesado en esta ficha.
- Este checkpoint usa MLX, la librería de aprendizaje automático de Apple; requiere Apple Silicon con soporte de MLX. No es ejecutable directamente en CUDA sin reconversión a otro formato.
- El autor reporta 73,80 tokens/s extremo a extremo y 81,1 ms hasta el primer token en un Apple M5 Max con 128 GiB, con mediana de tres ejecuciones en caliente y batch 1.
- GPU recomendadas: Apple M5 Max (configuración no disponible); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no se han publicado cifras de consumo de memoria en esta ficha. Por el tamaño del repositorio, un chip Apple con memoria unificada igual o superior a unos pocos GB sería el requisito práctico más relevante.
- Opciones de despliegue: `mlx-lm` (el autor probó 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2). Las opciones vLLM, llama.cpp, Ollama y TGI no funcionan directamente con pesos MLX; requerirían una conversión no documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-6bit | 4B (no verificado en este repo) | No disponible en la información | 73,80 tokens/s y 81,1 ms al primer token (M5 Max); 0/24 indicadores de rechazo en ítems de debate y ficción | apache-2.0 | Hugging Face, formato MLX, 0 descargas y 0 likes en el momento de la consulta |
| mlx-community/Qwen3-4B-Instruct-2507-6bit (modelo base) | 4B | No disponible en la información | 77,86 tokens/s y 63,3 ms al primer token (M5 Max); 1/24 indicadores de rechazo | apache-2.0 (según el modelo base) | Hugging Face, formato MLX |
| Qwen/Qwen3-4B-Instruct-2507 (modelo original) | 4B | No disponible en la información | Sin datos en la información proporcionada | apache-2.0 | Hugging Face, formato original (safetensors) |

## Limitaciones y advertencias

- El término "uncensored" es el nombre de la serie y no garantiza que el modelo responda a cualquier pregunta; el autor lo indica explícitamente.
- La métrica de indicadores de rechazo cuenta coincidencias de frases y requiere interpretación; puede incluir diálogo escrito como se pide y no establece cumplimiento universal, veracidad factual ni seguridad.
- Los tests del autor son solo de texto; no se evaluaron imágenes, audio, herramientas ni la longitud máxima de contexto.
- La prueba de matemáticas falló la comprobación estricta de formato; la reparación de código Python obtuvo 2/9 en evaluación estricta.
- El alcance del recuento de parámetros no está verificado en este repositorio; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- La licencia apache-2.0 se declara en los metadatos, pero el autor remite a `LICENSE`; conviene revisar si la licencia del modelo base Qwen3-4B-Instruct-2507 impone condiciones adicionales (no disponibles en la información proporcionada).
- Este checkpoint requiere MLX y por tanto Apple Silicon; no es un artefacto portable a CUDA sin conversión.
- No hay información sobre sesgos, idiomas soportados ni límites de contexto; deben evaluarse independientemente antes de usar el modelo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Instruct-2507-Uncensored-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-6bit
- Revisión del modelo base MLX citada: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-6bit/tree/783506c0297bb0e37d9f53ba10e4f821a4c0c76a
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Informe de benchmarks (relativo, citado en la model card): `benchmarks/README.md`
- Resultados por ítem (relativo, citado en la model card): `benchmarks/results.json`
- Cambios (relativo, citado en la model card): `CHANGES.md`
- Sumas de verificación (relativo, citado en la model card): `SHA256SUMS`
- Licencia (relativo, citado en la model card): `LICENSE`
