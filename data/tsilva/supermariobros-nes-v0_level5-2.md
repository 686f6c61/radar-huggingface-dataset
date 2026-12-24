# tsilva/SuperMarioBros-Nes-v0_Level5-2

## Resumen

Super Mario Bros. 5-2 PPO + SIL es una política de aprendizaje por refuerzo entrenada desde cero por tsilva para completar el nivel World 5-2 de Super Mario Bros. de NES. El modelo no es un modelo de lenguaje, sino un agente de control que recibe observaciones del emulador y emite acciones para avanzar en el nivel. Se distribuye como un paquete de GradLab que combina pesos de política, manifiesto, receta de entrenamiento y una previsualización en vídeo.

El entrenamiento combina PPO (Proximal Policy Optimization) y SIL (self-imitation learning) sobre más de 29 millones de transiciones, utilizando fotogramas agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El checkpoint seleccionado logra 292 aciertos de 310 episodios en el panel de evaluación (94,2 % ± 1,4 puntos porcentuales) y completa el nivel en 617,5 pasos de política de media.

Su relevancia es acotada: se trata de una política especializada de referencia para el nivel 5-2, con una receta reproducible y artefactos verificables, no de un modelo generalista. No hay información sobre licencia ni idiomas, y el uso requiere disponer de una ROM de Super Mario Bros. NES obtenida legalmente y del runtime GradLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (destacado por el autor como política PPO + SIL entrenada desde cero; la arquitectura de red no se detalla en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (observaciones basadas en fotogramas agrupados; no se especifica ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Paquete GradLab: `model.zip` (política), `model.json` (manifiesto), `recipe.yaml` (receta), `replay.mp4` (previsualización) |

## Arquitectura y entrenamiento

La información disponible indica que la política se entrena desde cero mediante PPO combinado con self-imitation learning (SIL). El agente opera sobre el entorno `SuperMarioBros-Nes-v0` y usa fotogramas agrupados como observación, con retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador para robustecer la política frente a condiciones de arranque variables. No se especifica en la model card el tipo de red neuronal, el número de capas, el tamaño de las capas ocultas ni los hiperparámetros de PPO o SIL.

El entrenamiento acumuló 29.360.128 transiciones. La evaluación se realizó con la política estocástica congelada, con diez episodios por cada retardo inicial entre 0 y 30 fotogramas en bruto. El checkpoint se seleccionó sobre ese mismo panel de evaluación. Los metadatos de procedencia indican semilla de entrenamiento `4401`, ejecución `gradlab-53a7abf07bfdee88acef44a05f360c44` y checkpoint `checkpoint-29360128-2b9ce25e9d2295c3`.

## Capacidades

- Control de acciones en Super Mario Bros. NES para el nivel World 5-2: emite acciones de política a partir de observaciones del emulador.
- Completar el nivel con alta fiabilidad en el panel evaluado: 292 de 310 episodios (94,2 % ± 1,4 pp).
- Robustez al retardo inicial: 10 de 10 aciertos con retardo inicial cero y evaluación con diez episodios en cada retardo de 0 a 30 fotogramas.
- Eficiencia en pasos: 617,5 ± 4,9 pasos de política por nivel completado.
- Reproducibilidad mediante la receta incluida (`recipe.yaml`) y el manifiesto (`model.json`).
- Reproducción visual del comportamiento mediante `replay.mp4`.

## Casos de uso

- Investigación en aprendizaje por refuerzo: la política sirve como línea base reproducible para comparar algoritmos PPO, SIL u otros en el entorno `SuperMarioBros-Nes-v0`.
- Estudio de robustez frente a retardos o condiciones iniciales variables: el panel con retardos de 0 a 30 fotogramas permite analizar degradación de rendimiento conforme aumenta la incertidumbre inicial.
- Experimentos de self-imitation learning: la receta ejecutada y los artefactos de la ejecución permiten reproducir y modificar el pipeline SIL.
- Demostraciones de política congelada: el vídeo y la evaluación estocástica con 310 episodios sirven como material de análisis cualitativo y cuantitativo.
- Integración en pipelines de GradLab: la política se carga directamente con `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level5-2'`.
- Análisis de eficiencia en pasos por nivel completado (617,5 ± 4,9): referencia para medir el coste de política de otras soluciones sobre el mismo nivel.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---:|
| Aciertos en el panel de evaluacion | 292/310 (94,2 % ± 1,4 pp) |
| Aciertos con retardo inicial cero | 10/10 |
| Pasos de politica por acierto | 617,5 ± 4,9 |
| Transiciones de entrenamiento | 29.360.128 |

La evaluación se realizó con la política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 fotogramas en bruto. La variación corresponde a la desviación estándar muestral entre lotes de semillas de acción, y los pasos de política se promedian por semilla antes de agregar. No se han publicado resultados comparativos con otros modelos o políticas para este nivel en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño de la red de la política).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime GradLab (repositorio https://github.com/tsilva/gradlab), con carga remota vía `hf://tsilva/SuperMarioBros-Nes-v0_Level5-2`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a una política de RL de este tipo.
- Latencia y throughput: no disponibles. El único dato de coste es de 617,5 ± 4,9 pasos de política por nivel completado.
- Requisito adicional: una ROM de Super Mario Bros. NES obtenida legalmente, ya que el bundle no incluye la ROM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tsilva/SuperMarioBros-Nes-v0_Level5-2 | Politica RL PPO + SIL para World 5-2 | No disponible | No aplica | 292/310 aciertos (94,2 % ± 1,4 pp) | No disponible | Hugging Face, libreria GradLab |
| Otras politicas de la coleccion tsilva/policies-supermariobros-nes-v0 | Politicas RL para Super Mario Bros. NES | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | Coleccion de Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas frente a otras políticas del mismo entorno en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre sesgos de la politica.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero el agente puede fallar en niveles no contemplados o ante variaciones del entorno distintas de las evaluadas.
- Alcance limitado: la política esta entrenada y evaluada especificamente en Super Mario Bros. NES World 5-2; no se ha validado su rendimiento en otros niveles u otros juegos.
- Dependencia de la ROM: el uso requiere una ROM de Super Mario Bros. NES obtenida legalmente; el bundle no la incluye.
- Licencia no disponible: la ausencia de licencia explicita impide confirmar condiciones de uso comercial, redistribucion o modificacion.
- Evaluacion limitada: el panel utiliza diez episodios por retardo (310 episodios en total) con politica estocastica congelada; no se reportan resultados con politica determinista ni en condiciones fuera de ese rango de retardos.
- Detalles de arquitectura no publicados: no se conocen numero de parametros, capas ni criterios de entrenamiento mas alla de PPO + SIL y el numero de transiciones.
- El modelo no es un LLM: no soporta generacion de texto, tool calling, agentes multi-paso ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level5-2
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Codigo de entrenamiento (commit concreto): https://github.com/tsilva/gradlab/tree/70266f9a1008a725df3170ef8901a44b6316397d
- Archivo verificado de la ejecucion de entrenamiento: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/326fb2ac275b295d0b2df435833f4be9218195db/gradlab-53a7abf07bfdee88acef44a05f360c44.tar.zst
- Coleccion de politicas Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
