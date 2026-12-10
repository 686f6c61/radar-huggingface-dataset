# open-athena/Snowball-67B-A2B-Math-RL-E1-ctx8k-p8-Step5

## Resumen

Snowball-67B-A2B-Math-RL-E1-ctx8k-p8-Step5 es un checkpoint de investigación liberado por la organización open-athena dentro de la campaña Snowball, un experimento de aprendizaje por refuerzo orientado a matemáticas sobre la infraestructura Marin. Se trata de un modelo de arquitectura MoE con 67.078.876.160 parámetros totales y aproximadamente 2B activos (la nomenclatura A2B del nombre lo indica), entrenado con contexto de 8k y un pipeline de RL sobre el que se aplicó una reparación del sesgo del router (router-bias repair) para evitar el colapso que sufren exportaciones anteriores de la misma campaña.

El modelo no es un lanzamiento de producción: el propio autor lo describe como un research artifact cuyo valor depende de que se preserve la integridad del router reparado y de que se mantenga el conjunto completo de ficheros (config.json, tokenizer y todos los shards referenciados por model.safetensors.index.json). Los repositorios antiguos con nombres similares bajo el prefijo laion/rl-snowball-* contienen exportaciones con router mutable que colapsan en inferencia y no son sustituibles por este checkpoint.

Es relevante ahora porque documenta de forma trazable un paso concreto (Step 5 del brazo E1 ctx8k-p8) de un experimento de RL matemático a escala 67B-A2B, con artefactos de evidencia públicos y métricas held-out reportadas en AIME24, MATH-500 y OlympiadBench. Su interés es fundamentalmente metodológico y de reproducibilidad, no de despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (tag `grug_moe`), familia Marin/Snowball |
| Parámetros totales | 67.078.876.160 |
| Parámetros activos | ~2B (según nomenclatura A2B; no confirmado en la model card) |
| Longitud de contexto | 8k (brazo `ctx8k`) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (research artifact; sin términos comerciales explícitos) |
| Formato de pesos | safetensors (con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) identificado con el tag `grug_moe` dentro del ecosistema Marin. El checkpoint pertenece al brazo experimental E1 con contexto de 8k y patrón p8, y corresponde al paso global 5 (`global_step_5`) de un entrenamiento de aprendizaje por refuerzo sobre tareas matemáticas. El artefacto fuente procede de un export con reparación de sesgo del router (`snowball-bias-repaired`), lo que sugiere que el router había acumulado un sesgo que degradaba la distribución de expertos y que fue corregido antes de publicar este checkpoint.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset de RL, ni de si se aplicaron etapas adicionales de SFT o DPO más allá del pipeline de RL. La model card incide en que la utilidad del artefacto depende de preservar el router congelado/reparado y de mantener juntos config, tokenizer y todos los shards del índice de safetensors. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de texto y razonamiento matemático: el checkpoint está orientado explícitamente a tareas de matemáticas de competición (AIME24, MATH-500, OlympiadBench).
- Resolución de problemas multi-paso: el entrenamiento con RL sugiere optimización sobre cadenas de razonamiento, aunque no se detalla el esquema de recompensa.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Reproducibilidad experimental: el checkpoint está pensado para reproducir una fila concreta del experimento Snowball, con evidencia archivada.

## Casos de uso

- Reproducción de experimentos de RL matemático: sirve para replicar la fila reportada del brazo E1 ctx8k-p8 Step 5 y contrastar las métricas held-out publicadas en el archivo de evidencia.
- Investigación sobre reparación de sesgo de router en MoE: el checkpoint es un caso de estudio de un export con router reparado frente a exportaciones con router mutable que colapsan, útil para estudiar técnicas de estabilización de routers.
- Evaluación comparativa de checkpoints intermedios: al ser un paso concreto (Step 5), permite analizar la evolución del rendimiento matemático dentro de una campaña de RL.
- Estudio de eficiencia 67B-A2B: con ~2B parámetros activos, es adecuado para analizar el equilibrio entre capacidad total y coste de inferencia en arquitecturas MoE de gran escala.
- Docencia y divulgación sobre pipelines de RL: el artefacto incluye issue de experimento y archivo de evidencia, lo que facilita explicar el ciclo completo de un entrenamiento con RL a escala.
- Auditoría de artefactos de investigación: útil para equipos que necesitan verificar la integridad de un checkpoint (config, tokenizer, shards) y documentar caveats de evaluación.

## Benchmarks y rendimiento

| Benchmark | Resultado (held-out) |
|---|---|
| AIME24 | 15,67 |
| MATH-500 | 70,40 |
| OlympiadBench | 13,33 |

Datos reportados por el autor para el checkpoint Step 5 del brazo E1 ctx8k-p8. La model card indica que es el único checkpoint E1 evaluado y que se trata de puntuaciones de re-evaluación; los caveats de evaluación están recogidos en `MATH_EVALS.md` del archivo de evidencia. No se dispone de comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 67B parámetros totales, en fp16 se requieren aproximadamente 134 GB de VRAM; en cuantizaciones de 8 bits, en torno a 67 GB; en 4 bits, alrededor de 34 GB. No se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: para fp16, múltiples A100 80GB o H100 80GB (2-4 GPUs); para cuantización 4/8 bits, una o dos A100/H100 o configuraciones con varias RTX 4090/5090.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y reparto entre varias GPU; no es viable en una única GPU de consumo en fp16.
- Opciones de despliegue: no se especifican en la model card; al ser safetensors con índice, requiere cargadores compatibles con MoE y con el router reparado. vLLM, TGI o llama.cpp no están confirmados como soportados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (MoE ~67B con ~2B activos orientados a matemáticas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo de producción: el autor lo califica explícitamente de research artifact con utilidad limitada fuera del contexto experimental.
- Riesgo de colapso si se sustituye por exportaciones antiguas: los repos `laion/rl-snowball-*` con router mutable no son equivalentes y pueden fallar en inferencia.
- Integridad de artefacto crítica: deben conservarse juntos `config.json`, tokenizer y todos los shards del índice; un ensamblaje parcial invalida el checkpoint.
- Licencia `other`: no se detallan términos de uso comercial; debe revisarse antes de cualquier despliegue.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un checkpoint de RL matemático, su generalización fuera de ese dominio es incierta.
- Sesgos: no documentados; el sesgo del router fue reparado, pero no se detallan otros sesgos de datos o de alineación.
- Contexto limitado a 8k: insuficiente para tareas de contexto largo.
- Métricas modestas en benchmarks de competición (AIME24 15,67; OlympiadBench 13,33): no apto para uso como referencia de calidad matemática.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E1-ctx8k-p8-Step5
- Issue del experimento: https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
