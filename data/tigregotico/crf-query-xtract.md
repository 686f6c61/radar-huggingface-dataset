# TigreGotico/crf-query-xtract

## Resumen

`crf-query-xtract` es un extractor multilingue de terminos de busqueda para consultas de asistentes de voz, desarrollado por TigreGotico. No es una red neuronal: es un campo aleatorio condicional (CRF) de cadena lineal entrenado por idioma que etiqueta la parte de la frase que debe enviarse a una base de conocimiento o a un motor de busqueda. Por ejemplo, ante "what is the speed of light" devuelve "speed of light", y ante una orden sin tema ("set the volume to fifty") devuelve una cadena vacia.

El modelo cubre once idiomas (ca, da, de, en, es, eu, fr, gl, it, nl, pt) y se distribuye como un fichero CRF independiente por idioma en formato `.npz` (carga sin ejecucion de codigo mediante `nupyml`) y, por compatibilidad con la version 0.2.x de la libreria, tambien en `.pkl` (pickles que si ejecutan codigo al cargarse). Su relevancia practica esta en el ambito de Open Voice OS: separar la intencion del termino de consulta es un paso previo habitual antes de resolver una pregunta contra una base de conocimiento local, y hacerlo con un CRF consume una fraccion minima de los recursos de un modelo generativo.

Al ser un modelo basado en caracteristicas lexicas y morfologicas en lugar de un transformer, no tiene parametros en el sentido habitual, no maneja contexto conversacional largo y no genera texto: su unica tarea es la clasificacion de tokens (BIO de tres etiquetas) sobre una frase. El repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF de cadena lineal (`LinearChainCRF`, libreria nupyml) con tres etiquetas: fuera, primer token del termino, token posterior |
| Parametros totales | No disponible (modelo discriminativo de caracteristicas; no se informa del numero de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa la consulta completa como secuencia de tokens mediante el tokenizador `quebra_frases`) |
| Tipos de cuantizacion | No disponible (no aplica cuantizacion; los pesos se almacenan en `.npz` con cabecera JSON o en `.pkl`) |
| Idiomas soportados | ca, da, de, en, es, eu, fr, gl, it, nl, pt (un CRF por idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.npz` (recomendado, nupyml, sin ejecucion de codigo) y `.pkl` (solo para `crf_query_xtract` 0.2.x; ejecuta codigo al cargar) |
| Biblioteca | `crf_query_xtract` |
| Pipeline | token-classification |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Cada idioma dispone de un `LinearChainCRF` implementado en la libreria nupyml, con tres etiquetas (fuera, inicio de termino y continuacion de termino), penalizacion L2 de 0,05 y optimizacion mediante L-BFGS. Tras el primer ajuste se realiza un segundo ajuste que conserva solo las caracteristicas cuyos pesos por etiqueta se dispersan mas de 0,05. El tokenizador empleado es `quebra_frases`.

Las caracteristicas de cada token son: su forma en minusculas, sus 2 y 3 primeros y ultimos caracteres, indicadores de forma y mayusculas, las palabras hasta tres posiciones a izquierda y derecha, la palabra junto con cada vecino, y marcadores de inicio y fin de frase. El entrenamiento se realizo sobre el dataset `TigreGotico/search-term-extraction`.

La evaluacion usa como conjunto gold todas las filas de las configuraciones `-test` de intents-for-eval y massive-templates, sin texto de entrenamiento tras tokenizacion y normalizacion de mayusculas. Se reportan intervalos de confianza del 95% obtenidos con 2.000 muestras bootstrap de las filas gold. El autor advierte que la version anterior de la tabla puntuaba los pickles 0.2.x sobre 1.500 filas por idioma y que ambas tablas no son comparables.

## Capacidades

- Extraccion del termino de busqueda en consultas de asistente de voz: devuelve la subcadena relevante para una busqueda o base de conocimiento.
- Rechazo de consultas sin tema: devuelve cadena vacia en ordenes sin contenido informativo que buscar.
- Clasificacion de tokens con etiquetado BIO de tres clases.
- Soporte de once idiomas: catalan, danes, aleman, ingles, espanol, euskera, frances, gallego, italiano, neerlandes y portugues.
- Integracion con Open Voice OS (etiqueta `ovos`) y flujos de comprension de consultas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto abierto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Enrutado de consultas en asistentes de voz: antes de invocar un skill o una base de conocimiento, el modelo aísla el termino de busqueda de la transcripcion, de modo que "que velocidad tiene la luz" se resuelve buscando "velocidad tiene la luz" en lugar de la frase completa.
- Busqueda local en dispositivos de bajo consumo: al ser un CRF y no una red neuronal, la inferencia es puramente aritmetica sobre caracteristicas y cabe en Raspberry Pi o en un movil sin GPU.
- Filtrado de comandos sin consulta: las ordenes de control ("sube el volumen a cincuenta") se detectan por rechazo con cadena vacia, evitando busquedas innecesarias en la base de conocimiento.
- Pipelines de procesamiento de consultas en multiples idiomas: un mismo componente cubre los once idiomas del asistente, lo que simplifica el mantenimiento frente a mantener heuristas o regex por idioma.
- Preprocesado de consultas para motores de busqueda y catalogos: se puede emplear en un microservicio HTTP que reciba la frase y devuelva el termino extraido antes de consultar un indice.
- Sistemas de registro y analitica de voz: extraer el termino permite agrupar y analizar que temas consultan los usuarios sin almacenar la transcripcion completa.
- Deteccion de intencion de busqueda en chatbots de dominio acotado: si el resultado es no vacio, se activa la rama de busqueda; si esta vacio, se deriva a la gestion de comandos.

## Benchmarks y rendimiento

Resultados sobre el conjunto gold completo (exact: coincidencia exacta sin distinguir mayusculas en filas con termino; F1: F1 de palabras distintas del resultado y del termino; rejection: proporcion de filas sin termino devueltas como cadena vacia). Intervalos de confianza del 95% entre parentesis.

| Idioma | Filas con termino | Filas sin termino | Exact | F1 | Rejection |
|---|---:|---:|---|---|---|
| ca | 1.367 | 2.930 | 0,649 (0,622-0,675) | 0,786 (0,767-0,805) | 0,861 (0,847-0,874) |
| da | 1.365 | 2.946 | 0,683 (0,660-0,708) | 0,836 (0,821-0,852) | 0,873 (0,861-0,885) |
| de | 1.362 | 2.973 | 0,653 (0,628-0,679) | 0,782 (0,762-0,803) | 0,880 (0,868-0,891) |
| en | 1.373 | 2.976 | 0,654 (0,629-0,678) | 0,798 (0,779-0,816) | 0,857 (0,845-0,870) |
| es | 1.337 | 2.977 | 0,609 (0,581-0,636) | 0,759 (0,738-0,780) | 0,844 (0,831-0,857) |
| eu | 82 | 1.301 | 0,500 (0,397-0,608) | 0,705 (0,611-0,786) | 0,988 (0,982-0,993) |
| fr | 1.312 | 3.003 | 0,620 (0,594-0,645) | 0,777 (0,756-0,796) | 0,865 (0,852-0,876) |
| gl | 76 | 1.305 | 0,882 (0,803-0,948) | 0,966 (0,943-0,985) | 0,979 (0,971-0,986) |
| it | 1.359 | 2.928 | 0,639 (0,613-0,663) | 0,802 (0,784-0,820) | 0,851 (0,838-0,864) |
| nl | 1.368 | 2.957 | 0,628 (0,603-0,653) | 0,781 (0,760-0,801) | 0,859 (0,846-0,871) |
| pt | 1.363 | 2.942 | 0,623 (0,598-0,648) | 0,769 (0,751-0,789) | 0,868 (0,856-0,880) |

Diferencia frente a la version 0.2.1a7 (`sklearn_crfsuite`) reentrenada sobre las mismas filas y evaluada en el mismo gold:

| Idioma | Exact | F1 | Rejection |
|---|---|---|---|
| ca | +0,037 (+0,019 a +0,056) | +0,020 (+0,008 a +0,032) | +0,023 (+0,012 a +0,034) |
| da | +0,012 (-0,007 a +0,031) | +0,006 (-0,003 a +0,016) | +0,014 (+0,004 a +0,023) |
| de | +0,037 (+0,018 a +0,058) | +0,016 (+0,005 a +0,027) | +0,028 (+0,018 a +0,038) |
| en | +0,022 (+0,002 a +0,042) | +0,018 (+0,006 a +0,029) | +0,029 (+0,018 a +0,040) |
| es | +0,026 (+0,005 a +0,048) | +0,007 (-0,007 a +0,020) | +0,021 (+0,010 a +0,033) |
| eu | +0,024 (+0,000 a +0,063) | -0,008 (-0,038 a +0,012) | +0,011 (+0,005 a +0,019) |
| fr | +0,011 (-0,007 a +0,030) | +0,004 (-0,007 a +0,017) | +0,012 (+0,002 a +0,022) |
| gl | +0,066 (+0,000 a +0,139) | +0,023 (+0,002 a +0,049) | +0,015 (+0,007 a +0,023) |
| it | +0,027 (+0,007 a +0,048) | +0,017 (+0,005 a +0,029) | +0,023 (+0,012 a +0,034) |
| nl | +0,024 (+0,006 a +0,043) | +0,005 (-0,005 a +0,016) | -0,003 (-0,012 a +0,007) |
| pt | +0,040 (+0,020 a +0,060) | +0,027 (+0,015 a +0,040) | +0,029 (+0,018 a +0,040) |

Notas de comparacion del autor: la version antigua uso `quebra_frases` 0.3.7 y la nueva 0.3.8a11; con 0.3.8a11 en ambos, `ca` cambia en 51 filas y `en` y `fr` en una fila cada uno, siendo la diferencia de exact de `ca` de +0,038. Fuera de `eu` y `gl`, la mayoria de las filas con termino son de MASSIVE, que son mas dificiles: el exact es de 0,59 a 0,67 en ellas y de 0,86 a 0,96 en las filas de intents-for-eval. El fichero `train/results.json` del repositorio del paquete contiene ambos tipos de intervalo, la ejecucion con un unico tokenizador (`retrained_same_tokenizer`) y las puntuaciones de los pickles publicados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no emplear GPU, el modelo reside en memoria RAM. El repositorio ocupa 0,0 GB, por lo que la huella se mide en kilobytes por idioma.
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier CPU, incluidos dispositivos embebidos como Raspberry Pi o moviles.
- Opciones de despliegue: libreria `crf_query_xtract` (instalacion con `uv pip install --prerelease=allow crf_query_xtract`) y carga de `.npz` mediante `nupyml.load`, que no ejecuta codigo del fichero. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un CRF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| crf-query-xtract | CRF lineal por idioma | No disponible | No disponible | 11 | Apache-2.0 | Exact 0,50-0,88 segun idioma (tabla superior) |
| crf-query-xtract 0.2.1a7 (`sklearn_crfsuite`) | CRF lineal por idioma | No disponible | No disponible | 11 | Apache-2.0 | Inferior en la mayoria de idiomas (tabla de diferencias) |
| NER generico multilingue (p. ej. XLM-R) | Transformer token-classification | Millones de parametros | 512 tokens tipicamente | Decenas | Variable segun checkpoint | No evaluado en esta tarea en la informacion disponible |
| Modelos de extraccion de palabras clave basados en LLM | Generativo | Miles de millones | Muy largo | Muchos | Variable | No evaluado en esta tarea en la informacion disponible |

La unica comparativa directa con datos publicados es frente a la version 0.2.1a7 del propio modelo, que el autor incluye en la model card. No hay datos comparativos con transformers ni con extractores generativos en la informacion disponible.

## Limitaciones y advertencias

- Los ficheros `.pkl` ejecutan codigo al cargarse: el autor indica explicitamente cargarlos solo si se confia en el repositorio. Para produccion se recomienda el formato `.npz` con `nupyml.load`.
- El modelo no es un transformer y no maneja contexto conversacional ni memoria de turnos: solo procesa la frase que se le entrega.
- No genera texto, no responde preguntas y no realiza razonamiento: solo etiqueta el termino de busqueda.
- Rendimiento bajo en euskera (exact 0,500 con intervalo amplio 0,397-0,608) y en gallego el intervalo tambien es amplio (0,882, 0,803-0,948) por tener pocas filas con termino (82 y 76 respectivamente).
- Los intervalos bootstrap por filas estan subestimados: filas de una misma intencion estan relacionadas, por lo que el intervalo real es mas ancho en la mayoria de casos. El autor senala que, con intervalos por intencion, la mejora de exact en `en` y la mejora de rejection en `fr` no se separan claramente de cero.
- En la comparativa con 0.2.1a7, `eu` muestra una caida de F1 de -0,008 y `nl` una caida de rejection de -0,003; no son mejoras en todas las metricas e idiomas.
- El exact en filas de MASSIVE es notablemente inferior (0,59-0,67) que en filas de intents-for-eval (0,86-0,96); esperar rendimiento variable segun la dificultad del dominio.
- Al ser Apache-2.0, el uso comercial esta permitido con las obligaciones habituales de licencia (incluir el aviso de copyright y la licencia).
- No hay datos publicados de latencia, throughput ni consumo de memoria en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TigreGotico/crf-query-xtract
- Dataset: https://huggingface.co/datasets/TigreGotico/search-term-extraction
- Libreria nupyml: https://github.com/TigreGotico/nupyml
- Repositorio del paquete (referenciado en la card para `train/results.json`): no disponible como URL explicita en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
