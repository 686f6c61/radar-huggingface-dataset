# open-athena/Snowball-67B-A2B-Math-RL-E17f-Step16

## Resumen

Snowball-67B-A2B-Math-RL-E17f-Step16 es un checkpoint de investigación publicado por la organización open-athena dentro de la campaña Snowball, un experimento de aprendizaje por refuerzo sobre matemáticas aplicado a un modelo de mezcla de expertos (MoE) de 67.078.876.160 parámetros totales. El modelo forma parte del ecosistema Marin y emplea la arquitectura `grug_moe`, una variante de transformer disperso orientada a entrenamiento a gran escala. Se trata de un artefacto de investigación, no de un producto listo para producción, y su model card lo declara explícitamente.

El checkpoint corresponde al brazo `E17f`, paso 16, descrito por el autor como el último checkpoint utilizable de ese brazo antes del colapso observado en el paso 20. Su relevancia es fundamentalmente metodológica: documenta un estado de router congelado (sin deriva del sesgo del router) y sirve como referencia reproducible para estudiar la estabilidad del enrutamiento en MoE durante RL. El autor advierte que repositorios de nombre similar con router mutable pueden colapsar en inferencia y no deben sustituir a este artefacto.

Los resultados declarados en el propio repositorio son modestos: 14,00 en AIME24, 60,80 en MATH-500 y 9,33 en OlympiadBench sobre conjuntos held-out. No hay información publicada sobre idiomas soportados, tipos de cuantización ni formato de pesos más allá de safetensors, y la licencia figura como "other" sin texto adicional en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | grug_moe (MoE, ecosistema Marin) |
| Parametros totales | 67.078.876.160 (67B) |
| Parametros activos | A2B (aproximadamente 2B activos, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea `grug_moe`, una arquitectura de mezcla de expertos del stack Marin. La nomenclatura "67B-A2B" indica 67B parámetros totales con aproximadamente 2B activos por token, lo que sitúa al modelo en la categoría de MoE disperso de gran anchura y bajo coste de inferencia por token. El checkpoint conserva un estado de router congelado con sesgo fijo y deriva cero, condición que el autor señala como imprescindible para que el modelo no colapse durante la inferencia.

El entrenamiento consistió en RL sobre tareas matemáticas (math-RL) partiendo del artefacto fuente `rl-snowball-e17f-rno2a-deepscaler-frozen-sr-20260826-014936`, con exportación en `global_step_16`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de SFT, RLHF o DPO más allá de la fase de RL matemático indicada. El checkpoint seleccionado es el último utilizable del brazo E17f antes del colapso en el paso 20, lo que sugiere un entrenamiento inestable en las etapas finales.

## Capacidades

- Generación de texto y razonamiento matemático, con resultados medidos en AIME24, MATH-500 y OlympiadBench.
- Razonamiento multi-paso orientado a problemas de competición matemática.
- Entrenamiento mediante RL sobre recompensas de matemáticas, lo que favorece cadenas de razonamiento largas.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Modo thinking explícito: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre estabilidad de routers en MoE: el checkpoint sirve como referencia de router congelado para comparar contra exportaciones con router mutable que colapsan, tal como advierte el autor.
- Reproducción de experimentos de RL matemático: permite replicar la fila reportada del brazo E17f, paso 16, con las mismas condiciones de evaluación.
- Estudio de colapso en entrenamiento RL: al ser el último checkpoint antes del colapso del paso 20, es útil para analizar qué señales preceden a la degradación del modelo.
- Evaluación comparativa de checkpoints intermedios: útil para trazar curvas de rendimiento en AIME24, MATH-500 y OlympiadBench a lo largo del entrenamiento.
- Docencia e investigación académica: adecuado para cursos o trabajos que estudien MoE dispersos y dinámica de enrutamiento, no para aplicaciones de usuario final.
- Auditoría de artefactos de investigación: el repositorio incluye referencias a un archivo de evidencia con `MATH_EVALS.md`, lo que facilita la verificación de resultados y la trazabilidad del experimento.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 14,00 |
| MATH-500 | 60,80 |
| OlympiadBench | 9,33 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 67B parámetros totales en safetensors, la carga en precisión completa requiere del orden de 134 GB, coherente con el tamaño del repo (134,2 GB); en cuantización de 8 bits se situaría alrededor de 67 GB y en 4 bits alrededor de 34 GB, estimaciones no verificadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, un despliegue en precisión completa requeriría múltiples A100/H100 de 80 GB; no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no disponible; improbable en precisión completa, posible en cuantizaciones agresivas no publicadas.
- Opciones de despliegue: no disponible. El autor no documenta soporte para vLLM, llama.cpp, Ollama o TGI, y advierte que el modelo puede colapsar si no se preserva la integridad del router congelado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (MoE de ~67B con ~2B activos) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no es una versión de producción y que su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de colapso en inferencia: repositorios de nombre similar con router mutable pueden colapsar; no deben sustituir a este checkpoint.
- Inestabilidad del entrenamiento: el propio autor señala un colapso en el paso 20, lo que sugiere que el estado del modelo es frágil.
- Rendimiento matemático limitado: 14,00 en AIME24 y 9,33 en OlympiadBench son resultados bajos en términos absolutos.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Licencia "other" sin texto adicional: no se puede confirmar si el uso comercial está permitido; hay que consultar los términos del ecosistema Marin antes de cualquier uso.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Integridad de artefactos: deben conservarse juntos `config.json`, los ficheros del tokenizer y todos los shards indicados por `model.safetensors.index.json`.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E17f-Step16
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia (dataset): https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Artefacto fuente: `s3://marin-us-east-02a/marin/users/benjaminfeuer/skyrl/rl-snowball-e17f-rno2a-deepscaler-frozen-sr-20260826-014936/exports/global_step_16/policy/`
