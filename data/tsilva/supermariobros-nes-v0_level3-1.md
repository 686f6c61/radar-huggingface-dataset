# tsilva/SuperMarioBros-Nes-v0_Level3-1

## Resumen

SuperMarioBros-Nes-v0_Level3-1 es una política de refuerzo (no un modelo de lenguaje) entrenada para jugar el nivel 3-1 de Super Mario Bros. de NES. La desarrolla el usuario tsilva dentro del ecosistema GradLab, una librería propia de entrenamiento de agentes con PPO y aprendizaje por autoimitación (SIL). El artefacto es un checkpoint de agente, no un modelo generativo: no procesa texto ni imágenes de forma general, sino que mapea observaciones del emulador a acciones discretas del mando de NES.

El modelo se entrenó desde cero con PPO combinado con self-imitation learning, max pooling sobre frames y arranques muestreados uniformemente con entre 0 y 30 frames de no-op. Según la model card, el checkpoint seleccionado completa el nivel en 306 de 310 episodios de un panel fijo de evaluación (98,7 %), con una media de 744,7 pasos por partida completada. El entrenamiento consumió 29.360.128 transiciones del entorno.

Es relevante como ejemplo reproducible de entrenamiento de agentes en videojuegos con recetas abiertas: el bundle incluye la política (model.zip), el manifiesto, la receta resuelta y un vídeo de demostración. No obstante, el repositorio es de 0,1 GB, no tiene descargas ni likes, y la licencia no está declarada, lo que limita su uso fuera de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de RL (red neuronal para control de acciones; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente sobre emulador; observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | model.zip (bundle GradLab), con model.json y recipe.yaml |
| Entorno | SuperMarioBros-Nes-v0, nivel 3-1 |
| Algoritmo | PPO + self-imitation learning (SIL) |
| Transiciones de entrenamiento | 29.360.128 |
| Semilla de entrenamiento | 4402 |
| SHA-256 del checkpoint | aa9fe39ce9baf99caf01ed86a61be01eb55d119c684294ba5161e7018fc0d02a |
| Libreria | gradlab |

## Arquitectura y entrenamiento

La política se entrenó desde cero con PPO y self-imitation learning, una variante que reutiliza trayectorias exitosas pasadas como objetivo auxiliar para acelerar el aprendizaje en entornos con recompensa dispersa. La receta incluye max pooling sobre frames (reducción de la observación visual) y arranques uniformemente muestreados con 0 a 30 frames de no-op, lo que obliga al agente a ser robusto a distintos estados iniciales del nivel y a pequeñas variaciones temporales.

El entrenamiento acumuló 29.360.128 transiciones del entorno con una única semilla (4402). No se especifican en la información disponible el número de capas, el tamaño de la red, la composición exacta del reward shaping ni si hubo ajuste fino posterior. El checkpoint se eligió sobre un panel fijo de evaluación con acciones estocásticas y diez episodios por cada retardo inicial, separando además el rendimiento con cero no-ops (9/10) del rendimiento con 1-30 no-ops (297/300).

## Capacidades

- Control de acciones discretas del mando de NES para completar el nivel 3-1 de Super Mario Bros.
- Robustez a retardos iniciales de entre 0 y 30 frames sin operación (no-op).
- Generalización limitada a variaciones estocásticas de la política durante la evaluación.
- Ejecución de episodios completos con una media de 744,7 pasos por partida exitosa.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión general ni de audio.
- No dispone de modo thinking ni de etiquetas think.
- Reproducibilidad parcial: el bundle incluye receta resuelta y manifiesto del run.

## Casos de uso

- Investigación en RL con recompensa dispersa: sirve como referencia reproducible de PPO+SIL en un entorno de plataformas con arranques aleatorios, útil para comparar variantes de exploración.
- Benchmark de robustez temporal: el panel con 0-30 no-ops permite medir la sensibilidad del agente a retrasos de acción, un caso práctico en robótica y control con latencias variables.
- Estudio de self-imitation learning: al incluir recipe.yaml y model.json, se puede replicar el entrenamiento y aislar el efecto de SIL frente a PPO puro.
- Educación y divulgación: el replay.mp4 y el comando `gradlab play` permiten demostrar un agente entrenado desde cero en un entorno clásico sin infraestructura compleja.
- Base para transferencia a otros niveles: la política puede servir de inicialización o de línea base al entrenar niveles similares dentro del mismo emulador.
- Evaluación de frameworks de RL: GradLab como librería puede compararse con Stable-Baselines3 o CleanRL usando este checkpoint como referencia de rendimiento en Super Mario Bros. NES.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos sobre un panel fijo de evaluación:

| Metrica | Resultado |
|---|---|
| Nivel completado en panel de selección | 306/310 (98,7 %) |
| Nivel completado con cero no-ops | 9/10 |
| Nivel completado con 1-30 no-ops | 297/300 |
| Pasos por partida exitosa | 744,7 ± 0,8 |
| Transiciones de entrenamiento | 29.360.128 |

No se han publicado resultados comparativos con otros agentes (por ejemplo, baselines de PPO puro o de ALE) en la información disponible. Las cifras de desviación corresponden a la desviación estándar muestral de las medias por lote de semillas de acción.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer e incluso en CPU para inferencia.
- VRAM estimada para inferencia: no disponible con precisión, pero previsiblemente inferior a 1 GB dado el tamaño del bundle y la naturaleza del entorno.
- GPU recomendadas: no es necesario un acelerador dedicado; una RTX 4090, A100 o H100 no aportan ventaja significativa para la inferencia de esta política.
- Cabe en GPU consumer (cualquier modelo con al menos 2 GB de VRAM) y en CPU.
- Despliegue mediante la herramienta `gradlab play` con el comando indicado en la model card; requiere un ROM de Super Mario Bros. NES propio y compatible.
- Latencia y throughput estimados: no disponibles; dependen principalmente del emulador y del hardware, no de la política.
- El reentrenamiento sí requiere más recursos: 29,36 millones de transiciones implican un coste de simulación considerable, aunque manejable en una sola GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level3-1 | Política RL (PPO+SIL) | Super Mario Bros. NES, nivel 3-1 | 98,7 % de niveles completados en panel fijo | no disponible | Hugging Face, 0 descargas |
| Políticas del mismo autor en la colección Mario | Políticas RL | Super Mario Bros. NES | no disponible en esta ficha | no disponible | Colección de Hugging Face |
| Baselines PPO genéricos (CleanRL, SB3) | Implementaciones de algoritmo | Múltiples entornos, incluido Atari | no disponible para este entorno concreto | MIT/Apache según proyecto | Repositorios públicos |

No se dispone de comparativas directas con otros checkpoints del mismo nivel ni con agentes de referencia en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica para el nivel 3-1 de Super Mario Bros. NES; no generaliza a otros niveles ni juegos sin reentrenamiento.
- La licencia no está declarada, por lo que no se puede asumir uso comercial ni redistribución.
- Requiere un ROM de Super Mario Bros. NES que el usuario debe aportar; el modelo no incluye el ROM.
- El rendimiento se midió con una sola semilla de entrenamiento (4402), lo que limita las conclusiones sobre estabilidad entre semillas.
- El panel de evaluación usa acciones estocásticas y diez episodios por retardo; los intervalos de confianza no se publican más allá de la desviación estándar indicada.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá de los no-ops evaluados.
- El enlace al archivo de run verificado apunta a un dataset privado, lo que dificulta la auditoría externa completa.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level3-1
- Instalación de GradLab: https://github.com/tsilva/gradlab#install
- Código de runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/0755da60b2870efabae000601149855012e3358a
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo de run verificado (privado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/bcdbf72124d81f5d321371eee68ee629ceb8b869/gradlab-2b1ebde986dc47a48e9194ec0ddf4caa.tar.zst
