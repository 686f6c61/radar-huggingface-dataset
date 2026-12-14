# sentientsai/sentients-catalog

## Resumen

`sentientsai/sentients-catalog` no es un modelo de lenguaje, sino un catálogo de metadatos distribuido como repositorio de Hugging Face. Lo publica la organizacion `sentientsai` y su funcion es servir de indice para el plugin de Sentients en Unreal Engine: enumera cada modelo que dicho plugin puede ejecutar, con su nucleo, su tipo y su configuracion, ademas del tamano de cada fichero, su hash SHA-256, los runtimes compatibles y la procedencia, junto con los espejos que los sirven.

El contenido principal es `catalog.json`, firmado con Ed25519 mediante `catalog.json.sig`. El plugin compila en su interior las claves publicas de `keys.json` y verifica la firma antes de leer un solo byte del catalogo, lo que establece una cadena de confianza desde el binario hasta los pesos descargados. Los ficheros referenciados residen en repositorios de la misma organizacion, uno por carpeta de modelo, cada uno fijado a un commit concreto.

La relevancia de este repositorio es operativa mas que algorítmica: no contiene pesos ni arquitectura propia, sino el mecanismo de descubrimiento y verificacion que permite a un motor de videojuegos descargar e instanciar modelos de IA de forma reproducible. La version del catalogo es la 7, con creacion el 20 de noviembre de 2026 y ultima actualizacion el 22 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un catalogo JSON firmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (`catalog.json`) con firma Ed25519 (`catalog.json.sig`) y claves publicas (`keys.json`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un transformer, un MoE ni un modelo de espacio de estados, y no se ha entrenado con datos textuales. Su "arquitectura" es un esquema de datos en JSON que describe, para cada modelo listado, cuatro bloques de informacion: identidad (nucleo, tipo y configuracion), integridad (tamano y SHA-256 por fichero), ejecucion (runtimes soportados) y procedencia (origen y espejos de descarga).

El mecanismo de seguridad es la firma digital Ed25519 sobre `catalog.json`. El plugin de Unreal Engine incluye compiladas las claves publicas de `keys.json`, de modo que la verificacion ocurre en el cliente antes de cualquier lectura. Cada entrada apunta a un repositorio de la organizacion fijado a un commit, lo que garantiza reproducibilidad: una version del catalogo siempre resuelve a los mismos artefactos. No se dispone de informacion sobre el proceso de generacion del catalogo, la frecuencia de publicacion ni el numero de modelos indexados.

## Capacidades

- Descubrimiento de modelos: enumera los modelos que el plugin de Sentients para Unreal Engine puede ejecutar, con su nucleo, tipo y configuracion.
- Verificacion de integridad: proporciona SHA-256 por fichero y firma Ed25519 del catalogo completo.
- Cadena de confianza en cliente: las claves publicas viajan compiladas en el plugin, no se descargan en tiempo de ejecucion.
- Fijacion a commit: cada carpeta de modelo apunta a una revision concreta del repositorio correspondiente.
- Resolucion de espejos: incluye las URLs de los espejos que sirven cada artefacto.
- Declaracion de runtimes: indica que runtimes son compatibles con cada modelo listado.
- Versionado: el catalogo se publica con numero de version (actualmente 7).
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias.

## Casos de uso

- Distribucion de IA en videojuegos con Unreal Engine: el plugin consulta el catalogo para saber que modelos puede cargar, descarga los pesos desde el espejo indicado y verifica el SHA-256 antes de instanciarlos, lo que evita ejecutar artefactos manipulados.
- Pipeline de build reproducible: al fijar cada modelo a un commit, un estudio puede reconstruir una version concreta del juego sabiendo exactamente que revision de cada modelo se uso.
- Auditoria de cadena de suministro: un equipo de seguridad puede revisar `catalog.json`, comprobar las firmas con las claves de `keys.json` y trazar la procedencia de cada fichero sin ejecutar el motor.
- Gestion de actualizaciones en produccion: al publicarse una nueva version del catalogo (por ejemplo, de la 6 a la 7), el plugin puede comparar versiones y decidir que modelos actualizar sin tocar el codigo del juego.
- Despliegue en entornos con conectividad restringida: la lista de espejos permite configurar un mirror interno y mantener el mismo esquema de verificacion.
- Integracion en herramientas de CI: un job puede validar la firma del catalogo y la existencia de cada commit referenciado como paso previo al empaquetado del juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no procede comparar metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende de los modelos que el catalogo indexe, no del catalogo en si.
- GPU recomendadas: no disponible por la misma razon.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el consumo previsto es a traves del plugin de Sentients para Unreal Engine; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el catalogo en si es un JSON pequeno; el espacio requerido lo determinan los pesos de los modelos referenciados.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada catalogos comparables de modelos para Unreal Engine con firma Ed25519 y fijacion a commit, ni se dispone de datos de parametros, contexto o rendimiento que permitan una tabla comparativa con modelos de lenguaje.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no puede usarse para tareas de inferencia. Cualquier evaluacion de calidad linguistica o de codigo es inaplicable.
- Licencia no declarada: la model card no especifica terminos de uso, por lo que no puede confirmarse la viabilidad de uso comercial sin consultar al autor.
- Dependencia del cliente: la seguridad de la firma solo es efectiva si el plugin compila las claves correctas; una version antigua del plugin con claves obsoletas rechazara catalogos nuevos o, peor, confiara en un conjunto de claves no actualizado.
- Riesgo de rotacion de claves: no se documenta el procedimiento de rotacion ni de revocacion de las claves Ed25519.
- Ambito cerrado: el catalogo solo cubre modelos de la organizacion `sentientsai`; no es un indice general de Hugging Face.
- Cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Fechas de creacion y actualizacion en noviembre de 2026: conviene verificar que el repositorio sigue mantenido y que la version 7 es la vigente.
- Sin informacion sobre sesgos, alucinacion o limitaciones de contexto e idioma, porque esas categorias no aplican al artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sentientsai/sentients-catalog
- Organizacion en Hugging Face: https://huggingface.co/sentientsai
- Ficheros citados en la model card: `catalog.json`, `catalog.json.sig`, `keys.json` (dentro del propio repositorio)
- Documentacion del plugin de Sentients para Unreal Engine: no disponible
- Paper, blog o demo: no disponible
