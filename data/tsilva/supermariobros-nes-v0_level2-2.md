# tsilva/SuperMarioBros-Nes-v0_Level2-2

## Resumen

SuperMarioBros-Nes-v0_Level2-2 es una política de aprendizaje por refuerzo entrenada para superar el nivel 2-2 de Super Mario Bros. en la consola NES. No es un modelo de lenguaje: es un agente que recibe observaciones visuales del emulador y emite acciones de control del mando. Lo desarrolla el usuario tsilva utilizando GradLab, una librería propia de entrenamiento RL, y se publica en Hugging Face como un bundle reproducible que incluye los pesos de la política, el manifiesto, la receta de entrenamiento y un vídeo de demostración.

El entrenamiento combina PPO (Proximal Policy Optimization) con self-imitation learning (SIL), max pooling de fotogramas y arranques muestreados uniformemente con entre 0 y 30 fotogramas de no-op. La política se entrenó desde cero durante 20.971.520 transiciones de entorno y el checkpoint seleccionado supera el nivel en el 90,6% de los episodios de un panel de evaluación con acciones estocásticas.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente RL que resuelve una tarea concreta de un videojuego clásico, con métricas de éxito detalladas y artefactos completos para replicar la inferencia mediante el comando `gradlab play`. El repositorio ocupa 0,1 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL; la model card no detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL sobre observaciones del emulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle GradLab); metadatos en `model.json` y `recipe.yaml` |
| Entorno | SuperMarioBros-Nes-v0, nivel 2-2 |
| Algoritmo | PPO + self-imitation learning |
| Transiciones de entrenamiento | 20.971.520 |
| Tamano del repo | 0,1 GB |
| SHA-256 del checkpoint | `1b7350aaaec89a835e0a1e74718488fdf0ce63503c1be1487ce30de04d20a7ff` |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal de la política. Sí especifica el procedimiento de entrenamiento: PPO combinado con self-imitation learning, max pooling de fotogramas (agregación temporal de observaciones) y arranques uniformemente muestreados con 0 a 30 fotogramas de no-op. El entrenamiento se realizó desde cero, sin inicialización a partir de otro checkpoint, durante 20.971.520 transiciones de entorno.

La provenance es trazable: run `gradlab-6f4dc07214434ccb9d1009c62e605ca3`, attempt `attempt-bdf476550e244e7e`, semilla de entrenamiento `4401`. El operador detuvo la campaña de entrenamiento tras guardar este checkpoint periódico. El bundle incluye la política (`model.zip`), su manifiesto (`model.json`), la receta resuelta (`recipe.yaml`) y una previsualización (`replay.mp4`), lo que permite reproducir la inferencia y auditar la configuración.

## Capacidades

- Control de un agente en Super Mario Bros. NES, nivel 2-2, a partir de observaciones del emulador.
- Superación del nivel con robustez ante retardos de inicio: 10/10 con cero no-ops y 271/300 con entre 1 y 30 no-ops en el panel de selección.
- Política estocástica: las evaluaciones se realizaron con acciones muestreadas, no deterministas.
- Reproducibilidad mediante GradLab: el comando `gradlab play` carga el bundle y ejecuta la política sobre una ROM propia.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo ni modalidades de texto, visión o audio en el sentido de un modelo generativo.

## Casos de uso

- Evaluación de algoritmos RL: sirve como referencia con métricas de éxito publicadas (90,6% en panel de 310 episodios) para comparar variantes de PPO, SIL o técnicas de exploración en un entorno discreto y determinista.
- Reproducción de experimentos: el bundle incluye receta, manifiesto y semilla, lo que permite reentrenar o reejecutar la política y contrastar resultados con los publicados.
- Docencia de aprendizaje por refuerzo: un entorno clásico con recompensa clara y un agente funcional facilitan explicar PPO, self-imitation learning y max pooling de fotogramas con un caso real.
- Benchmark de emuladores y wrappers: el agente permite validar la fidelidad de emuladores NES y de wrappers de observación/acción frente a una política conocida.
- Investigación en robustez ante condiciones iniciales: el panel con 0-30 no-ops mide la sensibilidad del agente a retardos de arranque, útil para estudiar estabilidad de políticas.
- Demostraciones y visualizaciones: el `replay.mp4` y la ejecución con `gradlab play` permiten generar material divulgativo de un agente RL resolviendo un nivel concreto.

## Benchmarks y rendimiento

| Medición | Resultado |
|---|---|
| Éxitos en panel de selección de checkpoint | 281/310 (90,6%) |
| Éxitos con cero no-ops | 10/10 |
| Éxitos con 1-30 no-ops | 271/300 |
| Pasos por superación exitosa | 921,2 ± 5,8 |
| Transiciones de entrenamiento | 20.971.520 |

El panel usó acciones estocásticas y diez episodios por cada retardo de inicio; los resultados seleccionaron el checkpoint de una única semilla de entrenamiento. La variación de pasos es la desviación estándar muestral entre las medias de diez lotes de semillas de acción. No se han publicado comparaciones con otros agentes en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y la política es de tamaño reducido, pero la model card no especifica requisitos.
- GPU recomendadas: no disponibles; al ser una política RL pequeña, es probable que funcione en CPU, aunque no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del bundle es plausible, pero no hay dato oficial.
- Despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level2-2' --rom-path /path/to/SuperMarioBros.nes`; requiere una ROM de Super Mario Bros. NES propia y compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes RL comparables ni datos de rendimiento de alternativas en el mismo entorno.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para el nivel 2-2 de SuperMarioBros-Nes-v0; no generaliza a otros niveles, juegos ni tareas.
- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso productivo.
- Requiere ROM propia: el bundle no incluye la ROM de Super Mario Bros. NES; el usuario debe aportar una copia legal y compatible.
- Selección sobre una única semilla: el checkpoint se eligió a partir de un solo entrenamiento (semilla 4401), por lo que la varianza entre semillas no está caracterizada.
- Evaluación estocástica: las métricas provienen de acciones muestreadas; el rendimiento en modo determinista no se reporta.
- Entrenamiento detenido manualmente: el operador paró la campaña tras guardar el checkpoint, sin indicación de convergencia completa.
- Sin datos de sesgos, alucinación o limitaciones de contexto idiomático: no aplican en el sentido habitual de modelos generativos, pero tampoco se documentan riesgos de robustez más allá del panel de no-ops.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level2-2
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
