# sengiai/research2rag

## Resumen

research2rag es una coleccion de componentes de aprendizaje automatico publicada por Sengi (usuario `sengiai` en Hugging Face) orientada al parseo de PDF cientificos con capa de texto para su uso en pipelines de retrieval-augmented generation (RAG). No es un modelo de lenguaje: es un conjunto de 83 componentes (redes neuronales, modelos de arboles potenciados con LightGBM y XGBoost, tablas de busqueda, diccionarios y ficheros de configuracion) que trabajan en CPU y resuelven tareas acotadas de extraccion de estructura documental.

El sistema convierte un PDF cientifico en parrafos enlazados a pagina, jerarquias de secciones, citas, tablas y metadatos. La arquitectura es una cadena de decisiones pequenas: una red convolucional asigna roles a las lineas, un modelo de arboles puntua si dos lineas adyacentes forman un mismo parrafo y otro modelo etiqueta la seccion resultante, combinando despues esas senales con las coordenadas del PDF. La distribucion esta versionada como `0.1.0rc4` y ocupa 23.804.124 bytes repartidos en 118 ficheros.

Es relevante porque propone una alternativa de bajo coste computacional (sin GPU) al parseo de documentos cientificos, un paso critico en la calidad de las bases vectoriales de corpora academicos. La advertencia principal es que el repositorio solo contiene pesos y tablas: el runtime completo de research2rag se distribuye por separado y no existe un pipeline de Transformers unico para la coleccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: red convolucional, ensemble de cuatro redes para asignacion de roles, modelos de arboles potenciados (LightGBM y XGBoost), tablas de busqueda, matrices de transicion y diccionarios JSON; ejecucion en CPU |
| Parametros totales | No disponible (repositorio de 83 componentes en 118 ficheros, 23.804.124 bytes; no se informa de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia de lenguaje) |
| Tipos de cuantizacion | No aplica; los predictors de arboles usan UBJ (XGBoost) y TEXT (LightGBM), y los tensores neuronales se distribuyen en NPY y NPZ |
| Idiomas soportados | No disponibles de forma explicita; incluye el detector de idioma fastText upstream y vocabularios de meses con entradas como "Março", lo que sugiere cobertura plurilingue progresiva |
| Licencia | `other`, bajo `research2rag-collection` (enlace en `LICENSE.md`) |
| Formato de pesos | XGBoost UBJ (7 ficheros), LightGBM TEXT (44 ficheros), NumPy NPY y NPZ (tensores aprendidos, matrices de transicion y splits exportados), JSON (diccionarios, coeficientes y ajustes de decodificacion), `catalog.json`, `SHA256SUMS`, `smoke-tests.json` |

## Arquitectura y entrenamiento

El modelo emplea una cadena de decisiones acopladas en lugar de una red unica. Una red convolucional asigna roles a las lineas del PDF (`Line roles`, `Header line type`, `Byline token type`); un predictor de arboles de 83 caracteristicas puntua la continuidad entre lineas adyacentes (`Paragraph continuity`); y modelos separados etiquetan secciones, detectan encabezados embebidos y resuelven la recuperacion de listas bibliograficas. Todo ello se combina con las coordenadas del PDF para localizar el pasaje. El repositorio incluye 77 predictores entrenados y cinco tablas de busqueda, ademas del detector de idioma fastText como componente upstream. Un ensemble de cuatro redes cuenta como una sola decision.

Los datos de entrenamiento del estudio principal de lectura son 1.220 articulos de ajuste y 528 de desarrollo. El ensemble de roles de linea se entreno con 1.075.136 lineas y el emparejador de parrafos con 583.159 pares adyacentes. La supervision combina XML de editorial alineado con el PDF impreso, ejemplos sinteticos, estadisticas lexicas y etiquetas revisadas por IA; el acuerdo entre revisores de IA esta documentado en la model card. Otros componentes tienen historiales y tamanos muestrales distintos, detallados en las ocho guias del repositorio (orden de lectura y secciones, autores y cabecera, referencias y campos de cita, figuras/tablas/notacion matematica, direcciones y metadatos de publicacion, declaraciones y apoyo a la investigacion, numeros de subvencion y patrocinadores, receptores y clausulas de financiacion). Se ofrecen ademas perfiles de ejecucion diferenciados: `text` (prosa y estructura), `rag` (evidencia de recuperacion y navegacion), `metadata`, `references`, `funding` y `full` (pipeline amplio), mas una utilidad autonoma de nombres de persona.

## Capacidades

- Conversion de PDF cientificos con capa de texto en parrafos enlazados a pagina.
- Reconstruccion de la jerarquia de secciones y deteccion de encabezados embebidos en una linea.
- Asignacion de orden de lectura y tipos de linea (cabecera, cuerpo, referencia).
- Extraccion de autores y datos de la cabecera del articulo, incluidas paginas adicionales de firma.
- Analisis de referencias: inicio de entradas, recuperacion de filas y listas bibliograficas, titulo citado y campos de publicacion.
- Tratamiento de figuras, tablas y notacion matematica: enlace de leyenda a grafico, llamadas a ecuaciones y a notas al pie.
- Extraccion de metadatos de publicacion: fechas, segmentos de afiliacion, fechas editoriales.
- Procesamiento de declaraciones y apoyo a la investigacion, proyectos nombrados, programas y premios.
- Extraccion de numeros de subvencion, identificadores de subvencion y organizaciones financiadoras.
- Deteccion de receptores y clausulas de financiacion.
- Deteccion de idioma mediante fastText upstream y lookup de meses con formas como "Março".
- Inferencia en CPU sin GPU, lo que permite ejecutar en entornos de bajo perfil.
- No hay soporte de generacion de texto, tool calling ni agentes: es un parser de documentos, no un asistente conversacional.

## Casos de uso

- Construccion de bases vectoriales para RAG academico: el perfil `rag` anade evidencia de recuperacion y navegacion a los parrafos, de modo que cada fragmento indexado conserva pagina, seccion y orden de lectura, lo que reduce las citas incorrectas en las respuestas generadas.
- Extraccion de metadatos bibliograficos en repositorios institucionales: los componentes de referencias y metadatos de publicacion permiten poblar registros (titulo, autores, afiliaciones, fechas) a partir de PDF ya digitalizados sin intervencion manual.
- Analisis de financiacion cientifica: los perfiles `funding` y las guias de subvenciones identifican agencias, programas, numeros de subvencion y beneficiarios, util para auditorias de financiacion en lote de corpus completos.
- Indexacion de literatura cientifica en buscadores internos: al reconstruir la jerarquia de secciones y las tablas, las busquedas pueden acotarse por seccion (metodos, resultados) en lugar de por pagina completa.
- Normalizacion de corpora para entrenamiento y evaluacion de modelos de lenguaje cientifico: el pipeline `text` produce prosa estructurada y limpia, separando prosa de ruido de cabecera y notas al pie.
- Procesamiento de bajo coste en gran volumen: al ejecutarse en CPU, puede desplegarse en maquinas sin GPU para tandas masivas de PDF, reservando la GPU para las etapas generativas del pipeline RAG.
- Extraccion de relaciones figura-leyenda y llamadas de ecuaciones: util para sistemas de indexacion multimodal que necesitan enlazar texto con objetos graficos o con ecuaciones concretas.
- Verificacion de integridad de artefactos en produccion: `SHA256SUMS`, `catalog.json` y `smoke-tests.json` permiten validar descargas y comprobar que los predictores cargan con las anchuras esperadas en LightGBM 4.7.0 y XGBoost 3.5.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones de humo (`smoke-tests.json`) que registran la anchura de cada predictor y la prediccion esperada sobre una fila de ceros en float32; esas predicciones tienen caracter meramente estructural y, segun el propio autor, carecen de significado cientifico o clinico.

## Requisitos de hardware

- Inferencia en CPU por diseno: el repositorio esta etiquetado con `cpu` y los predictores de arboles no requieren aceleracion.
- VRAM estimada para GPU: no aplica; no se distribuyen pesos neuronales en formato de checkpoint para inferencia en GPU. Los tensores neuronales (NPY y NPZ) requieren su definicion de red correspondiente y el runtime externo.
- GPU recomendadas: no disponible. El fabricante no indica aceleradores compatibles.
- Encaje en GPU de consumo: no aplica al diseno CPU-first; la ejecucion completa depende del runtime de research2rag, que se distribuye aparte.
- Opciones de despliegue: carga directa con `huggingface_hub` (`hf_hub_download` o `hf download`), `lightgbm.Booster(model_file=...)` para los 44 ficheros TEXT, `xgboost.Booster().load_model()` para los 7 ficheros UBJ y `numpy.load(path, allow_pickle=False)` para NPY y NPZ. No hay pipeline de Transformers ni integracion documentada con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponible.
- Huella en disco: 23.804.124 bytes en 118 ficheros, sin cuenta de pesos de red neuronal de gran tamano.

## Comparativa con modelos similares

| Aspecto | research2rag (sengiai) | Modelos de parsing de documentos basados en LLM o VLM | Librerias de extraccion de texto de PDF |
|---|---|---|---|
| Enfoque | Cadena de predictores especificos (CNN, LightGBM, XGBoost, tablas) | Generacion secuencial del documento por un modelo de lenguaje | Reglas y heuristica de posicion y fuente |
| Computo | CPU | GPU o CPU, coste alto por pagina | CPU |
| Salida estructurada | Parrafos, secciones, citas, tablas y metadatos con enlace a pagina | Texto o Markdown generado, con riesgo de omision | Texto plano o bloques |
| Reproducibilidad | Digests SHA-256 y comprobaciones de humo por componente | Depende del muestreo y la version del modelo | Depende de la version de la libreria |
| Licencia | `other` (`research2rag-collection`), revisar `LICENSE.md` | Variable por modelo | Variable (MIT, Apache-2.0, etc.) |
| Integracion | Requiere runtime propio no incluido | SDK estandar de inferencia | Depende de la libreria |

No se dispone en la informacion proporcionada de nombres concretos de modelos comparables con los que contrastar parametros, contexto o rendimiento, por lo que la comparativa se limita al plano arquitectonico.

## Limitaciones y advertencias

- Solo procesa PDF cientificos con capa de texto: los PDF escaneados sin OCR previo quedan fuera del alcance.
- El repositorio contiene unicamente pesos, tablas y ajustes; el parseo completo exige el runtime de research2rag, con generacion de candidatos, ordenacion de caracteristicas, normalizacion y decodificacion, que se distribuye por separado.
- No existe un pipeline de Transformers unico para la coleccion; cada fichero tiene su propio formato (UBJ, TEXT, NPY, NPZ, JSON) y los tensores neuronales requieren su definicion de red correspondiente.
- Un cambio en un umbral o en un vocabulario puede alterar la salida final aunque los pesos de los arboles sean identicos, lo que exige fijar versiones y settings en produccion.
- Decide tareas candidatas sobre cada pagina y puede no encontrar candidatos aplicables en algunas paginas o perfiles.
- Riesgo de errores de extraccion en cabeceras, referencias y financiacion poco convencionales; las etiquetas supervisadas incluyen revision por IA, cuyo acuerdo esta documentado pero no cuantificado en la model card.
- La licencia es `other` bajo terminos `research2rag-collection`; deben revisarse las condiciones de `LICENSE.md` antes de cualquier uso comercial.
- Idiomas soportados no disponibles; la cobertura linguistica depende del detector fastText upstream y de los vocabularios incluidos.
- Las pruebas de humo publicadas usan una fila de ceros y no constituyen evaluacion de calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-30: version preliminar (release candidate) sin validacion externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sengiai/research2rag
- Fichero de catalogo (referenciado en la model card): `catalog.json`
- Sumas de verificacion: `SHA256SUMS`
- Pruebas de humo: `smoke-tests.json`
- Licencia: `LICENSE.md`
- Guias citadas: `guides/01-reading-order-and-sections.md`, `guides/02-authors-and-the-paper-header.md`, `guides/03-references-and-citation-fields.md`, `guides/04-figures-tables-and-mathematical-notation.md`, `guides/05-addresses-and-publication-metadata.md`, `guides/06-statements-and-research-support.md`, `guides/07-grant-numbers-and-sponsors.md`, `guides/08-recipients-and-funding-clauses.md`
- Paper, blog o demo: no disponible
