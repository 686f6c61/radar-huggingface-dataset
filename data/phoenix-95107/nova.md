# Phoenix-95107/NOVA

## Resumen

NOVA es un repositorio publicado en Hugging Face bajo el identificador `Phoenix-95107/NOVA` por el usuario Phoenix-95107. A pesar del nombre, el contenido de la model card no describe un modelo de lenguaje: se trata de un entorno de desarrollo para mineros de la subred SN68 (Bittensor), concretamente para la competición NOVA Blueprint. El repositorio contiene clones de referencia de los repositorios upstream `metanova-labs/nova` y `metanova-labs/nova-blueprint`, junto con un devkit de pruebas y una plantilla de minero funcional.

El objetivo del entorno es permitir a los participantes desarrollar y validar algoritmos de búsqueda molecular que compitan en la mecanismo 1 de la subred. Cada envío es un archivo de código que, ejecutado en un sandbox Docker sin red y con raíz de solo lectura, debe leer un `input.json` con una proteína diana, dos anti-dianas y reglas de moléculas, y escribir exactamente 100 identificadores `rxn:*` en `/output/result.json`. La puntuación se calcula con el oráculo Nesso-1 (pIC50) y se rige por un esquema de campeón-retador con margen de mejora de 0,1 y 4 victorias consecutivas.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia, idiomas ni pipeline. No es, por tanto, un modelo entrenado con pesos publicados, sino un kit de herramientas para una competición descentralizada de diseño molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; es un entorno de mineria para SN68) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene código Python, bases de datos SQLite y un devkit, no pesos) |

## Arquitectura y entrenamiento

El repositorio no incluye ningún modelo entrenado ni pesos. La model card describe un entorno de desarrollo compuesto por: `nova-blueprint/` (clon de referencia del validador upstream, sandbox y `nova_miner`), `nova/` (clon de referencia de la competición Compound), `data/db/molecules.sqlite` (base de datos combinatoria de 205 MB con índice `molecule_roles`), `data/proteins/proteins.sqlite` (2.068.865 filas de `Metanova/Proteins` indexadas en orden de dataset), `.venv/` (Python 3.12 con las versiones exactas del sandbox), `miner/` (plantilla de envío funcional), `miner-baseline/` (baseline upstream sin modificar), `devkit/` (arnés de pruebas) y `runs/` (directorio por ejecución con input, informe y log del contenedor).

El sistema de evaluación se apoya en el oráculo Nesso-1, que devuelve valores de afinidad convertidos a pIC50 mediante `clip(6 - affinity_pred_value, 1, 11)`. La puntuación de una molécula es `mean(target pIC50) - 0.9 * mean(antitarget pIC50)` y la del envío es la media sobre las 100 moléculas. El sandbox (`urdof7/miner-sandbox:latest`) carece de red, tiene raíz de solo lectura y uid 10001, y solo expone `rdkit`, `pandas`, `numpy`, `scikit-learn`, `scipy`, `tqdm` y `nova_miner`, con acceso al oráculo únicamente a través de un socket Unix en `$ORACLE_SOCKET`.

## Capacidades

- Ejecución de algoritmos de búsqueda molecular en un sandbox Docker aislado con presupuesto de 3600 s por envío.
- Lectura de un `input.json` con proteína diana, dos anti-dianas y reglas de moléculas, y escritura de exactamente 100 identificadores `rxn:*`.
- Evaluación de afinidad contra el oráculo Nesso-1 mediante socket Unix, con latencia simulada por defecto de 45 s por petición.
- Modo `--slowmo K` para ejecutar la carrera contra un oráculo local más lento manteniendo las ratios de tiempo y CPU honestas (K medido de 13 con kernels cuEquivariance en una RTX 4090).
- Replay exacto de épocas reales mediante `--blockhash 0x…` y selección de época con `--epoch 20790`.
- Puntuación de un `result.json` con `devkit/score.py`, usando surrogate por defecto u oráculo real con `--oracle nesso`.
- Consulta del estado de la competición en vivo con `devkit/submit.py --hotkey <ss58>` (solo lectura salvo `--go`).
- Gestión del ciclo campeón-retador: margen de mejora de 0,1, 4 victorias consecutivas, eliminación condicional y tratamiento de puntuaciones no finitas como fallo de infraestructura.

## Casos de uso

- Desarrollo iterativo de algoritmos de búsqueda molecular: el minero puede ejecutar `devkit/run_local.py --miner miner --budget 300 --latency 0` para iterar sobre la lógica sin Docker y con oráculo instantáneo, antes de validar en el sandbox real.
- Validación pre-envío en condiciones de producción: `devkit/run_sandbox.py --miner miner --budget 3600` reproduce la imagen real (sin red, raíz de solo lectura, uid 10001, límites reales) para detectar fallos que solo aparecen en el entorno del validador.
- Replay forense de épocas pasadas: con `--blockhash 0x…` o `--epoch 20790` se puede reproducir exactamente una época registrada y comparar el comportamiento del algoritmo con el de la competición real.
- Simulación de latencia del oráculo: el parámetro `--latency` (45 s por defecto, coincidente con los logs en vivo) permite ajustar el algoritmo al presupuesto temporal realista antes de competir.
- Pruebas de escalado contra el modelo real: `--slowmo 13` con oráculo Nesso-1 local en una RTX 4090 permite una carrera de fidelidad completa en aproximadamente 13 h, útil para validar el rendimiento del algoritmo con el modelo real.
- Análisis de la dinámica de competición: el estudio de `apply_contest_transition` permite diseñar estrategias de envío múltiple (varios snapshots por hotkey) y entender cuándo un empate es superviviente o cuándo una puntuación `-inf` congela una racha.
- Integración en pipelines de CI para mineros: el devkit puede incorporarse a un flujo automatizado que valide cada snapshot antes de firmarlo y enviarlo a `https://submission-api.metanova-labs.ai/submit`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene un modelo; el oráculo Nesso-1 se ejecuta en un endpoint alojado o, en modo `--slowmo`, en local).
- GPU recomendadas: no disponible para el repositorio; la model card menciona una RTX 4090 para ejecutar el oráculo Nesso-1 local con `--slowmo 13`.
- Cabe en GPU consumer: sí, para el oráculo local con `--slowmo`, según la referencia a una RTX 4090; no aplica al repositorio en sí.
- Opciones de despliegue: Docker (`urdof7/miner-sandbox:latest`), Python 3.12 con `.venv` pineado, `devkit/run_local.py` sin Docker y `devkit/run_sandbox.py` con Docker.
- Latencia y throughput: latencia del oráculo de 45 s por petición por defecto; presupuesto de 3600 s por envío; K medido de 13 con kernels cuEquivariance en RTX 4090 para el modo `--slowmo`.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje ni pesos comparables; es un entorno de mineria para la subred SN68 de Bittensor. No se han identificado en la información proporcionada alternativas equivalentes de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos: no es utilizable como modelo de lenguaje, visión u otra tarea de inferencia estándar.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- El sandbox de evaluación no tiene red y la raíz es de solo lectura; cualquier dependencia externa no incluida en la lista permitida (`rdkit`, `pandas`, `numpy`, `scikit-learn`, `scipy`, `tqdm`, `nova_miner`) provocará fallo del envío.
- Un envío que no pase todas las reglas de `neurons/validator/validity.py` obtiene puntuación cero, independientemente de la calidad de las moléculas (trampa de entropía).
- La competición Blueprint no está documentada en el repositorio `nova`; la model card advierte que `grep -ri blueprint nova/` no devuelve resultados, por lo que la referencia correcta es `nova-blueprint/`.
- El esquema de competición es winner-takes-all con margen de 0,1 y 4 victorias consecutivas: un envío fuerte puede eliminar a otros envíos del mismo hotkey, y una puntuación `-inf` congela la racha en lugar de terminarla.
- Riesgo de alucinación y sesgos: no aplica, al no ser un modelo generativo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06), lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoenix-95107/NOVA
- Repositorio upstream Compound: `metanova-labs/nova` (referenciado en la model card)
- Repositorio upstream Blueprint: `metanova-labs/nova-blueprint` (referenciado en la model card)
- Endpoint de envío: https://submission-api.metanova-labs.ai/submit
- Imagen Docker del sandbox: `urdof7/miner-sandbox:latest`
- Dataset de proteínas: `Metanova/Proteins` (2.068.865 filas, referenciado en la model card)
- Panel Grafana: `blueprint-logs` (mencionado en la model card)
