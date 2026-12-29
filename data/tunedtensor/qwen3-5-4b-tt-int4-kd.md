# tunedtensor/Qwen3.5-4B-TT-INT4-KD

## Resumen
Qwen3.5-4B-TT-INT4-KD es un checkpoint de investigación de texto publicado por tunedtensor, derivado de Qwen/Qwen3.5-4B, en el que se aplica cuantización INT4 y una corrección aprendida de rango 8 mediante destilación de conocimiento. El objetivo declarado no es ofrecer un modelo listo para producción, sino comprobar experimentalmente si una corrección pequeña y entrenada específicamente mejora el comportamiento de la versión cuantizada a 4 bits frente a un control sin corrección.

El modelo conserva 4.206 mil millones de parámetros de texto (los pesos de visión y auxiliares del original quedan excluidos) y ocupa 2,40 GB en disco, con dos ficheros de pesos que incluyen tanto la variante control de 4 bits como la variante corregida. La conclusión del autor es negativa: la corrección publicada obtiene 77,00% en su evaluación original frente al 76,60% del control, pero al repetir el entrenamiento con la misma semilla y hardware la nueva corrección puntúa 76,55%, por lo que no se observa una ganancia consistente.

Su relevancia ahora es doble: por un lado, ofrece un caso reproducible y transparente de cuantización más adaptación ligera sobre un modelo de 4B; por otro, advierte de un problema metodológico real, la sensibilidad de las técnicas de destilación de bajo rango a la variabilidad del entrenamiento. La integración no es estándar: requiere el cargador propietario TT 0.36.0 y no funciona con `from_pretrained` de Transformers ni con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto derivado de Qwen3.5-4B (sin pesos de visión ni auxiliares) |
| Parametros totales | 4.206 mil millones de parámetros de texto |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | INT4 con escala y offset afines por cada 64 pesos; parámetros sensibles menores a precisión de origen; corrección extra de rango 8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de tunedtensor (2,40 GB en disco); requiere el cargador TT 0.36.0 para reconstruir tensores BF16 en memoria |
| Parametros de la correccion | 15.237.120 (rango 8), 30,5 MB |
| Tamaño del repo | 2,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), del que se extrae únicamente el submodelo de texto, excluyendo visión y pesos auxiliares. Las matrices cuantizables se cuantizan a INT4 con una escala y un offset afines por cada grupo de 64 pesos; los parámetros pequeños o sensibles mantienen su precisión original. Sobre esa base congelada se añade una corrección de rango 8 con 15.237.120 parámetros, que el cargador aplica al reconstruir los tensores en BF16.

El entrenamiento consistió en destilación de conocimiento del profesor BF16 (8.412 GB) hacia el estudiante cuantizado congelado, durante 96 pasos de AdamW sobre 49.152 tokens procedentes de 2.872 prompts deduplicados del dataset `mlabonne/harmless_alpaca`, minimizando la divergencia KL entre las probabilidades de siguiente token del profesor y del estudiante. La selección se hizo con una muestra de validación disjunta de 2.048 tokens y 119 prompts, eligiendo el paso 96 como mejor KL. Tanto el profesor BF16 como el estudiante cuantizado permanecieron congelados durante todo el proceso; solo se entrenó la corrección. La ejecución original consumió unos 26,3 GB de asignaciones CUDA durante el entrenamiento en un DGX Spark (NVIDIA GB10).

## Capacidades
- Generación de texto en inglés en modo conversacional y de respuesta a preguntas.
- Resolución de preguntas de opción múltiple, dentro de los conjuntos evaluados: ARC-Challenge, WinoGrande, HellaSwag y MMLU.
- Razonamiento de conocimiento general y sentido común limitado a los dominios cubiertos por esos benchmarks.
- No hay datos sobre soporte de tool calling o function calling en la información proporcionada.
- No hay datos sobre capacidad de agentes ni razonamiento multi-paso en la información proporcionada.
- Solo inglés: el autor declara explícitamente `en` como único idioma.
- Se distribuye con la variante control de 4 bits (sin corrección) accesible mediante el flag `--before-distillation` del script de ejemplo.

## Casos de uso
- Evaluación reproducible de cuantización INT4 en modelos de 4B: el repo incluye la especificación `builtin:qwen35-4b-int4` para relanzar el pipeline completo de cuantización y destilación con `tt pipeline run`, útil para investigadores que quieren medir la pérdida real de cuantizar Qwen3.5-4B.
- Investigación sobre sensibilidad de destilación de bajo rango: el contraste entre las dos repeticiones (77,00% y 76,55%) permite estudiar la varianza de las técnicas de destilación con correcciones de rango pequeño.
- Punto de partida para experimentos de corrección sobre modelos congelados: la corrección de solo 30,5 MB y los scripts de entrenamiento del repo permiten probar nuevas configuraciones de rango, tasas de aprendizaje o datasets sin tocar los pesos base.
- Prototipado de despliegue en memoria compartida: el ejemplo del autor se ejecuta en un DGX Spark (GB10) con un pico de 15,37 GiB de asignaciones CUDA, un escenario relevante para sistemas embebidos con memoria unificada.
- Tests de regresión en pipelines propios de tunedtensor: el script `reply.py` con el prompt de capital de Francia (`Paris`) sirve como comprobación de humo del cargador y de las herramientas de descarga.
- Análisis de seguridad de modelos cuantizados: el autor advierte que no se realizó evaluación de seguridad separada; el modelo puede usarse como sujeto de estudio en auditorías de sesgos y seguridad de checkpoints destilados.

## Benchmarks y rendimiento
La evaluación se realizó sobre 2.000 preguntas de opción múltiple (dos muestras disjuntas, 250 preguntas de cada uno de ARC-Challenge, WinoGrande, HellaSwag y MMLU), restringiendo la puntuación a las opciones de respuesta.

| Variante | Pesos de texto | Ejecución original | Repetición |
|---|---:|---:|---:|
| Profesor BF16 | 8,412 GB | 78,15% | 78,15% |
| Control 4 bits | 2,373 GB | 76,60% | 76,60% |
| 4 bits con corrección de rango 8 | 2,403 GB | 77,00% | 76,55% |

El estudiante publicado obtiene 1.540/2.000 aciertos frente a 1.563 del BF16 y 1.532 del control. La corrección de 30,5 MB corrigió 29 errores del control e introdujo 21 errores nuevos. En la repetición, con los mismos pesos de 4 bits reproducidos exactamente, la corrección aprendida fue distinta y obtuvo 1.531/2.000. El autor subraya que estos resultados no miden tool calling, seguridad, chat abierto, calidad multilingüe ni latencia.

## Requisitos de hardware
- Inferencia en memoria CUDA: pico medido de 15,37 GiB de asignaciones de tensores CUDA y 16,83 GiB reservados por PyTorch, con PyTorch 2.13.0+cu130 y Transformers 5.15.0, para un prompt corto y límite de generación de 64 tokens. El propio autor indica que no ha medido un tamaño mínimo de GPU ni una ventaja de velocidad.
- Hardware de referencia: DGX Spark (NVIDIA GB10, memoria compartida), donde se obtuvieron las mediciones. Deben tenerse en cuenta la memoria de host, los drivers y los prompts largos, no incluidas en el pico.
- GPU recomendadas: no disponibles en la información proporcionada. El requisito explícito es una máquina CUDA con soporte BF16.
- Entrenamiento de una nueva corrección: unos 26,3 GB de asignaciones CUDA según la ejecución original en Spark, más memoria de host y sobrecarga del runtime.
- Despliegue: no compatible con `from_pretrained` de Transformers ni con llama.cpp. Solo funciona con el cargador de TT 0.36.0 mediante el repositorio `https://github.com/tunedtensor/TT` (etiqueta `v0.36.0`), el entorno bloqueado con `uv` y el proyecto `training/adapter`.
- Latencia y throughput: no disponibles; el autor declara no haber medido ventaja de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (BF16, profesor) | 4,206 mil millones (solo texto) | No disponible | 78,15% en el mismo conjunto | Apache 2.0 | Hugging Face (formato estándar) |
| Qwen3.5-4B TT INT4 (control) | 4,206 mil millones | No disponible | 76,60% | Apache 2.0 | Incluido en este repo, requiere cargador TT |
| Qwen3.5-4B TT INT4 KD (este) | 4,206 mil millones + 15,2 M de corrección | No disponible | 77,00% / 76,55% (dos ejecuciones) | Apache 2.0 | Hugging Face, requiere cargador TT |

No se dispone de datos sobre otros modelos cuantizados comparables en la información proporcionada; la comparación anterior se limita a las tres variantes evaluadas por el propio autor.

## Limitaciones y advertencias
- Ganancia no demostrada: la ventaja de la corrección sobre el control aparece en la ejecución original (77,00% frente a 76,60%) pero desaparece al repetir el entrenamiento (76,55%), por lo que no hay evidencia de mejora consistente.
- No es un modelo de producción: el autor lo etiqueta como checkpoint de investigación y recomienda empezar por el control de 4 bits para la carga de trabajo analizada.
- Restricción de formato: el layout personalizado solo lo carga el loader de TT 0.36.0; `from_pretrained` de Transformers y llama.cpp fallan directamente.
- Solo inglés: la model card declara `en` como único idioma; el rendimiento en castellano u otros idiomas no está evaluado.
- Sin evaluación de seguridad: no se realizó evaluación de seguridad separada y el autor indica que las respuestas generadas deben tratarse como no verificadas.
- Benchmarks limitados: los resultados miden únicamente opción múltiple en cuatro conjuntos y no cubren tool calling, chat abierto, calidad multilingüe ni latencia.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo es una cuantización de 4 bits de un modelo de 4B, con la pérdida añadida que ello implica.
- Memoria: el pico medido (15,37 GiB asignados, 16,83 GiB reservados) corresponde a un prompt corto y 64 tokens de generación; prompts más largos o mayor longitud de contexto requieren margen adicional.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones estándar de atribución y aviso de cambios (el repo incluye NOTICE y LICENSE).
- Dataset de destilación: `mlabonne/harmless_alpaca`; su composición y posibles sesgos no se detallan en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Repositorio TT (release v0.36.0): https://github.com/tunedtensor/TT/releases/tag/v0.36.0
- Cargador/codec de compresión: https://github.com/tunedtensor/TT/blob/v0.36.0/training/adapter/src/compression_codec.py
- Resultados comparativos completos: https://github.com/tunedtensor/TT/tree/v0.36.0/scripts/spark-kd/results-4b
- Resultados originales del benchmark: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/blob/main/benchmark.json
- Métricas de entrenamiento: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/blob/main/training.json
- Checksums: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/blob/main/SHA256SUMS
- Cambios: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/blob/main/NOTICE
- Licencia: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/blob/main/LICENSE
- Dataset de destilación: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Repositorio TT: https://github.com/tunedtensor/TT
