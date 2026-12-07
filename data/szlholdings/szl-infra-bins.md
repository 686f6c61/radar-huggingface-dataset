# SZLHOLDINGS/szl-infra-bins

## Resumen

`SZLHOLDINGS/szl-infra-bins` no es un modelo de inteligencia artificial entrenado, sino un repositorio de artefactos operativos ("estate tooling repository") publicado en Hugging Face bajo la organizacion SZLHOLDINGS. La propia model card, generada por una auditoria interna ("LAP105 estate-wide model audit", con fecha 2026-12-06), indica explicitamente que se trata de ficheros operativos y no de un modelo entrenable. La auditoria recursiva del arbol de ficheros no encontro ningun fichero de pesos.

El repositorio contiene 4 ficheros y ocupa 1,9 GB. No declara pipeline, licencia, idiomas ni etiquetas de tarea mas alla de `region:us`. En el momento de la auditoria registraba 0 descargas y 0 likes, algo que el propio autor describe como esperado por tratarse de un artefacto interno de linaje, tooling o canary.

Por tanto, esta ficha documenta un repositorio de artefactos y no un modelo con arquitectura, parametros o capacidades de inferencia. Cualquier evaluacion de rendimiento, contexto o cuantizacion carece de objeto en este caso, y se indica como "no disponible" en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo entrenado; repositorio de artefactos operativos) |
| Parametros totales | no disponible (ningun fichero de pesos encontrado en la auditoria) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (sin ficheros de pesos; repositorio de 4 ficheros, 1,9 GB) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. La model card describe el repositorio como "ESTATE TOOLING REPOSITORY (operational files, not a trainable model)" y confirma mediante auditoria recursiva del arbol de ficheros que no hay ficheros de pesos. No se documentan datos de entrenamiento, tokens procesados, tecnicas de alineacion (RLHF/DPO) ni innovaciones de inferencia.

El contenido declarado corresponde a artefactos internos de la organizacion: linaje de modelos, herramientas de soporte, canaries e historicos. La card sustituye un texto placeholder o stub previo y conserva, si existia, el README original debajo del aviso de auditoria.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se declara modo thinking, vision, audio ni ninguna capacidad especial de inferencia.
- La unica funcion verificada es la de almacenar artefactos operativos internos de la organizacion SZLHOLDINGS.

## Casos de uso

- Archivado de linaje de modelos: el repositorio puede servir como registro historico de artefactos internos de la organizacion, dado que la card lo describe como repositorio de linaje.
- Distribucion interna de herramientas: al tratarse de un "estate tooling repository", puede alojar binarios o utilidades de soporte para los flujos internos del estate, sin proposito de inferencia.
- Canaries de infraestructura: la card menciona repositorios canary como uno de los tipos esperados; este repositorio podria emplearse para verificar rutas de publicacion y descarga dentro de la organizacion.
- Auditoria y cumplimiento: los metadatos de la auditoria LAP105 (recibo en `SZLHOLDINGS/wave-logs`) permiten trazar el estado del repositorio en una fecha concreta para revisiones internas.
- Conservacion de historicos: util para preservar contenido historico sustituido por la card unificada, ya que esta indica que el README original se conserva debajo del aviso.
- Verificacion de integridad de artefactos: con 1,9 GB y 4 ficheros, puede usarse para probar pipelines de checksum y replicacion de artefactos binarios dentro de la infraestructura de la organizacion.
- No es adecuado para ningun caso de uso de inferencia, generacion o despliegue de IA, al no contener pesos ni pipeline declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni pipeline de inferencia declarado.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1,9 GB y contiene 4 ficheros, por lo que su descarga requiere ese espacio en disco, sin requisitos de computo acelerado.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA y no existe una categoria de modelos comparable. Los repositorios de artefactos operativos de otras organizaciones no se han identificado en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene ficheros de pesos: la auditoria recursiva del arbol de ficheros no encontro ninguno, por lo que no puede cargarse en ningun framework de inferencia.
- Sin licencia declarada: no se especifican terminos de uso, lo que impide determinar si el uso comercial esta permitido.
- Sin idiomas ni pipeline declarados: no hay metadatos que permitan clasificarlo funcionalmente.
- Repositorio interno: la card indica que las 0 descargas son esperadas por tratarse de un artefacto interno, lo que sugiere que no esta pensado para consumo externo.
- Fechas futuras en los metadatos (creacion 2026-12-04, actualizacion 2026-12-06): conviene verificar la coherencia temporal antes de citar el repositorio en documentacion.
- Riesgo de confusion: su presencia en Hugging Face bajo una organizacion puede llevar a interpretarlo erroneamente como un modelo; la propia card advierte de que no es entrenable.
- Sin garantias de soporte ni mantenimiento: no se documenta politica de actualizacion, versionado ni retirada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-infra-bins
- Recibo de auditoria citado en la card: SZLHOLDINGS/wave-logs, ruta `mesh/2026-12-06/ouroboros/lap105-model-audit/` (no se proporciona URL directa en la informacion disponible)
