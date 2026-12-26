# tsilva/SuperMarioBros-Nes-v0_Level7-4

## Resumen

SuperMarioBros-Nes-v0_Level7-4 es una política de aprendizaje por refuerzo entrenada desde cero por tsilva para superar el nivel 7-4 de Super Mario Bros. (NES). No es un modelo de lenguaje: se distribuye como un paquete de GradLab con la política entrenada mediante PPO combinado con aprendizaje por autoimitación (SIL), frames agrupados y retardos iniciales muestreados de forma uniforme entre 0 y 30 frames del emulador. El problema que resuelve es el control autónomo de un nivel concreto del juego a partir de observaciones visuales del emulador, sin datos de demostración externos ni preentrenamiento.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de un run de RL completo (receta, manifiesto, checkpoint y vídeo de repetición incluidos en el repositorio) y muestra un resultado medido y trazable, con 15 880 192 transiciones de entrenamiento y un 96,8 % de niveles superados en el panel de evaluación interno. El repositorio ocupa 0,1 GB, no tiene descargas ni likes y su licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + self-imitation learning) entrenada sobre frames agrupados del emulador; arquitectura de red no detallada |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; observación basada en frames agrupados y retardo inicial de 0 a 30 frames del emulador |
| Tipos de cuantizacion | No disponible (pesos de política RL, no cuantizables como LLM) |
| Idiomas soportados | No disponible (entrada visual de juego, sin texto) |
| Licencia | No disponible |
| Formato de pesos | Paquete GradLab: `model.zip` (política), `model.json` (manifiesto), `recipe.yaml` (receta ejecutada), `replay.mp4` (previsualización) |

## Arquitectura y entrenamiento

La política se entrenó desde cero con PPO más aprendizaje por autoimitación (SIL), una técnica que reutiliza las trayectorias con mejor retorno ya generadas por el propio agente para reforzar acciones de alta recompensa. La observación utiliza frames agrupados y, para evitar que la política dependa de una condición inicial fija, el entrenamiento muestrea retardos iniciales uniformemente entre 0 y 30 frames brutos del emulador.

El run tiene procedencia completa: semilla de entrenamiento 4401, identificador `gradlab-240da76f6970cd6ced3a5020a307b3ed`, checkpoint `checkpoint-15880192-e86639f7430cb064` y 15 880 192 transiciones consumidas. La selección del checkpoint se hizo maximizando los niveles superados en un panel de evaluación con política estocástica congelada (10 episodios por cada retardo inicial de 0 a 30 frames; desempate por el paso de entrenamiento más temprano). No se usó conjunto de retención independiente, por lo que las cifras reportadas miden rendimiento de selección de checkpoint, no generalización a episodios nuevos.

## Capacidades

- Jugar el nivel 7-4 de Super Mario Bros. (NES) desde el estado inicial del emulador.
- Robustez a retardos iniciales: soporta arranques desplazados entre 0 y 30 frames brutos del emulador.
- Política estocástica: expone distribución de acciones, evaluada con 10 semillas de acción por configuración.
- Paquete reproducible: incluye receta de entrenamiento, manifiesto y vídeo de repetición.
- Ejecución mediante la herramienta GradLab (`gradlab play`).
- No dispone de generación de texto, visión general, tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento: la única tarea soportada es el control del juego.

## Casos de uso

- Reproducción de investigación en RL: cargar el paquete y ejecutar la receta con la misma semilla (4401) para validar el pipeline PPO + SIL en un entorno NES, aprovechando que se publican `recipe.yaml` y `model.json`.
- Línea base para comparación de algoritmos: usar la métrica de niveles superados por panel (300/310 con ±2,2 pp) como referencia al probar variantes de PPO, SIL o agrupación de frames.
- Estudio de robustez a condiciones iniciales: el barrido de retardos de 0 a 30 frames permite analizar cuánto degrada el rendimiento un arranque desplazado, algo útil en entornos con temporización variable.
- Demostraciones y docencia: el `replay.mp4` incluido sirve como material visual de un agente RL resolviendo un nivel tardío del juego sin grabaciones adicionales.
- Integración en colecciones de políticas: encaja con la colección `policies-supermariobros-nes-v0` del autor para organizar agentes por nivel y comparar ejecuciones.
- Validación de infraestructura de inferencia: ejecutar `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-4'` como prueba de humo del despliegue de GradLab en CPU, dado que el paquete pesa 0,1 GB.
- Auditoría de trazabilidad de experimentos: el archivo privado verificado del run y el código de runtime fijado a un commit concreto permiten reconstruir totalmente el entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (política estocástica congelada, 10 episodios por cada retardo inicial de 0 a 30 frames, 10 semillas de acción; sin conjunto de retención independiente):

| Metrica | Valor |
|---|---|
| Niveles superados en el panel de evaluación | 300/310 (96,8 % ± 2,2 pp) |
| Niveles superados con retardo inicial cero | 10/10 |
| Pasos de política por nivel superado | 609,0 ± 2,1 |
| Transiciones de entrenamiento | 15 880 192 |

No se han publicado otros resultados de benchmarks (por ejemplo, comparativas frente a otros agentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo pesa 0,1 GB y la política se ejecuta junto a un emulador NES, por lo que cabe holgadamente en memoria de consumo.
- GPU recomendadas: no disponibles; no se documenta uso de GPU ni requisitos de entrenamiento en la model card.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño del paquete, aunque no se detalla el hardware empleado en el entrenamiento.
- Opciones de despliegue: la única documentada es GradLab (`gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level7-4'`), previa instalación desde el repositorio GitHub del proyecto y con una ROM de Super Mario Bros. NES obtenida legalmente.
- Latencia y throughput: no disponibles; los pasos por nivel superado (609,0 ± 2,1) no equivalen a throughput medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level7-4 | Política RL PPO + SIL, nivel 7-4 | No disponible | No aplica | 300/310 niveles superados en panel interno | No disponible | Hugging Face, colección del autor |
| Otras políticas de la colección `policies-supermariobros-nes-v0` | Políticas RL por nivel del mismo entorno | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Hugging Face (misma colección) |
| Políticas RL para Atari/NES de terceros | Políticas RL por juego | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos comparativos públicos de terceros en la información provided, por lo que la única comparación fiable es contra el resto de políticas del mismo autor.

## Limitaciones y advertencias

- Alcance restringido a un único nivel (7-4): no hay evidencia de transferencia a otros niveles, mundos o juegos.
- Las métricas de rendimiento provienen de un panel de selección de checkpoint sin conjunto de retención independiente; los 300/310 podrían sobreestimar el rendimiento en episodios nuevos.
- El rendimiento está condicionado por retardos iniciales de hasta 30 frames; fuera de ese rango el comportamiento no está caracterizado.
- Requiere una ROM de Super Mario Bros. NES obtenida legalmente para ejecutar la política; el repositorio no distribuye la ROM.
- Licencia no declarada: no se puede asumir autorización de uso comercial ni condiciones de redistribución.
- Modelo sin documentación de sesgos, seguridad ni análisis de fallos (p. ej. modos de atascamiento en el nivel) más allá de las métricas agregadas.
- Repositorio sin comunidad: 0 descargas, 0 likes y licencia ausente, lo que limita el mantenimiento y la verificación externa.
- No es un modelo de propósito general: no admite texto, imágenes generales, herramientas ni conversación.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level7-4
- GradLab (repositorio): https://github.com/tsilva/gradlab
- Código de runtime de entrenamiento (commit fijado): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo verificado del run (dataset): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/39363b14aff19f5eb25d64711aef34fcda41b920/gradlab-240da76f6970cd6ced3a5020a307b3ed.tar.zst
- Colección de políticas de Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
