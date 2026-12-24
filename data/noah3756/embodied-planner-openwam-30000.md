# noah3756/embodied-planner-openwam-30000

## Resumen

embodied-planner-openwam-30000 es un checkpoint de ejecucion de acciones (action executor) del sistema OpenWAM, archivado en Hugging Face por el usuario noah3756 el 24 de diciembre de 2026. Se trata del paso de entrenamiento 30000 de un componente de un sistema mayor denominado embodied-planner-harness, orientado a planificacion encarnada y control robotico. El repositorio ocupa 24,8 GB e incluye pesos, tokenizador, estadisticas de normalizacion y la configuracion de entrenamiento.

No se trata de un modelo de lenguaje generalista, sino de un artefacto especializado dentro de un pipeline de robotica: un ejecutor de acciones que, segun la model card, forma parte de un sistema que requiere ademas el codigo del planificador, modelos de percepcion y dependencias de simulador para poder ejecutarse. Su relevancia es limitada para el publico general, pero resulta de interes como ejemplo de publicacion de artefactos parciales de sistemas encarnados y para desarrolladores que quieran reproducir o auditar el harness completo.

La model card es muy escueta: no detalla arquitectura, parametros, contexto ni datos de entrenamiento, y no se indica licencia ni idiomas. El checkpoint ha sido archivado sin descargas ni valoraciones registradas en el momento de la consulta (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de action executor de OpenWAM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a robotica, no a texto general) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo de 24,8 GB incluye tokenizador, estadisticas de normalizacion y configuracion de entrenamiento) |

## Arquitectura y entrenamiento

La model card describe el artefacto como "OpenWAM action executor, checkpoint step 30000", es decir, el componente encargado de traducir las salidas del planificador en acciones ejecutables para un entorno encarnado. El repositorio incluye el tokenizador, las estadisticas de normalizacion (necesarias para transformar observaciones y acciones entre el espacio del simulador y el del modelo) y la configuracion de entrenamiento. No se proporciona informacion sobre el tipo de red (transformer, MoE, hibrido), numero de parametros, volumen de datos ni proceso de alineacion.

El checkpoint fue archivado desde el espacio de trabajo propiedad del usuario "embodied-planner-harness" el 24 de diciembre de 2026. Segun la propia model card, para ejecutar el sistema completo no basta con estos pesos: hace falta el codigo fuente del planificador, modelos de percepcion y dependencias de simulador. Por tanto, el repositorio conserva los artefactos del modelo, pero no un sistema autonómo listo para ejecutar.

## Capacidades

- Ejecucion de acciones en entornos encarnados como componente de un sistema de planificacion ja(G)erarquica (planner + executor).
- Procesamiento de observaciones normalizadas mediante las estadisticas incluidas en el repositorio.
- Uso de tokenizador propio y de una configuracion de entrenamiento reproducible.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision general ni tool calling.
- No se documenta soporte multilingue, modo de pensamiento ni llamadas a funciones.

## Casos de uso

- Investigacion en robotica encarnada: el checkpoint sirve como paso intermedio (step 30000) para estudiar la evolucion del entrenamiento de un action executor dentro de un harness de planificacion.
- Reproduccion de experimentos: con la configuracion de entrenamiento y las estadisticas de normalizacion incluidas, un equipo puede intentar reproducir el estado del ejecutor en el paso 30000.
- Auditar pipelines de planificacion jerarquica: el repositorio permite inspeccionar como se separa el planificador de alto nivel del ejecutor de bajo nivel.
- Integracion en simuladores: si se dispone del codigo del planificador y los modelos de percepcion, el executor puede conectarse a un entorno simulado para evaluar politicas.
- Benchmarking de ejecutores: utilizar el checkpoint como linea base frente a otros pasos o variantes del mismo harness.
- Docencia y formacion: util como ejemplo real de publicacion de artefactos parciales de un sistema encarnado, con tokenizador, normalizacion y configuracion de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito de tareas, recompensas ni comparaciones con otros ejecutores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 24,8 GB, lo que sugiere un modelo de varios miles de millones de parametros, pero no se confirma el tamano ni el regimen de precision.
- GPU recomendadas: no disponible; por el tamano del repo seria necesario al menos una GPU con 24 GB o mas para carga completa, pero no esta confirmado por el autor.
- Posibilidad en GPU de consumo: incierta; probablemente no cabe en GPUs de 8-16 GB sin cuantizacion adicional, pero no hay datos oficiales.
- Opciones de despliegue: no disponible; la model card indica que requiere codigo del planificador, modelos de percepcion y dependencias de simulador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no identifica modelos comparables de la misma categoria (action executors dentro de harnesses de planificacion encarnada) ni ofrece metricas para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no especifica licencia; el autor indica que se conservan los archivos de licencia y avisos originales donde estan disponibles, pero no se confirma cual es, lo que impide saber si el uso comercial es posible.
- El repositorio no contiene un sistema completo: faltan el planificador, los modelos de percepcion y las dependencias de simulador, imprescindibles para ejecutar el modelo.
- No hay informacion sobre sesgos, alucinacion, limitaciones de contexto ni idiomas soportados; al tratarse de un modelo de robotica, la aplicabilidad fuera de ese dominio es incierta.
- El checkpoint corresponde a un paso intermedio de entrenamiento (step 30000), por lo que no se garantiza que sea el estado final ni el mejor de la serie.
- Al no haber descargas ni valoraciones en el momento de la consulta, no existe evidencia externa de uso o validacion.
- Para produccion seria necesaria una evaluacion propia de robustez del ejecutor en el simulador o robot objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/noah3756/embodied-planner-openwam-30000
- No se han encontrado otros enlaces (paper, blog, demo, repositorio de codigo) en la informacion disponible.
