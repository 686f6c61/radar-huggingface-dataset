# tsilva/SuperMarioBros-Nes-v0_Level8-1

## Resumen

SuperMarioBros-Nes-v0_Level8-1 es una política de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) en el framework GradLab para completar el nivel 8-1 del entorno `SuperMarioBros-Nes-v0`, partiendo siempre del inicio canónico del nivel. Lo desarrolla el usuario tsilva y se publica como un artefacto de investigación reproducible más que como un modelo de lenguaje: no es un LLM, sino un agente de control que mapea observaciones del emulador NES a acciones del mando.

El modelo se entrenó durante 42.254.336 transiciones de entorno y alcanzó 184 despejes en 300 episodios de evaluación independiente (61,3 %), con tasas por semilla base de 59/100, 64/100 y 61/100. En las últimas 100 episodios de entrenamiento registró 81 despejes, y acumuló 16.752 despejes sobre 80.864 episodios totales durante el entrenamiento. El checkpoint publicado corresponde al run `gradlab-1c8b4e9600416a9e9c5a8e43352f9116`.

Es relevante como referencia de receta de RL para un nivel concreto y difícil de Super Mario Bros. (NES), y como ejemplo de empaquetado reproducible: el bundle incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`). No hay información sobre arquitectura de red, hiperparámetros ni composición de observaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO; sin detalle de red en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política), `model.json` (metadatos), `recipe.yaml` (receta); librería `gradlab` |
| Entorno | `SuperMarioBros-Nes-v0`, nivel 8-1, inicio canónico |
| Algoritmo | PPO |
| Transiciones de entrenamiento | 42.254.336 |
| Semilla de entrenamiento | 12 |
| Checkpoint | `checkpoint-42254336-dc06d4486eeffcca` |
| Run ID | `gradlab-1c8b4e9600416a9e9c5a8e43352f9116` |
| Tamaño del repo | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal de la política (número de capas, tipo de extractor de características, si usa CNN sobre frames o features del emulador, tamaño del espacio de acciones). Lo que sí se documenta es el procedimiento: entrenamiento desde cero con PPO en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, con una única ejecución de semilla `12`, contando cada episodio desde el inicio canónico del nivel 8-1.

El entrenamiento acumuló 42.254.336 transiciones de entorno y 80.864 episodios, con 16.752 despejes acumulados. La evaluación independiente se realizó con el checkpoint congelado, su entorno de evaluación registrado para el nivel 8-1 y acciones estocásticas sobre CPU, ejecutando 100 episodios por cada semilla base (`20000`, `30000`, `40000`). No se documentan en la información disponible innovaciones técnicas como decodificación especulativa, atención lineal ni fases de RLHF/DPO (no aplicables a este tipo de modelo).

## Capacidades

- Control de agente en el entorno `SuperMarioBros-Nes-v0`, específicamente en el nivel 8-1 desde el inicio canónico.
- Política entrenada con PPO que produce acciones estocásticas en evaluación.
- Despeje del nivel con tasa medida del 61,3 % en evaluación independiente (184/300).
- Reproducibilidad: el bundle incluye política, metadatos de checkpoint y receta ejecutada.
- Ejecución en CPU para evaluación (según la model card).
- No soporta tool calling, function calling, agentes multi-paso de propósito general ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio fuera de las observaciones del propio emulador.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `gradlab play` y verificar la tasa de despeje reportada sobre el nivel 8-1, usando la receta incluida para auditar el pipeline.
- Baseline para comparación de algoritmos: servir como referencia PPO con métricas conocidas (61,3 % de despeje) frente a otras variantes de RL en el mismo nivel.
- Estudio de recetas por nivel: el run forma parte de un informe de cualificación de receta por nivel (`smb-per-level-recipe-qualification`), útil para analizar qué configuración funciona en niveles concretos.
- Docencia y demostraciones de RL: ejemplo tangible de entrenamiento desde cero con PPO y evaluación con múltiples semillas base.
- Investigación en estabilidad de políticas: analizar la diferencia entre la tasa en entrenamiento (81/100 en los últimos 100 episodios) y la de evaluación independiente (61,3 %) para estudiar sobreajuste o varianza.
- Integración en pipelines de evaluación automatizada: usar el checkpoint congelado y acciones estocásticas en CPU para pruebas de regresión de frameworks de RL.
- Archivado y trazabilidad de experimentos: el bundle con `model.json` y `recipe.yaml` sirve como plantilla de empaquetado reproducible para publicar runs de RL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Despejes en los últimos 100 episodios de entrenamiento | 81 / 100 |
| Despejes acumulados en entrenamiento | 16.752 / 80.864 |
| Transiciones de entorno | 42.254.336 |
| Despejes en evaluación independiente | 184 / 300 (61,3 %) |
| Evaluación, semilla base 20000 | 59 / 100 |
| Evaluación, semilla base 30000 | 64 / 100 |
| Evaluación, semilla base 40000 | 61 / 100 |

No se han publicado resultados de benchmarks comparativos con otros modelos o políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la evaluación reportada se ejecutó en CPU con acciones estocásticas.
- GPU recomendadas: no disponibles; no se documenta requisito de GPU para la política publicada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Despliegue: `gradlab play` con el identificador `hf://tsilva/SuperMarioBros-Nes-v0_Level8-1` y una ROM de Super Mario Bros. NES propia que coincida.
- Requisito adicional: el usuario debe aportar su propia ROM legal de Super Mario Bros. NES; no se distribuye con el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno / tarea | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level8-1 | Política PPO (GradLab) | Nivel 8-1, inicio canónico | 61,3 % despeje en evaluación (184/300) | no disponible | Hugging Face |
| Otras políticas de la colección GradLab SuperMarioBros-Nes-v0 | Políticas PPO (GradLab) | Otros niveles | no disponible en esta ficha | no disponible | Colección en Hugging Face |
| Alternativas externas de RL en Super Mario Bros. | Políticas RL | Niveles o juego completo | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con políticas externas en la información proporcionada.

## Limitaciones y advertencias

- Específico del nivel 8-1: la política está entrenada y evaluada únicamente para ese nivel desde el inicio canónico; no se garantiza comportamiento en otros niveles ni desde estados intermedios.
- Tasa de éxito no determinista: 61,3 % en evaluación independiente, con variación entre semillas base (59 % a 64 %); no es un agente fiable al 100 %.
- Diferencia entrenamiento/evaluación: 81/100 en los últimos episodios de entrenamiento frente a 61,3 % en evaluación independiente, lo que sugiere posible sobreajuste o varianza alta.
- Una sola semilla de entrenamiento (`12`): no hay evidencia de robustez entre inicializaciones.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; consultar con el autor antes de cualquier uso más allá de investigación.
- Requiere ROM propia: el modelo no incluye la ROM de Super Mario Bros. NES; el usuario debe aportar una copia legal.
- Dependencia del framework: el uso requiere instalar GradLab y su versión compatible; no se documentan exportaciones a otros formatos (ONNX, TorchScript, etc.).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o bloqueos en el nivel.
- Sesgos conocidos: no documentados en la información disponible.
- Repositorio de archivo del run marcado como privado en la model card; la trazabilidad completa puede no ser accesible públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-1
- Informe de entrenamiento (nivel 8-1): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level8-1--2026-11-17
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Archivo del run (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/a79bb3140a1aec2f0c1b0f018d85ae3a8da7f359/gradlab-1c8b4e9600416a9e9c5a8e43352f9116.tar.zst
- Colección Mario en Hugging Face: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
