# ScAGI/AGILLM-905B-Training-Lineage

## Resumen

AGILLM 905B es un repositorio de Hugging Face publicado por ScAGI bajo el identificador `ScAGI/AGILLM-905B-Training-Lineage`. A pesar del nombre, no contiene los pesos de un modelo de lenguaje: es un artefacto de procedencia de entrenamiento (training provenance) que agrupa el código del trainer y el registro del mix de datos comprometido en el paso 9966, generación 83. La model card indica explícitamente que los shards del checkpoint completo "no están publicados todavía" y que el repositorio no debe usarse por sí solo como punto de restauración.

El contenido se centra en la trazabilidad del pipeline de datos: un registro de mezcla con pesos y contadores para 93 fuentes, de las cuales 11 enlazan a revisiones públicas fijadas y 82 están anonimizadas sin incluir sus datos. También incluye tres scripts auxiliares (`sample_lineage.py`, `restore_shards.py` y `dataset_index_only.py`) orientados a registrar linaje de muestras en futuras ejecuciones y a verificar shards una vez publicados.

Por tanto, no es un modelo evaluable ni desplegable, sino documentación técnica y utilidades de auditoría para reproducir o auditar un entrenamiento a gran escala del que solo se conocen referencias indirectas: el nombre sugiere 905B parámetros y la metadata apunta a un artefacto binario, pero no hay arquitectura, tokenizador, configuración ni pesos disponibles en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere 905B, sin confirmacion tecnica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo Python y registros de linaje; los shards del checkpoint no estan publicados) |

## Arquitectura y entrenamiento

No se describe arquitectura de red en la informacion disponible. El repositorio documenta el lado de datos y entrenamiento: un mix record con pesos y contadores para 93 fuentes de datos, 11 de ellas vinculadas a revisiones upstream publicas fijadas y 82 anonimizadas cuyos textos no se incluyen. El registro corresponde al paso 9966, generacion 83, y el resultado de validacion registrado se asocia al paso de evaluacion 9750, no al mix del paso 9966; la propia model card advierte que los contadores de muestreo no establecen el efecto de ninguna fuente sobre la calidad del modelo.

El codigo incluye `sample_lineage.py`, un registrador opt-in para nuevos entrenadores que permite anotar ventanas de tokens por fila upstream y actualizaciones del optimizador (marcando los intentos omitidos con `applied=False`), con pseudonimizacion mediante una clave local secreta. `dataset_index_only.py` engancha la ruta nativa de commit de datos y registra el indice de dataset seleccionado, la revision de mezcla, el numero de intento y si la actualizacion del optimizador se aplico, sin leer texto, token IDs ni hashes. `restore_shards.py` verifica shards y ficheros reconstruidos, pero requiere un manifiesto de checkpoint y shards publicados que aun no existen.

## Capacidades

- No hay capacidades de inferencia documentadas: el repositorio no contiene pesos ni configuracion de modelo.
- Registro de linaje de muestras para entrenamientos futuros mediante `sample_lineage.py`, con ventanas de tokens y seguimiento de intentos del optimizador.
- Registro de indices de dataset a nivel de commit mediante `dataset_index_only.py`, sin acceso al contenido de las muestras.
- Verificacion de integridad de shards y reconstruccion de ficheros mediante `restore_shards.py`, condicionada a la publicacion futura del manifiesto.
- Trazabilidad parcial de mezcla de datos: 93 fuentes con pesos y contadores, 11 con revision upstream publica fijada.
- Capacidades multilingues, tool calling, agentes, vision o modo de razonamiento: no disponibles.

## Casos de uso

- Auditoria de procedencia de datos: un equipo de cumplimiento puede inspeccionar el mix record del paso 9966 para verificar que fuentes contribuyeron y con que pesos, aunque 82 de las 93 esten anonimizadas.
- Reproducibilidad de experimentos de mezcla: los scripts permiten fijar semilla, presupuesto de tokens, optimizador, conjunto de evaluacion y calendario para comparar mixes de datos bajo condiciones controladas.
- Instrumentacion de nuevos entrenadores: `sample_lineage.py` se integra como registrador opt-in para anadir linaje de muestras a ejecuciones futuras sin exponer texto crudo.
- Monitorizacion de commits de datos en produccion: `dataset_index_only.py` registra que indice de dataset se selecciono en cada intento del optimizador, util para depurar sustituciones por codigo de curriculum.
- Verificacion de checkpoints distribuidos: `restore_shards.py` permite validar shards y ficheros reconstruidos una vez que el autor publique el manifiesto y los shards.
- Investigacion sobre anonimizacion de fuentes: el repositorio documenta el equilibrio entre trazabilidad publica (11 fuentes fijadas) y proteccion de datos privados (82 fuentes anonimizadas), como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion mencionado es un resultado held-out asociado al paso 9750, sin cifras ni metricas concretas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable, no hay pesos publicados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable en el estado actual del repositorio.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables; el contenido son scripts Python de registro y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la misma categoria (artefactos de procedencia de entrenamiento) a partir de la informacion proporcionada, y el repositorio no publica pesos que permitan comparacion con modelos de lenguaje de 905B parametros.

## Limitaciones y advertencias

- El repositorio no contiene los shards del checkpoint; la model card prohibe usarlo por si solo como punto de restauracion.
- El mix record solo cubre el paso 9966 (generacion 83) y no representa el estado final del entrenamiento.
- El resultado held-out registrado pertenece al paso 9750, no al mix del paso 9966; no debe atribuirse a esa mezcla.
- Los contadores de muestreo no demuestran el efecto de ninguna fuente sobre la calidad del modelo.
- 82 de las 93 fuentes estan anonimizadas y su texto no se incluye; reconstruir el flujo de entrada original exige datos no publicados.
- `dataset_index_only.py` registra la fuente seleccionada, no necesariamente los objetivos del optimizador cuando el codigo de curriculum sustituye entradas.
- Tras reanudar una ejecucion, deben contarse solo las filas hasta el intento comprometido y conservar el ultimo registro por intento.
- El ledger crudo no debe publicarse; la pseudonimizacion requiere una clave local secreta por ejecucion.
- Licencia no disponible: no puede confirmarse el uso comercial del codigo ni de los registros.
- Riesgo de confusion: el nombre "905B" puede llevar a asumir un modelo desplegable que no existe en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ScAGI/AGILLM-905B-Training-Lineage
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
