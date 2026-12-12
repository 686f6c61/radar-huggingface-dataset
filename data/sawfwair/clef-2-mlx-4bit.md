# Sawfwair/Clef-2-MLX-4bit

## Resumen

Clef-2-MLX-4bit es una conversión cuantizada a 4 bits del modelo Cloudflare Clef 2, publicada por el usuario Sawfwair para su uso con el runtime mere.run sobre Apple Silicon. El modelo base es un Qwen4-35B-A3B (arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del model card), y esta versión empaqueta los pesos en formato MLX de precisión mixta para reducir el espacio en disco y la huella de memoria en equipos con memoria unificada.

Clef 2 no es un modelo generativo conversacional al uso: su función es puntuar un conjunto de respuestas permitidas en una sola pasada. Acepta entradas de texto, JSON estructurado, imágenes locales y arrays de fotogramas de vídeo, y devuelve elecciones, probabilidades verdadero/falso o puntuaciones. Esto lo orienta a tareas de clasificación, decisión estructurada y validación de campos, más que a la generación libre de texto.

La relevancia de esta ficha radica en que es una conversión muy específica: requiere un build de mere.run con soporte para el layout de expertos y cabecera de esquema conjunto del modelo. Un cargador MLX genérico no puede ejecutarlo. El pack ocupa 39,7 GB, un 65,1 % menos que el payload BF16 original de 113,87 GB, y mantiene en BF16 las capas de atención, routers, expertos compartidos, embeddings, codificador visual y cabecera de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con cabecera de decisión conjunta y layout de expertos y n-gram personalizado |
| Parametros totales | 55.964.637.040 (dato de safetensors) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | 16.384 tokens (límite del runtime mere.run) |
| Tipos de cuantizacion | 4 bits afín por grupos de 32 pesos (escala y sesgo BF16), ~5 bits por peso empaquetado con overhead; capas críticas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, precisión mixta) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con proyecciones gate/up fusionadas que la conversión separa. El checkpoint cuantizado empaqueta las 120 proyecciones de expertos enrutados y 128 fragmentos n-gram con códigos afines de cuatro bits. Cada grupo de 32 pesos almacena además una escala y un sesgo en BF16. La conversión minimiza el error de reconstrucción cuadrático dentro de cada grupo, sin usar prompts ni etiquetas de evaluación. Se omiten los pesos de predicción multi-token no utilizados y se regeneran en tiempo de ejecución los buffers hash deterministas.

Las capas de atención, routers, expertos compartidos, embeddings, codificador visual y cabecera de decisión se mantienen en BF16. El modelo incorpora una cabecera de esquema conjunto que permite puntuar respuestas candidatas en una sola pasada, incluyendo preguntas de tipo elección, verdadero/falso y criterios definidos por el usuario. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Puntuación de conjuntos de respuestas permitidas en una sola pasada (choice, true/false, criterios con descripciones).
- Procesamiento de texto y JSON estructurado como estado de entrada.
- Procesamiento de imágenes locales y arrays de fotogramas de vídeo (multimodal).
- Salida de probabilidades y puntuaciones para cada opción, útil para umbrales configurables.
- Soporte de tareas de clasificación y validación de campos estructurados.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento multi-paso o thinking: no disponible.

## Casos de uso

- Validación de facturas y estados de pago: el modelo recibe un JSON con el estado de la factura y responde a preguntas como si el total supera un umbral o cuál es el estado, devolviendo probabilidades calibradas para automatizar la revisión.
- Clasificación de documentos con opciones cerradas: dado un texto y un conjunto de categorías con descripciones, el modelo puntúa cada categoría y permite fijar un umbral de confianza antes de enrutar el documento.
- Verificación de campos en pipelines de datos: se puede usar para comprobar si un campo estructurado cumple una condición (verdadero/falso) sin generar texto libre, lo que simplifica la integración en sistemas deterministas.
- Inspección visual de imágenes: con el codificador visual en BF16, puede responder preguntas de reconocimiento simple de color o de presencia de elementos en imágenes locales, útil en controles de calidad automatizados.
- Análisis de vídeo por fotogramas: acepta arrays de fotogramas repetidos y puede puntuar decisiones sobre secuencias, adecuado para prototipos de monitorización visual.
- Evaluación de respuestas en sistemas de anotación: permite puntuar candidatos generados por otros modelos contra criterios definidos, actuando como juez de clasificación en un pipeline de evaluación.
- Decisión estructurada en local: al ejecutarse con mere.run sobre Apple Silicon, encaja en flujos de trabajo que requieren que los datos no salgan del equipo, como el análisis de documentos internos.

## Benchmarks y rendimiento

Los datos de evaluación del autor comparan BF16 y Q4 sobre tareas de validación de SuperGLUE y una muestra de BoolQ, ejecutados en un Apple M5 Max con 128 GiB de memoria unificada.

| Tarea de validación | BF16 correctas | Q4 correctas | Misma decisión |
|---|---:|---:|---:|
| COPA | 99/100 | 100/100 | 99/100 |
| CB | 51/56 | 51/56 | 56/56 |
| BoolQ (muestra) | 59/64 | 59/64 | 62/64 |
| Total | 209/220 | 210/220 | 217/220 |

La pérdida logarítmica de validación pasó de 0,1300 a 0,1329. El Q4 corrigió dos errores e introdujo uno. El autor advierte que la muestra es pequeña y no establece paridad general de precisión. La huella de memoria observada fue de 30,93 GB para Q4 y 75,39 GB para BF16 en la misma carga de trabajo.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 30,93 GB observados en Q4 sobre M5 Max con 128 GiB; se recomienda margen adicional para macOS y otras aplicaciones.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M5 Max observado); no se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en GPU de consumo: no disponible para NVIDIA; en Apple Silicon requiere configuraciones de gama alta con al menos ~32 GB de memoria unificada para Q4, aunque el autor no garantiza ese mínimo.
- Opciones de despliegue: exclusivamente mere.run con soporte de Clef 2 en precisión mixta; un cargador MLX genérico no puede ejecutarlo.
- Almacenamiento: se recomienda SSD local rápido, ya que el runtime lee filas n-gram del disco según sea necesario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-MLX-4bit | 55.964.637.040 | 16.384 (runtime) | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Alternativas de clasificación de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de clasificación estructurada con las mismas características en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: está diseñado para puntuar respuestas candidatas, por lo que no sirve para chat conversacional genérico.
- Requiere un runtime específico (mere.run con soporte de Clef 2); no funciona con cargadores MLX estándar ni con llama.cpp, vLLM u Ollama.
- El contexto está limitado a 16.384 tokens en este runtime.
- La evaluación se basa en muestras pequeñas (220 ejemplos en total) y el propio autor advierte que no demuestra paridad general de precisión.
- La pérdida logarítmica empeora ligeramente en Q4 (0,1300 a 0,1329); se recomienda calibrar umbrales de probabilidad con datos representativos.
- El rendimiento en GPU NVIDIA no está documentado; la conversión está orientada a Apple Silicon.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación; al tratarse de clasificación con opciones cerradas, el riesgo se limita a la elección entre opciones permitidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Cloudflare y a Sawfwair por los pesos modificados.
- El modelo base es un Qwen4-35B-A3B; la información sobre sus datos de entrenamiento y sesgos no está incluida en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Sawfwair/Clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio mere.run: https://github.com/sawfwair/mere-run
- Dataset SuperGLUE: https://huggingface.co/datasets/aps/super_glue
- Manifiesto de conversión: ./conversion-manifest.json (referenciado en la model card)
- Recibo de evaluación: ./qualification.json (referenciado en la model card)
