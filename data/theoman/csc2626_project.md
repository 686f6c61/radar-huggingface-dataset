# theOman/CSC2626_Project

## Resumen

`theOman/CSC2626_Project` no es un modelo de lenguaje, sino un repositorio de investigación de aprendizaje por refuerzo para manipulación diestra en robótica. Lo publica el usuario theOman como proyecto de la asignatura CSC2626 y contiene políticas PPO entrenadas sobre manos Adroit simuladas en MuJoCo-Warp (4096 entornos en GPU) para las tareas Relocate, Pen, Door y Hammer de D4RL Adroit.

El núcleo técnico es el estudio de espacios de acción latentes compactos: en lugar de comandar las 24-39 articulaciones directamente, la política elige un código latente de dimensión pequeña (8 o 16) que un decodificador congelado (PCA, DCT, VAE o autoencoder disperso, ajustado sobre 25 demostraciones humanas) traduce a comandos articulares. El repositorio incluye checkpoints de PPO, representaciones, curvas de entrenamiento, evaluaciones en CPU y demostraciones procesadas, con una extensión posterior para Door y Hammer que añade codificadores y decodificadores VAE condicionados y VAEs de "action chunking".

Es relevante para investigadores en RL robótico porque documenta de forma reproducible ablaciones sistemáticas (tamaño de VAE, peso KL, ruido de exploración, inicialización por BC, arquitectura MLP, autoencoders dispersos) sobre un benchmark estándar, algo poco habitual en repositorios de proyectos académicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas PPO con actor MLP (512-256-128, activación SiLU) que emite media gaussiana sobre el espacio latente; decodificador congelado (PCA, DCT, VAE o SAE) que mapea el latente a objetivos articulares en [-1, 1] |
| Parametros totales | No disponible (los checkpoints son `.pkl` con parámetros de actor/crítico; no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; horizonte de episodio de 200 pasos en Adroit) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pkl` y `.pt` en FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.pkl` (checkpoints PPO con parámetros de actor/crítico, normalizador de observaciones y argumentos de entrenamiento) y `.pt` (representaciones PCA/DCT/VAE/SAE) |

## Arquitectura y entrenamiento

La política es un MLP de tres capas ocultas (512-256-128) con activación SiLU que recibe la observación y produce la media de una distribución gaussiana sobre el código latente `z`. El decodificador congelado, entrenado previamente sobre demostraciones humanas de D4RL Adroit, convierte `z` (junto con estado de condicionamiento opcional) en comandos articulares acotados a [-1, 1]. El entrenamiento de las políticas usa PPO sobre MuJoCo-Warp con 4096 entornos paralelos en GPU, y se evalúa cada 5 millones de pasos de entorno.

Los decodificadores se ajustan sobre 25 demostraciones humanas procesadas (`data/<task>_human.npz`) y cubren varias familias: bases lineales PCA y DCT, VAEs condicionales con distintas entradas de condicionamiento (`none`, `hand`, `std`, `priv`), VAEs de action chunking con longitudes H=4 y H=8, y autoencoders dispersos con penalización L1. Las carpetas de la semana 3 documentan barridos de ruido de exploración (sigma), tamaño de VAE, peso KL, tamaño del MLP y arquitectura SAE. La extensión Door/Hammer usa VAEs de 256 unidades y tres capas ocultas en codificador y decodificador, beta 0.001, 20.000 actualizaciones y semilla 0, con 20 episodios de entrenamiento y 5 reservados (IDs [0, 3, 12, 15, 21]).

## Capacidades

- Control continuo de manos diestras simuladas en cuatro tareas Adroit: Relocate, Pen, Door y Hammer.
- Aprendizaje por refuerzo con PPO en simulación masivamente paralela (4096 entornos en GPU vía MuJoCo-Warp).
- Representación de acciones en espacios latentes compactos de dimensión 8 o 16 mediante PCA, DCT, VAE condicional y autoencoder disperso.
- Decodificación condicionada por estado: variantes `none`, `hand`, `std` y `priv` con dimensiones de condicionamiento de 0/28/39/120 en Door y 0/26/46/134 en Hammer.
- Action chunking temporal: VAEs que emiten bloques de 4 u 8 pasos (112/224 dimensiones de salida en Door; 104/208 en Hammer).
- Evaluación reproducible: éxito en entorno MuJoCo de CPU con 50 episodios deterministas (`cpu_eval.json`) y curvas de aprendizaje (`train.csv`).
- No soporta generación de texto, visión, tool calling ni capacidades multilingües: es un artefacto de RL robótico.

## Casos de uso

- Investigación en espacios de acción latentes: comparar PCA, DCT, VAE y SAE como decodificadores congelados sobre las mismas políticas PPO para medir el efecto de la dimensión latente en la tasa de éxito.
- Reproducción de experimentos académicos: el repositorio incluye curvas de entrenamiento, evaluaciones en CPU y manifiesto con hashes SHA256, lo que permite verificar resultados de forma independiente.
- Desarrollo de controladores para manos robóticas: las políticas entrenadas en Adroit sirven como punto de partida para transferir a hardware real mediante decodificadores que acotan las acciones a [-1, 1].
- Estudio de action chunking en RL: los VAEs temporales de Door y Hammer permiten evaluar si predecir bloques de 4 u 8 pasos mejora la estabilidad frente a acciones por paso.
- Análisis de condicionamiento del decodificador: las variantes `hand`, `std` y `priv` permiten estudiar cuánta información de estado necesita el decodificador para reconstruir acciones humanas.
- Docencia y formación en RL: el proyecto CSC2626 está estructurado por semanas con ablaciones aisladas, lo que lo hace útil como material didáctico para enseñar PPO, VAEs y evaluación en MuJoCo.
- Benchmarking de infraestructura de simulación: el uso de MuJoCo-Warp con 4096 entornos sirve para medir rendimiento de entrenamiento RL en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye métricas de reconstrucción de decodificadores (`metrics_*.json`), tasas de éxito en CPU (`cpu_eval.json`) y curvas de aprendizaje (`train.csv`), pero no se han proporcionado los valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 3,3 GB, pero corresponde a checkpoints de entrenamiento, no a un modelo de inferencia único.
- GPU recomendadas: no disponible. El entrenamiento usa MuJoCo-Warp con 4096 entornos en GPU, lo que requiere una GPU con soporte CUDA; no se especifica el modelo mínimo.
- Cabe en GPU de consumo: no disponible. La evaluación en CPU (`latact.viz evalcpu`) está soportada explícitamente, lo que sugiere que la inferencia de políticas individuales es ligera, pero no se dan cifras.
- Opciones de despliegue: scripts propios del repositorio (`python -m latact.viz evalcpu` y `python -m latact.viz policy`), carga de representaciones con `latact.action_reps.load_rep`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, el repositorio se sitúa en la línea de trabajos de RL sobre D4RL Adroit con espacios de acción latentes, pero no se aportan datos de comparación.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, visión, tool calling ni multilingüismo.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Los checkpoints de Door/Hammer son representaciones congeladas (codificadores y decodificadores VAE), no políticas PPO entrenadas; no deben usarse como controladores directamente.
- El conjunto de entrenamiento de las representaciones Door/Hammer es pequeño (20 episodios, 5 reservados), lo que limita la generalización del decodificador.
- Las políticas se entrenan y evalúan en simulación (MuJoCo Adroit); no hay evidencia de transferencia a hardware real.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado documentación de licencia ni de idiomas; es un proyecto académico sin validación externa conocida.
- Los resultados de éxito solo se reportan como archivos JSON por checkpoint; sin los valores numéricos no se puede verificar el rendimiento real de las políticas.
- El proyecto depende de código externo (repositorio GitHub, rama `Owen`, paquete `latact/`) y de MuJoCo-Warp; la reproducibilidad depende de versiones concretas no fijadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/theOman/CSC2626_Project
- Repositorio de código: el proyecto referencia un repositorio GitHub en la rama `Owen` (paquete `latact/`), pero la URL no está disponible en la información proporcionada.
- Paper, blog o demo: no disponible.
