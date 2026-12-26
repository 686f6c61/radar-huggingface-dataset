# south-estonian-nlp/south-estonian-giellalt

## Resumen

South-estonian-giellalt es un paquete de herramientas morfológicas construido sobre la infraestructura GiellaLT y publicado por el usuario south-estonian-nlp. No es un modelo de lenguaje neuronal, sino un conjunto de analizadores, generadores, separadores silábicos, correctores ortográficos y correctores gramaticales para tres variedades del estonio meridional: võro (vro), seto y mulgi. Los archivos se distribuyen en formato HFST (`.hfstol`), ZHST (`.zhfst`) y ZCheck (`.zcheck`), y cubren tanto el reconocimiento morfológico como la detección de errores gramaticales y ortográficos.

El repositorio ocupa 0,8 GB e incluye carpetas independientes para cada variedad (`giella/vro/`, `giella/seto/`, `giella/mulgi/`), además de los parches fuente necesarios para reconstruir las herramientas desde los repositorios públicos de GiellaLT. Los analizadores reconocen entre el 82,5 % y el 90,7 % de las palabras de textos reales según la variedad y el modo de análisis, y las pruebas internas detectan todos los errores planteados sin apenas falsos positivos sobre oraciones correctas.

Su relevancia radica en que cubre lenguas y variedades con muy pocos recursos digitales, incorporando además léxico del South Estonian WordNet y reglas gramaticales específicas para võro, seto y mulgi. El autor advierte explícitamente de que el proyecto es experimental: se construyó con ayuda de modelos de lenguaje y no ha sido revisado por hablantes nativos, por lo que no constituye una versión oficial de GiellaLT ni una norma ortográfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: analizadores y generadores morfológicos de estados finitos en formato HFST, más correctores en ZHST y ZCheck sobre la infraestructura GiellaLT |
| Parametros totales | No disponible (no aplica; el paquete ocupa 0,8 GB en disco) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; el análisis es por palabra u oración) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | vro (võro), et (estoniano); incluye además seto y mulgi como variedades del estonio meridional |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | HFST optimizado (`.hfstol`), ZHST (`.zhfst`) y ZCheck (`.zcheck`) |

## Arquitectura y entrenamiento

El paquete no emplea redes neuronales ni pesos entrenados, sino transductores de estados finitos. Para cada variedad (vro, seto, mulgi) se proporcionan seis artefactos: dos analizadores (`analyser-gt-norm.hfstol` para la norma y `analyser-gt-desc.hfstol` con tolerancia a más grafías), un generador (`generator-gt-norm.hfstol`), un separador silábico (`hyphenator-gt-desc.hfstol`) y dos correctores (`vro.zhfst`, `seto.zhfst`, `mulgi.zhfst` para ortografía, y `vro.zcheck`, `seto.zcheck`, `mulgi.zcheck` para gramática y ortografía combinadas).

El material léxico y las reglas se construyen a partir de los repositorios públicos de GiellaLT, mediante parches aplicados sobre `giellalt/lang-vro` y `giellalt/template-lang-und`, junto con dependencias como `giella-core`, `shared-mul` y `shared-smi`. Los analizadores también aceptan palabras procedentes de los diccionarios del South Estonian WordNet; para 1 192 de esas palabras la flexión se infirió por analogía con palabras similares, por lo que algunas formas resultantes son incorrectas. Las reglas gramaticales detectan, entre otros fenómenos, concordancia entre verbo y sujeto, formas verbales incorrectas tras `ei`, casos erróneos tras números o `ilma`, terminaciones estonianas `-nud` y `-tud`, palabras repetidas y espaciado incorrecto.

## Capacidades

- Análisis morfológico: obtención de lema y forma gramatical de una palabra, en modo normativo y en modo descriptivo (más permisivo con variantes de grafía).
- Generación de formas: producción de una forma flexiva a partir de un lema y una etiqueta gramatical.
- Separación silábica: división de palabras en sílabas, con marcas de frontera de compuesto (`#`).
- Corrección ortográfica: validación y sugerencias sobre vocabulario mediante archivos `.zhfst`.
- Corrección gramatical y de puntuación: reglas lingüísticas con perfiles configurables (`vrogram`, `vrogram-nospell`, `vrospell` en võro, y perfiles equivalentes con prefijo `seto` y `mulgi`).
- Mensajes de error en tres idiomas: võro, estoniano e inglés.
- Cobertura de tres variedades del estonio meridional (võro, seto, mulgi) más reconocimiento parcial de estoniano estándar en las reglas.
- No incluye generación de texto, razonamiento, visión ni tool calling.

## Casos de uso

- Corrección ortográfica integrada en editores de texto: usar `vro.zhfst` con `divvun-checker` para marcar palabras no reconocidas en documentos en võro, seto o mulgi, con sugerencias basadas en el analizador de la variedad.
- Revisión gramatical en publicaciones digitales: pasar oraciones por `vro.zcheck` (o `seto.zcheck`, `mulgi.zcheck`) con el perfil `vrogram-nospell` para detectar concordancia verbal, casos tras numerales o errores de espaciado sin revisar ortografía.
- Tokenización y preprocesado para corpus lingüísticos: emplear `analyser-gt-norm.hfstol` con `hfst-optimized-lookup` para etiquetar morfológicamente 9 000 palabras de muestra, tal como hicieron los autores en la evaluación (82,9 % de reconocimiento en võro normativo).
- Generación de ejercicios y materiales educativos: a partir de un lema y una etiqueta, usar `generator-gt-norm.hfstol` para producir tablas de conjugación y declinación que sirvan en la enseñanza del võro, seto o mulgi.
- Segmentación silábica para maquetación tipográfica: aplicar `hyphenator-gt-desc.hfstol` sobre líneas de texto (por ejemplo, `võrokõnõ` → `võ-ro-kõ-nõ`) antes de distribuir guiones en un compositor.
- Integración en pipelines de búsqueda léxica: combinar el analizador con los diccionarios del South Estonian WordNet para recuperar lemas normalizados en un índice y responder consultas independientes de la flexión.

## Benchmarks y rendimiento

| | Võro | Seto | Mulgi |
| :--- | ---: | ---: | ---: |
| Palabras de texto real reconocidas por `norm` | 82,9 % | 82,5 % | 88,9 % |
| Palabras de texto real reconocidas por `desc` | 90,7 % | 82,8 % | 88,9 % |
| Errores detectados en las oraciones de prueba | 25 de 25 | 22 de 22 | 17 de 17 |
| Oraciones correctas no marcadas | 27 de 27 | 14 de 14 | 12 de 12 |
| Oraciones comunes marcadas (falso positivo) | 1 de 300 | 1 de 300 | 1 de 300 |

Notas de medición facilitadas por los autores:

- El reconocimiento se midió sobre 9 000 palabras aleatorias por variedad extraídas de textos reservados para la prueba.
- Las oraciones de prueba las redactaron los propios autores al construir las reglas, por lo que muestran que las reglas funcionan, no la tasa de acierto sobre errores reales.
- Las oraciones comunes son traducciones de FLORES+ generadas por modelos de lenguaje y comprobadas sin ortografía.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la información disponible, ya que no aplican a este tipo de herramienta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los analizadores HFST, ZHST y ZCheck se ejecutan en CPU y no emplean GPU.
- GPU recomendadas: no aplica; no se requiere GPU para ningún componente.
- Cabida en consumer GPU: no aplica; el consumo es de memoria RAM del orden de los cientos de MB a partir del repositorio de 0,8 GB, ejecutable en un portátil convencional.
- Opciones de despliegue: `hfst-optimized-lookup` del paquete HFST para analizadores, generadores y separadores; `divvun-checker` (paquete `divvun-gramcheck`) para los correctores `.zhfst` y `.zcheck`. El repositorio de Apertium proporciona `divvun-gramcheck` para Linux; en macOS debe compilarse desde fuente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Herramienta | Variedades cubiertas | Formato | Revisión por hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| south-estonian-giellalt | Võro, seto, mulgi | HFST, ZHST, ZCheck | No (experimental) | GPL-3.0-or-later | Hugging Face `south-estonian-nlp/south-estonian-giellalt` |
| giellalt/lang-vro | Võro | GiellaLT (HFST) | Sí (proyecto GiellaLT) | GPL-3.0-or-later | GitHub `giellalt/lang-vro` |
| giellalt/template-lang-und | Plantilla para lenguas sin determinar | GiellaLT (HFST) | No aplica (plantilla) | GPL-3.0-or-later | GitHub `giellalt/template-lang-und` |

No se disponen de otras herramientas comparables para seto o mulgi en la información proporcionada. El paquete de south-estonian-nlp se diferencia de `lang-vro` en que amplía la cobertura a seto y mulgi y añade correctores gramaticales, pero carece de validación por hablantes y no se presenta como una versión oficial.

## Limitaciones y advertencias

- Proyecto experimental: construido con ayuda de modelos de lenguaje y sin revisión por hablantes nativos; no es una versión oficial de GiellaLT ni establece una norma ortográfica.
- La flexión de 1 192 palabras procedentes del South Estonian WordNet se infirió por analogía, por lo que algunas formas generadas son incorrectas.
- Las pruebas de corrección gramatical se hicieron con oraciones redactadas por los propios autores, lo que puede sobreestimar la detección de errores reales.
- El reconocimiento se limita al rango del 82,5 % al 90,7 % de palabras en texto real; para võro `desc` y mulgi la diferencia respecto a `norm` es nula o mínima, lo que sugiere cobertura incompleta.
- Los falsos positivos son bajos en la muestra evaluada (1 de 300 oraciones comunes), pero la muestra es reducida.
- Licencia GPL-3.0-or-later: cualquier distribución o incorporación a un producto obliga a propagar la licencia; conviene revisar la compatibilidad antes de usar el paquete en productos comerciales.
- Requiere el paquete HFST (y `divvun-gramcheck` para los correctores); en macOS el corrector debe compilarse desde fuente, lo que añade fricción en despliegues multiplataforma.
- Los mensajes de error están en võro, estoniano e inglés; no hay interfaz en castellano.
- Los archivos de seto y mulgi se renombraron desde `qaa.zhfst` y `qaa.zcheck`; las guías y herramientas que esperen los nombres originales pueden fallar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-giellalt
- South Estonian WordNet (dataset usado como léxico): https://huggingface.co/datasets/south-estonian-nlp/south-estonian-wordnet
- Documentación de HFST: https://hfst.github.io/
- Repositorio giellalt/lang-vro (base de los parches de võro): https://github.com/giellalt/lang-vro
- Repositorio giellalt/template-lang-und (base de los parches de seto y mulgi): https://github.com/giellalt/template-lang-und
- Repositorio giella-core: https://github.com/giellalt/giella-core
- Repositorio shared-mul: https://github.com/giellalt/shared-mul
- Repositorio shared-smi: https://github.com/giellalt/shared-smi
- Instalación de paquetes de Apertium (`divvun-gramcheck` para Linux): https://wiki.apertium.org/wiki/Install_Apertium_core_using_packaging
- Texto de la licencia GPL-3.0-or-later: https://www.gnu.org/licenses/gpl-3.0.html
