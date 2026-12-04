# Triz1/so101_calibration

## Resumen

`Triz1/so101_calibration` no es un modelo de inteligencia artificial, sino un repositorio de ficheros de calibración para el brazo robótico SO-101 dentro del ecosistema LeRobot. Contiene dos ficheros JSON que almacenan los parámetros de calibración de un par de brazos SO-101 (uno seguidor y otro líder de teleoperación), con los valores de ID de servo, modo de giro, offset de homing y límites software por articulación.

El propósito es permitir la reproducción de experimentos o la puesta en marcha rápida de una configuración concreta de hardware. El autor advierte explícitamente de que la calibración está ligada a una máquina física específica y que reutilizarla en otro brazo puede provocar desviaciones de postura, por lo que debe tomarse solo como referencia.

Dado que se trata de un artefacto de configuración y no de un modelo entrenado, no dispone de arquitectura, pesos, contexto ni capacidades de inferencia. Su relevancia es operativa: sirve como ejemplo del formato de calibración de LeRobot y como punto de partida documentado para quien monte un SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un conjunto de ficheros de calibración) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ficheros no contienen texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (ficheros `follower_my_follower.json` y `leader_my_leader.json`) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni parámetros neuronales. Contiene dos ficheros JSON con la calibración de un SO-101: uno para el brazo seguidor (`so_follower`, id `my_follower`) y otro para el brazo líder de teleoperación (`so_leader`, id `my_leader`). Cada articulación registra cuatro campos: `id` (servo 1–6, correspondientes a pan, lift, elbow, wflex, wroll y gripper), `drive_mode` (0 = sentido directo, 1 = invertido), `homing_offset` (compensación que fija la posición actual como cero) y `range_min`/`range_max` (límites software en cuentas crudas del encoder, no en grados).

El autor documenta un ajuste manual del `homing_offset` de `wrist_roll` (de −1161 a −11) para alinear la pinza con el brazo líder. No hay datos de entrenamiento, dataset ni proceso de optimización asociado.

## Capacidades

- Almacenar y transportar los parámetros de calibración de un par de brazos SO-101 en formato LeRobot.
- Permitir la restauración de una calibración previa copiando los ficheros a las rutas de caché de LeRobot.
- Servir como referencia del esquema de calibración (campos `id`, `drive_mode`, `homing_offset`, `range_min`, `range_max`).
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Replicación de experimentos: restaurar los ficheros en `~/.cache/huggingface/lerobot/calibration/robots/so_follower/` y `~/.cache/huggingface/lerobot/calibration/teleoperators/so_leader/` para recuperar una configuración de teleoperación concreta antes de repetir una prueba.
- Puesta en marcha de un SO-101 nuevo: usar los valores como punto de partida documentado y reajustar `homing_offset` y límites en la máquina real antes de operar.
- Depuración de teleoperación: comparar los offsets y límites de este par líder/seguidor con los de la propia máquina para detectar desalineaciones, por ejemplo en `wrist_roll`.
- Formación y documentación: emplear los JSON como ejemplo del formato de calibración de LeRobot en guías o talleres sobre el SO-101.
- Integración en código: cargar los parámetros mediante `SO101FollowerConfig(port=..., id="my_follower")`, usando el mismo id que el nombre del fichero.
- Auditoría de límites software: revisar `range_min`/`range_max` en cuentas de encoder para definir límites de seguridad antes de mover el brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no existen métricas de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- No requiere GPU ni VRAM: son ficheros JSON de configuración.
- Hardware destino: brazo robótico SO-101 (seguidor y líder) gestionado mediante LeRobot.
- Almacenamiento: tamaño despreciable (ficheros de texto con decenas de entradas).
- Despliegue: copia manual a las rutas de caché de LeRobot; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no aplica.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Uso |
|---|---|---|---|---|
| Triz1/so101_calibration | Calibración de hardware | 2 JSON (seguidor y líder SO-101) | Apache 2.0 | Referencia y restauración |
| Otros repositorios de calibración SO-101 en Hugging Face | Calibración de hardware | JSON equivalentes por máquina | Variable | Solo válidos para su propia máquina |
| Modelos LeRobot (políticas ACT, Diffusion Policy) | Modelos de IA | Pesos entrenados para control | Variable | Inferencia robótica |

No se dispone de datos de rendimiento comparables, ya que este repositorio no es un modelo.

## Limitaciones y advertencias

- La calibración está ligada a una máquina física concreta: si cambia el montaje de los servos (desmontaje, cambio de engranajes), la calibración deja de ser válida.
- El autor advierte de que reutilizarla en otro brazo puede provocar desviaciones de postura; recomienda recalibrar antes de usar.
- El ajuste manual de `wrist_roll` (−1161 → −11) es específico de esa unidad y no debe copiarse sin verificar.
- `range_min`/`range_max` son cuentas crudas del encoder, no ángulos; interpretarlos como grados produce errores.
- El nombre del fichero debe coincidir con el id del robot en el código (`my_follower`, `my_leader`); si no, LeRobot no lo cargará.
- Sin garantías de idoneidad para producción: es material de referencia, no un artefacto validado.
- Licencia Apache 2.0 permite uso comercial y modificación, pero no exime de la necesidad de recalibrar el hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Triz1/so101_calibration
- LeRobot (framework de referencia): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
