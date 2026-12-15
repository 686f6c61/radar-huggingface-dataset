# veripazari/turkish-humanify

## Resumen

`veripazari/turkish-humanify` no es un modelo de lenguaje en sentido estricto: es un paquete de habilidades (skill) y plugin para Claude Code que reescribe texto en turco generado por IA para que suene escrito por una persona. Lo desarrolla originalmente `durmazoguzhan` y lo archiva y traduce al turco la plataforma VeriPazarı, según indica la propia model card. El repositorio de Hugging Face tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta.

El problema que aborda es la "robotización" del turco producido por LLM: texto gramaticalmente correcto pero con estructura sintáctica calcada del inglés, con conectores como `ve` usados donde correspondería un gerundio y con frases encorsetadas en una banda uniforme de 18 a 25 palabras. La propuesta no es sustituir palabras, sino reconstruir la arquitectura de la oración en tres capas (kurgu, cümle y yüzey), con siete archivos de referencia que se leen en tiempo de ejecución.

Es relevante ahora porque el ajuste estilístico de texto generado en lenguas distintas del inglés es un nicho poco cubierto y porque el paquete se distribuye como plugin de Claude Code y mediante Skills CLI, lo que permite integrarlo en flujos de trabajo de edición sin entrenar ni desplegar ningún modelo propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo neuronal; es un paquete de instrucciones y referencias para Claude / Claude Code) |
| Parámetros totales | No disponible (0,0 GB de tamaño de repositorio) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo Claude que ejecute la habilidad) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | No disponible (no contiene pesos; contiene archivos Markdown de instrucciones y referencias) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal que describir. El componente principal es `skills/turkish-humanify/SKILL.md`, descrito en la model card como un enrutador simple, complementado por siete archivos de referencia que se cargan en el momento de uso. La decisión de diseño explícita es que los pares antes/después procesados funcionan como la propia instrucción, y que un resumen memorizado de esos pares no produce el mismo resultado.

El flujo tiene dos modos: reparación (cuando se aporta texto, con fidelidad bloqueada y prohibición de añadir contenido) y escritura (cuando se aporta un resumen, en cuyo caso las decisiones de kurgu se toman en turco antes de la primera frase, para evitar que un borrador concebido en estructura inglesa conserve ese esqueleto). Después se ajusta un "registro y voz" y se aplican tres capas: capa 1 de kurgu, capa 2 de oración y capa 3 de superficie, con una comprobación de fidelidad al final que devuelve el texto a la capa 1 si una intervención no aporta ganancia.

La capa 2 concentra el grueso del trabajo con catorce reglas. Dos de ellas, la dirección de ramificación y el sistema de gerundios, son las que la model card identifica como responsables de la mayor parte de la sensación de "turco fabricado por máquina". El ejemplo incluido muestra cuatro cambios en tres frases: sustitución de `ve` por coma, división de una oración larga, uso de la partícula `ise` en lugar de la estructura inglesa de contraste y eliminación del sufijo `-DIr` en presente.

## Capacidades

- Reescritura de texto en turco para eliminar marcas estilísticas de generación automática.
- Modo reparación: transforma un texto existente manteniendo la fidelidad y sin añadir información nueva.
- Modo escritura: genera texto nuevo a partir de un resumen, tomando las decisiones estructurales en turco desde el inicio.
- Ajuste de registro y voz del texto resultante.
- Aplicación de reglas sintácticas específicas del turco: dirección de ramificación de modificadores, sistema de gerundios, longitud de oración, uso de conectores y sufijos.
- Activación automática a partir de su propia descripción, tanto en turco como en inglés.
- Distribución como plugin de Claude Code, mediante Skills CLI o por copia manual del directorio de la habilidad.
- Salida limitada al texto resultante, sin frases de introducción, informes ni recuento de palabras; solo explica los cambios si se le pregunta.
- No dispone de tool calling, visión, audio, modo de razonamiento ni capacidades de agente propias más allá de las del modelo Claude anfitrión.

## Casos de uso

- Edición de artículos de blog y documentación técnica: el modo reparación reescribe entradas generadas con asistencia de IA manteniendo el contenido y corrigiendo la sintaxis calcada del inglés, que es el defecto más visible para un lector nativo.
- Localización de contenido corporativo al turco: cuando un texto se redacta primero en inglés y luego se traduce, la habilidad reconstruye la estructura oracional en lugar de limitarse a sustituir vocabulario, evitando el esqueleto inglés residual.
- Redacción de boletines y comunicaciones internas: el modo escritura permite partir de un resumen breve y obtener un texto con decisiones de kurgu tomadas en turco desde la primera frase.
- Preparación de publicaciones en redes sociales: la capa de superficie y el ajuste de registro permiten adaptar el tono de un mismo contenido a distintos canales sin reescribirlo manualmente.
- Revisión editorial en medios digitales: el control de fidelidad al final del flujo evita que la reescritura introduzca afirmaciones que no estaban en el original, algo crítico en contenido informativo.
- Integración en flujos de trabajo con Claude Code: al instalarse como plugin, puede invocarse dentro de un pipeline de edición de repositorios de documentación o de ficheros Markdown sin salir del entorno de desarrollo.
- Normalización de textos para evaluación o publicación académica: útil cuando se quiere reducir la variabilidad estilística de textos asistidos por IA antes de publicarlos o compararlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye ejemplos cualitativos de pares antes/después (`evals/input/technical-3.md` frente a `evals/output/v11/technical-3.md`), sin métricas cuantitativas ni comparaciones con otras herramientas.

## Requisitos de hardware

- No requiere GPU: el repositorio no contiene pesos (0,0 GB) y toda la ejecución la realiza el modelo Claude anfitrión.
- El coste de inferencia es el de la sesión de Claude o Claude Code en la que se ejecuta la habilidad.
- No cabe plantear cuantizaciones ni opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, porque no hay modelo que servir.
- La instalación se realiza con `/plugin marketplace add durmazoguzhan/turkish-humanify` y `/plugin install turkish-humanify@durmazoguzhan`, con `npx skills add durmazoguzhan/turkish-humanify --skill turkish-humanify`, o copiando `skills/turkish-humanify` en `~/.claude/skills/`.
- Latencia y throughput: no disponibles; dependen del modelo Claude subyacente y de la longitud del texto.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otras herramientas de "humanización" de texto en turco ni métricas que permitan una comparación cuantitativa. Como referencia estructural, la alternativa más directa sería la edición manual o el uso de prompts ad hoc en un LLM, pero no se dispone de datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Solo cubre turco; no hay soporte declarado para otras lenguas.
- No es un modelo: depende por completo de un modelo Claude anfitrión y de la instalación del plugin o de la habilidad, por lo que no puede desplegarse de forma autónoma.
- El repositorio de Hugging Face no contiene artefactos de modelo (0,0 GB), cero descargas y cero likes; el código y las referencias residen en el repositorio de GitHub del autor original.
- La model card indica que la versión alojada es una traducción y archivo de documentación realizada por VeriPazarı sobre el trabajo de `durmazoguzhan`; conviene contrastar con el repositorio original para cambios y versiones.
- El propio diseño advierte de que un resumen memorizado de las reglas no reproduce el resultado: la calidad depende de que los siete archivos de referencia se lean completos en tiempo de ejecución, algo que puede degradarse si el entorno trunca el contexto.
- El modo reparación impone fidelidad bloqueada y prohíbe añadir contenido, lo que limita la capacidad de mejorar textos con información incompleta.
- Riesgo de alucinación: no evaluado en la información disponible; el control de fidelidad del flujo está pensado precisamente para mitigarlo, pero no hay métricas que lo respalden.
- Licencia MIT, permisiva para uso comercial, sin restricciones adicionales declaradas.
- No se han publicado evaluaciones cuantitativas ni revisiones independientes de la herramienta.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/turkish-humanify
- Repositorio original en GitHub: https://github.com/durmazoguzhan/turkish-humanify
- README en turco del proyecto original: https://github.com/durmazoguzhan/turkish-humanify/blob/master/README.tr.md
- Plataforma que archiva y traduce la documentación: https://veripazari.com.tr
