# sasakiy84/bibform-lite

## Resumen

Bibform Lite v2.2 es un modelo compacto de extraccion de informacion bibliografica desarrollado por el usuario independiente sasakiy84. Su funcion es analizar citas y notas bibliograficas en japones e ingles para identificar titulo, ano de publicacion, fuente, personas u organizaciones, nombre y apellido, y el rol de cada contribuyente (autor, editor, traductor). A partir de esos campos extraidos, el modelo permite generar entradas BibLaTeX, lo que lo convierte en una herramienta practica para flujos de gestion bibliografica automatizados.

La relevancia del modelo reside en su tamano: el conjunto completo pesa menos de 10 MB (9,97 MB en la version Python y 9,92 MB en la version ONNX), lo que permite ejecutarlo en CPU local e incluso en el navegador con WASM. Es un modelo de 24 capas y anchura 228 que procesa la entrada como bytes UTF-8, una decision de diseno que le permite manejar texto sin depender de un vocabulario tokenizado convencional.

La version 2.2 amplia el entrenamiento con notas bibliograficas que presentan campos ausentes, reordenados, pegados desde tablas o con saltos de linea, mejorando de forma notable la extraccion exacta en ese tipo de entradas respecto a la version 2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 24 capas y anchura 228, procesamiento de entrada como bytes UTF-8, con modulo auxiliar para limites de entidades y campos |
| Parametros totales | no disponible (peso del modelo: 9,97 MB en Python, 9,92 MB en ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 (parte propia); licencias de software externo en NOTICE |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es una red de 24 capas con anchura 228 que trata la entrada como una secuencia de bytes UTF-8, en lugar de usar un tokenizador subword clasico. Esta eleccion permite manejar directamente caracteres japoneses e ingleses y conservar posiciones exactas en el texto original. Segun la model card, se incluye un pequeno modulo auxiliar que ajusta los limites de personas u organizaciones, editoriales y fuentes, asi como los rangos de campos partidos por saltos de linea. La version Lite tiene una configuracion y un metodo de entrenamiento elegidos de forma independiente al modelo Bibform completo (40,71 MB en Python).

El entrenamiento se realizo sobre bibformDatasetTrial v2.1, construido a partir de datos bibliograficos de Crossref, DataCite, JaLC, la Biblioteca Nacional de la Dieta de Japon y editoriales y sociedades academicas. Se generaron citas en 32 formatos y se alinearon los campos originales con sus posiciones de visualizacion para crear etiquetas de rango y rol. Para v2.2 se anadieron notas bibliograficas con campos ausentes y reordenados, lineas etiquetadas, tabulaciones, multiples separadores y saltos de linea tipicos de texto pegado desde PDF. La separacion entre entrenamiento, desarrollo y prueba se hizo por grupos de obras (versiones y capitulos relacionados agrupados) para evitar filtraciones.

## Capacidades

- Extraccion de campos bibliograficos: titulo, ano de publicacion, fuente de publicacion, editorial, personas u organizaciones.
- Identificacion de contribuyentes y roles: autor, editor, traductor, con descomposicion en nombre y apellido.
- Manejo de notas bibliograficas con campos ausentes o reordenados, lineas etiquetadas y multiples separadores.
- Procesamiento de texto pegado desde tablas o PDF, incluyendo saltos de linea dentro de un campo.
- Inferencia de tipo de recurso BibLaTeX entre article, book, collection, incollection, inproceedings, misc, online, proceedings y thesis.
- Generacion de entradas BibLaTeX a partir de los campos extraidos.
- Soporte bilingue japones-ingles.
- Ejecucion local en CPU y en navegador mediante ONNX Runtime y WASM.
- Salida estructurada en JSON con rangos de caracteres (start/end en puntos de codigo Unicode) para cada campo.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Gestion bibliografica personal: procesar lotes de citas en JSONL y generar un fichero .bib listo para importar en Zotero, JabRef o LaTeX, aprovechando la exportacion BibLaTeX incluida.
- Migracion de bibliografias: convertir listas de referencias en formatos heterogeneos (32 formatos soportados) a BibLaTeX de forma automatizada en CPU, sin depender de servicios en la nube.
- Limpieza de notas tomadas a mano: extraer campos de apuntes bibliograficos desordenados o incompletos, un escenario para el que v2.2 alcanza un 92,36% de coincidencia exacta en el conjunto de evaluacion.
- Integracion en pipelines de publicacion cientifica: incorporar la extraccion como paso previo a la validacion de referencias en flujos de revision editorial, con la ventaja de que el modelo es pequeno y desplegable en el mismo servidor.
- Procesamiento en el navegador con privacidad: usar la version ONNX/WASM para analizar citas localmente en el cliente, sin enviar texto a servidores externos, util en herramientas web de gestion de referencias.
- Extraccion de metadatos desde texto pegado de PDF: recuperar campos partidos por saltos de linea o tabulaciones, un caso contemplado explicitamente en el entrenamiento de v2.2.
- Herramientas de escritorio o plugins ligeros: empaquetar el modelo (menos de 10 MB) dentro de aplicaciones de escritorio o extensiones donde el espacio y la latencia en CPU son criticos.

## Benchmarks y rendimiento

Evaluacion en CPU sobre el conjunto final, con grupos de obras separados del entrenamiento (2.920 grupos):

| Metrica | v2.1 | v2.2 |
|---|---:|---:|
| Coincidencia exacta de extraccion, 32 formatos | 93,15% | 94,41% (39.416 / 41.749) |
| Tipo de recurso correcto, 32 formatos | 98,35% | 98,21% (41.001 / 41.749) |
| Coincidencia exacta incluyendo tipo, 32 formatos | 92,17% | 93,37% (38.979 / 41.749) |
| Coincidencia exacta en notas bibliograficas | 4,43% | 92,36% (10.439 / 11.302) |

Ademas, en una comprobacion separada, los 51 casos de nombres con punto medio japones coincidieron todos. En la comparacion entre la version Python y la ONNX (CPU y WASM en Node.js), 318 casos coincidieron en rangos de extraccion, nombre y apellido, roles y orden de candidatos de tipo de recurso. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para inferencia en CPU. El conjunto pesa menos de 10 MB.
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto, ya que el objetivo es ejecucion local en CPU.
- Opciones de despliegue: Python (con requirements propios), ONNX Runtime en CPU, Node.js con WASM para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma numerica; la model card solo indica que se ejecuta en CPU y en el navegador, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Bibform Lite v2.2 | <10 MB (9,97 MB Python; 9,92 MB ONNX) | no disponible | Apache 2.0 | Extraccion bibliografica ja/en |
| Bibform (completo, mismo autor) | 40,71 MB Python; 42,97 MB ONNX | no disponible | Apache 2.0 | Extraccion bibliografica ja/en |
| Otros extractores bibliograficos | no disponible | no disponible | no disponible | no disponible |

La comparativa disponible se limita al modelo Bibform completo del mismo autor, que es mas grande y esta orientado a la misma tarea; la model card no ofrece una comparacion de rendimiento entre ambos. No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de notas bibliograficas se realizo con ejemplos derivados de bibliografias originales; la precision en formatos desconocidos, errores OCR o notas escritas por usuarios reales queda fuera del alcance de la tabla.
- Cuando hay pocas pistas en el texto, el modelo puede equivocarse en el tipo de recurso o en el rol de los contribuyentes.
- Si la puntuacion principal del tipo de recurso no alcanza 0,90, el campo resource_type.biblatex.selected se devuelve como null y requiere seleccion manual o paso de --type en el script de conversion.
- Solo soporta japones e ingles; no se documenta cobertura de otros idiomas.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso; es un extractor de campos, no un modelo generativo general.
- La licencia Apache 2.0 cubre la parte propia; el software externo incluido se rige por las licencias indicadas en NOTICE, que deben revisarse antes de su redistribucion.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo de extraccion con salida estructurada, el riesgo principal es la asignacion incorrecta de campos o roles, no la generacion libre de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sasakiy84/bibform-lite
- Modelo Bibform completo: https://huggingface.co/sasakiy84/bibform
- Demo publica: https://sasakiy84-bibform-demo.static.hf.space/
- Licencia: https://huggingface.co/sasakiy84/bibform-lite/blob/main/LICENSE
- NOTICE: https://huggingface.co/sasakiy84/bibform-lite/blob/main/NOTICE.md
- Documentacion de la implementacion web: web-src/README.md dentro del repositorio
