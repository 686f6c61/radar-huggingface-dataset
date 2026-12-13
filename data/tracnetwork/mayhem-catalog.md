# TracNetwork/mayhem-catalog

## Resumen

TracNetwork/mayhem-catalog no es un modelo de lenguaje en sentido estricto, sino un repositorio que aloja un catálogo JSON firmado por el administrador del proyecto Mayhem, publicado bajo el paraguas de Trac Network. Su funcion es servir como mecanismo de descubrimiento y verificacion de los modelos que componen el ecosistema Mayhem, anclando cada fichero a un hash BLAKE3 y a una clave de firma de catalogo. El ledger de Trac, a traves del ancla `catalog/current`, actua como fuente canonica para localizar y validar estos artefactos.

El repositorio no contiene pesos de red neuronal, tokenizador ni configuracion de inferencia. Por tanto, las secciones habituales de una ficha de modelo (arquitectura, parametros, contexto, benchmarks) no son aplicables y se marcan como no disponibles. La relevancia de este artefacto es de tipo infraestructural: quien consuma modelos del ecosistema Mayhem necesita verificar la integridad y autenticidad del catalogo antes de descargar los binarios referenciados.

La informacion publica disponible es muy limitada: cero descargas, cero likes, sin pipeline declarado, sin idiomas y con licencia etiquetada como "other" sin texto adicional. Cualquier evaluacion tecnica del contenido del catalogo requiere inspeccionar el propio JSON y el ledger de Trac, extremo que queda fuera del alcance de los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de red neuronal; es un catalogo JSON firmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia publicado en la model card) |
| Formato de pesos | no disponible (el artefacto es JSON con hashes BLAKE3 y firma de catalogo) |

## Arquitectura y entrenamiento

No aplica. El repositorio no describe un transformer, MoE, SSM ni arquitectura hibrida, ni contiene datos de entrenamiento, tokens procesados, fases de RLHF o DPO. Su "arquitectura" funcional es un esquema de publicacion firmada: ficheros JSON emitidos por el administrador, con integridad garantizada por hash BLAKE3 y autenticidad por una clave de firma de catalogo. La fuente canonica de descubrimiento es el ancla `catalog/current` del ledger de Trac.

La innovacion tecnica, en la medida en que puede calificarse asi, es el modelo de confianza: el consumidor no confia en el repositorio de Hugging Face por si mismo, sino en el ledger de Trac, que fija por hash los ficheros publicados. Esto permite detectar sustituciones o manipulaciones del catalogo aunque el hosting cambie.

## Capacidades

- Publicacion de un catalogo JSON firmado con metadatos de modelos del ecosistema Mayhem.
- Anclaje criptografico de ficheros mediante hashes BLAKE3.
- Verificacion de autenticidad mediante clave de firma de catalogo.
- Descubrimiento canonico a traves del ancla `catalog/current` del ledger de Trac.
- No ofrece generacion de texto, razonamiento, codigo, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues declaradas.

## Casos de uso

- Verificacion de integridad en pipelines de descarga: un script de CI puede leer el catalogo, comprobar el hash BLAKE3 de cada artefacto referenciado y abortar el despliegue si no coincide con el ancla del ledger de Trac.
- Descubrimiento automatizado de modelos Mayhem: herramientas internas pueden consultar el catalogo para listar versiones disponibles sin depender de busquedas manuales en Hugging Face.
- Auditoria de cadena de suministro: equipos de seguridad pueden contrastar la firma del catalogo contra la clave publicada por el administrador antes de permitir la carga de modelos en produccion.
- Espejo y replicacion: un operador puede replicar el catalogo en infraestructura propia y validar que la copia sigue siendo autentica comparando hashes y firmas.
- Control de versiones de modelos en entornos regulados: el catalogo permite fijar una version concreta de cada modelo y demostrar que el artefacto desplegado corresponde exactamente al publicado.
- Integracion en sistemas de gestion de artefactos: el JSON puede ingerirse en un registro interno que asocie cada modelo a su hash y firma, facilitando la trazabilidad entre entornos de staging y produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no existen metricas de MMLU, HumanEval, GSM8K ni equivalentes aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no ejecuta inferencia.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: cualquier cliente capaz de descargar y validar JSON y hashes BLAKE3; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del tamano del catalogo y del mecanismo de validacion implementado por el consumidor.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada catalogos firmados comparables ni modelos de la misma categoria con los que establecer una comparacion de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para tareas de inferencia.
- La licencia figura como "other" sin texto publicado, lo que impide determinar condiciones de uso comercial, redistribucion o modificacion.
- No se declaran idiomas soportados ni pipeline, lo que limita la integracion automatica en frameworks que esperan metadatos estandar.
- Cero descargas y cero likes: no hay evidencia publica de adopcion ni de validacion por terceros.
- La confianza depende enteramente del ledger de Trac y de la clave de firma del administrador; si esa clave se ve comprometida, la garantia de autenticidad del catalogo se pierde.
- El contenido del JSON no es inspeccionable desde la informacion proporcionada; no puede confirmarse que modelos referencia, en que versiones ni con que hashes.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo, pero si existe riesgo de desactualizacion si el ancla `catalog/current` no se consulta en el momento de la validacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TracNetwork/mayhem-catalog
- Ledger de Trac (ancla `catalog/current`): no disponible como URL en la informacion proporcionada
- Documentacion de Mayhem: no disponible
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
