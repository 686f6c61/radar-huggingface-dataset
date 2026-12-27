# tsilva/SuperMarioBros-Nes-v0_Level6-1

## Resumen

SuperMarioBros-Nes-v0_Level6-1 es una política de aprendizaje por refuerzo entrenada por tsilva con la librería GradLab para completar el nivel World 6-1 de Super Mario Bros. en NES. Se entrenó desde cero con PPO combinado con self-imitation learning (SIL), utilizando frames agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 frames del emulador. El objetivo es resolver un problema clásico de control secuencial con entradas de píxeles y horizonte largo en un entorno de videojuego con dinámicas deterministas pero sensibles a la temporización.

El modelo es relevante como ejemplo reproducible de una política RL pequeña (el repositorio ocupa 0,1 GB e incluye el checkpoint `model.zip`, su manifiesto, la receta ejecutada y un vídeo de previsualización) que logra un 98,7 % ± 1,7 pp de clears sobre un panel de evaluación de 310 episodios, y un 10/10 con retardo inicial cero. No es un modelo de lenguaje: no tiene tokenizador, ventana de contexto ni capacidades generativas, por lo que las filas de arquitectura, parámetros, cuantización e idiomas de la ficha se marcan como no disponibles. La utilidad principal es como referencia de entrenamiento RL y como política jugable dentro de GradLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para PPO + self-imitation learning (GradLab); no disponible el detalle de la red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en frames agrupados del emulador, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (bundle de GradLab), con manifiesto `model.json` y receta `recipe.yaml` |
| Tarea | reinforcement-learning |
| Entorno | Super Mario Bros. NES, nivel World 6-1 |
| Transiciones de entrenamiento | 14.114.816 |
| Pasos de política por clear | 530,5 ± 0,6 |
| Checkpoint | `checkpoint-14114816-6b9f28fc7cff9f1c` |
| Semilla de entrenamiento | 4401 |
| Run | `gradlab-9ec485cd028088db39f6e8eb57c99fc3` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La política se entrena desde cero con GradLab sobre el nivel World 6-1 de Super Mario Bros. (NES). El método combina PPO con self-imitation learning (SIL), según las etiquetas de la model card, y consume frames agrupados del emulador como observación. Para evitar que la política dependa de una única fase de inicio, los episodios de entrenamiento muestrean retardos iniciales de forma uniforme entre 0 y 30 frames del emulador, y la evaluación se realiza congelando la política estocástica y ejecutando diez episodios por cada retardo de 0 a 30 frames. El entrenamiento acumuló 14.114.816 transiciones y el checkpoint seleccionado fue `checkpoint-14114816-6b9f28fc7cff9f1c` de la ejecución `gradlab-9ec485cd028088db39f6e8eb57c99fc3` (semilla 4401).

No se dispone de detalles sobre la topología de la red (capas convolucionales, número de parámetros, función de valor, tamaño de la ventana de frames apilados), ni sobre hiperparámetros concretos de PPO o de SIL, más allá de la receta `recipe.yaml` incluida en el bundle. La model card informa de que la variación reportada es la desviación típica muestral entre lotes de semillas de acción, y que los pasos de política se promedian dentro de cada semilla contribuyente antes de agregar.

## Capacidades

- Control secuencial en Super Mario Bros. NES (World 6-1) a partir de observaciones de píxeles del emulador.
- Generalización a distintos retardos iniciales entre 0 y 30 frames del emulador: 306/310 clears en el panel de evaluación.
- Robustez en el caso de retardo cero: 10/10 clears.
- Política estocástica con evaluación congelada; los resultados se reportan con intervalos de variación entre semillas de acción.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos RL: el bundle incluye la receta ejecutada (`recipe.yaml`) y el manifiesto (`model.json`), de modo que un investigador puede reinstanciar la política con GradLab y verificar los resultados de la model card sobre el mismo entorno y los mismos retardos iniciales.
- Referencia para entrenamiento PPO + SIL: sirve como línea base documentada con 14.114.816 transiciones y métricas por retardo inicial para comparar variantes de PPO, SIL o cambios en el muestreo de retardos en un entorno de control discreto con píxeles.
- Evaluación de robustez temporal: el panel de 31 retardos iniciales (0 a 30 frames, 10 episodios cada uno) permite medir sensibilidad a la fase de inicio, útil para estudiar cómo las políticas RL sobreviven a perturbaciones de temporización en videojuegos.
- Generación de demostraciones y vídeos: el repositorio incluye `replay.mp4`, y la política puede grabarse con GradLab para producir trayectorias de referencia que alimenten un buffer de imitación o un conjunto de datos de comportamiento.
- Docencia y divulgación de RL: el caso de Super Mario Bros. NES con un único nivel y un checkpoint reproducible permite explicar PPO, self-imitation learning y evaluación estocástica congelada sin infraestructura pesada (0,1 GB de repositorio).
- Investigación en self-imitation learning: la combinación de PPO con SIL sobre un nivel concreto proporciona un punto de comparación para estudiar cuánto aporta la autoimitación frente a PPO puro en un dominio con recompensas dispersas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Clears en el panel de evaluacion | 306/310 (98,7 % ± 1,7 pp) |
| Clears con retardo inicial cero | 10/10 |
| Pasos de politica por clear | 530,5 ± 0,6 |
| Transiciones de entrenamiento | 14.114.816 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje; las métricas anteriores son las únicas reportadas en la model card. La evaluación utiliza política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 frames crudos del emulador, desviación típica muestral entre lotes de semillas de acción y pasos de política promediados por semilla antes de agregar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio completo ocupa 0,1 GB, lo que sugiere un checkpoint pequeño que en la práctica cabe en memoria de sistema o de GPU consumer; no obstante, no se publican cifras de parámetros.
- GPU recomendadas: no disponibles. Una política de este tamaño (bundle de 0,1 GB) debería ejecutarse en CPU o en cualquier GPU consumer moderna; la emulación del NES también consume CPU.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del bundle; sin cifras oficiales.
- Opciones de despliegue: GradLab mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level6-1'`, con una ROM de Super Mario Bros. NES obtenida legalmente. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Contexto / entorno | Metrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level6-1 (tsilva) | RL, World 6-1 | Retardos 0-30 frames | 306/310 clears (98,7 %) | no disponible | Hugging Face, coleccion Mario policies de tsilva |
| Otras politicas de la coleccion tsilva/policies-supermariobros-nes-v0 | RL, Super Mario Bros. NES | no disponible | no disponible | no disponible | Hugging Face |
| Modelos RL publicos para Super Mario Bros. NES (terceros) | RL, Super Mario Bros. NES | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de terceros en la información proporcionada para construir una comparación cuantitativa más amplia; los niveles, semillas, protocolos de evaluación y licencias de otros modelos de la misma colección no se detallan en la model card.

## Limitaciones y advertencias

- Restricción de dominio: la política está entrenada específicamente para World 6-1 de Super Mario Bros. NES; no se reporta transferencia a otros niveles, otros juegos u otras configuraciones.
- Dependencia del entorno: el uso requiere GradLab y una ROM de Super Mario Bros. NES obtenida legalmente; el modelo no incluye la ROM.
- Licencia no disponible: la model card no declara licencia, por lo que no se puede asumir uso comercial sin confirmación del autor.
- Sensibilidad a la evaluación: las métricas corresponden a política estocástica congelada con un protocolo concreto (10 episodios por retardo, 31 retardos); otros modos de muestreo de acciones o de inicialización pueden dar resultados distintos.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión general, tool calling ni multilingüismo, y las filas correspondientes se han marcado como no disponibles.
- Riesgo de sobreajuste al panel de selección: el checkpoint se seleccionó sobre el mismo panel de evaluación (retardos 0-30), por lo que la métrica reportada es la del checkpoint elegido sobre ese panel y no una estimación independiente.
- Trazabilidad limitada: el archivo del run se enlaza como archivo privado verificado en Hugging Face; la reproducibilidad completa depende del acceso a ese archivo y de la versión concreta del runtime de GradLab (`3db4f5bf2e3e4505bc0cbc030971361429acfabd`).
- Variación reportada: la desviación de ± 1,7 pp corresponde a la desviación típica muestral entre lotes de semillas de acción, no a un intervalo de confianza formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level6-1
- Repositorio GradLab: https://github.com/tsilva/gradlab
- Runtime de entrenamiento (commit concreto): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Colección de políticas Mario: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
- Archivo del run (privado verificado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/87c7afafbbfb6bb1de5b257c2bce6153cf4e1aad/gradlab-9ec485cd028088db39f6e8eb57c99fc3.tar.zst
