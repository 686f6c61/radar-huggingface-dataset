# Saiteja-madineni/catalyst-compass

## Resumen

CatalystCompass es un sistema de prediccion de numeros EC (Enzyme Commission) a partir de reacciones quimicas, desarrollado por el usuario de Hugging Face Saiteja-madineni. No se trata de un modelo de lenguaje generativo al uso, sino de un ensemble de inferencia en CPU que combina huellas estructurales de reacciones, codificadores tipo BERT de reacciones y recuperacion por vecindad quimica, todo ello envuelto en una capa de decision consensuada conservadora y un decodificador top-one rapido.

El problema que aborda es la anotacion funcional de enzimas: dada una reaccion quimica descrita en formato reaction-SMILES, el sistema devuelve un unico numero EC valido. Esto es relevante en bioinformatica y biologia sintetica, donde la asignacion manual de numeros EC es lenta y propensa a errores. El modelo se distribuye como un paquete ONNX con un script de arranque (`run_mac.sh`) y una imagen Docker, con un peso total de repositorio de 0,7 GB y una descarga inicial de aproximadamente 727 MB de activos.

El proyecto es muy reciente (creado en noviembre de 2026), no tiene descargas ni likes registrados y su model card reconoce explicitamente que no se ha medido la precision privada ni se ha demostrado una ganancia de score sobre los datos de validacion publicos. Es, por tanto, una propuesta experimental de nicho orientada a quimica computacional mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble en CPU: huellas de reaccion (fingerprints), codificadores BERT de reacciones, recuperacion por vecindad quimica y capa de consenso |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en formato ONNX) |
| Idiomas soportados | no disponible (entrada en reaction-SMILES, no texto natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (activos descargados en un zip de aproximadamente 727 MB) |

## Arquitectura y entrenamiento

La arquitectura es un ensemble heterogeneo orientado a CPU. Segun la model card, combina cuatro componentes: vistas estructurales para reconocer sustratos y contexto de transformacion, codificadores de reacciones (reaction BERT) que aportan representaciones aprendidas, una busqueda de consenso que reconoce codificaciones alternativas de la misma reaccion y comprobaciones de salida que preservan los identificadores de entrada y devuelven un unico EC valido. Sobre esta base se anade una capa de decision consensuada conservadora y un decodificador top-one que evita ordenar todas las clases y mantiene el orden del decodificador base cuando hay empates en las puntuaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; estos datos no aparecen en la model card. La innovacion declarada es de inferencia, no de entrenamiento: el emparejamiento canonico estricto de reacciones preserva estereoquimica, etiquetas isotopicas, direccion de reaccion, roles de reactivos y numero de moleculas, y solo acepta una coincidencia cuando las referencias registradas coinciden en un unico EC completo. Ademas, los fallos de compatibilidad de huellas detienen la inferencia en lugar de continuar con un entorno desalineado.

## Capacidades

- Prediccion de numeros EC completos a partir de reacciones en formato reaction-SMILES.
- Reconocimiento de sustratos y contexto de transformacion mediante vistas estructurales.
- Representacion aprendida de reacciones mediante codificadores tipo BERT.
- Recuperacion por vecindad quimica para reconocer codificaciones alternativas de la misma reaccion.
- Emparejamiento canonico estricto que conserva estereoquimica, isotopos, direccion y roles de reactivos.
- Decodificacion top-one con retorno de una unica clase EC valida.
- Inferencia en CPU sin acceso a red durante la prediccion (la red solo se requiere en la instalacion y construccion de imagen).
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Anotacion funcional de enzimas en pipelines de bioinformatica: dado un conjunto de reacciones en reaction-SMILES, el sistema devuelve un EC por reaccion, lo que permite automatizar la asignacion previa a revision manual en proyectos de genomica funcional.
- Curacion de bases de datos metabolicas: integracion en flujos que reconstruyen rutas metabolicas y necesitan un EC consistente para cada paso, aprovechando el emparejamiento canonico estricto para no mezclar reacciones con estereoquimica distinta.
- Biologia sintetica y diseno de rutas: verificacion rapida de la clase enzimatica asociada a una reaccion candidata antes de buscar enzimas concretas en bases de datos.
- Preprocesado en entornos sin GPU: al ejecutarse en CPU y con la red deshabilitada durante la prediccion, encaja en servidores de laboratorio o contenedores aislados donde no hay aceleradores disponibles.
- Reproducibilidad de experimentos: la distribucion como imagen Docker (`catalyst-compass`) y la descarga fijada a una revision concreta permiten repetir predicciones en entornos controlados.
- Filtrado y control de calidad de datasets: detectar reacciones cuya codificacion no coincide con ninguna referencia canonica, ya que el sistema detiene la inferencia ante incompatibilidades de huellas en lugar de devolver un resultado dudoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que los datos de validacion publicos no contienen coincidencias canonicas elegibles con el entrenamiento, por lo que la busqueda de consenso no aporta una ganancia de score medible en ellos, y que la precision privada no se ha medido.

## Requisitos de hardware

- Inferencia en CPU por diseno; no se especifican requisitos de VRAM porque el sistema no esta pensado para GPU.
- Descarga inicial de aproximadamente 727 MB de activos del modelo, con reutilizacion de ficheros ya verificados en ejecuciones posteriores.
- Tamano total del repositorio: 0,7 GB.
- Despliegue mediante script (`run_mac.sh`) o imagen Docker (`catalyst-compass`).
- Requiere conexion a internet solo para la instalacion y la construccion de la imagen; la prediccion se ejecuta con acceso a red deshabilitado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de prediccion de numeros EC ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Precision no medida: la model card reconoce que la precision privada no se ha evaluado y que no hay ganancia de score demostrada en los datos de validacion publicos.
- Cobertura limitada del consenso: si una reaccion no coincide de forma canonica con las referencias registradas, la busqueda de consenso no aporta nada y el resultado depende del resto del ensemble.
- Entrada restringida: solo acepta reacciones en formato reaction-SMILES; no procesa texto natural ni otros formatos.
- Comportamiento ante fallos: los fallos de compatibilidad de huellas detienen la inferencia, lo que puede interrumpir lotes completos si el entorno no coincide exactamente.
- Sin datos sobre sesgos, composicion del dataset de entrenamiento ni cobertura idiomatica.
- Riesgo de alucinacion no evaluado en el sentido generativo, pero existe riesgo de asignacion incorrecta de EC cuando ninguna referencia canonica respalda la prediccion.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar `THIRD_PARTY_NOTICES.md` para las atribuciones de codigo y datos de terceros reutilizados.
- Proyecto sin traccion registrada (0 descargas, 0 likes) y muy reciente; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saiteja-madineni/catalyst-compass
- Notas tecnicas internas del autor: `docs/MODEL_CARD.md` (dentro del paquete distribuido)
- Comprobaciones medidas: `docs/CHECKS.json` (dentro del paquete distribuido)
- Atribuciones de terceros: `THIRD_PARTY_NOTICES.md` (dentro del paquete distribuido)
