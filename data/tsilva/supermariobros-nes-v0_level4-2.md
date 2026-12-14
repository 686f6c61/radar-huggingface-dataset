# tsilva/SuperMarioBros-Nes-v0_Level4-2

## Resumen

SuperMarioBros-Nes-v0_Level4-2 es una política de aprendizaje por refuerzo entrenada desde cero para completar el nivel 4-2 del juego Super Mario Bros. de NES en el entorno `SuperMarioBros-Nes-v0`. Lo desarrolla el usuario tsilva dentro del framework GradLab, una librería propia de experimentación en RL, y no se trata de un modelo de lenguaje: es un agente que recibe observaciones del emulador y emite acciones de control del mando.

El agente se entrena con una combinación de PPO (Proximal Policy Optimization) y SIL (Self-Imitation Learning), y el checkpoint publicado alcanza una tasa de éxito del 97,0 % en evaluación independiente (291 de 300 episodios) y del 98 % en los últimos 100 episodios de entrenamiento. La relevancia es acotada: sirve como referencia reproducible de un pipeline de RL para un único nivel concreto, no como modelo general.

El repositorio es de tamaño 0,0 GB según Hugging Face y contiene los artefactos del entrenamiento (política en `model.zip`, metadatos del checkpoint y receta ejecutada). No hay información sobre arquitectura de red, hiperparámetros ni composición del dataset más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con PPO + SIL en GradLab) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el agente opera por pasos de entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control sobre Super Mario Bros. NES) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política serializada), `model.json` (metadatos), `recipe.yaml` (receta) |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal de la política. Lo que sí se documenta es el procedimiento: entrenamiento desde cero con PPO combinado con SIL, sobre el entorno `SuperMarioBros-Nes-v0`, partiendo siempre del inicio canónico del nivel 4-2. El run identificado es `gradlab-73cb685204003de262fc5bff16227e05`, que produjo el checkpoint `checkpoint-9310208-2debbb474e9ec5bc`.

El volumen de entrenamiento registrado es de 9.310.208 transiciones de entorno, con 5.491 despejes acumulados sobre 14.330 episodios. La semilla del run es `1801`. La evaluación independiente se realizó con el checkpoint congelado, el entorno de evaluación registrado para el nivel 4-2 y acciones estocásticas sobre CPU, con 100 episodios por semilla base (`20000`, `30000`, `40000`). No se especifican en la información disponible la composición del dataset, el uso de recompensas conformadas ni detalles de la fase de imitación de SIL.

## Capacidades

- Control de un agente sobre el entorno `SuperMarioBros-Nes-v0`, limitado al nivel 4-2 y al inicio canónico.
- Despeje del nivel con una tasa medida del 97,0 % en 300 episodios de evaluación independiente.
- Política entrenada desde cero, sin inicialización a partir de modelos preentrenados.
- Acciones estocásticas en evaluación, lo que permite medir robustez frente a la variabilidad del entorno.
- Reproducibilidad del pipeline mediante la receta `recipe.yaml` y los metadatos del checkpoint.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni visión más allá de la observación del emulador.

## Casos de uso

- Reproducción de experimentos de RL: el bundle incluye receta y metadatos, de modo que un investigador puede reejecutar el entrenamiento y contrastar la tasa de despeje publicada.
- Línea base para comparar algoritmos: sirve como referencia PPO + SIL sobre un nivel concreto para evaluar variantes (otras semillas, otros hiperparámetros, otros niveles).
- Docencia y divulgación de RL: un entorno clásico con una métrica de éxito clara (despejes sobre episodios) facilita explicar bucle de entrenamiento, evaluación estocástica y checkpointing.
- Pruebas de infraestructura de emulación: permite validar pipelines de emulador NES, gestión de ROMs y ejecución en CPU con acciones estocásticas.
- Estudio de estabilidad de políticas: la diferencia entre el 98 % en entrenamiento y el 97,0 % en evaluación independiente es un caso útil para analizar sobreajuste leve y varianza entre semillas.
- Integración en colecciones de agentes por nivel: la colección de Hugging Face agrupa políticas por nivel, lo que permite componer un agente que resuelva varios niveles de forma secuencial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Despejes en los últimos 100 episodios de entrenamiento | 98 / 100 |
| Despejes acumulados en entrenamiento | 5.491 / 14.330 |
| Transiciones de entorno | 9.310.208 |
| Despejes en evaluación independiente | 291 / 300 (97,0 %) |
| Semilla base `20000` | 98 / 100 |
| Semilla base `30000` | 98 / 100 |
| Semilla base `40000` | 95 / 100 |

No se han publicado resultados frente a otros agentes en la información disponible.

## Requisitos de hardware

- Inferencia sobre CPU: la evaluación independiente se ejecutó en CPU con acciones estocásticas, por lo que no se requiere GPU.
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política se serializa en `model.zip`.
- GPU recomendadas: no aplica para inferencia; para reentrenar no se especifican requisitos en la model card.
- Cabe en cualquier equipo de consumo que pueda ejecutar el emulador de NES y GradLab.
- Despliegue: comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-2' --rom-path /path/to/SuperMarioBros.nes`, previa instalación de GradLab.
- Latencia y throughput: no disponibles.
- Requisito adicional: es necesario aportar una ROM de Super Mario Bros. NES compatible; no se distribuye con el modelo.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Tasa de despeje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level4-2 | SuperMarioBros-Nes-v0, nivel 4-2 | PPO + SIL | 97,0 % (291/300) | no disponible | Hugging Face |
| Otras políticas de la colección GradLab SuperMarioBros-Nes-v0 | mismo entorno, otros niveles | PPO + SIL | no disponible en esta ficha | no disponible | Hugging Face (colección) |
| Agentes RL clásicos sobre Super Mario Bros. (referencias externas) | variantes del entorno | PPO, A2C, DQN | no disponible | variable | no disponible |

No se dispone de datos comparativos verificables frente a agentes de terceros en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para el nivel 4-2 desde el inicio canónico; no generaliza a otros niveles ni a posiciones iniciales distintas.
- No es un modelo de lenguaje ni un modelo multimodal: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Dependencia de la ROM: el uso requiere una ROM de Super Mario Bros. NES que el usuario debe aportar; la distribución del modelo no incluye el juego.
- Licencia no especificada: no hay información sobre condiciones de uso comercial, redistribución o modificación. Conviene contactar con el autor antes de cualquier uso en producción.
- Evaluación limitada a tres semillas base y 300 episodios; la varianza entre semillas (95 a 98 despejes) sugiere que la tasa real puede oscilar fuera de ese rango.
- Ausencia de benchmarks frente a terceros: no es posible situar el rendimiento relativo del agente con rigor.
- Riesgo de sobreajuste al entorno de entrenamiento: pequeñas modificaciones del emulador, del ritmo de frames o de la versión de la ROM pueden degradar el rendimiento.
- Repositorio de 0,0 GB y sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa independiente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-2
- Informe de entrenamiento (nivel 4-2): https://github.com/tsilva/gradlab/blob/9f7c156de28c68f06e34eb177c1b35bd9dad87ec/experiments/reports/smb-per-level-recipe-qualification.md#level4-2--2026-11-19
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Archivo del run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/be3c14d9f7015623eebd208165b77c6ba362c802/gradlab-73cb685204003de262fc5bff16227e05.tar.zst
- Colección GradLab SuperMarioBros-Nes-v0: https://huggingface.co/collections/tsilva/gradlab-supermariobros-nes-v0-6a5675af108d798040f3aafb
