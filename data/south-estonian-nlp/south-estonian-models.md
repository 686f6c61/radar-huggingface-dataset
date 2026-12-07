# south-estonian-nlp/south-estonian-models

## Resumen

El repositorio `south-estonian-nlp/south-estonian-models` no contiene un modelo de lenguaje neuronal, sino un conjunto de recursos de procesamiento del lenguaje natural basados en transductores de estados finitos para las variedades del estonio meridional: võro, seto y mulgi. Lo desarrolla el colectivo south-estonian-nlp y se distribuye como una release experimental de investigación etiquetada como `giella-v3.2`, construida sobre la infraestructura GiellaLT. Incluye analizadores morfológicos, generadores, separadores silábicos (hyphenators) y correctores ortográficos en formato `.zhfst`, además de un clasificador de identificación de variedad lingüística entrenado con fastText.

La relevancia de este paquete es doble: por un lado cubre lenguas de bajos recursos con herramientas de análisis morfológico determinista, y por otro incorpora un modelo de identificación de variedad que permite enrutar texto entre võro, seto y mulgi. El repositorio ocupa 0,3 GB y no incluye pesos neuronales en formato safetensors ni GGUF; los artefactos son binarios HFST (`.hfstol`) y diccionarios de corrección (`.zhfst`).

Es importante señalar que los autores declaran explícitamente que se trata de builds experimentales asistidos por modelos de lenguaje y que no constituyen releases oficiales de GiellaLT ni estándares ortográficos avalados por la comunidad. El fork `lang-vro` deriva del repositorio upstream `giellalt/lang-vro` bajo GPL-3.0-or-later, y las reglas adicionales se derivaron de léxicos de investigación y análisis de corpus (Murdekorpus, diccionario EKI), sin redistribuir los registros brutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductores de estados finitos (HFST) y clasificador fastText para identificación de variedad |
| Parametros totales | No disponible (no es un modelo neuronal con parámetros declarados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (analizadores léxicos, no modelos generativos) |
| Tipos de cuantizacion | No aplica (artefactos HFST binarios y `.zhfst`) |
| Idiomas soportados | võro (vro), seto, mulgi; etiqueta `et` (estonio) como referencia |
| Licencia | No disponible en la ficha; el fork upstream `lang-vro` es GPL-3.0-or-later |
| Formato de pesos | `.hfstol` (analizadores, generadores, hyphenator), `.zhfst` (correctores), `model.bin` (fastText) |

## Arquitectura y entrenamiento

Los componentes principales son transductores de estados finitos construidos con la cadena GiellaLT. Para cada variedad se distribuyen un analizador normativo (`analyser-gt-norm.hfstol`), un analizador descriptivo (`analyser-gt-desc.hfstol`), un generador normativo (`generator-gt-norm.hfstol`) y, en el caso del võro, un hyphenator descriptivo. Los correctores ortográficos se empaquetan en `.zhfst`, el formato estándar de Hunspell/ZHFST. El componente de identificación de variedad es un modelo fastText (`lid/fasttext_balanced/model.bin`) entrenado para distinguir entre las variedades del estonio meridional.

Según la model card, los builds `giella-v3.2` son experimentales y asistidos por modelos de lenguaje. Los stems y reglas de inflexión adicionales se derivaron de léxicos de investigación y del análisis de corpus, incluyendo Murdekorpus y evidencia del diccionario EKI. No se redistribuyen los registros brutos de corpus ni de diccionario. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable al no tratarse de un modelo neuronal generativo.

## Capacidades

- Análisis morfológico de palabras en võro, seto y mulgi mediante transductores HFST.
- Generación de formas flexionadas a partir de lemas y etiquetas morfológicas.
- Separación silábica (hyphenation) para võro.
- Corrección ortográfica mediante diccionarios `.zhfst` compatibles con el ecosistema Hunspell/ZHFST.
- Identificación de variedad del estonio meridional con el modelo fastText incluido en `lid/`.
- Integración mediante el SDK `south-estonian-sdk` (clases `Giella` y `Speller` con `from_hub()`).
- Integración mediante el servidor `south-estonian-mcp` (objetivo `make giella`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes multi-paso.

## Casos de uso

- Corrección ortográfica en editores y procesadores de texto: el corrector `vro.zhfst` puede cargarse en correctores compatibles con Hunspell para señalar errores en textos en võro, seto o mulgi.
- Análisis morfológico para lingüística de corpus: los analizadores `analyser-gt-norm.hfstol` permiten etiquetar lemas y categorías gramaticales en corpus de estonio meridional para estudios dialectales.
- Enrutamiento lingüístico en pipelines multilingües: el modelo fastText de `lid/` puede clasificar previamente un texto como võro, seto o mulgi antes de aplicar el analizador correspondiente.
- Generación de formas para aplicaciones de aprendizaje de lengua: el generador normativo permite construir ejercicios de flexión a partir de lemas y etiquetas morfológicas.
- Maquetación y tipografía: el hyphenator de võro facilita la partición silábica correcta en publicaciones impresas y web.
- Normalización de texto para búsqueda: el analizador normativo puede reducir variantes ortográficas a formas canónicas antes de indexar documentos.
- Integración en asistentes y herramientas de desarrollo: mediante `south-estonian-mcp` se pueden exponer las funciones de análisis y corrección a agentes que necesiten procesar texto en estas variedades.

## Benchmarks y rendimiento

La model card publica un benchmark de especificidad congelado (`giella-v3.2`) que mide la aceptación de tokens ordinarios no marcados como error:

| Analizador | Test mulgi | Test seto | Test võro | Estonio equilibrado | Estonio no visto (inferior) |
|---|---:|---:|---:|---:|---:|
| `mulgi/norm` | 87,24% | 39,39% | 49,45% | 41,16% | 17,39% |
| `seto/norm` | 48,12% | 80,60% | 69,40% | 28,71% | 4,01% |
| `seto/desc` | 48,34% | 80,84% | 69,90% | 28,71% | 4,01% |
| `vro/norm` | 49,29% | 64,23% | 81,40% | 28,52% | 6,64% |
| `vro/desc` | 49,29% | 75,75% | 83,29% | 28,52% | 6,64% |

Los datos muestran una especificidad alta sobre la variedad propia (80-87%) y una aceptación cruzada considerable entre variedades del estonio meridional, con una tasa baja de aceptación de estonio no visto (4-17%). No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla.

## Requisitos de hardware

- No requiere GPU: los transductores HFST y los correctores `.zhfst` se ejecutan en CPU.
- Huella de disco: el repositorio completo ocupa 0,3 GB.
- Memoria RAM: no especificada; los transductores HFST suelen cargarse en memoria y requieren órdenes de magnitud de decenas a cientos de MB según el artefacto.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y entornos embebidos.
- Opciones de despliegue: bibliotecas HFST, correctores Hunspell/ZHFST, el SDK `south-estonian-sdk` y el servidor `south-estonian-mcp`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser operaciones de estados finitos, la latencia por token es de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `south-estonian-nlp/south-estonian-models` | HFST + fastText | võro, seto, mulgi | No disponible (fork upstream GPL-3.0-or-later) | Hugging Face |
| `giellalt/lang-vro` (upstream) | HFST | võro | GPL-3.0-or-later | GitHub |
| GiellaLT (otros idiomas) | HFST | Múltiples lenguas urálicas y otras | GPL-3.0-or-later | GitHub |
| Hunspell/ZHFST estándar | Correctores | Múltiples | Varía | Amplia |

No se dispone de datos de rendimiento comparables de estos recursos en la información proporcionada.

## Limitaciones y advertencias

- Los builds son experimentales y asistidos por modelos de lenguaje; los autores advierten que no son releases oficiales de GiellaLT ni estándares ortográficos avalados por la comunidad.
- La licencia no está declarada en la ficha; el fork upstream es GPL-3.0-or-later, lo que puede condicionar el uso comercial y la redistribución.
- No se redistribuyen los corpus ni los diccionarios de origen (Murdekorpus, EKI), lo que limita la reproducibilidad completa del entrenamiento.
- El modelo fastText de identificación de variedad puede confundir variedades cercanas del estonio meridional y el estonio estándar.
- Los analizadores muestran una aceptación baja de estonio no visto (4-17%), lo que puede generar falsos positivos en textos mixtos o con préstamos.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La cobertura de vocabulario depende de los léxicos utilizados; palabras nuevas o coloquiales pueden no analizarse.
- No se han publicado métricas de latencia, throughput ni cobertura léxica en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-models
- Fork upstream `lang-vro`: https://github.com/giellalt/lang-vro
- GiellaLT: https://giellalt.github.io/
- HFST: https://hfst.github.io/
- fastText: https://fasttext.cc/
- Hunspell/ZHFST: https://github.com/hunspell/hunspell
