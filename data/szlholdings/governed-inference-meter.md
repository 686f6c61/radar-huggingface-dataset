# SZLHOLDINGS/governed-inference-meter

## Resumen

`governed-inference-meter` es un repositorio publicado bajo la organizacion SZLHOLDINGS en Hugging Face, etiquetado como activo de su "estate" interno y clasificado como herramienta (`tooling`) bajo licencia Apache 2.0. No se trata de un modelo de lenguaje entrenado: la model card indica explicitamente que en la auditoria del 6 de diciembre de 2026 no se encontraron archivos de pesos en el repositorio, y que el estado del artefacto es "STAGED / NO WEIGHT FILES AT AUDIT", con la finalizacion pendiente de la cola secuencial de entrenamiento en GPU del estate.

El repositorio ocupa 0.0 GB, contiene 10 archivos y registra 0 descargas y 0 likes en el momento de la consulta. La libreria declarada es `kernels`, lo que sugiere que el contenido podria ser codigo de inferencia o utilidades de medicion en lugar de un checkpoint. No hay informacion sobre arquitectura, parametros, contexto, idiomas ni datos de entrenamiento, por lo que esta ficha documenta el artefacto tal como existe y senala explicitamente los datos ausentes en lugar de inferirlos.

Su relevancia actual es limitada para desarrolladores externos: se trata de un activo de gobernanza y trazabilidad de un estate privado, con proposito de auditoria y linaje, no de un modelo desplegable. Se incluye aqui para dejar constancia rigurosa del estado del repositorio y evitar que se confunda con un modelo operativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (sin archivos de pesos en la auditoria del 2026-12-06) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del artefacto. La model card no describe transformer, MoE, SSM ni ninguna otra topologia, y confirma que no existen archivos de pesos en el arbol recursivo del repositorio a fecha de auditoria. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de ajuste como RLHF o DPO.

El unico dato tecnico verificable es que el repositorio declara la libreria `kernels` y contiene 10 archivos, lo que apunta a codigo fuente o utilidades de medicion de inferencia mas que a un checkpoint. La model card indica que la finalizacion del artefacto depende de la cola secuencial de entrenamiento en GPU del estate y que los recibos se registran en `SZLHOLDINGS/wave-logs`, sin ofrecer detalles tecnicos adicionales.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documenta modo de razonamiento ni etiquetas think, vision ni audio.
- El proposito declarado del artefacto es de gobernanza y trazabilidad dentro del estate SZLHOLDINGS (etiquetas `szl-estate`, `estate`, `tooling`), no de inferencia de un modelo de lenguaje.

## Casos de uso

- Auditoria de linaje de activos: el repositorio sirve como registro verificable del estado de un activo del estate SZLHOLDINGS, con recibos de auditoria en `SZLHOLDINGS/wave-logs`, util para trazabilidad interna de que se audito, cuando y con que resultado.
- Control de gobernanza en pipelines internos: las etiquetas `szl-estate` y `estate` permiten filtrar y clasificar artefactos dentro del inventario del estate, por ejemplo para excluir repositorios sin pesos de los despliegues.
- Documentacion de artefactos incompletos: la model card ejemplifica una practica de divulgacion honesta del estado "STAGED / NO WEIGHT FILES AT AUDIT", reutilizable como plantilla para otros repositorios del estate pendientes de finalizacion.
- Referencia de cumplimiento de licencia: al declarar Apache 2.0 de forma explicita, el repositorio puede citarse en revisiones de cumplimiento de licencias dentro de la organizacion, aunque no contiene codigo o pesos que licenciar en la practica.
- Seguimiento de la cola de entrenamiento: el artefacto actua como marcador de posicion en la cola secuencial de GPU del estate, de modo que un proceso automatizado puede detectar cuando se completen los pesos y actualizar el estado.
- Formacion y revision interna: el texto de la model card, que describe la doctrina de "measured truth" y el sistema de scorecard, puede usarse como material de referencia para auditores internos que revisan la coherencia entre lo declarado y lo publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no existen archivos de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica mientras no haya pesos publicados.
- Opciones de despliegue: no disponible. La libreria declarada es `kernels`, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje con pesos publicados, por lo que no existe una categoria de modelos comparables en terminos de parametros, contexto o rendimiento. Las unicas referencias son otros repositorios del mismo estate SZLHOLDINGS, sobre los que no se proporciona informacion en la consulta.

## Limitaciones y advertencias

- Ausencia total de pesos: la auditoria del 2026-12-06 confirma que no hay archivos de pesos en el repositorio, por lo que el artefacto no es desplegable ni evaluable.
- Estado incompleto: la model card lo declara "STAGED", con finalizacion pendiente de la cola secuencial de entrenamiento del estate; no hay fecha comprometida en la informacion disponible.
- Sin datos de arquitectura, parametros, contexto ni idiomas: cualquier evaluacion tecnica del artefacto es imposible con la informacion publicada.
- Sin benchmarks: no hay evidencia publicada de rendimiento en ninguna tarea.
- Cero descargas y cero likes: el repositorio es un activo interno con nula adopcion externa, lo que reduce la probabilidad de soporte o mantenimiento por parte de terceros.
- Licencia Apache 2.0 declarada, pero al no haber pesos ni codigo sustantivo publicado no queda claro que material queda cubierto por la licencia; conviene verificar el contenido real del repositorio antes de reutilizarlo.
- Riesgo de confusion: el nombre "governed-inference-meter" puede llevar a interpretarlo como un modelo de inferencia o una herramienta de medicion operativa, cuando la evidencia disponible indica que es un artefacto de gobernanza sin pesos.
- Fechas futuras en los metadatos (creacion 2026-11-26, actualizacion 2026-12-15): deben tratarse con cautela y verificarse contra la fuente original.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/governed-inference-meter
- Repositorio fuente: https://github.com/szl-holdings/governed-inference-meter
- Organizacion en GitHub: https://github.com/szl-holdings
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Recibos de auditoria (referenciados en la model card): SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/` (no se proporciona URL directa)
