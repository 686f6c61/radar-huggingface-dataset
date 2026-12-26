# tsilva/SuperMarioBros-Nes-v0_Level4-1

## Resumen

SuperMarioBros-Nes-v0_Level4-1 es una política de aprendizaje por refuerzo entrenada desde cero por el usuario tsilva mediante la librería GradLab para resolver el nivel 4-1 de Super Mario Bros. de NES. El agente se ha optimizado con PPO combinado con self-imitation learning (SIL), procesando fotogramas agrupados (pooled frames) y con retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El problema que resuelve es el control secuencial de un juego de plataformas clásico a partir de píxeles, sin uso de conocimiento previo ni demostraciones expertas.

Con 29,36 millones de transiciones de entrenamiento, el checkpoint seleccionado logra completar el nivel en 270 de 310 episodios de una panel de evaluación (87,1 % ± 4,3 pp) y 10 de 10 a retardo inicial cero, con una media de 733,6 ± 5,0 pasos por nivel completado. Es relevante ahora como experimento reproducible y verificable de RL en un entorno retro: el autor publica receta de entrenamiento, semilla, hash del run y un archivo privado de verificación, además de un vídeo de replay.

El repositorio ocupa 0,1 GB e incluye la política (`model.zip`), su manifiesto, la receta ejecutada y una vista previa en vídeo. No es un modelo de lenguaje ni tiene capacidades de texto, código o visión general: es un agente de control específico para un único nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL entrenada con PPO + self-imitation learning (SIL) sobre observaciones de píxeles agrupadas; red neuronal subyacente no detallada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el entorno observa fotogramas de emulador (retardo inicial 0-30 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (agente de videojuego, sin idioma natural) |
| Licencia | No disponible |
| Formato de pesos | Paquete GradLab: `model.zip` (política) + `model.json` (manifiesto) + `recipe.yaml` + `replay.mp4` |

## Arquitectura y entrenamiento

Se trata de una política de aprendizaje por refuerzo profundo entrenada mediante Proximal Policy Optimization (PPO) con self-imitation learning (SIL), una combinación que refuerza las trayectorias exitosas propias del agente para acelerar la convergencia. Las observaciones son fotogramas agrupados del emulador y se aplica un muestreo uniforme de retardos iniciales entre 0 y 30 fotogramas para hacer la política robusta a arranques en distintos puntos del nivel. El entrenamiento partió de cero (sin pesos preentrenados) y acumuló 29.360.128 transiciones.

La ingeniería del experimento es totalmente reproducible: la model card documenta semilla de entrenamiento `4401`, identificador de run `gradlab-92a5ac1f96389b72e1f0fc25fa0e36ed` y checkpoint `checkpoint-29360128-812630c25a6e3231`. La selección del checkpoint se realizó sobre un panel de evaluación de diez episodios por cada retardo inicial de 0 a 30 fotogramas, eligiendo el que más niveles completaba y desempatando por el paso de entrenamiento más temprano. Como el propio autor indica, esta puntuación mide rendimiento de selección de checkpoint y no existe un conjunto de validación independiente. La arquitectura concreta de la red (capas, tamaño de embedded state, hiperparámetros) no se detalla en la información disponible.

## Capacidades

- Control de un agente jugador en Super Mario Bros. (NES), nivel 4-1, a partir de píxeles del emulador.
- Robustez a retardos iniciales: entrenamiento con retardo uniforme de 0 a 30 fotogramas y evaluación en cada valor.
- Política estocástica con evaluación congelada para medir consistencia a través de diez semillas de acción.
- Completar el nivel con alta fiabilidad: 270/310 episodios en el panel, 10/10 con retardo inicial cero.
- Eficiencia de trayectoria medida: 733,6 ± 5,0 pasos por nivel completado.
- No dispone de generación de texto, visión general, tool calling, agentes en lenguaje natural ni capacidades multilingües; su alcance es exclusivamente el entorno retro mencionado.

## Casos de uso

- Investigación en RL reproducibilidad: el bundle incluye receta, semilla y manifiesto, lo que permite reproducir el entrenamiento y comparar curvas de aprendizaje entre variantes de PPO/SIL.
- Estudio de self-imitation learning: sirve como referencia empírica de cómo SIL complementa a PPO en tareas con recompensa dispersa (completar un nivel requiere cientos de pasos).
- Evaluación de robustez a retardo inicial: el panel de 0 a 30 fotogramas muestra qué tolerancia tiene una política ante arranques no sincronizados en entornos con latencia variable.
- Benchmarking de librerías de RL: el uso de GradLab y la integración `gradlab play hf://...` permiten comparar con otras políticas del mismo autor dentro de la colección de Super Mario Bros.
- Demostraciones y material docente: el `replay.mp4` incluido y la ejecución vía comando permiten mostrar RL en videojuegos clásicos sin entrenar nada.
- Base para transferencia o fine-tuning: la política entrenada en nivel 4-1 puede servir de punto de partida para entrenar otros niveles o variantes del emulador, aunque no se documenta dicha capacidad.

## Benchmarks y rendimiento

| Metrica | Valor del checkpoint seleccionado |
|---|---|
| Niveles completados en el panel de evaluación | 270/310 (87,1 % ± 4,3 pp) |
| Niveles completados con retardo inicial 0 | 10/10 |
| Pasos de política por nivel completado | 733,6 ± 5,0 |
| Transiciones de entrenamiento | 29.360.128 |

Metodología: evaluación con política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 fotogramas crudos del emulador, con diez semillas de acción. Los ± corresponden a desviación estándar muestral entre las diez semillas. No se empleó conjunto de holdout independiente, por lo que los números miden selección de checkpoint. No se han publicado resultados frente a otros agentes (por ejemplo, PPO sin SIL) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño de la red no se detalla, aunque el repositorio completo ocupa 0,1 GB y las políticas de RL sobre píxeles suelen ejecutarse en CPU o en GPUs consumer.
- GPU recomendadas: no disponibles; al ser una política de control, la inferencia es compatible probablemente con CPU y cualquier GPU, pero la información disponible no lo confirma.
- Cabe en GPU consumer: no confirmado; el tamaño del paquete (0,1 GB) sugiere que sí, aunque no se especifica.
- Opciones de despliegue: GradLab mediante `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-1'`, con un ROM legal de Super Mario Bros. NES.
- Latencia y throughput: no disponibles; se conoce el número de pasos por nivel (733,6 ± 5,0) pero no tiempos reales de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entorno | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level4-1 (tsilva) | Política RL (PPO + SIL) | Nivel 4-1, retardos 0-30 | 87,1 % ± 4,3 pp de niveles | No disponible | HF, integrado en GradLab |
| Otras políticas de la colección `policies-supermariobros-nes-v0` de tsilva | Políticas RL | Otros niveles/variantes | No disponible en esta ficha | No disponible | HF Colección |
| PPO sin SIL (baseline genérico) | Política RL | Super Mario Bros. nivel 4-1 | No disponible | No aplica | Referencia teórica |

No se han identificado comparaciones directas publicadas en la información proporcionada. La colección del autor es el único punto de comparación plausible, pero no se aportan métricas de sus otros miembros.

## Limitaciones y advertencias

- Sobreajuste a selección: la métrica principal (87,1 %) se obtiene del mismo panel usado para elegir checkpoint; no hay conjunto de holdout independiente, por lo que el rendimiento real puede ser inferior.
- Específico de nivel y juego: la política está entrenada únicamente en el nivel 4-1 de Super Mario Bros. NES y no se documenta generalización a otros niveles.
- Dependencia de ROM: para ejecutarla se necesita un ROM legal de Super Mario Bros. NES, que el usuario debe aportar; el modelo no incluye el juego.
- Licencia no especificada: no se indica la licencia del modelo, por lo que no se puede garantizar uso comercial o redistribución.
- Sin detalles de arquitectura: no se documentan tamaño de red, hiperparámetros ni cuantización, lo que dificulta estimar requisitos de cómputo en producción.
- Alcance limitado: no es un modelo de lenguaje; no genera texto, código ni mantiene conversaciones.
- Estocasticidad: los resultados se reportan sobre política estocástica congelada; un despliegue determinista probablemente muestre varianza distinta.

## Enlaces

- Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-1
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Código de runtime de entrenamiento (commit): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Colección de políticas Super Mario Bros.: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo privado de verificación del run: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/c7ca58ba3db8fb8340a879f5284caf65f7894332/gradlab-92a5ac1f96389b72e1f0fc25fa0e36ed.tar.zst
