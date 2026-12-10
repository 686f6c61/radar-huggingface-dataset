# open-athena/Snowball-67B-A2B-Math-RL-Hero-v3g-Step12

## Resumen
Snowball-67B-A2B-Math-RL-Hero-v3g-Step12 es un checkpoint de investigación publicado por el colectivo open-athena, resultado de un experimento de aprendizaje por refuerzo (RLVR, reinforcement learning with verifiable rewards) sobre un modelo base de la familia Snowball, de 67.078 millones de parámetros totales y arquitectura MoE denominada grug_moe dentro del ecosistema Marin. El modelo está especializado en razonamiento matemático y se distribuye como artefacto científico, no como un lanzamiento de producción.

La relevancia de esta ficha es doble. Por un lado, documenta un punto concreto (arm hero-v3g, step 12) de una campaña de RL sobre matemáticas con contexto de 10.000 tokens, con métricas held-out reportadas (AIME24 19,33; MATH-500 64,80; OlympiadBench 18,67). Por otro, advierte de una peculiaridad crítica: el router del MoE está congelado con sesgo fijo, y exportaciones de nombre similar con router mutable colapsan en inferencia, lo que convierte la integridad del router en condición necesaria para que el artefacto sea utilizable.

El modelo no declara idiomas soportados ni una licencia estándar (licencia "other"), y su tamaño de repositorio es de 268,3 GB en safetensors. Está pensado para investigadores que quieran reproducir o auditar resultados de RL sobre matemáticas, no para despliegues de producto sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (grug_moe), familia Snowball / Marin |
| Parametros totales | 67.078.876.160 (67,08 B) |
| Parametros activos | A2B (aproximadamente 2 B activos, segun la nomenclatura del nombre; no se detalla el reparto exacto) |
| Longitud de contexto | 10.000 tokens (ctx10k, segun el identificador del experimento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (con model.safetensors.index.json y shards) |

## Arquitectura y entrenamiento
La arquitectura es un transformer con mezcla de expertos (MoE) etiquetado como grug_moe, integrado en la infraestructura Marin y en la línea Snowball. El nombre A2B indica del orden de 2.000 millones de parámetros activos por token sobre un total de 67.078 millones, un ratio de activación típico de los MoE de gran escala orientados a eficiencia de inferencia. El checkpoint corresponde al paso 12 del brazo hero-v3g de una campaña de RL con recompensas verificables sobre matemáticas (rlvrmath), con ventana de contexto de 10.000 tokens y entrenamiento gestionado mediante SkyRL según la ruta del artefacto fuente.

La innovación técnica central de este artefacto no es el algoritmo de RL, sino la gestión del router: el estado del router es un sesgo congelado (frozen router bias). El autor advierte explícitamente de que repositorios de nombre parecido con prefijo laion/rl-snowball-* pueden contener exportaciones con router mutable que colapsan bajo inferencia, por lo que este checkpoint solo es válido si se preservan conjuntamente config.json, los ficheros del tokenizer y todos los shards referenciados por el índice. No se detalla en la información disponible la composición del dataset de RL, el número de tokens de entrenamiento ni si hubo fases adicionales de DPO o RLHF aparte del RLVR matemático.

## Capacidades
- Razonamiento matemático: especialización principal, entrenado con RL sobre problemas verificables de competición (AIME, MATH, OlympiadBench).
- Generación de texto y razonamiento de varios pasos: el entrenamiento RLVR fomenta cadenas de razonamiento extensas, aunque no se documenta un modo "thinking" con etiquetas think explícitas.
- Resolución de problemas de matemáticas de nivel secundaria y olimpiada, con contexto de hasta 10.000 tokens para enunciados y desarrollos largos.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-turno con herramientas.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso
- Reproducción de experimentos de RLVR matemático: el checkpoint exacto del paso 12 permite replicar las métricas held-out reportadas y comparar contra otros brazos de la campaña Snowball, siempre que se respete la integridad del router congelado.
- Auditoría de colapso de router en MoE: sirve como referencia de un export con router congelado frente a exportaciones con router mutable que fallan en inferencia, útil para estudiar estabilidad de routing.
- Evaluación comparativa en benchmarks de matemáticas: uso del modelo como línea base de 67 B totales y ~2 B activos en AIME24, MATH-500 y OlympiadBench para calibrar el efecto del RL a corto plazo (paso 12).
- Generación de soluciones matemáticas largas: con 10.000 tokens de contexto puede alojar enunciados complejos y desarrollos extensos, adecuado para conjuntos de problemas de olimpiada en pipelines de evaluación automática.
- Investigación sobre eficiencia de MoE: el ratio 67 B/A2B permite estudiar el coste de inferencia y la calidad por token activo en tareas de razonamiento, comparándolo con modelos densos de tamaño similar.
- Estudio de artefactos de investigación y trazabilidad: la ruta S3 de origen, el issue de Marin y el archivo de evidencias permiten auditar la cadena de procedencia del checkpoint en trabajos de reproducibilidad.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 19,33 |
| MATH-500 | 64,80 |
| OlympiadBench | 18,67 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos. Las advertencias y caveats de evaluación están recogidos en MATH_EVALS.md dentro del archivo de evidencias.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (BF16): en torno a 134 GB solo para pesos, más caché KV y overhead; requiere múltiples GPU.
- Cuantización: no se documentan tipos soportados; al ser un checkpoint de investigación con router congelado, la cuantización puede alterar el comportamiento del routing y debe validarse antes de usarse.
- GPU recomendadas: para BF16, nodos con varias A100 80 GB o H100 80 GB; el modelo no cabe en una sola GPU de 80 GB en precisión completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones consumer habituales en precisión completa; requeriría cuantización agresiva no documentada y validación del router.
- Opciones de despliegue: no se especifican en la información disponible (vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto); debe verificarse compatibilidad con grug_moe antes de asumir soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Snowball-67B-A2B-Math-RL-Hero-v3g-Step12 | 67,08 B totales, ~2 B activos | 10.000 tokens | AIME24 19,33; MATH-500 64,80; OlympiadBench 18,67 | other | Hugging Face, artefacto de investigación |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma campaña con métricas publicadas que permitan una comparación rigurosa.

## Limitaciones y advertencias
- Artefacto de investigación, no un lanzamiento de producción: el propio autor indica que su utilidad es limitada salvo que se preserve la reparación del sesgo del router o la integridad del router congelado.
- Riesgo de sustitución: repositorios de nombre similar (laion/rl-snowball-*) pueden contener exportaciones con router mutable que colapsan en inferencia; no son intercambiables con este checkpoint.
- Integridad de ficheros: deben conservarse juntos config.json, los ficheros del tokenizer y todos los shards referenciados por model.safetensors.index.json; un shard perdido o renombrado invalida el artefacto.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier uso en producción.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe ni de calidad fuera del dominio matemático.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento RLVR matemático no garantiza veracidad fuera de dominios verificables.
- Sesgos: no documentados.
- Contexto limitado a 10.000 tokens, insuficiente para tareas de documentos largos o conversaciones multi-turno extensas.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-Hero-v3g-Step12
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencias y evaluaciones: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Repositorio Marin: https://github.com/marin-community/marin
