# Tahuubinh/hydroshear-tactile-rl-checkpoints

## Resumen

HydroShear tactile RL checkpoints es un repositorio de puntos de control (checkpoints) de políticas de aprendizaje por refuerzo y modelos de sondeo lineal (linear probing) para manipulación robótica con contacto rico, entrenados en simulación con el sensor táctil HydroShear. Lo desarrolla el autor Tahuubinh (con base en el trabajo de An Dang, Jayjun Lee, Mustafa Mukadam, X. Alice Wu, Bernadette Bucher, Manikantan Nambi y Nima Fazeli) y se publica bajo licencia MIT. No es un modelo de lenguaje: es un artefacto de investigación en robótica, compuesto por pesos de actor-crítico entrenados con PPO y por sondas lineales que predicen magnitudes físicas táctiles a partir de representaciones internas.

El repositorio resuelve el problema de reproducir y auditar experimentos de sim-to-real en tareas de inserción de clavija (peg insertion) y apertura de cajón (drawer pulling). Su relevancia radica en que expone no solo las políticas finales, sino también hitos intermedios del entrenamiento (M100 a M2200) y sondas que permiten estudiar qué información física codifican las representaciones del actor en cada etapa. El tamaño del repositorio es de 1,3 GB y la librería es PyTorch nativo, no Transformers.

La arquitectura subyacente combina un codificador CNN de dos dedos para los campos táctiles, una LSTM y varias capas MLP en el actor, con un crítico que observa estado privilegiado del simulador. El contexto no es una ventana de tokens: se trata de observaciones táctiles de dos campos tangenciales de 9 x 7 x 2 y un horizonte PPO de 512 pasos con 256 entornos paralelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico con CNN de dos dedos, LSTM y MLP; entrenado con PPO en Isaac Gym Preview |
| Parametros totales | no disponible (el nombre de los checkpoints sugiere ~150M transiciones, no parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte PPO de 512 pasos, 256 entornos paralelos |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch nativos en FP32, presumiblemente) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | `.pth` y `.pt` (PyTorch pickle) |
| Simulador | Isaac Gym Preview |
| Sensor tactil | HydroShear, dos campos tangenciales de 9 x 7 x 2 |
| Semilla | 3924 |
| Transiciones solicitadas | 150.000.000 (ampliado a 300.000.000) |
| Checkpoint final (peg) | paso 150.077.440; ampliado a 300.023.808 |
| Checkpoint final (drawer) | paso 150.077.440 |
| Episodios de evaluacion | 320 (192 train, 64 validacion, 64 test) |

## Arquitectura y entrenamiento

La política y el crítico privilegiado se inicializaron desde cero y se optimizaron conjuntamente con PPO. El actor procesa observaciones táctiles de dos campos tangenciales de 9 x 7 x 2 mediante un codificador CNN de dos dedos que produce un embedding de 256 dimensiones; a continuación una LSTM con LayerNorm de 256 dimensiones y tres capas MLP con activaciones de 512, 128 y 64 dimensiones generan la acción. El crítico recibe estado privilegiado del simulador. No se cargó ningún profesor ni estudiante preentrenado.

El entrenamiento se realizó en Isaac Gym Preview con 256 entornos paralelos, horizonte PPO de 512 pasos y una época PPO de 131.072 transiciones. La ejecución de inserción de clavija se detuvo en 150.077.440 transiciones y se reanudó con estado completo de optimizador y normalización hasta 300.023.808 transiciones. La ejecución de apertura de cajón terminó en 150.077.440 transiciones. Los checkpoints guardan parámetros de actor y crítico, estadísticas de normalización de observación y estado, estados del optimizador, estados del generador de números aleatorios y metadatos reanudables. Los hitos se guardan cada 100 épocas PPO (M100 a M1100 en 150M; M1200 a M2200 en la extensión a 300M).

La innovación metodológica destacable es el conjunto de sondas lineales: 245 sondas en la versión original de peg (M100–M1000) y 485 en la extendida (M100–M2000), cada una prediciendo una de cuatro magnitudes físicas táctiles (fuerza normal, fuerza de cizalladura, localización de contacto o velocidad de deslizamiento) a partir de siete representaciones distintas del actor (campo táctil crudo de 252 dimensiones, embedding CNN de 256, CNN más pose de 270, post-LSTM y LayerNorm de 256, y activaciones de las tres capas MLP de 512, 128 y 64 dimensiones). Para drawer pulling se publican 124 sondas (120 de representación aprendida y 4 de táctil crudo) sobre M100–M500.

## Capacidades

- Control de políticas de manipulación robótica con contacto rico en simulación: inserción de clavija y apertura de cajón.
- Percepción táctil simulada mediante el sensor HydroShear con dos campos tangenciales de 9 x 7 x 2.
- Predicción de magnitudes físicas táctiles (fuerza normal, fuerza de cizalladura, localización de contacto, velocidad de deslizamiento) mediante sondas lineales sobre representaciones internas del actor.
- Análisis de representaciones por etapa de entrenamiento: permite comparar qué información codifica el actor en cada hito (M100 a M2200).
- Reanudación de entrenamiento con estado completo de optimizador, normalización y RNG.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión ni audio: es un artefacto de robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode) ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos de sim-to-real en inserción de clavija: cargar los checkpoints con la configuración HydroShear correspondiente y evaluar la política en Isaac Gym Preview con los mismos 320 episodios (192/64/64) para contrastar resultados publicados.
- Estudio de representaciones táctiles: entrenar o reutilizar las sondas lineales para medir qué información física (fuerza, contacto, deslizamiento) codifica el actor en cada hito de entrenamiento, comparando representaciones CNN, LSTM y MLP.
- Análisis de curvas de aprendizaje: comparar checkpoints M100 a M2200 para trazar la evolución de la recompensa y la tasa de éxito a lo largo de 300M de transiciones, identificando mesetas y puntos de mejora.
- Reanudación de entrenamiento: partir del checkpoint final de 300M con estado de optimizador y normalización intacto para continuar el entrenamiento con PPO sin reiniciar desde cero.
- Investigación en sensores táctiles simulados: usar los checkpoints como referencia para validar el modelo HydroShear de cizalladura hidroelástica frente a otros sensores táctiles en tareas de contacto.
- Desarrollo de pipelines de evaluación de políticas: integrar los checkpoints en un banco de pruebas reproducible con semilla 3924, 256 entornos y horizonte 512 para comparar variantes de política o de codificador.
- Docencia e investigación en aprendizaje por refuerzo: emplear los hitos intermedios como material didáctico para ilustrar la evolución de políticas actor-crítico en tareas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodología de evaluación (320 episodios simulados: 192 de entrenamiento, 64 de validación y 64 de test) y menciona checkpoints de mejor recompensa y mejor tasa de éxito, pero no incluye cifras numéricas de recompensa, tasa de éxito ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 1,3 GB en total, por lo que un solo checkpoint es de tamaño reducido y probablemente quepa en GPUs de consumo, pero no se especifica.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó en Isaac Gym Preview, que requiere GPU NVIDIA, pero no se indica el modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del artefacto es plausible, pero no se aporta dato.
- Opciones de despliegue: carga nativa en PyTorch con las definiciones de red y configuración de HydroShear; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros repositorios de checkpoints de RL táctil comparables ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de generación de texto, código, matemáticas, visión o audio; cualquier uso en esos dominios es inadecuado.
- Los checkpoints son específicos de las tareas de inserción de clavija y apertura de cajón en Isaac Gym Preview; no se garantiza su transferencia a otras tareas o simuladores sin reentrenamiento.
- Dependencia estricta de la configuración y definiciones de red de HydroShear: cargar los pesos sin la configuración correspondiente fallará o producirá resultados incorrectos.
- Los archivos `.pt` y `.pth` pueden usar pickle de Python; deben cargarse solo desde fuentes de confianza por riesgo de ejecución de código arbitrario.
- Los tensores de representación extraídos y el conjunto de datos de rollouts no se incluyen en el repositorio, lo que limita la reproducibilidad completa de las sondas sin regenerar los datos.
- La extensión de sondas de drawer pulling M100–M1000 está incompleta y no se publica como release completo; solo M100–M500 está disponible.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un artefacto de simulación, el gap sim-to-real no está cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero el uso en producción requiere validación propia del rendimiento y de la seguridad del sistema robótico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tahuubinh/hydroshear-tactile-rl-checkpoints
- Paper HydroShear (arXiv:2603.00446): https://arxiv.org/abs/2603.00446
- Isaac Gym (NVIDIA): no disponible en la información proporcionada
- Repositorio de código HydroShear: no disponible en la información proporcionada
