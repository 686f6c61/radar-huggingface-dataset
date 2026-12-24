# TeamIDE/pantheon-catalog

## Resumen

TeamIDE/pantheon-catalog es un repositorio de Hugging Face que aloja el manifiesto firmado de modelos instalables por Moltra Local (anteriormente Pantheon), un sistema de despliegue local desarrollado por TeamIDE. El repositorio no contiene pesos de un modelo de IA, sino un fichero `catalog.json` con el listado de modelos que un equipo Moltra puede instalar, junto con su firma minisign (`catalog.json.minisig`) verificada contra la clave pública integrada en Moltra.

Cada entrada del manifiesto fija los ficheros por revisión de repositorio y hash sha256, lo que permite verificar la integridad de lo descargado antes de su uso. Los mismos ficheros firmados se publican en `TeamIDE/moltra-catalog` (para builds actuales de Moltra) y en `TeamIDE/pantheon-catalog` (para builds anteriores al cambio de nombre).

El proyecto se creó el 28 de octubre de 2026 y se actualizó por última vez el 18 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. Su relevancia no reside en ser un modelo con capacidades de inferencia, sino en actuar como mecanismo de distribución y verificación criptográfica del catálogo de modelos que Moltra gestiona localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un repositorio de manifiesto/catálogo, no un modelo neuronal |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No dispone de pesos; contiene `catalog.json` y `catalog.json.minisig` |

## Arquitectura y entrenamiento

No aplica. El repositorio no corresponde a un modelo entrenado ni a un artefacto de inferencia. Su contenido es un manifiesto JSON que enumera modelos candidatos a instalarse en una caja Moltra Local, con cada fichero referenciado mediante revisión de repositorio y hash sha256, más una firma minisign verificada contra la clave pública embebida en Moltra.

El mecanismo de confianza se basa en criptografía asimétrica (minisign): las cajas Moltra verifican la firma del manifiesto antes de utilizarlo, y cada entrada del manifiesto verifica a su vez los ficheros instalados mediante sha256. La coexistencia de dos repositorios (`TeamIDE/moltra-catalog` y `TeamIDE/pantheon-catalog`) garantiza compatibilidad con builds anteriores y posteriores al renombrado de Pantheon a Moltra.

## Capacidades

- Publicación de un manifiesto `catalog.json` con modelos instalables por Moltra Local, cada uno referenciado por revisión y sha256.
- Firma minisign del manifiesto (`catalog.json.minisig`) verificable con la clave pública integrada en Moltra.
- Compatibilidad dual: los mismos ficheros firmados se sirven desde `TeamIDE/moltra-catalog` y `TeamIDE/pantheon-catalog`.
- Trazabilidad de revisiones: cada entrada fija la revisión del repositorio de origen, permitiendo auditoría de versiones.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, por no ser un modelo.

## Casos de uso

- Verificación de integridad en despliegues locales de Moltra: la caja Moltra descarga `catalog.json` y `catalog.json.minisig`, verifica la firma contra su clave pública embebida y, solo si es válida, procede a leer el listado de modelos instalables. Esto evita instalar artefactos manipulados en tránsito.
- Despliegue de modelos por hash fijado: cada entrada del manifiesto fija revisión y sha256, de modo que un operador puede automatizar la descarga y comprobación de cada fichero antes de exponerlo en una caja de inferencia local.
- Auditoría de versiones en producción: al registrar la revisión del manifiesto consumido, es posible reproducir exactamente qué modelos y qué revisiones tenía instalados un equipo en una fecha determinada.
- Control de cambios en el catálogo: el equipo de TeamIDE puede añadir o retirar modelos editando un único fichero firmado, lo que simplifica la gestión de la lista de modelos disponibles para todas las cajas Moltra.
- Compatibilidad con builds históricos: mantenimiento del repositorio alias `TeamIDE/pantheon-catalog` para que las instalaciones anteriores al renombrado sigue obteniendo el mismo manifiesto firmado sin cambios de código.
- Distribución de catálogos privados en redes restringidas: al ser ficheros estáticos servidos por Hugging Face, el manifiesto puede replicarse en un mirror interno y validarse offline con las mismas firmas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no es un modelo con salida generativa, por lo que las métricas habituales (MMLU, HumanEval, GSM8K, etc.) no son aplicables.

## Requisitos de hardware

- VRAM: no aplica. El fichero `catalog.json` y su firma son textos pequeños; el almacenamiento en disco es del orden de kilobytes.
- GPU: no requiere GPU. La verificación minisign y el cálculo de sha256 se ejecutan en CPU.
- Dispositivos de consumo: cualquier máquina con un runtime de verificación minisign y acceso a red o a un mirror interno es suficiente.
- Opciones de despliegue: descarga directa desde Hugging Face, mirror HTTP interno, o empaquetado junto al binario de Moltra. No aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir.
- Latencia y throughput: no se han publicado mediciones; la verificación criptográfica de un manifiesto de tamaño reducido es despreciable frente a la descarga de los modelos a los que referencia.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre otros catálogos firmados equivalentes para comparar. Como referencia conceptual, corresponde al mismo rol que un fichero de índice firmado en sistemas de distribución de modelos locales, pero no se han consultado alternativas con datos verificables.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni ofrece ninguna capacidad de inferencia. Cualquier uso que asuma función de modelo fallará.
- La licencia del repositorio no está declarada en la información disponible; conviene comprobar los términos antes de redistribuir el manifiesto.
- El catálogo no declara idiomas ni métricas; cualquier afirmación sobre los modelos a los que referencia debe verificarse en sus respectivos repositorios.
- La seguridad del catálogo depende de la protección de la clave privada minisign usada por TeamIDE: su compromiso permitiría firmar manifiestos maliciosos que las cajas aceptarían como válidos.
- Los hashes sha256 fijados implican que cualquier actualización de un modelo referenciado requiere publicar una nueva versión firmada del manifiesto; los clientes que no refresquen el catálogo seguirán usando las revisiones antiguas.
- Con 0 descargas y 0 likes, el repositorio no tiene evidencia pública de adopción; en producción conviene validar la firma contra la clave pública oficial de Moltra y registrar la revisión consumida.

## Enlaces

- Hugging Face: https://huggingface.co/TeamIDE/pantheon-catalog
- Repositorio de Moltra (antes Pantheon): https://github.com/dcherrera/Moltra
- Repositorio espejo del catálogo: https://huggingface.co/TeamIDE/moltra-catalog (referenciado en la model card; no verificado en esta consulta)
