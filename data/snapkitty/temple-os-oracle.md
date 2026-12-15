# Snapkitty/temple-os-oracle

## Resumen

`Snapkitty/temple-os-oracle` es un repositorio publicado en Hugging Face por el usuario Snapkitty que, segun su model card, no contiene un modelo de lenguaje entrenado, sino una superposicion («overlay») de software denominada Sovereign Etymology Oracle construida sobre un fork de TempleOS llamado SNAPKITTYWEST. El componente descrito, `SovereignOracle.HC`, esta escrito en HolyC y ofrece consultas de etimologia de palabras con anotaciones propias y sellado encadenado mediante SHA-256 (estructura tipo WORM, *write once, read many*).

El proyecto se presenta como una extension filosofica de TempleOS, el sistema operativo de 64 bits escrito por Terry Davis en unas 100.000 lineas de HolyC, con ejecucion en anillo 0 y sin proteccion de memoria entre nucleo y usuario. La relevancia para la comunidad de IA open source es limitada: no hay pesos, no hay arquitectura de red neuronal, no hay tokenizador ni pipeline de inferencia declarados. Se trata, por tanto, de un artefacto de software de sistema con etiquetas de compiladores y HolyC, no de un modelo fundacional.

La ficha se redacta con la informacion disponible en la model card y en los metadatos de Hugging Face. Cualquier dato ausente se marca explicitamente como «no disponible».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; overlay de software sobre TempleOS (fork SNAPKITTYWEST) escrito en HolyC |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible |
| Licencia | CC0-1.0 |
| Formato de pesos | No disponible (no hay pesos; el codigo fuente reside en el repositorio de GitHub del autor) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de software compuesta por cinco modulos en HolyC dentro del directorio `SOVEREIGN/`: `EtymologyDB` (tabla hash de raices de palabras), `ChainWalk` (recorrido en profundidad del arbol etimologico), `AnnotationLayer` (comentario propio sobre cada nodo), `WORMSeal` (sello SHA-256 encadenado por consulta) y `ConsoleRender` (salida de terminal nativa de TempleOS). El ejemplo de consola muestra una cadena etimologica desde el ingles `governance` hasta la raiz protoindoeuropea `*kewbʰ-`, pasando por frances antiguo, latin y griego, acompanada de una anotacion sobre cibernetica y un sello con timestamp y hash.

No se proporciona informacion sobre entrenamiento: no hay corpus, numero de tokens, proceso de RLHF o DPO, ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. El proyecto no emplea redes neuronales; la «inteligencia» del oraculo proviene de una base de datos etimologica y de reglas de recorrido, no de pesos aprendidos. Tampoco se documenta el origen de los datos etimologicos ni su licencia, mas alla de la licencia CC0-1.0 del propio repositorio.

## Capacidades

- Consulta de cadenas etimologicas de palabras mediante la funcion `SovereignOracle("palabra")`.
- Recorrido en profundidad de un arbol de raices linguisticas almacenado en una tabla hash en HolyC.
- Anotaciones propias del autor sobre cada nodo de la cadena (capa `AnnotationLayer`).
- Generacion de recibos encadenados con SHA-256 por consulta, con timestamp y enlace al hash anterior (`WORMSeal`).
- Renderizado de resultados en la consola nativa de TempleOS.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues mas alla de las lenguas presentes en las cadenas etimologicas de ejemplo (ingles, frances antiguo, latin, griego y protoindoeuropeo).

## Casos de uso

- Consulta etimologica interactiva en consola: un usuario de TempleOS puede invocar `SovereignOracle("termino")` y obtener la cadena completa de raices con anotaciones, util como herramienta de estudio linguistico dentro de ese entorno.
- Auditoria de consultas con sello criptografico: el encadenamiento SHA-256 de `WORMSeal` permite registrar cada consulta con un recibo verificable, aplicable a escenarios donde se quiera demostrar que una anotacion no se ha modificado a posteriori.
- Ensenanza de linguistica historica: las cadenas de ejemplo (por ejemplo, de `governance` a `*kewbʰ-`) sirven como material didactico para ilustrar la evolucion fonetica y semantica de terminos.
- Experimentacion con HolyC y TempleOS: el codigo de `SovereignOracle.HC` puede servir como referencia para desarrolladores interesados en programar sobre el fork SNAPKITTYWEST.
- Archivado de anotaciones con trazabilidad: la estructura WORM resulta adecuada para mantener un historial append-only de comentarios sobre raices, sin posibilidad de reescritura.
- Demostracion de filosofia de sistemas: el proyecto ilustra la idea de un sistema pequeno, transparente y comprensible por una sola persona, util en debates sobre minimalismo en sistemas operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no es un modelo de lenguaje y no presenta metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni inferencia neuronal.
- GPU recomendadas: no aplica; el sistema se ejecuta sobre TempleOS, que no requiere GPU.
- Cabe en cualquier equipo capaz de ejecutar TempleOS en modo nativo o en emulador (por ejemplo, QEMU o VirtualBox); no se especifican requisitos minimos en la model card.
- Opciones de despliegue: ejecucion nativa de TempleOS con el fork SNAPKITTYWEST y la superposicion `SOVEREIGN/`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la implementacion de la tabla hash y del recorrido del arbol en HolyC, sin datos publicados.

## Comparativa con modelos similares

No disponible. No se conocen modelos de lenguaje comparables porque el artefacto no es un modelo de lenguaje. Como referencia de categoria, podria compararse con otras herramientas de consulta etimologica o con proyectos de software sobre TempleOS, pero la informacion proporcionada no incluye alternativas con datos verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona ni responde preguntas fuera del dominio etimologico implementado.
- La calidad de las cadenas etimologicas depende de la base de datos `EtymologyDB`, cuyo origen, cobertura y metodo de verificacion no se documentan.
- Las anotaciones de `AnnotationLayer` son comentarios del autor y no deben tomarse como consenso linguistico sin verificacion externa.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no existe un componente generativo; el riesgo principal es la posible inexactitud de los datos etimologicos.
- La licencia CC0-1.0 permite uso comercial y modificacion sin restricciones, pero no cubre necesariamente los datos etimologicos de terceros que pudieran estar incorporados.
- El proyecto se ejecuta sobre TempleOS, un sistema con ejecucion en anillo 0 sin proteccion de memoria; no es adecuado para entornos de produccion multiusuario ni conectados a red.
- El repositorio de Hugging Face no contiene pesos ni pipeline; su valor practico esta en el codigo fuente alojado en GitHub.
- No se dispone de documentacion sobre mantenimiento, versionado ni soporte del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/temple-os-oracle
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/temple-os-oracle
- Demo en vivo: https://snapkittywest.github.io/temple-os-oracle/
