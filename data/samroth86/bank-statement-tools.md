# Samroth86/bank-statement-tools

## Resumen

`bank-statement-tools` es una herramienta local de linea de comandos publicada por el usuario Samroth86 en Hugging Face, no un modelo de lenguaje. Se distribuye como un repositorio con un script principal (`statement_tools.py`) y un fichero de dependencias, y resuelve un problema concreto de cumplimiento de privacidad: procesar extractos bancarios en PDF reales sin que los datos personales salgan del equipo del usuario. Se compone de dos subcomandos: `scrub`, que redacta informacion personal identificable (PII) y datos de cuenta en lotes de PDF y elimina metadatos del documento, y `generate`, que produce extractos sinteticos claramente marcados a partir de las estadisticas de forma de los extractos ya anonimizados.

La relevancia actual viene de la presion regulatoria sobre el tratamiento de datos financieros: equipos que necesitan datos realistas para demos, pruebas de software o entrenamiento de modelos de document AI se enfrentan a la prohibicion practica de usar extractos reales. Esta herramienta propone un flujo determinista y sin red (no realiza llamadas de red) que separa la fase de anonimizacion de la de sintesis, conservando la estructura estadistica sin conservar los valores.

No hay informacion sobre arquitectura de modelo, tamano de parametros, longitud de contexto ni pesos: el repositorio no contiene ningun modelo entrenado. La deteccion se basa en expresiones regulares y sumas de verificacion (Luhn, mod-97, checksum ABA 3-7-1), lo que la hace auditable pero limitada a los formatos que reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (herramienta CLI basada en reglas; no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (los patrones de deteccion son de formato estadounidense: SSN, ABA, IBAN) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene codigo Python y `requirements.txt`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. La herramienta es un pipeline determinista en Python que opera en dos etapas. La etapa `scrub` recorre los PDF de entrada, extrae texto (incluidas capas de texto invisibles de tipo OCR overlay o render-mode-3) y aplica detectores por tipo de dato: numeros de cuenta de 7 a 17 digitos cerca de palabras clave de contexto, codigos de routing de 9 digitos que pasan el checksum 3-7-1, PAN de tarjeta de 13 a 19 digitos validados con Luhn, IBAN validados con mod-97, SSN con y sin formato, telefonos, correos, fecha de nacimiento y campos etiquetados de cabecera (titular, direccion). La sustitucion se estampa sobre el area detectada y se aplica un mapeo consistente: el mismo valor subyacente produce el mismo token en todos los ficheros, lo que permite enlazar registros sin poder recuperar el valor original. Los valores crudos nunca se escriben en disco; el manifiesto solo guarda tokens.

La limpieza de metadatos usa `pikepdf.sanitize` para vaciar el diccionario Info, borrar XMP, eliminar adjuntos y JavaScript, y recolectar objetos con `garbage=4` para que el texto redactado no permanezca en el fichero. Cualquier elemento que la herramienta no logre localizar en la pagina se marca en el manifiesto como "not redacted — review manually". La etapa `generate` consume los perfiles estadisticos (numero de paginas, periodo, numero de filas de transaccion, distribucion de fechas e importes, longitudes de descripcion) y produce PDF sinteticos con institucion, cuenta, titular y comercios completamente ficticios, con marca de agua diagonal "SYNTHETIC" en cada pagina, banner de pie y metadatos Info/XMP que declaran el documento como sintetico. El generador acepta `--count` y `--seed` para reproducibilidad.

## Capacidades

- Redaccion por lotes de PII en PDF de extractos bancarios: numeros de cuenta, routing ABA, PAN de tarjeta, IBAN, SSN, telefonos, correos, fecha de nacimiento y campos etiquetados de titular y direccion.
- Redaccion opcional de un nombre de titular conocido en todo el lote mediante `--holder-name`.
- Tokenizacion consistente entre ficheros: el mismo valor produce el mismo token, lo que permite correlacionar registros sin exponer el dato.
- Limpieza de metadatos PDF: diccionario Info, XMP, adjuntos incrustados, JavaScript y recoleccion de objetos eliminados.
- Deteccion y redaccion en capas de texto invisibles (OCR overlay, render-mode-3).
- Generacion de extractos sinteticos a partir de perfiles estadisticos, con identidades falsas y marcado explicito de sinteticidad.
- Generacion de un manifiesto de auditoria (`scrub_manifest.json`) con tokens y avisos de revision manual.
- Funcionamiento totalmente local y sin llamadas de red.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto libre: no es un modelo generativo.

## Casos de uso

- Preparacion de datos para demos comerciales: a partir de un lote de extractos reales se obtienen PDF sinteticos con la misma forma (numero de filas, rango de importes, periodo) pero con titular, banco y comercios ficticios, evitando exponer datos de clientes en presentaciones.
- Pruebas de software de conciliacion bancaria: los perfiles estadisticos permiten generar fixtures con volumen y distribucion de importes realistas para validar parsers, reglas de categorizacion y calculos de saldo sin usar datos reales.
- Entrenamiento de modelos de document AI: la etapa `scrub` produce corpus anonimizados y la etapa `generate` amplia el conjunto con documentos sinteticos marcados, lo que reduce el riesgo legal de entrenar con extractos reales.
- Cumplimiento y auditoria interna: el manifiesto `scrub_manifest.json` documenta que se detecto y donde, con tokens en lugar de valores, lo que facilita justificar el tratamiento ante un responsable de proteccion de datos.
- Publicacion de conjuntos de datos abiertos: los perfiles sin PII (`profiles/<name>.profile.json`) pueden compartirse para que terceros regeneren datos sinteticos sin acceder a los originales.
- Limpieza previa a un proceso de OCR o indexacion: la herramienta elimina metadatos, adjuntos y JavaScript de los PDF antes de introducirlos en un pipeline de extraccion, reduciendo la superficie de exposicion.
- Generacion de material de formacion: instructores pueden crear extractos sinteticos con estructura verosimil para ejercicios de analisis financiero sin riesgo de filtrar cuentas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU. La carga es de CPU y depende del numero y tamano de los PDF procesados.
- Entorno Python con virtualenv; dependencias declaradas en `requirements.txt` (incluye `pikepdf`).
- Memoria RAM: proporcional al tamano de los PDF individuales; no se publican cifras concretas.
- Despliegue: ejecucion local mediante `python statement_tools.py scrub ...` y `python statement_tools.py generate ...`; no hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no hay modelo.
- Latencia y throughput: no disponibles; dependen del numero de paginas y de la complejidad de las capas de texto.
- No realiza llamadas de red, por lo que puede ejecutarse en entornos aislados (air-gapped).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada herramientas comparables de la misma categoria (anonimizacion local de extractos bancarios en PDF con generacion sintetica asociada), ni se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La deteccion es exclusivamente regex mas checksums: no comprende el documento y puede fallar ante formatos no previstos, nombres de campo no etiquetados o variaciones tipograficas.
- Los extractos escaneados como imagen no tienen capa de texto: solo se limpian sus metadatos, no el cuerpo. Es necesario aplicar OCR previo si se quiere redactar el contenido.
- Los patrones estan orientados a formatos estadounidenses (SSN, routing ABA); la cobertura de identificadores de otros paises no esta documentada.
- Es obligatorio revisar manualmente los ficheros marcados con avisos "not located" en `scrub_manifest.json`; la propia documentacion lo recomienda.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido.
- El generador de sinteticos no debe usarse para producir documentos que simulen registros financieros reales; el marcado de agua y metadatos es parte integral de la herramienta y su eliminacion desvirtua el proposito.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni comunidad que respalde su calidad.
- No hay tests, versionado ni publicacion de resultados de validacion en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Samroth86/bank-statement-tools
- Pagina de ML Intern citada en la model card: https://hf.co/chat?mode=ml-intern
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al proyecto.
