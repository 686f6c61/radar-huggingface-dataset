# south-estonian-nlp/south-estonian-giellalt

## Resumen

`South-estonian-giellalt` es un paquete de herramientas lingüísticas del ecosistema GiellaLT para el estonio meridional, publicado por el usuario `south-estonian-nlp`. No es un modelo neuronal de lenguaje: son analizadores morfológicos, generadores de formas, separadores silábicos, correctores ortográficos y correctores gramaticales construidos con tecnología HFST (transductores de estados finitos) y VISL CG-3, empaquetados en el formato `.hfstol`/`.zhfst`/`.zcheck` que consume la infraestructura de Divvun y GiellaLT. Cubre tres variedades: võro (`vro`), seto y mulgi.

El paquete resuelve tareas de procesamiento lingüístico de bajo nivel para variedades del estonio meridional que carecen de herramientas estándar consolidadas: lematización y análisis gramatical, generación de paradigmas, división en sílabas y compuestos, detección de errores ortográficos y comprobación de reglas gramaticales (concordancia verbo-sujeto, formas tras `ei`, casos tras numerales o `ilma`, terminaciones `-nud`/`-tud` de influencia estonia, palabras repetidas y espaciado). Es relevante porque las variedades meridionales del estonio son lenguas minoritarias con recursos escasos y porque el propio autor declara que está construido con ayuda de modelos de lenguaje y sin revisión de hablantes nativos.

El repositorio pesa 1,3 GB, está bajo licencia GPL-3.0 y tiene 0 descargas y 0 likes en el momento de la consulta. No declara pipeline estándar de Hugging Face (`pipeline: no disponible`), ya que su consumo se hace con `hfst-optimized-lookup` y `divvun-checker`, no con librerías de inferencia neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductores de estados finitos (HFST, `.hfstol`), correctores en formato Zhfst/Zcheck y reglas de desambiguación VISL CG-3 |
| Parametros totales | no disponible (no es un modelo neuronal; no procede) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un autómata de estados finitos) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | vro (võro), et (estoniano, en mensajes de error y fuentes); también seto y mulgi como variedades en los directorios `giella/seto/` y `giella/mulgi/` |
| Licencia | GPL-3.0 |
| Formato de pesos | `.hfstol` (analizadores, generadores, separadores), `.zhfst` (corrector ortográfico), `.zcheck` (corrector gramatical y ortográfico); parches en `source/` |

## Arquitectura y entrenamiento

El paquete no se entrena con descenso de gradiente: se compone de léxicos y reglas morfológicas compiladas con HFST en transductores de estados finitos optimizados (`.hfstol`). La estructura de cada directorio de variedad (`giella/vro/`, `giella/seto/`, `giella/mulgi/`) contiene los mismos artefactos: `analyser-gt-norm.hfstol` (análisis morfológico normativo), `analyser-gt-desc.hfstol` (análisis descriptivo, que acepta más grafías), `generator-gt-norm.hfstol` (generación de formas a partir de lema y etiquetas) y `hyphenator-gt-desc.hfstol` (división silábica y de compuestos). Los correctores ortográficos se distribuyen como `vro.zhfst`, `seto.zhfst` y `mulgi.zhfst`, y los correctores gramaticales como `vro.zcheck`, `seto.zcheck` y `mulgi.zcheck`.

El conocimiento lingüístico proviene de los repositorios públicos de GiellaLT: `giellalt/lang-vro` (base del võro, sobre la que se aplica `vro.patch`) y `giellalt/template-lang-und` (base para seto y mulgi con `seto.patch` y `mulgi.patch`). La compilación requiere `giella-core`, `shared-mul`, `shared-smi`, HFST, VISL CG-3, `divvun-gramcheck`, ICU y GNU make 4. Los analizadores aceptan además palabras de los diccionarios del South Estonian WordNet; para 1.192 de esas palabras la flexión se infirió por analogía con palabras similares. El autor advierte explícitamente de que el contenido se construyó con ayuda de modelos de lenguaje, no está revisado por hablantes y no constituye una versión oficial de GiellaLT ni una norma ortográfica. Los parches de `source/` modifican, entre otras cosas, los léxicos de reconocimiento de números, nombres, préstamos y formas flexionadas extraídas de prensa y textos publicados.

## Capacidades

- Análisis morfológico: identificación de lema y forma gramatical de una palabra (`analyser-gt-norm.hfstol` y `analyser-gt-desc.hfstol`).
- Generación de formas: producción de una forma flexionada a partir de lema y etiquetas (`generator-gt-norm.hfstol`).
- División silábica y de compuestos: marca de cortes de sílaba y de unión de compuestos (`hyphenator-gt-desc.hfstol`), con selección por peso mínimo de la respuesta.
- Corrección ortográfica: detección de palabras mal escritas y sugerencias (`*.zhfst`), con cobertura ampliada desde la versión v3.7.0.
- Corrección gramatical y de puntuación: reglas para concordancia verbo-sujeto, forma verbal incorrecta tras `ei`, caso incorrecto tras numeral o tras `ilma`, terminaciones estonianas `-nud` y `-tud`, palabras repetidas y espaciado incorrecto (`*.zcheck`).
- Modos de comprobación seleccionables con `-n`: por ejemplo `vrogram` (gramática y ortografía, por defecto), `vrogram-nospell` (solo gramática y puntuación) y `vrospell` (solo ortografía); nombres análogos con prefijo `seto` y `mulgi`.
- Mensajes de error en tres idiomas: võro, estonio e inglés.
- Reconocimiento de nombres propios: una palabra capitalizada desconocida en mitad de frase se trata como nombre y no se marca como error.
- Etiqueta `+X` en `analyser-gt-desc` para palabras de las que solo se conoce la forma y no el análisis completo.
- No incluye capacidades de generación de texto, razonamiento, visión, audio, tool calling ni comportamiento de agente: es una colección de autómatas deterministas.

## Casos de uso

- Corrección ortográfica en editores y procesadores de texto: integrar `vro.zhfst`, `seto.zhfst` o `mulgi.zhfst` en el motor de correctores de Divvun para marcar errores y proponer alternativas en textos escritos en estas variedades, con tasas de falsos positivos medidas de 3,3 % a 4,3 % de palabras marcadas como mal escritas en artículos de prensa.
- Corrección gramatical en herramientas de escritura: usar `divvun-checker` con `*.zcheck` en un comprobador de estilo para señalar, por ejemplo, concordancias verbo-sujeto incorrectas o terminaciones `-nud`/`-tud` de influencia estonia; útil en redacción de prensa y materiales didácticos.
- Segmentación silábica para composición tipográfica: emplear `hyphenator-gt-desc.hfstol` para insertar guiones de corte en textos impresos o en maquetación web con `hyphens`, donde el separador reconoce además uniones de compuestos como `kee-le#op-põ#prog-ramm`.
- Lematización y búsqueda en corpus: usar `analyser-gt-norm.hfstol` o `analyser-gt-desc.hfstol` para indexar corpus históricos o de prensa en võro, seto o mulgi por lema en lugar de por forma superficial, con vocabularios que reconocen entre el 85,0 % y el 90,4 % de palabras de artículos de prensa en modo `norm` y entre el 93,6 % y el 95,9 % en modo `desc`.
- Generación de ejercicios y material didáctico: a partir de un lema y etiquetas gramaticales, `generator-gt-norm.hfstol` produye paradigmas completos para fichas de conjugación y ejercicios de rellenado de huecos en la enseñanza del võro, el seto o el mulgi.
- Normalización de texto en pipelines de PLN: analizar las formas de un corpus y normalizar variantes con `analyser-gt-desc` antes de tareas posteriores, como construcción de léxicos o estadísticas morfológicas, aprovechando la etiqueta `+X` para aislar palabras conocidas solo por su forma.
- Investigación lingüística y documentación: obtener análisis morfológicos sistemáticos de muestras de habla de Leivu y Lutsi y de textos de variedad desconocida, ya que el propio repositorio incluye textos de esas procedencias en sus mediciones de separación silábica.
- Preliminar de verificación ortográfica en formularios o redes sociales: desplegar el `.zhfst` en un cliente que envíe cadenas al comprobador y marque avisos; el paquete declara una tasa de 1 aviso en 300 frases ordinarias correctas.

## Benchmarks y rendimiento

| Métrica | Võro | Seto | Mulgi |
|---|---:|---:|---:|
| Palabras de artículos de prensa reconocidas por `norm` | 86,3 % | 85,0 % | 90,4 % |
| Palabras de artículos de prensa reconocidas por `desc` | 95,9 % | 94,4 % | 93,6 % |
| Errores encontrados en las frases de prueba propias | 25 de 25 | 22 de 22 | 17 de 17 |
| Frases de prueba correctas no marcadas | 27 de 27 | 14 de 14 | 12 de 12 |
| Frases ordinarias marcadas | 1 de 300 | 1 de 300 | 1 de 300 |

| Ortografía (v3.6.2 frente a versión actual) | Võro | Seto | Mulgi |
|---|---:|---:|---:|
| Palabras marcadas como mal escritas, v3.6.2 | 8,6 % | 16,1 % | 11,6 % |
| Palabras marcadas como mal escritas, actual | 3,3 % | 3,3 % | 4,3 % |
| Erratas de una letra detectadas, v3.6.2 | 89,4 % | 79,0 % | 86,1 % |
| Erratas de una letra detectadas, actual | 88,6 % | 84,8 % | 87,4 % |

| Separación silábica (v3.8.0 frente a versión actual) | Võro | Seto | Mulgi | Todas las palabras |
|---|---:|---:|---:|---:|
| Palabras evaluadas | 1.444 | 70 | 183 | 5.966 |
| Cortes marcados encontrados, v3.8.0 | 82,5 % | 92,9 % | 88,0 % | 83,4 % |
| Cortes marcados encontrados, actual | 95,8 % | 97,1 % | 91,3 % | 93,0 % |

Notas metodológicas aportadas por el autor: el reconocimiento se midió sobre 40 artículos de prensa por variedad (entre 10.000 y 13.000 palabras) no usados para la recopilación de vocabulario; las frases de prueba de errores fueron redactadas por el propio autor y muestran que las reglas funcionan, no cuántos errores reales detectan; las frases ordinarias son traducciones FLORES+ generadas por modelos de lenguaje y comprobadas sin ortografía. Para separación silábica, las palabras con guiones blandos provienen de textos publicados que también se usaron para crear reglas y unas 170 palabras compuestas están listadas directamente, por lo que se espera un resultado inferior en palabras nuevas; antes de listar esas compuestas, las reglas resolvían el 51 % de los errores reservados para validación. La categoría "todas las palabras" incluye fuentes de Leivu, Lutsi y textos de variedad desconocida con algo de estonio, ruso e inglés.

## Requisitos de hardware

- No se requiere GPU: los transductores HFST y los correctores se ejecutan en CPU.
- El repositorio completo ocupa 1,3 GB; el despliegue principal es disco y memoria RAM suficiente para cargar el transductor o el corrector en uso (referencia orientativa: varios cientos de MB por transductor; el dato exacto por fichero no está disponible).
- Dependencias de software: HFST (`hfst-optimized-lookup`) para analizadores, generadores y separadores; `divvun-checker` del paquete `divvun-gramcheck` para los `.zcheck`.
- Distribución de `divvun-gramcheck`: disponible en Linux mediante la infraestructura de empaquetado del repositorio de Apertium; en macOS compilado desde fuentes.
- Compilación desde fuentes: HFST, VISL CG-3, `divvun-gramcheck`, ICU y GNU make 4, más los repositorios `giella-core` (commit `4b83ec318090`), `shared-mul` (`d45f082f9e8c`), `shared-smi` (`27e330060eb3`), `giellalt/lang-vro` (`02e81a81c001`) y `giellalt/template-lang-und` (`0abbb753346a`).
- Latencia y throughput: no disponibles en la información proporcionada; al ser autómatas de estados finitos, la latencia típica es de milisegundos por palabra, pero no se publica una medición.
- Opciones de despliegue: `hfst-optimized-lookup`, `divvun-checker`, y empaquetado como corrector Zhfst/Zcheck para la infraestructura de Divvun; no aplica vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Herramienta | Variedades | Formalismo | Licencia | Disponibilidad |
|---|---|---|---|---|
| south-estonian-giellalt (este paquete) | võro, seto, mulgi | HFST + VISL CG-3 + Zhfst/Zcheck | GPL-3.0 | Hugging Face, 0 descargas |
| `giellalt/lang-vro` | võro | HFST + VISL CG（GiellaLT oficial） | Licencia de GiellaLT (no verificada aquí) | GitHub `giellalt/lang-vro` |
| `giellalt/template-lang-und` | plantilla genérica | HFST + VISL CG | Licencia de GiellaLT (no verificada aquí) | GitHub `giellalt/template-lang-und` |
| `giella-core` / `shared-mul` / `shared-smi` | recursos compartidos | HFST, código y scripts | Licencias de GiellaLT (no verificadas aquí) | GitHub `giellalt/*` |
| Herramientas de estonio estándar (`et`) | estonio | no disponible en la búsqueda | no disponible | no disponible en la búsqueda |
| Modelos neuronales multilingües para generación | multilingües | transformer | variable | no comparables en esta tarea |

La comparación relevante es con las propias bases de las que deriva el paquete: `giellalt/lang-vro` para võro y `template-lang-und` para seto y mulgi. Este repositorio añade parches propios (reconocimiento de vocabulario de prensa, reglas gramaticales y separación de compuestos), pero no está ratificado como versión oficial de GiellaLT. Las herramientas disponibles para estonio estándar no se han podido identificar en los resultados de búsqueda proporcionados, por lo que la comparativa con ellas queda como no disponible.

## Limitaciones y advertencias

- Estado experimental: el autor declara que las herramientas se construyeron con ayuda de modelos de lenguaje y que los hablantes no las han revisado; no son versiones oficiales de GiellaLT ni una norma ortográfica.
- Las métricas de errores gramaticales provienen de frases de prueba escritas por el propio autor durante la elaboración de las reglas, por lo que no indican la tasa de detección en errores reales.
- Las métricas de separación silábica se evaluaron sobre textos usados para construir las reglas y con unas 170 palabras compuestas listadas directamente; se espera un rendimiento inferior en palabras no vistas.
- Los compuestos con partes fuera de las listas se dividen únicamente con reglas silábicas generales, lo que puede dar cortes incorrectos.
- El analizador acepta palabras del South Estonian WordNet en las que la flexión de 1.192 vocablos se dedujo por analogía; algunas de sus formas son erróneas.
- Una palabra capitalizada desconocida en mitad de frase se trata como nombre propio, de modo que las erratas en esa posición no se notifican.
- La categoría "todas las palabras" de las pruebas de separación incluye fuentes de Leivu, Lutsi y textos de variedad desconocida con estonio, ruso e inglés, lo que sesga esa métrica global.
- Licencia GPL-3.0: cualquier uso en producción que distribuya el paquete o trabajos derivados obliga a cumplir las condiciones copyleft; conviene revisar la compatibilidad con el producto antes de integrarlo.
- No hay evidencia de soporte de idiomas distintos de võro, seto y mulgi; los mensajes de error están en võro, estonio e inglés.
- No existen benchmarks neuronales (MMLU, HumanEval, GSM8K) porque el paquete no es un modelo de lenguaje generativo; los datos disponibles son las métricas internas de reconocimiento, corrección y separación del propio repositorio.
- Riesgo de alucinación no aplicable: al ser reglas deterministas, los errores son de cobertura o de análisis incorrecto, no invenciones de texto.

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-giellalt
- Dataset South Estonian WordNet: https://huggingface.co/datasets/south-estonian-nlp/south-estonian-wordnet
- Repositorio base del võro: https://github.com/giellalt/lang-vro
- Plantilla de lenguas de GiellaLT: https://github.com/giellalt/template-lang-und
- Núcleo de GiellaLT: https://github.com/giellalt/giella-core
- Recursos compartidos: https://github.com/giellalt/shared-mul y https://github.com/giellalt/shared-smi
- Documentación de HFST: https://hfst.github.io/
- Instalación de Apertium (paquete `divvun-gramcheck`): https://wiki.apertium.org/wiki/Install_Apertium_core_using_packaging
