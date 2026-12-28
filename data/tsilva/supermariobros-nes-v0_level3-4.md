# tsilva/SuperMarioBros-Nes-v0_Level3-4

## Resumen

SuperMarioBros-Nes-v0_Level3-4 es una política de aprendizaje por refuerzo distribuida por el usuario tsilva dentro de la librería GradLab, entrenada desde cero para superar el nivel 3-4 de Super Mario Bros. de NES. No es un modelo de lenguaje ni una red neuronal de propósito general: es un agente de control que recibe observaciones del emulador y emite acciones de juego, entrenado con PPO combinado con self-imitation learning (SIL) sobre fotogramas agrupados y retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador.

El interés práctico del artefacto está en su trazabilidad y reproducibilidad: el bundle incluye la política (`model.zip`), el manifiesto (`model.json`), la receta ejecutada (`recipe.yaml`) y una previsualización en vídeo (`replay.mp4`), además de la referencia al archivo privado de la ejecución de entrenamiento. Según la model card, el checkpoint seleccionado logra 294/310 despejes en el panel de evaluación (94,8 % ± 2,7 pp) y 10/10 despejes con retardo inicial cero, tras 25.165.824 transiciones de entrenamiento.

Los metadatos de Hugging Face son mínimos: 0 descargas, 0 likes, licencia no disponible, idiomas no disponibles y un tamaño de repositorio de 0,1 GB, coherente con una política pequeña de control y no con un modelo de parámetros masivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO + self-imitation learning); arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; el agente consume fotogramas agrupados del emulador, ventana no especificada |
| Tipos de cuantizacion | no disponible (bundle `model.zip`, no se documentan formatos cuantizados) |
| Idiomas soportados | no aplica (agente de control de videojuego) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (política), acompañado de `model.json`, `recipe.yaml` y `replay.mp4`; librería `gradlab` |

## Arquitectura y entrenamiento

La model card describe una política entrenada desde cero sobre el nivel 3-4 de Super Mario Bros. (NES) mediante PPO con self-imitation learning. El entorno se presenta con fotogramas agrupados (*pooled frames*) y un retardo inicial muestreado de forma uniforme entre 0 y 30 fotogramas del emulador, lo que obliga al agente a ser robusto a distintos estados iniciales de la fase. No se documenta la topología de la red (capas convolucionales, tamaño de las capas densas, función de valor), ni la composición exacta del buffer de SIL o del dataset de imitación.

El entrenamiento acumuló 25.165.824 transiciones. La evaluación se realizó con la política congelada en modo estocástico, diez episodios por cada retardo inicial entre 0 y 30 fotogramas, y la selección de checkpoint se hizo maximizando los despejes del panel, desempatando por el paso de entrenamiento más temprano. Procedencia registrada: semilla de entrenamiento 4401, ejecución `gradlab-37e5e3a4fe831f551ce46afd0dc402bb`, checkpoint `checkpoint-25165824-1859c7a71256fabf`.

## Capacidades

- Control de acciones en el nivel 3-4 de Super Mario Bros. de NES a partir de observaciones del emulador.
- Robustez a retardos iniciales de entre 0 y 30 fotogramas: 10/10 despejes con retardo cero y 294/310 en el panel completo.
- Política estocástica evaluada con diez semillas de acción distintas por retardo inicial.
- Aprendizaje por imitación de trayectorias propias (SIL) combinado con PPO, que refuerza las acciones que condujeron a despejes previos.
- Ejecución local reproducible mediante el comando `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level3-4'`.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes multi-paso, matemáticas ni multilingüismo: su dominio es exclusivamente el videojuego indicado.

## Casos de uso

- Reproducción de resultados de RL: ejecutar el comando de GradLab con una ROM de Super Mario Bros. de NES obtenida legalmente para verificar de forma independiente el 94,8 % de despejes reportado.
- Línea base (*baseline*) para investigación en RL: usar la política como referencia PPO+SIL al comparar nuevas variantes de algoritmo, curvas de recompensa o estrategias de exploración en el mismo nivel.
- Estudio de robustez ante condiciones iniciales: el muestreo de retardos entre 0 y 30 fotogramas permite analizar cómo degrada el rendimiento un agente cuando el episodio empieza en estados no triviales.
- Análisis de *self-imitation learning*: inspeccionar `recipe.yaml` y el archivo de la ejecución para reproducir la configuración exacta de PPO+SIL y medir su efecto frente a PPO puro.
- Docencia en aprendizaje por refuerzo: un entorno con métricas claras (despejes, pasos por despeje, transiciones) y un bundle autocontenido simplifica las prácticas de laboratorio.
- Evaluación de infraestructura de RL: aprovechar el tamaño reducido del repositorio (0,1 GB) para probar canalizaciones de entrenamiento, versionado de checkpoints y empaquetado de políticas en `gradlab`.

## Benchmarks y rendimiento

| Metrica | Checkpoint seleccionado |
|---|---|
| Despejes en el panel de evaluacion | 294/310 (94,8 % ± 2,7 pp) |
| Despejes con retardo inicial cero | 10/10 |
| Pasos de politica por despeje | 470,3 ± 1,4 |
| Transiciones de entrenamiento | 25.165.824 |

La evaluación congela la política en modo estocástico, con diez episodios por cada retardo inicial de 0 a 30 fotogramas del emulador. Los valores ± son desviaciones estándar muestrales entre diez semillas de acción; los tiempos de despeje se promedian dentro de cada semilla que logró un despeje. La model card advierte explícitamente de que estas cifras corresponden al rendimiento de selección de checkpoint y de que no se empleó un conjunto de validación (*holdout*) independiente. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB, lo que sugiere requisitos muy reducidos compatibles con CPU.
- GPU recomendadas: no aplica para inferencia; probablemente suficiente con CPU, aunque la información disponible no lo confirma.
- Compatibilidad con GPU de consumo: no documentada, aunque el tamaño del bundle no presenta indicios de requisitos elevados.
- Opciones de despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level3-4'` (librería GradLab); no se documentan otros motores como vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles. Como referencia, el agente requiere 470,3 ± 1,4 pasos de política por despeje.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Resultados publicados | Disponibilidad |
|---|---|---|---|---|---|
| SuperMarioBros-Nes-v0_Level3-4 | Politica RL (PPO + SIL) para Mario Bros. NES, nivel 3-4 | 0,1 GB de repo | no disponible | 294/310 despejes (94,8 %) | Hugging Face, `tsilva` |
| Otros modelos de la coleccion `policies-supermariobros-nes-v0` | Politicas RL para otros niveles | no disponible | no disponible | no disponible | Hugging Face, coleccion publica del autor |
| Alternativas externas (p. ej., agentes de RL para Mario Bros. de terceros) | Politicas RL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables sobre modelos comparables fuera de la colección del mismo autor; los valores de licencia, parámetros y benchmarks de las alternativas no figuran en la información suministrada.

## Limitaciones y advertencias

- Sesgos: el agente está sobreajustado al nivel 3-4 concreto y a la distribución de retardos iniciales de 0 a 30 fotogramas; no se reporta generalización a otros niveles o versiones del juego.
- Riesgo de sobreajuste al panel de evaluación: la model card indica que la selección de checkpoint se hizo sobre el mismo panel empleado para reportar resultados y sin *holdout* independiente, por lo que las cifras pueden estar optimistamente sesgadas.
- Licencia no disponible: no se indican términos de uso comercial o redistribución, por lo que no debe asumirse permiso alguno.
- Requisito de ROM: la ejecución exige una ROM de Super Mario Bros. de NES obtenida legalmente; el bundle no la incluye.
- Ausencia de datos técnicos: no se documentan arquitectura de red, recuento de parámetros, cuantizaciones ni idiomas, lo que dificulta auditorías de seguridad y eficiencia.
- Advertencia legal sobre propiedad intelectual: las políticas entrenadas con videojuegos pueden verse afectadas por las restricciones de derechos de autor del título original según la jurisdicción.
- Repositorio con 0 descargas y 0 likes: no existe validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level3-4
- Repositorio de GradLab: https://github.com/tsilva/gradlab
- Código del runtime de entrenamiento (commit específico): https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo privado de la ejecución de entrenamiento: https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/b9ff05493c0ed912f2348ab2bb9ca591674452fd/gradlab-37e5e3a4fe831f551ce46afd0dc402bb.tar.zst
- Colección de políticas de Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
