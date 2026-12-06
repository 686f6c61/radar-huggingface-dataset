# PatrykT/minidreamer

## Resumen

MiniDreamer es un proyecto de investigación en aprendizaje por refuerzo basado en modelos (model-based RL) que implementa un world model de estilo PlaNet para el entorno `MiniGrid-FourRooms-v0`. Lo desarrolla PatrykT y se publica bajo licencia MIT. El modelo aprende una dinámica latente recurrente a partir de observaciones RGB parciales, predice recompensa y terminación del episodio, y utiliza planificación CEM discreta en el espacio latente para seleccionar acciones.

No se trata de un modelo de lenguaje: es un artefacto de RL compuesto por un codificador CNN, un RSSM gaussiano (recurrent state-space model), cabezas de recompensa y done, y un decodificador opcional. El repositorio incluye además wrappers del entorno MiniGrid, un buffer de replay con conciencia de episodio y splits reproducibles, un planificador CEM con puntuación de retorno consciente de la terminación, y una línea base PPO con extractor de características CNN compatible con MiniGrid.

Es relevante para quienes trabajan en model-based RL, planificación en espacio latente y entornos de cuadrícula pequeños, ya que ofrece un pipeline completo y reproducible (recolección, entrenamiento, evaluación) con un baseline congelado como referencia. El tamaño del repositorio es de 2,3 GB, aunque los checkpoints y métricas están excluidos de git por diseño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model estilo PlaNet: codificador CNN + RSSM gaussiano recurrente + cabezas de recompensa/done + decodificador opcional; planificador CEM discreto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre episodios de MiniGrid) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | checkpoints `.pt` (PyTorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema PlaNet: un codificador CNN procesa observaciones RGB parciales del entorno `MiniGrid-FourRooms-v0` y las proyecta a un estado latente; un RSSM gaussiano modela la dinámica recurrente del estado latente a lo largo del tiempo; cabezas separadas predicen recompensa y terminación del episodio; y un decodificador opcional permite reconstruir observaciones. La selección de acciones se realiza mediante planificación CEM (cross-entropy method) discreta en el espacio latente, con una puntuación de retorno que tiene en cuenta la terminación del episodio.

El entrenamiento se alimenta de un buffer de replay con conciencia de episodio y splits reproducibles de train/val/test, recogidos mediante wrappers del entorno MiniGrid. El repositorio incluye scripts de recolección de trayectorias bootstrap, entrenamiento del world model, evaluación del planificador y una línea base PPO con extractor CNN. Se ha ejecutado un run baseline completo cuyos artefactos congelados sirven de referencia; el resumen se registra en `results.md`. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica en este contexto).

## Capacidades

- Aprendizaje de dinámica latente a partir de observaciones RGB parciales en `MiniGrid-FourRooms-v0`.
- Predicción de recompensa y de terminación del episodio.
- Planificación en espacio latente mediante CEM discreto con puntuación de retorno consciente de la terminación.
- Reconstrucción opcional de observaciones mediante decodificador.
- Recolección de trayectorias bootstrap y buffer de replay con conciencia de episodio.
- Splits reproducibles de train/val/test.
- Línea base PPO con extractor de características CNN compatible con MiniGrid.
- Evaluación del planificador desde checkpoint.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.

## Casos de uso

- Investigación en model-based RL: reproducir el pipeline completo (recolección, entrenamiento del world model, evaluación del planificador) sobre `MiniGrid-FourRooms-v0` para estudiar la calidad del modelo de dinámica latente.
- Estudio de planificación en espacio latente: usar el planificador CEM discreto para analizar cómo la puntuación de retorno consciente de la terminación afecta a las decisiones en episodios con horizonte limitado.
- Comparación de paradigmas: contrastar el rendimiento del world model con planificación frente a la línea base PPO incluida, en el mismo entorno y con los mismos wrappers.
- Reproducibilidad experimental: emplear los splits reproducibles y el baseline congelado como referencia para validar nuevas variantes (por ejemplo, acciones restringidas mediante `MINIDREAMER_OUTPUT_DIR`).
- Docencia y formación: utilizar el repositorio como ejemplo didáctico de un RSSM con cabezas de recompensa/done y planificación CEM en un entorno de cuadrícula pequeño.
- Desarrollo de variantes arquitectónicas: modificar el codificador CNN, el RSSM o el decodificador opcional y evaluar el impacto con los scripts de entrenamiento y evaluación existentes.
- Reanudación de experimentos largos: usar `--resume-checkpoint` para continuar entrenamientos interrumpidos desde checkpoints guardados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un resumen en `results.md` y artefactos congelados en `artifacts/world_model/`, pero no se incluyen cifras concretas (retorno medio, tasa de éxito, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entorno MiniGrid y un world model CNN+RSSM de este tipo suelen ser ligeros, pero no se especifica.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por la naturaleza del entorno y del modelo, es plausible que quepa en GPU de consumo, pero no se aporta dato.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI (no es un LLM). El despliegue se realiza mediante los scripts del repositorio (`scripts/train_world_model.sh`, `scripts/eval_planner.sh`, `scripts/train_ppo.sh`) y los entrypoints `src/train_world_model.py` y `src/evaluate.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniDreamer | World model estilo PlaNet para MiniGrid | no disponible | no aplica | MIT | Hugging Face (repo 2,3 GB) |
| PlaNet (referencia original) | World model con RSSM y planificación CEM | no disponible | no aplica | no disponible | Paper y código de referencia |
| Dreamer / DreamerV2 | World model con RSSM y aprendizaje en imaginación | no disponible | no aplica | no disponible | Repositorios públicos |
| PPO baseline (incluido en el repo) | RL model-free | no disponible | no aplica | MIT (en el repo) | Incluido en MiniDreamer |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni soporta tool calling, agentes conversacionales ni capacidades multilingües.
- Diseñado específicamente para `MiniGrid-FourRooms-v0`; la generalización a otros entornos no está documentada.
- Las observaciones son RGB parciales; el rendimiento depende de la calidad del codificador CNN y del RSSM.
- No se han publicado cifras de benchmarks en la información disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- Los checkpoints y métricas están excluidos de git (`artifacts/world_model/`), por lo que la reproducibilidad depende de ejecutar el pipeline.
- El entrenador rechaza sobrescribir un directorio de run existente salvo que se use `--resume-checkpoint` o `--allow-overwrite-existing-output`.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del proyecto (PyTorch, MiniGrid, etc.) y sus respectivas licencias.
- Riesgo de sobreajuste al entorno y a los splits concretos; los splits reproducibles mitigan pero no eliminan este riesgo.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de LLM; el riesgo principal es de planificación subóptima o de dinámica latente mal calibrada.

## Enlaces

- Hugging Face: https://huggingface.co/PatrykT/minidreamer
- Repositorio del proyecto: no disponible como URL pública en la información proporcionada (la model card referencia rutas locales como `results.md` y `artifacts/world_model/`).
- Paper de PlaNet: no disponible en la información proporcionada.
- Documentación del proyecto: carpeta `docs/` dentro del repositorio (sin URL pública indicada).
- Scripts y entrypoints: `scripts/collect_random.sh`, `scripts/train_world_model.sh`, `scripts/eval_planner.sh`, `scripts/train_ppo.sh`, `src/train_world_model.py`, `src/evaluate.py` (rutas dentro del repositorio, sin URL pública indicada).
