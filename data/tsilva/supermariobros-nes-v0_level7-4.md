# tsilva/SuperMarioBros-Nes-v0_Level7-4

## Resumen

SuperMarioBros-Nes-v0_Level7-4 es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 7-4 de Super Mario Bros. de NES en el entorno `SuperMarioBros-Nes-v0`. No es un modelo de lenguaje ni un transformer generativo: es un agente entrenado con PPO (Proximal Policy Optimization) combinado con SIL (Self-Imitation Learning) dentro del framework GradLab, desarrollado por el autor tsilva. El problema que resuelve es concreto y verificable: superar un nivel especialmente difícil del juego original de NES partiendo siempre del inicio canónico del nivel.

La relevancia del artefacto es metodológica más que de producto: documenta un pipeline de entrenamiento reproducible con recuento explícito de transiciones (12.615.680), semilla fijada (1801) y una evaluación independiente sobre el checkpoint congelado (253/300 episodios superados, 84,3%). El checkpoint publicado alcanza 95/100 episodios superados en las últimas 100 partidas de entrenamiento y acumula 3.466 superaciones sobre 23.482 episodios totales de entrenamiento.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB y fue creado el 20 de noviembre de 2026. La licencia no está declarada, lo que condiciona cualquier reutilización. El modelo se distribuye como bundle de GradLab (política en `model.zip`, metadatos en `model.json` y receta en `recipe.yaml`), no como pesos en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + SIL) en GradLab; topología de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observaciones del entorno `SuperMarioBros-Nes-v0` |
| Tipos de cuantizacion | no disponible (no se publican pesos en formatos cuantizables) |
| Idiomas soportados | no aplica (agente sobre entorno de juego; sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política), `model.json` (metadatos), `recipe.yaml` (receta ejecutada) |
| Framework | GradLab (`library_name: gradlab`) |
| Entorno | `SuperMarioBros-Nes-v0` (nivel 7-4, inicio canónico) |
| Algoritmo | PPO + SIL |
| Semilla de entrenamiento | 1801 |
| Transiciones de entorno | 12.615.680 |
| Checkpoint | `checkpoint-12615680-f177a7dde7904311` |
| Run ID | `gradlab-db1d2f77ea9334122af8481e7cee219b` |
| Tamaño del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal de la política (número de capas, canales, tamaño de la representación latente ni función de valor). Lo que sí documenta con precisión es el procedimiento: entrenamiento desde cero con PPO y Self-Imitation Learning en GradLab, sobre el entorno `SuperMarioBros-Nes-v0`, con una única semilla (`1801`) y arranque de cada episodio contado en el inicio canónico del nivel 7-4. Se acumularon 12.615.680 transiciones de entorno hasta el checkpoint publicado.

El resultado del entrenamiento se reporta de forma granular: 95/100 superaciones en las últimas 100 partidas de entrenamiento y 3.466 superaciones sobre 23.482 episodios acumulados. La evaluación independiente se realizó sobre el checkpoint congelado, con el entorno de evaluación de nivel 7-4 registrado en el bundle, acciones estocásticas y ejecución en CPU, con tres semillas base de 100 episodios cada una (20000: 85/100; 30000: 83/100; 40000: 85/100), totalizando 253/300 superaciones (84,3%). No se detalla en la información disponible ninguna innovación adicional (por ejemplo, decodificación especulativa o atención lineal), que además no aplican a este tipo de artefacto.

## Capacidades

- Control de política para Super Mario Bros. de NES, específicamente el nivel 7-4 desde el inicio canónico.
- Superación verificada del nivel con acciones estocásticas: 84,3% de éxito en evaluación independiente (253/300).
- Comportamiento entrenado con PPO + SIL, lo que implica una política que imita sus propias trayectorias exitosas además de optimizar la recompensa.
- Reproducibilidad: bundle con política, metadatos del checkpoint y receta ejecutada (`recipe.yaml`).
- Ejecución en CPU para la evaluación, según la model card.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, agentes de propósito general ni capacidades multilingües.
- No dispone de modo de razonamiento extendido, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de investigación en RL: cargar el bundle con `gradlab play` y verificar la tasa de éxito reportada (84,3%) sobre el checkpoint congelado, usando la receta incluida para auditar hiperparámetros y semilla.
- Benchmark de referencia para el nivel 7-4: servir como línea base cuantificada (253/300) frente a nuevas políticas entrenadas en el mismo entorno y con el mismo protocolo de evaluación.
- Estudio de PPO + SIL: analizar la contribución de Self-Imitation Learning comparando esta política con una entrenada solo con PPO bajo la misma semilla y presupuesto de transiciones (12,6 M).
- Docencia de aprendizaje por refuerzo: ejemplo completo y trazable de un pipeline de entrenamiento con recuento de episodios, semilla fijada y evaluación independiente separada del entrenamiento.
- Pruebas de infraestructura de entornos: validar instalaciones de GradLab y del emulador de NES con un artefacto que tiene un criterio de éxito objetivo y medible.
- Análisis de robustez: evaluar la varianza entre semillas base (85, 83 y 85 superaciones sobre 100) para estudiar la estabilidad de la política ante condiciones iniciales de evaluación distintas.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de éxito en el entorno, no benchmarks de modelos de lenguaje.

| Metrica | Resultado |
|---|---:|
| Superaciones en las últimas 100 partidas de entrenamiento | 95 / 100 |
| Superaciones acumuladas en entrenamiento | 3.466 / 23.482 |
| Transiciones de entorno | 12.615.680 |
| Evaluación independiente (total) | 253 / 300 (84,3%) |
| Evaluación, semilla base 20000 | 85 / 100 |
| Evaluación, semilla base 30000 | 83 / 100 |
| Evaluación, semilla base 40000 | 85 / 100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de modelos de lenguaje en la información disponible, y no serían aplicables a este artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card indica evaluación en CPU con acciones estocásticas, lo que sugiere requisitos modestos, pero no se publica el tamaño de la red ni el consumo medido.
- GPU recomendadas: no disponibles; no se documenta ningún requisito de GPU para este checkpoint.
- GPU de consumo: no se especifica compatibilidad con RTX 4090, RTX 3090 u otras; la evaluación reportada se hizo en CPU.
- Despliegue: la vía documentada es GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-4' --rom-path /path/to/SuperMarioBros.nes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Requisito adicional: es necesario aportar una ROM de Super Mario Bros. de NES que coincida; la ROM no se distribuye con el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para el nivel 7-4 de `SuperMarioBros-Nes-v0` ni de sus métricas, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el propio autor mantiene una colección de políticas por nivel en Hugging Face (colección `gradlab-supermariobros-nes-v0`), pero no se aportan datos de rendimiento de esos otros checkpoints en la información proporcionada.

| Modelo | Nivel | Éxito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level7-4 | 7-4 | 84,3% (253/300) en evaluación independiente | no disponible | pública en HF, 0 descargas |
| Otras políticas de la colección GradLab | varios | no disponible | no disponible | colección pública en HF |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está declarada; no hay autorización explícita para uso comercial ni para redistribución del checkpoint.
- Requiere una ROM de Super Mario Bros. de NES aportada por el usuario; la ROM es material con derechos de autor y no se incluye en el repositorio.
- El alcance es extremadamente estrecho: una única política para un único nivel, desde el inicio canónico. No generaliza a otros niveles, a otros puntos de partida ni a otros juegos.
- La tasa de éxito no es del 100%: 84,3% en evaluación independiente implica aproximadamente 1 de cada 6 episodios fallidos con acciones estocásticas.
- Los resultados provienen de una sola ejecución de entrenamiento (semilla 1801); no se reporta variabilidad entre semillas de entrenamiento.
- El bundle incluye una referencia a un archivo de ejecución verificado en Hugging Face marcado como privado, lo que limita la auditoría externa completa de la procedencia.
- No se documenta la arquitectura de la red, el número de parámetros ni el consumo de recursos, lo que dificulta estimar costes de despliegue.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia de validación por terceros independientes del autor.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni emplearse para tareas de texto, código o razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-4
- Informe de entrenamiento (nivel 7-4, 2026-11-19): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level7-4--2026-11-19
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/a79bb3140a1aec2f0c1b0f018d85ae3a8da7f359/gradlab-db1d2f77ea9334122af8481e7cee219b.tar.zst
- Colección de políticas Super Mario Bros. NES de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
