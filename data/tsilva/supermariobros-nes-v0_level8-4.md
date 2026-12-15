# tsilva/SuperMarioBros-Nes-v0_Level8-4

## Resumen

SuperMarioBros-Nes-v0_Level8-4 es una política de aprendizaje por refuerzo entrenada desde cero con PPO+SIL en el framework GradLab para completar el nivel 8-4 de Super Mario Bros. (NES) partiendo del inicio canónico del nivel. El modelo lo publica el usuario tsilva y se distribuye como un paquete de inferencia (`model.zip`) junto con metadatos del checkpoint y la receta ejecutada.

No es un modelo de lenguaje ni un transformer generativo: es un agente de control que recibe observaciones del entorno `SuperMarioBros-Nes-v0` y emite acciones de juego. Su relevancia radica en que documenta un resultado concreto y reproducible de RL sobre un entorno de videojuego clásico, con métricas de entrenamiento trazables (semilla, transiciones, checkpoints) y un comando de reproducción local mediante GradLab.

El resultado declarado es de 80 partidas completadas de 100 en la ventana móvil más reciente de entrenamiento, sobre un total acumulado de 1.906 partidas completadas en 28.321 episodios y 18.894.848 transiciones de entorno. No hay evaluación de aceptación independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO+SIL), arquitectura de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control sobre observaciones del entorno, no modelo de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab) con `model.json` y `recipe.yaml` |
| Entorno | `SuperMarioBros-Nes-v0` (nivel 8-4) |
| Algoritmo | PPO+SIL |
| Semilla de entrenamiento | 1802 |
| Transiciones de entorno | 18.894.848 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La model card describe una política entrenada desde cero con PPO+SIL dentro de GradLab. No se especifica la arquitectura de la red neuronal (capas, número de parámetros ni observaciones de entrada), por lo que ese dato queda como no disponible. El entrenamiento se realizó en una única ejecución con semilla `1802`, evaluando cada episodio contado desde el inicio canónico del nivel 8-4.

El proceso acumuló 18.894.848 transiciones de entorno y 28.321 episodios, con 1.906 partidas completadas en total. En la ventana móvil de los últimos 100 episodios de entrenamiento en el momento del checkpoint publicado se registraron 80 partidas completadas. El checkpoint corresponde a la ejecución `gradlab-446ba28dd121d552c3e7c8068d2743c5` y al identificador `checkpoint-18894848-96ce3a93c7185ee4`. El bundle incluye la política (`model.zip`), los metadatos del checkpoint (`model.json`) y la receta ejecutada (`recipe.yaml`). Existe además un checkpoint anterior del mismo nivel enlazado en la model card.

## Capacidades

- Control de un agente en el entorno `SuperMarioBros-Nes-v0`, concretamente en el nivel 8-4.
- Ejecución de políticas entrenadas con PPO+SIL mediante el comando `gradlab play`.
- Reproducción local de una partida completa, según el vídeo de previsualización incluido en la model card.
- Trazabilidad del entrenamiento: semilla, número de transiciones, checkpoints y receta ejecutada.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, capacidades de agente multi-paso ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigación en aprendizaje por refuerzo: el modelo sirve como referencia reproducible de una política PPO+SIL que resuelve un nivel difícil de Super Mario Bros., permitiendo comparar curvas de entrenamiento y recetas con otros experimentos.
- Reproducción de experimentos: el bundle incluye `recipe.yaml` y `model.json`, de modo que un investigador puede reejecutar o auditar la configuración exacta que produjo el checkpoint.
- Evaluación de algoritmos de RL: el nivel 8-4 es un entorno de control con horizonte largo y recompensas dispersas; la política publicada permite medir la tasa de éxito de nuevos métodos frente a una línea base concreta (80/100 en la ventana final de entrenamiento).
- Desarrollo de herramientas de GradLab: el modelo sirve para probar el flujo `gradlab play 'hf://...'` con un ROM propio y verificar la integración de descarga, carga y ejecución de políticas.
- Demostraciones y material docente: el vídeo de una partida completa permite ilustrar qué hace una política entrenada con RL en un entorno de videojuego clásico.
- Análisis de estabilidad del entrenamiento: la diferencia entre el rendimiento en la ventana móvil (80/100) y el acumulado (1.906/28.321) permite estudiar la evolución de la política a lo largo del entrenamiento.
- No es adecuado para aplicaciones de producción fuera del entorno de juego ni para tareas de lenguaje, visión general o agentes de software.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Partidas completadas en los últimos 100 episodios de entrenamiento | 80 / 100 |
| Partidas completadas acumuladas en entrenamiento | 1.906 / 28.321 |
| Transiciones de entorno | 18.894.848 |
| Evaluación de aceptación independiente | No disponible |

Los datos provienen de una única ejecución con semilla `1802`, contando cada episodio desde el inicio canónico del nivel 8-4. No se han publicado resultados de benchmarks adicionales ni comparaciones con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,1 GB, lo que sugiere un modelo pequeño, pero no se detalla la arquitectura ni el consumo de memoria.
- GPU recomendadas: no disponible; al ser una política de RL sobre NES, la inferencia puede ejecutarse probablemente en CPU, aunque no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level8-4' --rom-path /path/to/SuperMarioBros.nes`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.
- Requisito adicional: es necesario disponer de un ROM de Super Mario Bros. NES que coincida con el entorno utilizado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables del mismo entorno ni datos de otros modelos de RL sobre Super Mario Bros. NES. Existe una colección del mismo autor con otras políticas para `SuperMarioBros-Nes-v0`, pero no se aportan métricas de esas políticas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La evaluación de aceptación independiente no está disponible; los resultados publicados provienen del propio entrenamiento con una única semilla (`1802`), por lo que no hay evidencia de generalización a otras semillas o configuraciones.
- La tasa de éxito del 80/100 corresponde a una ventana móvil de entrenamiento, no a una evaluación separada en condiciones de test.
- La arquitectura de la red y el número de parámetros no se documentan, lo que dificulta reproducir el modelo desde cero sin la receta incluida.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido.
- El modelo requiere un ROM de Super Mario Bros. NES propiedad del usuario; la distribución del ROM no está incluida y su uso está sujeto a la legislación de derechos de autor aplicable.
- El modelo está especializado exclusivamente en el nivel 8-4 del entorno `SuperMarioBros-Nes-v0`; no se documenta su comportamiento en otros niveles ni en variantes del entorno.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- El archivo de ejecución verificado está alojado en un repositorio privado de Hugging Face, por lo que la auditoría completa de la ejecución puede no ser accesible públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-4
- Checkpoint anterior del nivel 8-4: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level8-4/tree/5603430c9df4a4c72a75dca84b3dee045b5a0fe3
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Colección de políticas de Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo de la ejecución verificada (repositorio privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/2ec88e5373f7a18a07817c47792d2307e8e7adb6/gradlab-446ba28dd121d552c3e7c8068d2743c5.tar.zst
