# tOMRmA/InsertAnything-checkpoints

## Resumen

InsertAnything-checkpoints es un conjunto de dos políticas de aprendizaje por refuerzo (RL-Games) publicadas por el usuario tOMRmA junto al artículo *InsertAnything: Generalizable Contact-Rich Precision Insertion from Simulation to Reality* (arXiv:2609.24511). El repositorio contiene los pesos entrenados para dos tareas de inserción de precisión con contacto rico: una pieza en forma de L (`LHole`) y una pieza hexagonal (`HexagonHole`), ambas en tolerancia III y con observaciones de fuerza bilateral en la punta de los dedos.

Las políticas se entrenaron íntegramente en Isaac Lab y están pensadas para evaluación, visualización y reproducción de resultados con el código de InsertAnything. No es un modelo de lenguaje: es un conjunto de checkpoints de control robótico que consumen observaciones de 26 dimensiones (estado del robot más suma de fuerzas normales y de fricción en los dos dedos, expresadas en el marco `panda_hand`) y producen acciones de control para corregir el movimiento durante la inserción.

Su relevancia radica en que ejemplifica el flujo sim-to-real en manipulación de contacto: políticas entrenadas en simulación con observaciones desplegables en un robot real, publicadas con licencia permisiva BSD 3-Clause y con protocolo de evaluación reproducible (semilla, número de entornos y tasas de éxito documentadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL-Games) para control robótico; arquitectura de red no especificada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD 3-Clause |
| Formato de pesos | `.pth` (checkpoints de PyTorch / RL-Games) |

## Arquitectura y entrenamiento

Se trata de políticas de RL entrenadas con la librería RL-Games dentro de Isaac Lab, para entornos de inserción de precisión con contacto rico (`InsertAnything-LHole-III-Direct-v0` e `InsertAnything-HexagonHole-III-Direct-v0`). La dimensión de observación es de 26 en ambos casos y combina observaciones desplegables del robot con la suma de fuerzas normales y de fricción en los dos dedos, medida en el marco `panda_hand`, lo que permite correcciones de movimiento sensibles al contacto.

La configuración de ambos checkpoints incluye fuerza bilateral en la punta de los dedos y una desviación estándar de política independiente del estado. La geometría, la construcción de observaciones, el tratamiento de simetrías y los ajustes de control están definidos por la tarea registrada en Isaac Lab, por lo que el nombre del checkpoint y el de la tarea deben coincidir. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplican a este tipo de modelo).

## Capacidades

- Control robótico para inserción de precisión en dos geometrías: pieza en L y pieza hexagonal, ambas en tolerancia III.
- Percepción táctil mediante suma de fuerzas normales y de fricción en ambos dedos, con corrección de movimiento sensible al contacto.
- Políticas entrenadas en simulación (Isaac Lab) con observaciones desplegables en robot real (flujo sim-to-real).
- Evaluación reproducible con semilla fija, número de entornos configurable (128 en el protocolo documentado) y modo headless.
- Integración con RL-Games e Isaac Lab mediante el script `scripts/rl_games/play.py`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de reproducibilidad: ejecutar `play.py` con semilla 0, 128 entornos y 3 episodios para verificar las tasas de éxito publicadas (80,47 % en L-shape y 93,23 % en Hexagon) antes de integrar las políticas en un pipeline propio.
- Validación de integridad de artefactos: comprobar los hashes SHA256 de los checkpoints con `sha256sum` antes de desplegarlos, como paso previo en un pipeline de CI de robótica.
- Investigación en manipulación de contacto: usar las políticas como línea base para comparar métodos de inserción de precisión con retroalimentación táctil bilateral.
- Desarrollo de control sim-to-real: emplear las observaciones desplegables y la configuración de fuerza bilateral como referencia para entrenar o ajustar políticas en un robot físico con mano Panda.
- Visualización y depuración de comportamientos: ejecutar los entornos en Isaac Lab con renderizado para inspeccionar las trayectorias de corrección durante la inserción.
- Transferencia a tareas de ensamblaje: adaptar la construcción de observaciones (estado del robot más fuerzas en `panda_hand`) a otras geometrías de inserción dentro del mismo framework de tareas registradas.

## Benchmarks y rendimiento

Tasas de éxito de episodio documentadas en la model card con Isaac Sim 5.0, semilla 0, 128 entornos y 3 episodios:

| Checkpoint | Tarea Isaac Lab | Episodio 1 | Episodio 2 | Episodio 3 | Total |
|---|---|---:|---:|---:|---:|
| `InsertAnything-LHole-III-Direct-v0.pth` | `InsertAnything-LHole-III-Direct-v0` | 81,25 % | 84,38 % | 75,78 % | 80,47 % (309/384) |
| `InsertAnything-HexagonHole-III-Direct-v0.pth` | `InsertAnything-HexagonHole-III-Direct-v0` | 92,97 % | 93,75 % | 92,97 % | 93,23 % (358/384) |

Los resultados pueden variar según la versión del simulador, el hardware y la semilla aleatoria. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño total del repositorio es de 0,9 GB para los dos checkpoints.
- GPU recomendadas: no especificadas; la evaluación con Isaac Sim 5.0 y 128 entornos paralelos requiere una GPU con capacidad para simulación física en paralelo (no se detalla modelo concreto).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: RL-Games sobre Isaac Lab mediante `scripts/rl_games/play.py`; no se documentan otras opciones (vLLM, llama.cpp, Ollama o TGI no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Las alternativas habituales en inserción de precisión con RL (políticas entrenadas en Isaac Lab o entornos equivalentes) no se detallan en la model card, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Los checkpoints están atados a tareas registradas concretas de Isaac Lab: el nombre del checkpoint y el de la tarea deben coincidir, ya que la geometría, la construcción de observaciones, el tratamiento de simetrías y los ajustes de control dependen de la tarea.
- Las tasas de éxito pueden variar con la versión del simulador, el hardware y la semilla aleatoria; los valores publicados corresponden a Isaac Sim 5.0, semilla 0 y 128 entornos.
- Solo se publican dos geometrías (L-shape y Hexagon) en tolerancia III; no hay checkpoints para otras tolerancias ni geometrías en este repositorio.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia BSD 3-Clause permite uso comercial con atribución y sin endoso; conviene revisar las obligaciones de redistribución del código acompañante.
- Los archivos están pensados para evaluación, visualización y reproducibilidad; no se documenta su robustez en un robot físico más allá del flujo sim-to-real descrito en el artículo.

## Enlaces

- Hugging Face: https://huggingface.co/tOMRmA/InsertAnything-checkpoints
- Artículo: https://arxiv.org/abs/2609.24511
- Código acompañante (InsertAnything): no se proporciona URL directa en la información disponible; la model card referencia el repositorio InsertAnything y la ruta `source/InsertAnything/InsertAnything/tasks/direct/insertanything/checkpoints`.
