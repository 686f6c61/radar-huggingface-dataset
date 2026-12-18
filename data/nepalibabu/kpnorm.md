# nepalibabu/kpnorm

## Resumen

`kpnorm` es un normalizador ortografico y de espaciado de palabras para nepalí (escritura devanagari), desarrollado por el usuario de Hugging Face `nepalibabu` y mantenido en el repositorio `anudeep-sh-nlp/nepali-kpnorm`. No es un modelo neuronal: es un motor basado en reglas que aplica una norma publicada concreta, la *Kalebung Prastavana* (resoluciones de Kalimpong de 2016, ed. Sanjay Bista, Upma Prakashan, 2017), y que documenta cada edición con la regla aplicada, la pagina del libro y los offsets de caracteres del texto original.

El proyecto aborda un problema tipico de lenguas de bajos recursos: la falta de una ortografia estandarizada y consistente en nepalí, especialmente en lo relativo a longitud vocalica, chandrabindu, anusvara, el plural `हरू`, el halant y el espaciado de posposiciones y secuencias verbales. Al ser determinista y trazable, resulta adecuado para pipelines de preprocesado de corpus, normalizacion de transcripciones y limpieza de texto antes de entrenar o evaluar modelos de lenguaje.

El repositorio no contiene pesos: aloja codigo Python, ficheros de reglas en YAML y las fuentes del articulo. La version actual es la 0.3.2 (beta), con 45 entradas de regla, 390 correcciones listadas, 12 patrones y 757 palabras protegidas. La evaluacion disponible es limitada: precision de 0,75 sobre las frases que modifica, medida en el conjunto usado para ajustar, sin cifra de exactitud en un conjunto reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor basado en reglas (rule-based), no neuronal; reglas declarativas en YAML |
| Parametros totales | No aplica (no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; procesa el texto frase a frase |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (`ne`), escritura devanagari |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no hay pesos; el repositorio contiene codigo, reglas y documentacion) |

## Arquitectura y entrenamiento

`kpnorm` no es una red neuronal ni un transformer: es un sistema de reescritura basado en reglas que carga un directorio de ficheros YAML y aplica transformaciones con trazabilidad completa. Cada edicion genera un evento con los campos `rule`, `page`, `action`, `before`, `after`, `word`, `start`, `end` y `original`, de modo que `sentence[start:end] == original` se cumple incluso despues de uniones y separaciones de palabras. Las acciones posibles son `apply` (texto modificado), `suggest` (se reporta sin cambiar el texto), `abstain` (las reglas entran en conflicto) y `keep` (una pista de contexto indica que la palabra es correcta); las pistas de contexto solo pueden rebajar la accion, nunca elevarla.

El catalogo de reglas cubre ortografia (formas tatsama y tadbhava, longitud vocalica, chandrabindu y anusvara, plural `हरू`, halant, con prefijos `KP-R*` y `KP-G*`), espaciado (union de posposiciones y marcadores de caso, como `सहर बाट` a `सहरबाट`, y separacion de secuencias verbales que el libro escribe separadas, como `गर्नुपर्छ` a `गर्नु पर्छ`), formas lineales de conjuntos irregulares mediante virama mas ZWNJ (desactivable con `--no-linear`) y la distincion entre repha y eyelash-ra en terminaciones verbales (`र्` + ZWJ + `य`), tomada de Rai, Sharma y Sinha (2026) y Muller (2005), bajo la regla `KP-RA`. Las reglas se transcribieron desde imagenes de pagina con ayuda de un modelo de lenguaje y han sido revisadas en parte por un linguista; falta una comprobacion independiente pagina a pagina.

El sistema incluye un guardia de idioma que devuelve sin cambios las frases que no juzga nepalí (marcadores de hindi, marathi o ingles). Las invariantes comprobadas sobre 1.159 frases de Common Voice y 6.170 frases de BIS son: el resultado es un punto fijo (una segunda pasada no cambia nada), no hay eventos `apply` en la segunda pasada, no hay eventos que dejen el texto igual y todos los offsets apuntan al texto original registrado.

## Capacidades

- Normalizacion ortografica del nepalí en devanagari segun una norma publicada, con trazabilidad de regla y pagina.
- Normalizacion de espaciado: union de posposiciones y marcadores de caso, y separacion de secuencias verbales.
- Gestion de formas lineales de conjuntos irregulares (virama y ZWNJ), configurable.
- Resolucion de `र्` + `य` como repha o eyelash-ra en terminaciones verbales.
- Modos de accion diferenciados: aplicar, sugerir, abstenerse y mantener, con pistas de contexto que solo pueden rebajar la accion.
- Deteccion de idioma para no alterar texto en hindi, marathi o ingles.
- Salida estructurada de eventos en JSONL con offsets de caracteres verificables.
- Procesado de HTML opcional (`--html`) para eliminar marcado web antes de normalizar.
- Soporte de lexico externo opcional en JSON (`--lexicon`) y de directorios de reglas alternativos (`--rules`).
- Interfaz de linea de comandos y API de Python (`Rules`, `normalize_sentence`, `normalize`, `main`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Limpieza de corpus para entrenamiento: normalizar transcripciones de Common Voice u otros corpus nepalíes antes de entrenar modelos, garantizando una ortografia consistente y registrando cada cambio con su regla y offsets para auditoria.
- Preprocesado de texto para evaluacion de modelos de lenguaje: aplicar `kpnorm` a las entradas y referencias de benchmarks en nepalí para reducir la variacion ortografica y que las metricas no penalicen diferencias de espaciado o de chandrabindu.
- Normalizacion de contenido web: con la opcion `--html`, extraer y normalizar texto de paginas antes de indexarlo en un buscador o de almacenarlo en un corpus, evitando duplicados por variantes ortograficas.
- Revision editorial asistida: generar una traza JSONL con los eventos `suggest` y `abstain` para que un editor humano revise solo los casos dudosos, gracias a que las reglas no deciden cuando no tienen evidencia suficiente.
- Estandarizacion de datos administrativos o periodisticos: unificar el espaciado de posposiciones y marcadores de caso en bases de datos de texto en nepalí, con trazabilidad completa de cada modificacion aplicada.
- Integracion en pipelines de publicacion: usar la CLI (`kpnorm input.txt --trace trace.jsonl > output.txt`) dentro de un flujo de integracion continua para validar que un documento cumple la norma de Kalimpong antes de publicarse.
- Filtrado de idioma en corpus multilingues: descartar o marcar frases en hindi, marathi o ingles gracias al guardia de idioma, que devuelve el texto sin cambios cuando no reconoce nepalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta una precision de 0,75 sobre las frases que el motor modifica, medida frente a las correcciones de un lector sobre 140 frases y en el conjunto usado para ajustar; no existe cifra de exactitud en un conjunto reservado. Se comprobaron invariantes sobre 1.159 frases de Common Voice y 6.170 frases de BIS (punto fijo, ausencia de eventos `apply` en segunda pasada, offsets validos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el motor es CPU-only y no usa GPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: instalacion via PyPI (`pip install kpnorm`), via GitHub (`pip install "git+https://github.com/anudeep-sh-nlp/nepali-kpnorm.git@v0.3.2"`), via wheel, o desde un clon con `pip install -e .`; ejecucion como CLI (`kpnorm`) o como biblioteca Python.
- Dependencias: Python 3.10 o superior y PyYAML como unica dependencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de herramientas comparables de normalizacion ortografica para nepalí, ni cifras de rendimiento de alternativas.

## Limitaciones y advertencias

- Version 0.3.2 en estado beta: las reglas se transcribieron desde imagenes de pagina con ayuda de un modelo de lenguaje y solo han sido revisadas en parte por un linguista; falta una comprobacion independiente pagina a pagina.
- Precision de 0,75 sobre las frases modificadas, medida en el conjunto de ajuste; no hay cifra en conjunto reservado. Conviene leer `docs/EVALUATION.md` antes de confiar en la salida.
- Solo cubre nepalí en devanagari; el guardia de idioma devuelve sin cambios las frases que detecta como hindi, marathi o ingles, pero puede fallar en textos mixtos o muy cortos.
- Cuando las reglas no deciden, el texto se deja tal cual; el motor no corrige errores fuera del catalogo de reglas.
- El diccionario Shabdakosh no se incluye ni es obligatorio; sin `--lexicon` se desactivan una comprobacion de chandrabindu y una sugerencia de union verbal.
- La forma lineal de conjuntos irregulares (KP-R13) esta activada por defecto y puede no ser deseable en todos los contextos; se desactiva con `--no-linear`.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; al ser software en beta, no hay garantias de idoneidad para produccion.
- Al ser determinista y basado en reglas, no genera texto ni razona; no debe confundirse con un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/nepalibabu/kpnorm
- Repositorio GitHub: https://github.com/anudeep-sh-nlp/nepali-kpnorm
- Demo Space: `kpnorm-demo` (misma cuenta de Hugging Face)
- CI: https://github.com/anudeep-sh-nlp/nepali-kpnorm/actions/workflows/ci.yml
- Documentacion de evaluacion: `docs/EVALUATION.md` (en el repositorio)
- Catalogo completo de reglas: `docs/RULE_APPENDIX.md` (en el repositorio)
- Wheel de la version 0.3.2: https://github.com/anudeep-sh-nlp/nepali-kpnorm/releases/download/v0.3.2/kpnorm-0.3.2-py3-none-any.whl
