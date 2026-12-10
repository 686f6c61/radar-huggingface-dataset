# open-athena/Snowball-67B-A2B-Math-RL-E2-Unreg-Step20

## Resumen

Snowball-67B-A2B-Math-RL-E2-Unreg-Step20 es un checkpoint de investigación liberado por la organización open-athena dentro de la campaña Snowball, un proyecto de experimentación con aprendizaje por refuerzo sobre modelos de razonamiento matemático. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 67.078.876.160 parámetros totales y aproximadamente 2.000 millones de parámetros activos por token (de ahí la denominación A2B), construido sobre la familia de herramientas Marin y con el formato de experto grug_moe. El checkpoint corresponde al paso 20 del brazo experimental "E2 unregularized" de un experimento de RL sobre matemáticas.

Su relevancia no reside en ser un modelo listo para producción, sino en ser un artefacto de investigación reproducible: el autor indica explícitamente que se trata del checkpoint exacto empleado para una fila reportada del experimento, con el estado del router reparado mediante sesgo (router-bias repaired) para evitar el colapso que sufren otras exportaciones con router mutable. Los resultados held-out reportados son AIME24 18,00, MATH-500 71,40 y OlympiadBench 14,67.

La ficha se basa únicamente en la información pública disponible en Hugging Face y en la model card del autor. Muchos datos técnicos habituales (idiomas, cuantizaciones publicadas, detalles de dataset) no están disponibles y se indican como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (grug_moe), familia Marin |
| Parámetros totales | 67.078.876.160 |
| Parámetros activos | aproximadamente 2.000 millones (denominación A2B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (con model.safetensors.index.json y shards) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con enrutamiento por token, identificada en los metadatos como grug_moe, dentro del ecosistema Marin. Con 67.000 millones de parámetros totales y unos 2.000 millones activos por token, el diseño busca un coste de inferencia comparable a un modelo denso de tamaño medio mientras conserva la capacidad de representación de un modelo grande. El checkpoint pertenece a la campaña Snowball, orientada a reforzar capacidades de razonamiento matemático mediante aprendizaje por refuerzo.

El entrenamiento reportado corresponde al brazo E2 unregularized del experimento de RL matemático, en el paso 20, seleccionado como el checkpoint final y con mejor agregado de ese brazo. Un aspecto técnico crítico es el estado del router: el autor indica que el sesgo del router fue reparado a partir de un estado SFT (router-bias repaired) y advierte que repositorios de nombre similar de la serie laion/rl-snowball-* pueden contener exportaciones con router mutable que colapsan en inferencia. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO más allá de la naturaleza de RL del experimento.

## Capacidades

- Razonamiento matemático: el modelo está entrenado y evaluado específicamente en tareas de competición matemática (AIME24, MATH-500, OlympiadBench).
- Generación de texto y razonamiento de varios pasos: propio de un modelo de lenguaje de 67B totales con RL orientado a cadenas de razonamiento.
- Resolución de problemas matemáticos con formato de respuesta final evaluable.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o multi-step reasoning con herramientas.
- Capacidades multilingües: no disponibles en la información publicada.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Investigación en aprendizaje por refuerzo para matemáticas: el checkpoint sirve como referencia reproducible del paso 20 del brazo E2 unregularized, útil para comparar curvas de entrenamiento y reproducir la fila reportada en el issue del experimento.
- Evaluación de robustez de routers MoE: al incluir un router con sesgo reparado, permite estudiar el colapso de enrutamiento en exportaciones con router mutable y validar técnicas de reparación.
- Reproducción de resultados en benchmarks de competición: adecuado para verificar los valores held-out de AIME24, MATH-500 y OlympiadBench en un entorno controlado.
- Estudio de eficiencia de MoE dispersos: con 67B totales y unos 2B activos, sirve para medir el equilibrio entre calidad y coste computacional en cargas de razonamiento matemático.
- Base para experimentos de destilación o ajuste posterior: el checkpoint puede emplearse como punto de partida en nuevos brazos de RL o SFT dentro del ecosistema Marin.
- Análisis de artefactos de investigación: útil para auditar la integridad de shards, index.json y tokenizer en pipelines de exportación de modelos.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor en la model card:

| Benchmark | Resultado |
|---|---|
| AIME24 | 18,00 |
| MATH-500 | 71,40 |
| OlympiadBench | 14,67 |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K) ni curvas de entrenamiento detalladas; las advertencias de evaluación se recogen en MATH_EVALS.md dentro del archivo de evidencias.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 134 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU.
- GPU recomendadas: clústeres con varias A100 80GB o H100 80GB para BF16; para cuantizaciones de 8 bits o 4 bits serían necesarias configuraciones multi-GPU de gama alta.
- No cabe en una GPU de consumo individual en precisión completa; una cuantización agresiva a 4 bits seguiría rondando los 35-40 GB de pesos, por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un artefacto de investigación con arquitectura MoE propia (grug_moe), la compatibilidad con frameworks estándar no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-E2-Unreg-Step20 | 67B | ~2B | no disponible | other | RL matemático, artefacto de investigación |
| Modelos MoE abiertos de escala similar (p. ej. familia Mixtral) | ~47B | ~13B | 32k (referencia) | Apache 2.0 (referencia) | Propósito general |
| Modelos matemáticos abiertos de 7B-70B | variable | densos | variable | variable | Razonamiento matemático |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; los datos de la fila de referencia son orientativos y no proceden de una evaluación conjunta.

## Limitaciones y advertencias

- Artefacto de investigación: el autor advierte explícitamente que no es una release de producción y que su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de colapso de enrutamiento: exportaciones con router mutable de la serie laion/rl-snowball-* pueden colapsar en inferencia; no deben sustituirse por este artefacto.
- Integridad de ficheros: deben conservarse juntos config.json, los ficheros del tokenizer y todos los shards referenciados por model.safetensors.index.json.
- Licencia "other": no se detallan términos de uso comercial; es necesario revisar las condiciones del autor antes de cualquier uso en producción.
- Idiomas y contexto no documentados: no hay información sobre cobertura multilingüe ni longitud de ventana, lo que limita su uso fuera de tareas matemáticas evaluadas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- Resultados de benchmarks con caveats de evaluación recogidos en MATH_EVALS.md; deben interpretarse en el contexto del experimento y no como rendimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E2-Unreg-Step20
- Issue del experimento: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
