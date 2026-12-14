# tsilva/SuperMarioBros-Nes-v0_Level4-1

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo entrenada con PPO para superar el nivel 4-1 del entorno `SuperMarioBros-Nes-v0`. Lo publica el usuario tsilva bajo la librería GradLab, un framework propio de reinforcement learning, y el artefacto principal es un fichero `model.zip` con los pesos de la política, acompañado de metadatos del checkpoint y la receta de entrenamiento ejecutada.

El interés del modelo es acotado y muy específico: sirve como referencia reproducible de un agente que completa un nivel concreto de Super Mario Bros. de NES partiendo siempre del inicio canónico del nivel. Según la model card, la política alcanza 293 superaciones de 300 episodios en evaluación independiente (97,7%), con acciones estocásticas y ejecución en CPU, tras 5.496.832 transiciones de entorno.

No hay información sobre arquitectura de red, número de parámetros ni contexto, porque no es un modelo generativo de texto. Su relevancia es la de un caso de estudio de PPO aplicado a un entorno de control discreto con recompensa dispersa, útil para quien quiera reproducir o comparar recetas de entrenamiento en GradLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO; la model card no detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el entorno es un emulador de NES) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el agente no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política), `model.json` (metadatos del checkpoint), `recipe.yaml` (receta ejecutada) |

## Arquitectura y entrenamiento

La model card indica únicamente que la política se entrenó desde cero con PPO (Proximal Policy Optimization) en GradLab sobre el entorno `SuperMarioBros-Nes-v0`, partiendo del inicio canónico del nivel 4-1. No se especifica la topología de la red (CNN, MLP u otra), el tamaño de la observación, el espacio de acciones ni los hiperparámetros de PPO.

Los datos disponibles sobre el entrenamiento son: una única ejecución con semilla `12`, 5.496.832 transiciones de entorno, 14.382 episodios acumulados de los cuales 6.984 terminaron en superación del nivel, y un 98/100 de superaciones en los últimos 100 episodios de entrenamiento. El checkpoint publicado corresponde al identificador `checkpoint-5496832-86597f65f2f145fe` de la ejecución `gradlab-cd5a1316a963f0e784e9cc5fc97b9799`. No se documenta el uso de RLHF, DPO ni técnicas de optimización adicionales, algo esperable en un entorno de RL puro.

## Capacidades

- Control de un agente sobre el emulador de Super Mario Bros. de NES, limitado al nivel 4-1 desde el inicio canónico.
- Superación del nivel con alta fiabilidad: 293/300 episodios en evaluación independiente con acciones estocásticas.
- Ejecución en CPU: la evaluación independiente se realizó sin GPU.
- Reproducibilidad: el bundle incluye política, metadatos y receta, y la model card enlaza un archivo de la ejecución verificada.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües, de visión general ni de audio; la entrada es el estado del emulador.
- No dispone de modo thinking ni de ninguna capacidad generativa de texto.

## Casos de uso

- Reproducción de experimentos de PPO: cargar el checkpoint con GradLab y comparar curvas de aprendizaje frente a nuevas ejecuciones con la misma receta y semilla.
- Benchmark de algoritmos de RL: usar el 97,7% de superaciones como línea base para evaluar variantes de PPO, cambios en el reward shaping o en la red.
- Estudio de recompensa dispersa: analizar cómo se alcanza la superación del nivel 4-1, conocido por su dificultad, a partir de 5,5 millones de transiciones.
- Docencia y divulgación: ejemplo ejecutable de un agente de RL en un entorno clásico, con instrucciones de reproducción y evaluación independiente documentadas.
- Verificación de infraestructura de entrenamiento: comprobar que un pipeline GradLab reproduce los resultados publicados antes de escalar a otros niveles o entornos.
- Investigación en generalización: evaluar la política con distintas semillas base (20000, 30000, 40000) para medir la varianza entre episodios.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Superaciones en los últimos 100 episodios de entrenamiento | 98 / 100 |
| Superaciones acumuladas en entrenamiento | 6.984 / 14.382 |
| Transiciones de entorno | 5.496.832 |
| Evaluación independiente (acciones estocásticas, CPU) | 293 / 300 (97,7%) |
| Semilla base 20000 | 97 / 100 |
| Semilla base 30000 | 98 / 100 |
| Semilla base 40000 | 98 / 100 |

No se han publicado comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la evaluación independiente se ejecutó en CPU y el emulador de NES no requiere GPU.
- GPU recomendadas: no disponibles; no se documenta entrenamiento ni inferencia en GPU.
- Cabe en cualquier equipo de consumo: el requisito práctico es ejecutar el emulador de NES y GradLab en CPU.
- Despliegue: comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-1' --rom-path /path/to/SuperMarioBros.nes`, previa instalación de GradLab.
- Latencia y throughput: no disponibles en la model card.
- Requisito adicional: es necesario aportar una ROM de Super Mario Bros. de NES compatible; no se distribuye con el modelo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de RL comparables, ni datos de rendimiento de alternativas sobre el mismo entorno.

## Limitaciones y advertencias

- El alcance es un único nivel (4-1) y un único punto de partida canónico; no se documenta generalización a otros niveles ni a posiciones iniciales distintas.
- El rendimiento del 97,7% corresponde a una sola ejecución de entrenamiento con semilla `12`; no hay evidencia de robustez entre semillas de entrenamiento.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial del checkpoint.
- Requiere una ROM de Super Mario Bros. de NES que el usuario debe aportar; la legalidad de esa ROM es responsabilidad del usuario.
- No se detalla la arquitectura de la red ni los hiperparámetros, lo que dificulta la auditoría técnica y la reproducción exacta sin la receta completa.
- El enlace al archivo de la ejecución verificada apunta a un repositorio privado en Hugging Face, por lo que la verificación externa puede no ser posible.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto, código o razonamiento.
- Riesgo de sobreajuste al entorno concreto: los resultados no implican capacidad de transferencia a otros juegos o variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-1
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Informe de entrenamiento (nivel 4-1): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level4-1--2026-11-16
- Archivo de la ejecución verificada (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/be3c14d9f7015623eebd208165b77c6ba362c802/gradlab-cd5a1316a963f0e784e9cc5fc97b9799.tar.zst
- Colección de modelos Mario de GradLab: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
