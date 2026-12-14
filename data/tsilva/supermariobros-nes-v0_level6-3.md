# tsilva/SuperMarioBros-Nes-v0_Level6-3

## Resumen

SuperMarioBros-Nes-v0_Level6-3 es una política de aprendizaje por refuerzo entrenada desde cero con el algoritmo PPO (Proximal Policy Optimization) combinado con SIL (Self-Imitation Learning) dentro del framework GradLab. No es un modelo de lenguaje: es un agente que controla el personaje de Super Mario Bros. en el emulador NES con el objetivo concreto de superar el nivel 6-3 del juego original desde el inicio canónico del nivel. Lo desarrolla el usuario tsilva como parte de una colección de políticas por nivel para el entorno `SuperMarioBros-Nes-v0`.

El interés de esta ficha es distinto al de un LLM: documenta un artefacto de investigación en RL con métricas de éxito verificables y reproducibles. El autor publica el recuento de episodios superados, el número de transiciones de entorno consumidas (7.139.328) y una evaluación independiente con semillas congeladas que alcanza 223/300 episodios superados (74,3%). El checkpoint se distribuye como un bundle que incluye los pesos de la política (`model.zip`), metadatos del checkpoint y la receta de entrenamiento ejecutada.

La relevancia es la trazabilidad: el modelo card enlaza el informe de entrenamiento, el archivo del run verificado y la receta exacta, lo que permite reproducir o auditar el resultado. No hay información sobre arquitectura de red, número de parámetros, licencia ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + SIL en GradLab; topología de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente opera sobre observaciones del emulador NES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab con `model.json` y `recipe.yaml`) |

## Arquitectura y entrenamiento

La política se entrena desde cero mediante PPO con un componente de Self-Imitation Learning (SIL), según la model card. El entorno es `SuperMarioBros-Nes-v0` y el objetivo está restringido al nivel 6-3 desde su inicio canónico. El entrenamiento consumió 7.139.328 transiciones de entorno en un único run con semilla `1801`, y acumuló 5.908 episodios superados de 22.668 totales durante el entrenamiento. En los últimos 100 episodios de entrenamiento la tasa de éxito fue de 80/100.

El checkpoint publicado corresponde al identificador `checkpoint-7139328-d6990bd3bb517d88`, producido por el run `gradlab-8b427b5dd20f830dc98a7f67168da0ca`. El bundle incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`), lo que permite auditar la configuración de entrenamiento. No se detalla en la información disponible la topología de la red (capas, canales, función de activación), el preprocesado de observaciones ni los hiperparámetros de PPO/SIL.

## Capacidades

- Control de un agente en Super Mario Bros. NES limitado al nivel 6-3 desde el inicio canónico del nivel.
- Superación del nivel con una tasa de éxito medida de 223/300 episodios (74,3%) en evaluación independiente con acciones estocásticas sobre CPU.
- Reproducibilidad mediante semillas base documentadas: `20000` (71/100), `30000` (74/100) y `40000` (78/100).
- Ejecución mediante el comando `gradlab play` con una ROM de Super Mario Bros. NES aportada por el usuario.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión, audio ni modo de razonamiento; no aplican a este tipo de artefacto.
- No hay información sobre generalización a otros niveles u otras tareas.

## Casos de uso

- Reproducción de investigación en RL: cargar el bundle con `gradlab play` y verificar la tasa de éxito reportada usando las semillas base documentadas, lo que permite auditar el resultado de forma independiente.
- Línea base para comparación de algoritmos: servir como referencia PPO+SIL en un nivel concreto de Super Mario Bros. NES frente a nuevas variantes de algoritmo o de preprocesado.
- Estudio de Self-Imitation Learning: analizar la receta `recipe.yaml` y el historial de entrenamiento para entender cómo contribuye SIL a la estabilidad de PPO en un entorno de recompensa dispersa.
- Docencia y divulgación de RL: ejemplo acotado y con métricas claras para explicar PPO, recompensas dispersas y evaluación con semillas congeladas.
- Ingeniería de evaluación de agentes: replicar el protocolo de evaluación independiente (checkpoint congelado, entorno de evaluación registrado, 100 episodios por semilla) como plantilla para otros entornos.
- Desarrollo de herramientas GradLab: usar el bundle como caso de prueba para el cargador de políticas, el reproductor y la gestión de ROMs externas.
- Archivado de artefactos de investigación: el run verificado y el bundle permiten conservar la procedencia exacta de un resultado reproducible.

## Benchmarks y rendimiento

| Metrica | Valor en el checkpoint publicado |
|---|---|
| Episodios superados en los últimos 100 de entrenamiento | 80 / 100 |
| Episodios superados acumulados en entrenamiento | 5.908 / 22.668 |
| Transiciones de entorno | 7.139.328 |
| Evaluación independiente (acciones estocásticas, CPU) | 223 / 300 (74,3%) |
| Evaluación por semilla base `20000` | 71 / 100 |
| Evaluación por semilla base `30000` | 74 / 100 |
| Evaluación por semilla base `40000` | 78 / 100 |

No se han publicado resultados de benchmarks comparativos con otros modelos o políticas en la información disponible.

## Requisitos de hardware

- La evaluación independiente se ejecutó en CPU con acciones estocásticas, según la model card; no se especifica el hardware concreto.
- No se documenta VRAM ni requisitos de GPU. Al tratarse de una política para un emulador NES y ejecutarse en CPU en la evaluación reportada, el despliegue no parece requerir GPU, aunque no hay confirmación explícita.
- Despliegue mediante GradLab: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-3' --rom-path /path/to/SuperMarioBros.nes`.
- Es necesario aportar una ROM de Super Mario Bros. NES compatible; no se incluye con el modelo.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del mismo autor ni de terceros, ni datos de rendimiento de alternativas sobre el nivel 6-3 de Super Mario Bros. NES.

## Limitaciones y advertencias

- El agente está entrenado específicamente para el nivel 6-3 desde el inicio canónico; no hay evidencia de generalización a otros niveles, a posiciones intermedias o a variantes del juego.
- La tasa de éxito en evaluación independiente es del 74,3%, no del 100%: aproximadamente uno de cada cuatro episodios no se supera.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial o redistribución del bundle.
- El uso requiere una ROM de Super Mario Bros. NES aportada por el usuario; la legalidad de esa ROM es responsabilidad del usuario y no se aborda en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el archivo del run verificado está alojado en un dataset privado, lo que limita la verificación externa completa.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el artefacto no es un modelo de lenguaje; esos criterios no aplican.
- No se detalla la arquitectura de red ni los hiperparámetros, lo que dificulta la reimplementación sin consultar el repositorio de GradLab y la receta incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-3
- Informe de entrenamiento: https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level6-3--2026-11-19
- Repositorio GradLab (instalación): https://github.com/tsilva/gradlab#install
- Archivo del run verificado (dataset privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/65ddf0653c171d8cc3a7c7e086f0ccd741178e90/gradlab-8b427b5dd20f830dc98a7f67168da0ca.tar.zst
- Colección Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
