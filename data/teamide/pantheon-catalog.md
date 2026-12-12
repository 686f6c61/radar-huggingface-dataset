# TeamIDE/pantheon-catalog

## Resumen

TeamIDE/pantheon-catalog no es un modelo de lenguaje, sino un repositorio de artefactos de distribucion: un catalogo firmado (`catalog.json`) y su firma minisign (`catalog.json.minisig`) que las cajas "Pantheon Local" verifican contra una clave publica embebida antes de instalar cualquier modelo. Cada entrada del manifiesto fija un repositorio por revision y un hash sha256, de modo que el cliente solo descarga artefactos cuya integridad y autoria han sido comprobadas criptograficamente.

El proposito del repositorio es servir de canal de suministro reproducible para un despliegue local de modelos: TeamIDE construye y mide cada modelo para una tarjeta concreta y publica la referencia pinneada en el catalogo. Esto resuelve el problema de la cadena de suministro en inferencia local, donde un tag movible o un archivo sustituido puede comprometer el entorno sin que el usuario lo detecte.

No hay informacion publica sobre arquitectura, parametros, contexto, licencia ni idiomas del contenido referenciado, porque el repositorio no contiene pesos ni model card de un modelo concreto. Cualquier evaluacion tecnica del modelo subyacente debe hacerse sobre las entradas individuales del catalogo, no sobre este repositorio. La relevancia actual esta en el patron de verificacion (pin por revision + sha256 + firma minisign), aplicable a cualquier pipeline de distribucion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefactos del repositorio: `catalog.json`, `catalog.json.minisig`) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado. Su contenido son dos artefactos de datos: `catalog.json`, un manifiesto en el que cada archivo queda fijado por revision del repositorio y sha256, y `catalog.json.minisig`, la firma minisign de ese manifiesto. El cliente Pantheon verifica la firma contra una clave publica compilada en el binario antes de consumir cualquier entrada, lo que constituye un mecanismo de confianza de tipo TOFU (trust on first use) con clave embebida.

No se dispone de informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) porque no aplica a este repositorio. La innovacion tecnica relevante es el esquema de integridad: pin por revision mas hash por archivo mas firma del manifiesto, que permite reproducibilidad bit a bit y deteccion de sustituciones en el canal de distribucion.

## Capacidades

- Distribucion verificada de modelos: el manifiesto permite a las cajas Pantheon Local resolver, descargar y validar artefactos antes de instalarlos.
- Integridad criptografica: cada archivo queda fijado por revision y sha256, con firma minisign del catalogo completo.
- Reproducibilidad: la revision pinneada evita que un tag movible altere silenciosamente lo que se instala.
- Construccion y medicion por tarjeta: segun la model card, cada modelo del catalogo se construye y mide para una tarjeta concreta.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, porque el repositorio no contiene un modelo.
- No se documentan capacidades multilingues.

## Casos de uso

- Despliegue de inferencia local con cadena de suministro verificada: una caja Pantheon Local descarga `catalog.json`, valida la firma minisign contra la clave embebida y solo entonces instala los modelos pinneados, evitando artefactos manipulados.
- Auditoria de procedencia en entornos regulados: el par revision + sha256 permite reconstruir exactamente que binario o pesos se instalaron en una maquina en una fecha dada.
- Espejo interno de modelos: un equipo puede replicar el catalogo en su infraestructura y comparar hashes con el original para detectar desviaciones.
- Automatizacion de aprovisionamiento: integrar la verificacion del manifiesto en scripts de bootstrap o en CI para que un despliegue falle si la firma o los hashes no coinciden.
- Gestion de actualizaciones controladas: al fijar revisiones, se puede diferir la actualizacion de un modelo hasta validar su nueva entrada en el catalogo.
- Formacion de equipos: el catalogo sirve como inventario firmado de los modelos medidos y aprobados por TeamIDE para un tipo de tarjeta, simplificando la seleccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo concreto referenciado en el catalogo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: cliente Pantheon Local, que consume el catalogo firmado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Verificacion de integridad | Licencia | Disponibilidad |
|---|---|---|---|---|
| TeamIDE/pantheon-catalog | Manifiesto firmado (catalogo) | minisign + revision pin + sha256 | no disponible | Hugging Face y git.teamide.dev |
| Repositorios de pesos en Hugging Face (generico) | Pesos safetensors/GGUF | hashes LFS, sin firma de manifiesto por defecto | variable | Hugging Face |
| Registros de contenedores (generico) | Imagenes OCI | digest sha256 + firma cosign/notary | variable | registros OCI |

La comparativa es estructural, no de rendimiento: este repositorio no compite como modelo, sino como mecanismo de distribucion frente a la descarga directa de pesos o el uso de registros de contenedores.

## Limitaciones y advertencias

- No es un modelo: no puede usarse para inferencia ni evaluarse con benchmarks de lenguaje.
- La licencia no esta declarada, lo que impide determinar condiciones de uso comercial del catalogo o de los artefactos referenciados.
- La seguridad depende de la clave publica embebida en el binario de Pantheon: si esa clave se compromete, la verificacion deja de aportar garantias.
- El esquema es TOFU: la confianza inicial en la clave embebida no se puede auditar desde el repositorio.
- La model card no detalla el formato exacto del manifiesto ni el algoritmo de verificacion, solo su existencia.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma, porque no hay modelo subyacente descrito.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion.
- Verificar siempre la firma antes de consumir el catalogo en produccion; no se debe confiar en el contenido sin esa comprobacion.

## Enlaces

- Hugging Face: https://huggingface.co/TeamIDE/pantheon-catalog
- Repositorio Pantheon: https://git.teamide.dev/David/Pantheon
