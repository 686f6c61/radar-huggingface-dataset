# open-athena/Snowball-67B-A2B-Math-RL-E11-Step24

## Resumen

Snowball-67B-A2B-Math-RL-E11-Step24 es un checkpoint de investigación publicado por open-athena (en el ecosistema del proyecto Marin) como artefacto reproducible de un experimento de aprendizaje por refuerzo orientado a matemáticas. No es un modelo listo para producción: la propia model card lo califica de "research checkpoint" y advierte de que su utilidad depende de que se preserve la integridad del router congelado.

El modelo parte de una arquitectura de mezcla de expertos (MoE) de tipo grug_moe, con 67.078.876.160 parámetros totales y un diseño A2B (aproximadamente 2 mil millones de parámetros activos por token). El checkpoint corresponde al brazo E11, paso 24, del experimento Snowball de RL sobre matemáticas, y fue seleccionado como el mejor checkpoint de ese brazo en tres suites de evaluación.

Su relevancia es fundamentalmente metodológica: sirve como referencia exacta para reproducir una fila concreta del informe del experimento, junto con el archivo de evidencias y el issue del repositorio Marin. Cualquier uso práctico exige reconstruir el entorno de inferencia con el router congelado, ya que los repositorios antiguos con nombres similares (`laion/rl-snowball-*`) contienen exportaciones con router mutable que colapsan en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo grug_moe, ecosistema Marin |
| Parametros totales | 67.078.876.160 (67,08 mil millones) |
| Parametros activos | A2B (aproximadamente 2 mil millones activos por token, segun la nomenclatura del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver model card) |
| Formato de pesos | safetensors, con indexado mediante `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos denominada grug_moe dentro del stack Marin, con 67,08 mil millones de parámetros totales y un régimen de activación A2B (alrededor de 2 mil millones de parámetros activos por token). El entrenamiento combina un proceso de aprendizaje por refuerzo sobre tareas matemáticas, con un estado de router congelado (frozen router bias) como decisión técnica central del experimento. Esa congelación es precisamente lo que distingue a este artefacto de las exportaciones con router mutable que, según la model card, colapsan durante la inferencia.

El checkpoint corresponde al brazo E11, paso 24, de la campaña Snowball, y fue elegido como el mejor de ese brazo tras evaluar tres suites (AIME24, MATH-500 y OlympiadBench). La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del propio bucle de RL. El origen de los datos es el pipeline de SkyRL registrado en el bucket `marin-us-east-02a`, con un identificador de ejecución que apunta a un entrenamiento con deepscaler y dapo sobre el modelo base del experimento.

## Capacidades

- Generación de texto y razonamiento matemático: el checkpoint está optimizado mediante RL para resolver problemas de competición (AIME24, MATH-500, OlympiadBench).
- Razonamiento de varios pasos: el formato de entrenamiento con RL favorece cadenas de razonamiento extensas antes de la respuesta final.
- Capacidad de investigación reproducible: permite replicar exactamente una fila del informe del experimento Snowball.
- No se documentan capacidades de tool calling ni de function calling.
- No se documenta soporte explícito de agentes ni de razonamiento multi-turno con herramientas.
- Capacidades multilingües: no disponibles; la model card no declara idiomas soportados.
- No se documentan capacidades de visión, audio ni modo thinking con etiquetas explícitas.

## Casos de uso

- Reproducción de resultados de investigación: cargar el checkpoint con el router congelado y evaluar en AIME24, MATH-500 y OlympiadBench para verificar las puntuaciones reportadas (20,00 / 72,80 / 19,33) y comparar con el resto de brazos del experimento.
- Estudio de dinámica de routers en MoE: analizar por qué las exportaciones con router mutable colapsan frente a esta versión con sesgo de router congelado, usando el checkpoint como referencia controlada.
- Ablación de técnicas de RL para matemáticas: comparar el paso 24 del brazo E11 con otros pasos y brazos del mismo experimento para aislar el efecto del número de pasos de RL.
- Desarrollo de pipelines de evaluación matemática: integrar el modelo en un arnés de evaluación tipo SkyRL o similar para validar métricas de exact-match en problemas de competición.
- Docencia e investigación académica: usar el artefacto como ejemplo documentado de checkpoint intermedio de RL, con trazabilidad completa hasta el issue y el archivo de evidencias.
- Auditoría de artefactos de investigación: verificar la integridad de los shards y del indexado (`model.safetensors.index.json`) como parte de un proceso de revisión de reproducibilidad.

## Benchmarks y rendimiento

| Benchmark | Resultado (E11, paso 24) |
|---|---|
| AIME24 (held-out) | 20,00 |
| MATH-500 (held-out) | 72,80 |
| OlympiadBench (held-out) | 19,33 |

Estos son los únicos datos de rendimiento publicados en la información disponible. No se han publicado comparaciones con modelos similares ni resultados en otros benchmarks (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 134 GB solo para pesos, más overhead de activaciones y caché KV; se requiere un nodo multi-GPU.
- GPU recomendadas: 2x H100 80 GB o 4x A100 80 GB como mínimo para BF16; para FP8 se puede reducir a 2x A100 80 GB.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en precisión completa; requeriría cuantización agresiva a 4 bits, no publicada para este checkpoint.
- Opciones de despliegue: vLLM o TGI para serving con soporte MoE; llama.cpp y Ollama no están validados para esta arquitectura grug_moe.
- Latencia y throughput: no disponibles. El tamaño del repositorio (268,3 GB) sugiere pesos en varios formatos o precisión mixta, lo que condiciona el tiempo de carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E11-Step24 | 67,08 B totales, A2B activos | no disponible | other | Hugging Face, 17 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~67 B con RL matemático) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no de producción: la model card lo declara explícitamente y limita su utilidad sin reparación del sesgo de router o sin preservar el router congelado.
- Riesgo de confusión con repositorios antiguos: los `laion/rl-snowball-*` contienen exportaciones con router mutable que colapsan en inferencia; no son sustitutos válidos.
- Integridad del artefacto: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards referenciados por `model.safetensors.index.json`; mezclarlos con otras versiones rompe la reproducibilidad.
- Licencia "other": no se detallan términos de uso comercial; hay que consultar la model card y el repositorio Marin antes de cualquier despliegue.
- Idiomas y sesgos: no documentados; no hay información sobre sesgos conocidos ni sobre cobertura lingüística más allá del inglés técnico de las evaluaciones.
- Riesgo de alucinación: no cuantificado; los benchmarks reportados son de matemáticas y no permiten extrapolar fiabilidad en otros dominios.
- Contexto: no se especifica la longitud de ventana, lo que impide planificar cargas con prompts largos.
- Advertencia de seguridad de los autores: el uso debe cumplir la legislación aplicable y realizarse de forma ética y responsable.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E11-Step24
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Repositorio Marin: https://github.com/marin-community/marin
