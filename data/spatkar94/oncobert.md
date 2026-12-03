# spatkar94/OncoBERT

## Resumen

OncoBERT es un modelo publicado en Hugging Face por el usuario spatkar94 bajo licencia Apache 2.0. Por su nombre, la intencion declarada es la de un modelo de lenguaje especializado en el dominio oncologico, presumiblemente basado en la arquitectura BERT y orientado a tareas de procesamiento de lenguaje natural biomedico (clasificacion, extraccion de entidades, recuperacion de informacion en textos clinicos). Sin embargo, la model card publicada no contiene ninguna descripcion funcional: unicamente incluye la clausula de licencia, sin informacion sobre arquitectura, datos de entrenamiento, tokenizador ni metricas.

El repositorio presenta cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en la misma marca temporal (2026-12-03T17:29:10Z), lo que sugiere una publicacion sin iteraciones posteriores ni validacion por parte de la comunidad. No se declara pipeline de inferencia, idiomas soportados ni resultados de evaluacion.

Por tanto, esta ficha debe leerse como una descripcion de un artefacto con documentacion practicamente inexistente: cualquier uso en produccion requeriria una auditoria directa de los pesos y del tokenizador antes de asumir capacidades oncologicas o clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere familia BERT; no confirmado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador "OncoBERT" sugiere un encoder basado en BERT, pero no hay confirmacion documental de si se trata de un modelo preentrenado desde cero, de un fine-tuning sobre un checkpoint existente (por ejemplo BioBERT, PubMedBERT o SciBERT) ni de un modelo con cabecera especifica para clasificacion o extraccion de entidades.

Tampoco se documentan los datos de entrenamiento: no se indica el numero de tokens, la composicion del corpus (guias clinicas, articulos de oncologia, registros de tumores, notas clinicas), ni si se aplicaron tecnicas de ajuste como MLM, RLHF o DPO. No hay informacion sobre tokenizador, vocabulario ni innovaciones tecnicas.

## Capacidades

- No se declaran capacidades explicitas en la model card.
- Por el nombre, se infiere un posible uso en clasificacion de texto oncologico y extraccion de entidades biomedicas, pero no esta confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

Dado que la model card no documenta capacidades, los siguientes escenarios son hipoteticos y requeririan validacion previa de los pesos y del tokenizador:

- Clasificacion de informes oncologicos: uso potencial como encoder para etiquetar informes de anatomia patologica por tipo de tumor o estadio, siempre que se verifique el vocabulario del tokenizador frente a terminologia clinica en castellano.
- Extraccion de entidades biomedicas: posible aplicacion en pipelines de NER sobre notas clinicas oncológicas, condicionada a que el modelo haya sido entrenado con corpus biomedicos.
- Recuperacion de informacion en literatura cientifica: uso como encoder para busqueda semantica sobre articulos de oncologia, previa evaluacion de su rendimiento en tareas de retrieval.
- Filtrado de cohortes: posible clasificador auxiliar para seleccionar pacientes candidatos en estudios observacionales, con supervision humana obligatoria.
- Anonimizacion asistida: deteccion de menciones de pacientes en textos clinicos, si el modelo demuestra capacidad de reconocimiento de entidades.
- Prototipado academico: uso como punto de partida para experimentos de NLP clinico en entornos de investigacion, dado que la licencia Apache 2.0 permite modificacion y redistribucion.

En todos los casos, la ausencia de documentacion y de evaluacion publica impide recomendar su uso en produccion sin una validacion interna exhaustiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo.
- Opciones de despliegue: no documentadas; si se confirma una arquitectura tipo BERT, seria compatible con librerias estandar de transformers, ONNX Runtime y llama.cpp en formato GGUF tras conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa fiable sin conocer parametros, contexto ni evaluacion. A modo orientativo, se citan alternativas de dominio biomedico con documentacion publica, pero la comparacion cuantitativa no esta disponible:

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| OncoBERT | no disponible | no disponible | Apache 2.0 | practicamente inexistente |
| BioBERT | ~110M (base) | 512 tokens | Apache 2.0 | extensa, con benchmarks |
| PubMedBERT | ~110M (base) | 512 tokens | MIT | extensa, con benchmarks |
| SciBERT | ~110M (base) | 512 tokens | Apache 2.0 | extensa, con benchmarks |

## Limitaciones y advertencias

- Ausencia total de model card funcional: no hay descripcion de arquitectura, datos ni evaluacion.
- Riesgo elevado de alucinacion y de comportamiento impredecible en dominios clinicos al no existir validacion publica.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos demograficos, geograficos o linguisticos.
- Idiomas no declarados: no se puede asumir soporte de castellano ni de terminologia clinica en espanol.
- Cero descargas y cero likes: sin evidencia de uso ni de validacion por la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion traslada al usuario toda la responsabilidad sobre el cumplimiento regulatorio (por ejemplo, normativa de productos sanitarios o proteccion de datos clinicos).
- No apto para decisiones clinicas sin supervision humana y sin validacion prospectiva.
- Fecha de creacion futura respecto a la consulta: conviene verificar la integridad del repositorio antes de descargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/spatkar94/OncoBERT
- No se han encontrado papers, blogs, repositorios ni demos asociados en la informacion disponible.
