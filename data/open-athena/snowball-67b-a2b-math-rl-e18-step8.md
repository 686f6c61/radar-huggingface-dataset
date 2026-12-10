# open-athena/Snowball-67B-A2B-Math-RL-E18-Step8

## Resumen

Snowball-67B-A2B-Math-RL-E18-Step8 es un checkpoint de investigación publicado por open-athena, el brazo de publicación del proyecto Marin. Se trata del estado exacto del paso 8 de un experimento de aprendizaje por refuerzo (RL) sobre matemáticas, dentro de la campaña denominada Snowball 67B-A2B. No es un modelo listo para producción: es un artefacto de investigación cuyo valor depende de que se preserve íntegramente el estado del router congelado con el que fue entrenado.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 67.078.876.160 parámetros totales y un esquema de activación A2B (aproximadamente 2 mil millones de parámetros activos por token), construida sobre la infraestructura Marin y con la etiqueta de arquitectura `grug_moe`. El entrenamiento consistió en RL con recompensa verificable sobre problemas matemáticos (RLVR math), partiendo de un checkpoint base de la campaña Snowball a 5,7 billones de tokens.

Su relevancia es doble: por un lado, documenta un resultado concreto de la campaña (37,33 en AIME24, 83,00 en MATH-500 y 13,33 en OlympiadBench sobre conjuntos held-out); por otro, advierte explícitamente de un problema de integridad de router que invalida exportaciones antiguas con nombres similares. Cualquier uso debe tratar el artefacto como material de reproducción experimental, no como un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `grug_moe`, ecosistema Marin); esquema A2B |
| Parámetros totales | 67.078.876.160 |
| Parámetros activos | aproximadamente 2B (según el sufijo A2B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y shards) |
| Tamaño del repositorio | 134,2 GB |
| Pipeline declarado | reinforcement-learning |
| Descargas / likes | 19 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos etiquetado como `grug_moe` dentro del stack Marin. El nombre A2B indica activación dispersa de aproximadamente 2B parámetros por token sobre un total de 67B, lo que sitúa al modelo en la categoría de MoE de gran capacidad y bajo coste de inferencia relativo. El checkpoint conserva el tokenizador, `config.json` y todos los shards referenciados por el índice safetensors, que deben mantenerse juntos para que la carga sea correcta.

El entrenamiento parte de un estado Snowball a 5,7 billones de tokens y aplica RL con recompensa verificable sobre matemáticas (RLVR math) mediante SkyRL, en el brazo experimental E18, con router congelado y sesgo de router fijo. El checkpoint publicado corresponde al paso global 8 de esa política. La innovación técnica central no es la arquitectura sino la integridad del router: el autor afirma deriva cero respecto al estado inicial a 5,7T y advierte de que exportaciones antiguas con router mutable colapsan en inferencia. No se documentan en la información disponible el número de tokens de RL, la composición del dataset ni si hubo DPO u otras fases de alineamiento.

## Capacidades

- Razonamiento matemático: resolución de problemas de competición (AIME, MATH, OlympiadBench) como tarea principal de entrenamiento.
- Generación de texto y razonamiento de cadena larga en el dominio matemático, presumiblemente con etiquetas think, aunque la model card no lo confirma.
- Razonamiento agéntico: la ruta de artefacto de origen incluye el sufijo `agentic`, lo que sugiere entrenamiento con interacción multi-paso, si bien no se detallan las herramientas soportadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Visión, audio o modalidades adicionales: no disponible.
- Modo thinking explícito: no confirmado en la documentación.

## Casos de uso

- Reproducción de experimentos de RLVR: cargar el checkpoint junto con el tokenizador y los shards para replicar las puntuaciones reportadas en AIME24, MATH-500 y OlympiadBench bajo el mismo protocolo de evaluación.
- Investigación sobre integridad de routers en MoE: comparar el comportamiento de este checkpoint con router congelado frente a exportaciones antiguas de router mutable para estudiar el colapso en inferencia.
- Estudio de dinámica de RL a corto plazo: analizar cómo evoluciona la política entre pasos globales de entrenamiento (este es el paso 8) y qué señales de sobreajuste o deriva aparecen.
- Auditoría de evaluaciones matemáticas: usar el archivo de evidencias y `MATH_EVALS.md` para revisar los caveats de evaluación y contrastar metodologías de benchmark.
- Base para experimentos de continuación: servir como punto de partida controlado para nuevas rondas de RL manteniendo el router congelado, útil en laboratorios que estudian estabilidad de entrenamiento.
- Docencia e investigación académica: material para cursos o papers sobre MoE dispersos y entrenamiento con recompensas verificables, siempre con expectativas de calidad de checkpoint intermedio y no de producto final.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 37,33 |
| MATH-500 | 83,00 |
| OlympiadBench | 13,33 |

Estos son los únicos datos publicados en la información disponible. El autor indica que fueron los mejores absolutos de la campaña en AIME24 y MATH-500, y remite a `MATH_EVALS.md` para los caveats de evaluación. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 67B parámetros totales, en BF16 se requieren aproximadamente 134 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 67 GB y en 4 bits a unos 34 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: para BF16, múltiples A100 80GB o H100 80GB (al menos 2-4 unidades); para cuantización agresiva, una sola H100 80GB o A100 80GB podría ser suficiente.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni en 8 bits; en 4 bits sería muy ajustado y requeriría offloading, con rendimiento degradado. No hay GGUF oficial, por lo que llama.cpp u Ollama no son viables sin conversión propia.
- Despliegue: vLLM o TGI con soporte MoE para safetensors; requiere preservar `config.json`, tokenizador e índice de shards. No se documenta soporte en llama.cpp, Ollama ni MLX.
- Latencia y throughput: no disponibles. Al ser un artefacto de investigación con router congelado, el rendimiento en producción no está caracterizado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma campaña ni alternativas de referencia con parámetros, contexto, rendimiento y licencia verificables. Las únicas referencias son las exportaciones antiguas `laion/rl-snowball-*`, que el autor desaconseja explícitamente por su router mutable.

## Limitaciones y advertencias

- Artefacto de investigación, no release de producción: el propio autor indica que su utilidad es limitada salvo que se preserve la integridad del router congelado.
- Riesgo de sustitución: repositorios con nombres parecidos (`laion/rl-snowball-*`) pueden contener exportaciones con router mutable que colapsan en inferencia; no son intercambiables.
- Integridad de ficheros: deben conservarse juntos `config.json`, tokenizador y todos los shards del índice safetensors; una carga parcial o mezclada puede producir resultados inválidos.
- Licencia `other`: no se detallan los términos; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Idiomas y contexto no declarados: no hay garantías de comportamiento multilingüe ni de ventana de contexto.
- Riesgo de alucinación: no evaluado en la documentación; al ser un checkpoint intermedio de RL matemático, la generalización fuera del dominio es incierta.
- Sesgos: no documentados.
- Resultados de benchmarks con caveats: el autor remite a `MATH_EVALS.md`; no deben citarse sin revisar las condiciones de evaluación.
- Fecha de creación declarada en 2026-09-20, posterior a la fecha habitual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo en pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E18-Step8
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
