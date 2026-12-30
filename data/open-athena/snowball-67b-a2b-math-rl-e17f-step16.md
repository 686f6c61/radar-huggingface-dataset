# open-athena/Snowball-67B-A2B-Math-RL-E17f-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E17f-Step16 es un checkpoint de investigación publicado por open-athena dentro de la campaña Snowball de Marin, orientada a experimentos de reinforcement learning sobre modelos de razonamiento matemático. El artefacto corresponde exactamente al paso 16 del brazo E17f de un experimento de RL matemático, seleccionado como último checkpoint utilizable antes del colapso observado en el paso 20. Por su nomenclatura, el modelo pertenece a la familia Snowball 67B-A2B, con arquitectura de mezcla de expertos (MoE) y esquema activo A2B (parámetros activos reducidos frente al total), implementada con la familia de kernels y configuración `grug_moe` sobre el stack Marin.

El modelo resuelve un problema muy concreto: servir como evidencia reproducible de un experimento de RL en matemáticas, con evaluación en AIME24, MATH-500 y OlympiadBench (14,00 / 60,80 / 9,33 respectivamente). No es un lanzamiento de producción: la model card insiste en que se trata de un artefacto de investigación con utilidad limitada salvo que se preserve la integridad del router congelado o se aplique reparación del sesgo del router. Su relevancia ahora radica en que documenta el fenómeno de colapso de checkpoints en campañas de RL a gran escala y ofrece un punto de referencia verificable para estudiar el deterioro del enrutamiento.

Los pesos se distribuyen en safetensors con un índice `model.safetensors.index.json` de 134,2 GB en el repositorio, junto con `config.json`, tokenizador y todos los shards, que deben conservarse conjuntamente para que la carga sea consistente. El estado del router se describe como "sesgo de router congelado, deriva cero", lo que contrasta con repositorios antiguos de nombre similar (`laion/rl-snowball-*`) que contienen exportaciones con router mutable y colapsan en inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo `grug_moe` sobre el stack Marin; detalles de capas y atención no disponibles |
| Parámetros totales | No disponible (la nomenclatura indica 67B, pero el recuento no está verificado) |
| Parámetros activos | No disponible (la nomenclatura indica A2B, sin cifra verificada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (indexado mediante `model.safetensors.index.json`); repo de 134,2 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos identificada en los tags como `grug_moe`, integrada en la infraestructura de entrenamiento Marin. La model card no detalla el número de capas, la dimensión del modelo, la configuración de atención ni el número de expertos por capa. El estado del router se declara explícitamente como congelado con sesgo fijo y deriva cero, lo que es una condición necesaria para la reproducibilidad del checkpoint: los artefactos con router mutable de la misma campaña colapsan durante la inferencia.

El entrenamiento corresponde a una fase de reinforcement learning matemático sobre el brazo E17f, con origen en una ejecución `rl-snowball-e17f-rno2a-deepscaler-frozen-sr-20260826-014936` y exportación del paso global 16. El nombre sugiere entrenamiento con datos DeepScaler y router congelado durante el RL, aunque la model card no detalla el volumen de tokens, la composición del dataset, el algoritmo de RL concreto ni si hubo fases previas de SFT o DPO. El checkpoint se eligió por ser el último utilizable antes del colapso del paso 20, lo que implica que la curva de entrenamiento degradó el rendimiento del modelo más allá de ese punto.

## Capacidades

- Generación de texto y razonamiento matemático en el dominio de competición (AIME24, MATH-500, OlympiadBench), con puntuaciones publicadas por el autor.
- Resolución de problemas matemáticos de nivel de olimpiada y bachillerato, orientada a evaluación mediante benchmarks estándar.
- Capacidad base de modelo de lenguaje derivada de la familia Snowball 67B-A2B, aunque no se documentan capacidades específicas adicionales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la información proporcionada.
- Integración con infraestructura Marin y kernel `grug_moe` para entrenamiento e inferencia bajo la configuración del autor.

## Casos de uso

- Reproducción de experimentos de RL matemático: cargar el checkpoint con `config.json`, tokenizador y todos los shards para reproducir las puntuaciones de AIME24, MATH-500 y OlympiadBench reportadas en el archivo de evidencia; es adecuado porque el estado del router está congelado y sin deriva.
- Estudio de colapso de checkpoints en RL: comparar este paso 16 con checkpoints posteriores (paso 20) del mismo brazo E17f para analizar cómo decae el enrutamiento y el rendimiento matemático.
- Auditoría de integridad de routers en modelos MoE: usar el sesgo de router congelado como referencia para detectar exportaciones defectuosas frente a los repositorios `laion/rl-snowball-*` con router mutable.
- Investigación sobre datos de entrenamiento matemático: analizar la contribución de datos DeepScaler en un régimen de RL con router congelado, empleando las métricas de evaluación publicadas como línea base.
- Generación de problemas matemáticos de dificultad controlada en laboratorio: aprovechar el dominio de razonamiento matemático en tareas de evaluación offline, no en producción.
- Validación de pipelines de carga de safetensors indexados: usar el repositorio (134,2 GB, múltiples shards con índice JSON) como caso de prueba para herramientas de despliegue y verificación de integridad de pesos.
- Referencia para comparación de métodos de reparación de router: servir como checkpoint "sano" frente al que medir técnicas de reparación de sesgo de router en modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| AIME24 | 14,00 | Held-out, checkpoint paso 16 del brazo E17f |
| MATH-500 | 60,80 | Held-out, checkpoint paso 16 del brazo E17f |
| OlympiadBench | 9,33 | Held-out, checkpoint paso 16 del brazo E17f |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las advertencias de evaluación se encuentran en `MATH_EVALS.md` dentro del archivo de evidencia enlazado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de la nomenclatura 67B-A2B; además, el repositorio ocupa 134,2 GB en safetensors sin cuantizar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no determinada; el tamaño del repositorio (134,2 GB) hace inviable la carga completa en GPUs de consumo sin cuantización, pero no se publican versiones cuantizadas.
- Opciones de despliegue: inferencia bajo la configuración del autor con el kernel `grug_moe` y el stack Marin; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E17f-Step16 | 67B-A2B en nomenclatura, sin verificar | No disponible | AIME24 14,00 / MATH-500 60,80 / OlympiadBench 9,33 | openmdw-1.1 | Hugging Face, 17 descargas, 0 likes |
| `laion/rl-snowball-*` (checkpoints relacionados) | No disponible | No disponible | No disponible; el autor indica que colapsan en inferencia por router mutable | No disponible | Repositorios de nombre similar, no sustituibles según la model card |
| Otros checkpoints del mismo brazo E17f (p. ej. paso 20) | No disponible | No disponible | No disponible; el autor indica colapso tras el paso 16 | No disponible | Misma campaña Marin |

No hay datos suficientes en la información proporcionada para comparar este artefacto con modelos externos de la misma categoría (por ejemplo, otros MoE matemáticos de 67B).

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card declara que el modelo no ha sido debidamente probado ni evaluado y que puede no ser seguro para uso en producción.
- El autor indica que la utilidad del checkpoint es limitada salvo que se preserve la integridad del router congelado o se aplique reparación del sesgo de router.
- Riesgo de colapso de inferencia si se sustituye por checkpoints de nombre similar (`laion/rl-snowball-*`) con router mutable; no son intercambiables.
- Selección del checkpoint condicionada al colapso observado en el paso 20: existe evidencia de degradación del rendimiento en pasos posteriores del mismo brazo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo es un artefacto de investigación sin evaluación de seguridad.
- Idiomas soportados: no disponible; no se especifica cobertura multilingüe.
- Restricciones de licencia: openmdw-1.1; el usuario debe verificar los términos de uso comercial de esa licencia antes de reutilizar el artefacto.
- Advertencia del autor: "Use at your own risk in production settings" y la expectativa de uso seguro, ético y responsable cumpliendo la legislación aplicable.
- Al cargar el modelo deben conservarse conjuntamente `config.json`, los ficheros del tokenizador y todos los shards referenciados por `model.safetensors.index.json`.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17f-Step16
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Origen del artefacto (ruta S3): s3://marin-us-east-02a/marin/users/benjaminfeuer/skyrl/rl-snowball-e17f-rno2a-deepscaler-frozen-sr-20260826-014936/exports/global_step_16/policy/
- Notas de evaluación: `MATH_EVALS.md` dentro del archivo de evidencia
