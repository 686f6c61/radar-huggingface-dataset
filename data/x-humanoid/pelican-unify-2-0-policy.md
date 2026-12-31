# X-Humanoid/Pelican-Unify-2.0-Policy

## Resumen

Pelican-Unify 2.0 Policy es una política de visión-lenguaje-acción (VLA) para robótica de manipulación, publicada por X-Humanoid. El modelo controla dos brazos ARX X5 en el entorno de simulación RoboDojo: recibe una instrucción de tarea en lenguaje natural, tres vistas RGB, posiciones articulares y estados del efector final, y devuelve 32 comandos absolutos de doble brazo que se ejecutan a 25 Hz.

El repositorio, de 51,4 GB, distribuye dos conjuntos de pesos: `RoboDojo/`, la política ya entrenada para inferencia y evaluación, y `Base/`, el modelo padre previo al post-entrenamiento en RoboDojo, pensado como punto de partida para reentrenamiento. Cada conjunto consta de ocho shards de Safetensors indexados, un fichero de checksums y una descripción de política, y comparte un directorio `assets/` con configuraciones, procesadores, tokenizadores y pesos VAE de Cosmos y Qwen.

Resulta relevante porque la evaluación reportada cubre 42 tareas con 50 episodios por tarea en tres semillas (6.300 episodios en total) con una métrica compuesta de cinco dimensiones equiponderadas, y porque la licencia Apache 2.0 facilita su reutilización, aunque los componentes empaquetados conservan sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA); componentes Cosmos y Qwen empaquetados en `assets/` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en Safetensors) |
| Idiomas soportados | no disponible (el modelo consume instrucciones de tarea en lenguaje natural) |
| Licencia | Apache 2.0 (los componentes incluidos mantienen sus propios términos: `assets/cosmos/LICENSE`, `assets/cosmos/NOTICE`, `assets/qwen/LICENSE`) |
| Formato de pesos | Safetensors (8 shards indexados por modelo, con fichero de checksums y descripción de política) |
| Entradas | Instrucción de tarea, 3 vistas RGB, posiciones articulares, estados del efector final |
| Salidas | 32 comandos absolutos de doble brazo, ejecutados a 25 Hz |
| Robot objetivo | Dos brazos ARX X5 en RoboDojo |
| Entorno de evaluación | Simulación (RoboDojo Verified); despliegue físico no validado |
| Tamaño del repositorio | 51,4 GB (≈28,3 GiB por modelo con assets; ≈55,3 GiB para ambos) |

## Arquitectura y entrenamiento

La ficha del modelo no detalla la arquitectura interna más allá de identificarla como visión-lenguaje-acción y de indicar que el directorio compartido `assets/` contiene las configuraciones, procesadores, tokenizadores y pesos VAE de Cosmos y Qwen. El pipeline de inferencia se organiza en dos pasos: carga del modelo final junto con los assets compartidos mediante `pelican.model.load` y la clase `pelican.policy.Policy`, y generación de una secuencia de 32 comandos absolutos de doble brazo a partir de la instrucción, las tres vistas RGB y el estado propioceptivo.

El repositorio separa explícitamente los pesos de la política entrenada (`RoboDojo/`) del modelo padre (`Base/`), que se ofrece para iniciar post-entrenamiento con un optimizador y un scheduler nuevos. El número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Se advierte que los ficheros del modelo contienen únicamente pesos: reanudar una ejecución de optimizador interrumpida requiere el estado de entrenamiento original.

## Capacidades

- Control robótico de manipulación bimanual: genera comandos absolutos para dos brazos ARX X5 a 25 Hz.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica como texto y el modelo produce la trayectoria de acción correspondiente.
- Percepción visual multi-vista: consume tres vistas RGB simultáneas.
- Integración de estado propioceptivo: usa posiciones articulares y estados del efector final como entrada.
- Predicción de secuencias de acción: cada inferencia devuelve 32 comandos, lo que permite ejecutar bloques de acción sin replanificar en cada paso de control.
- Evaluación reproducible en simulación: soporte de RoboDojo Verified con 42 tareas, 50 episodios por tarea y tres semillas.
- Flujo de post-entrenamiento: el modelo padre `Base/` permite adaptar la política a nuevos datos con optimizador y scheduler reiniciados.
- Verificación de integridad: scripts `pelican-verify` para validar assets y pesos locales.

## Casos de uso

- Evaluación comparativa en RoboDojo: ejecutar la política `RoboDojo/` sobre las 42 tareas del benchmark con 50 episodios y tres semillas para reproducir la puntuación publicada de 33,03 ± 0,38 y la tasa de éxito del 26,24% ± 0,42 pp, y comparar contra políticas propias bajo el mismo protocolo.
- Post-entrenamiento en tareas de manipulación específicas: partir de `Base/` con optimizador y scheduler nuevos para adaptar la política a un subconjunto de tareas o a una distribución de objetos distinta, aprovechando que el repositorio separa explícitamente el modelo padre del modelo entrenado.
- Investigación en políticas VLA bimanuales: usar el modelo como línea base para estudiar el efecto de instrucciones en lenguaje natural, número de vistas RGB o representación del estado propioceptivo en el rendimiento de manipulación.
- Desarrollo de pipelines de control a 25 Hz: integrar la predicción de 32 comandos absolutos en un bucle de control que despache bloques de acción y reduzca la frecuencia de inferencia respecto a un esquema paso a paso.
- Validación de infraestructura de inferencia robótica: emplear los scripts de verificación y la carga vía `Policy(load(...), seed=0)` para comprobar que el entorno GPU, los shards de Safetensors y los assets de Cosmos y Qwen se cargan correctamente antes de escalar experimentos.
- Generación de datos sintéticos de demostración: ejecutar la política en simulación para producir episodios etiquetados con instrucción, observaciones RGB y comandos, útiles como datos auxiliares de entrenamiento o para análisis de fallos por tarea.
- Análisis de fallos por tarea: los resultados por tarea publicados en `docs/results/README.md` y `RoboDojo/results.json` permiten identificar las tareas con menor tasa de éxito y orientar esfuerzos de post-entrenamiento o de ingeniería de percepción.

## Benchmarks y rendimiento

| Modelo | Puntuación verificada | Tasa de éxito | Episodios |
|---|---:|---:|---:|
| Pelican-Unify 2.0 policy (`RoboDojo/`) | 33,03 ± 0,38 | 26,24% ± 0,42 pp | 6.300 |
| Modelo padre (`Base/`) | Sin puntuación en esta publicación | Sin puntuación en esta publicación | — |

La evaluación original cubre 42 tareas con 50 episodios por tarea para cada una de tres semillas. Las cinco dimensiones de la métrica tienen el mismo peso y la incertidumbre indicada es la desviación estándar entre semillas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede extrapolarlos a un modelo de robótica.

## Requisitos de hardware

- Almacenamiento: aproximadamente 28,3 GiB para un modelo con assets y 55,3 GiB para ambos (`RoboDojo/` y `Base/`); el repositorio completo ocupa 51,4 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; la ficha solo enlaza una guía de configuración de GPU (`docs/installation.md`) sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete Python `pelican` (`pelican.model.load` y `pelican.policy.Policy`) con descarga vía `huggingface_hub.snapshot_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de ejecución de los comandos predichos, 25 Hz, con 32 comandos por predicción.
- Requisito de acceso: la página del modelo puede solicitar acceso; es necesario iniciar sesión, solicitar permiso y ejecutar `hf auth login` con la misma cuenta en la máquina de descarga.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única comparación interna posible es entre los dos conjuntos de pesos del propio repositorio:

| Modelo | Uso previsto | Puntuación RoboDojo Verified | Licencia |
|---|---|---|---|
| `RoboDojo/` | Inferencia y evaluación RoboDojo Verified | 33,03 ± 0,38 (26,24% ± 0,42 pp de éxito) | Apache 2.0 |
| `Base/` | Punto de partida para post-entrenamiento con optimizador y scheduler nuevos | Sin puntuación en esta publicación | Apache 2.0 |

## Limitaciones y advertencias

- Despliegue físico no validado: la política se evaluó únicamente en simulación; no hay evidencia publicada de funcionamiento en robots reales.
- Tasa de éxito moderada: 26,24% ± 0,42 pp en RoboDojo Verified, lo que implica que aproximadamente tres de cada cuatro episodios no se completan con éxito en el protocolo evaluado.
- Especificidad de plataforma: el modelo está diseñado para dos brazos ARX X5 en RoboDojo y espera tres vistas RGB, posiciones articulares y estados del efector final; no hay información sobre transferencia a otras morfologías o configuraciones de sensores.
- Idiomas no disponibles: la ficha no documenta qué idiomas admiten las instrucciones de tarea.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero no hay datos sobre la fiabilidad de la interpretación de instrucciones ambiguas.
- Licencia: el modelo se publica bajo Apache 2.0, pero los componentes empaquetados de Cosmos y Qwen conservan sus propios términos; es necesario revisar `assets/cosmos/LICENSE`, `assets/cosmos/NOTICE` y `assets/qwen/LICENSE` antes de uso comercial.
- Pesos sin estado de entrenamiento: los ficheros contienen solo pesos; reanudar una ejecución de optimizador interrumpida exige el estado de entrenamiento original.
- Acceso potencialmente restringido: la página del modelo puede requerir solicitud y aprobación previas a la descarga.
- Nombres de directorio: la documentación indica mantener los nombres de directorio sin cambios y definir `PELICAN_MODEL` (`Base` o `RoboDojo`) y `PELICAN_ROOT` correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Policy
- Repositorio de código: https://github.com/enjoy4/pelican-unify-2.0
- Guía de configuración de GPU: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/installation.md
- Guía de evaluación: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/evaluation.md
- Guía de post-entrenamiento: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/training.md
- Resultados por tarea: https://github.com/enjoy4/pelican-unify-2.0/blob/a514c3b6cac9e2d4c22be22e0fef7d5db8d16921/docs/results/README.md
- Resultados en JSON: https://huggingface.co/X-Humanoid/Pelican-Unify-2.0-Policy/blob/main/RoboDojo/results.json
