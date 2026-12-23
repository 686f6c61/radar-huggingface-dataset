# south-estonian-nlp/south-estonian-giellalt

## Resumen

` south-estonian-nlp/south-estonian-giellalt` no es un modelo neuronal de lenguaje, sino un paquete de herramientas morfológicas de estados finitos (FST) construido con la infraestructura GiellaLT y el formato HFST, orientado a tres variedades del estonio del sur: võro, seto y mulgi. Incluye analizadores morfológicos, generadores, separadores silábicos (hyphenators) y correctores ortográficos (spellcheckers) en archivos `.hfstol` y `.zhfst`.

El paquete es experimental: según la propia model card, se construyó con ayuda de modelos de lenguaje, no constituye una versión oficial de GiellaLT ni un estándar ortográfico, y la salida de los hyphenators no ha sido revisada por hablantes nativos. El analizador de võro es un fork de `giellalt/lang-vro`. Aunque el repositorio aparece asociado a la tarea de Hugging Face, su contenido real son artefactos FST, no pesos de red neuronal; el tamaño del repositorio figura como 0.0 GB.

Su relevancia radica en que cubre lenguas de bajos recursos (võro, seto y mulgi, con códigos `vro` y `et` en el etiquetado) donde existen pocas herramientas de análisis morfológico y corrección ortográfica, y lo hace bajo licencia GPL-3.0-or-later compatible con el ecosistema upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autómata de estados finitos (FST) generado con GiellaLT y HFST; no es una red neuronal |
| Parametros totales | No disponible (no aplica: no hay pesos neuronales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: procesa palabras, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | `vro` (võro, con seto y mulgi como variedades cubiertas), `et` (estonio) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `.hfstol` (HFST optimized lookup) y `.zhfst` (correctores ortográficos) |

## Arquitectura y entrenamiento

El paquete se compone de transductores de estados finitos construidos a partir de lexicones y reglas de GiellaLT. Cada variedad (`giella/vro/`, `giella/seto/`, `giella/mulgi/`) contiene cinco artefactos: `analyser-gt-norm.hfstol` (análisis con norma estricta), `analyser-gt-desc.hfstol` (análisis descriptivo, acepta más grafías), `generator-gt-norm.hfstol` (generación de formas a partir de lema y etiquetas), `hyphenator-gt-desc.hfstol` (separación silábica) y un corrector ortográfico `.zhfst` (`vro.zhfst`, `seto.zhfst`, `mulgi.zhfst`).

Los tres hyphenators comparten un único conjunto de reglas silábicas en `source/hyphenation.xfscript`: mantienen juntas las vocales largas y los diptongos y cortan antes de la última consonante entre dos vocales. Los compuestos listados en cada lexicón se resuelven primero y las reglas cubren el resto de palabras escritas en alfabeto latino. El script `source/build_hyphenators.sh` documenta cómo se generan a partir de una carpeta de lengua GiellaLT. El hyphenator de võro sustituye a uno anterior que no trataba `õ` como vocal. No hay datos de entrenamiento en el sentido de tokens o datasets de preentrenamiento; el conocimiento lingüístico reside en los lexicones y reglas.

## Capacidades

- Análisis morfológico: identificación de lema y forma gramatical de una palabra (variantes `norm` y `desc`).
- Generación morfológica: producción de formas flexionadas a partir de lema y etiquetas.
- Separación silábica (hyphenation) con marcas de frontera de compuesto (`#`).
- Corrección ortográfica mediante archivos `.zhfst`.
- Cobertura de tres variedades del estonio del sur (võro, seto, mulgi) más tolerancia parcial frente a estonio estándar en los analizadores descriptivos.
- Consulta mediante línea de comandos con `hfst-optimized-lookup` (por ejemplo, `echo võrokõnõ | hfst-optimized-lookup -q giella/vro/hyphenator-gt-desc.hfstol` devuelve `võ-ro-kõ-nõ`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Corrección ortográfica en editores y correctores para võro, seto y mulgi: los archivos `.zhfst` se integran en motores compatibles con HFST para marcar palabras desconocidas en textos de estas variedades.
- Segmentación silábica para tipografía y justificación: el hyphenator permite insertar guiones de corte en composición editorial de textos en võro, seto o mulgi respetando diptongos y vocales largas.
- Análisis morfológico en corpus lingüísticos: los analizadores `norm` y `desc` permiten etiquetar lemas y formas gramaticales en corpus de estas lenguas de bajos recursos.
- Generación de formas para diccionarios y conjugadores: el generador produce paradigmas a partir de lemas y etiquetas, útil para herramientas de consulta morfológica.
- Normalización y detección de variedad: comparar la tasa de aceptación de un texto frente a los analizadores de mulgi, seto y võro permite estimar a qué variedad pertenece (según la model card, los textos de cada variedad obtienen su tasa más alta en su propio analizador).
- Filtrado de textos en pipelines de datos: usar los analizadores para medir la proporción de palabras aceptadas y descartar o clasificar documentos en estonio del sur frente a estonio estándar.
- Investigación en lingüística computacional de lenguas ugrofinesas: base reproducible (scripts de construcción incluidos) para experimentar con reglas de hyphenation y lexicones GiellaLT.

## Benchmarks y rendimiento

La model card publica la tasa de palabras aceptadas por cada analizador `norm` (versión 3.2) sobre textos de cada variedad y sobre estonio estándar. Para cada variedad, una tasa alta es buena; para estonio, una tasa baja es buena.

| Analizador | Texto mulgi | Texto seto | Texto võro | Texto estonio |
|---|---:|---:|---:|---:|
| Mulgi | **87,24 %** | 39,39 % | 49,45 % | 41,16 % |
| Seto | 48,12 % | **80,60 %** | 69,40 % | 28,71 % |
| Võro | 49,29 % | 64,23 % | **81,40 %** | 28,52 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un paquete FST.

## Requisitos de hardware

- VRAM: no requiere GPU; los transductores HFST se ejecutan en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo: el repositorio figura con 0.0 GB de tamaño y los artefactos `.hfstol`/`.zhfst` son ficheros de estados finitos de tamaño reducido.
- Despliegue: `hfst-optimized-lookup` para consulta por línea de comandos; los `.zhfst` se usan con motores de corrección compatibles con HFST/ZHFST; la construcción de los artefactos se realiza con los scripts de `source/` sobre una carpeta de lengua GiellaLT.
- Latencia y throughput: no disponible en la información proporcionada; al ser autómatas deterministas optimizados, la consulta es de tipo diccionario y no requiere inferencia neuronal.

## Comparativa con modelos similares

| Herramienta | Variedades cubiertas | Tipo | Licencia | Estado |
|---|---|---|---|---|
| `south-estonian-nlp/south-estonian-giellalt` | Võro, seto, mulgi | FST (análisis, generación, hyphenation, spellcheck) | GPL-3.0-or-later | Experimental, construido con ayuda de LLM |
| `giellalt/lang-vro` (upstream) | Võro | FST GiellaLT | GPL-3.0-or-later | Release oficial de GiellaLT; el paquete es un fork |
| Otras herramientas GiellaLT para lenguas ugrofinesas | Según lengua (estonio, finés, etc.) | FST GiellaLT | GPL-3.0-or-later | Oficiales |

No se dispone de datos comparativos de rendimiento frente a otras herramientas en la información proporcionada.

## Limitaciones y advertencias

- Carácter experimental: construido con ayuda de modelos de lenguaje; no es una release oficial de GiellaLT ni define un estándar ortográfico.
- La salida de los hyphenators no ha sido revisada por hablantes nativos.
- El analizador de võro es un fork de `giellalt/lang-vro`; conviene contrastar con el upstream antes de usarlo en producción.
- Cobertura desigual: las tasas de aceptación sobre textos de otras variedades son bajas (por ejemplo, el analizador mulgi acepta el 39,39 % de palabras en texto seto), por lo que no debe usarse un único analizador para todas las variedades.
- Licencia GPL-3.0-or-later: impone obligaciones de copyleft; hay que evaluar su compatibilidad con productos propietarios antes de integrarlo.
- No es un modelo de lenguaje: no genera texto, no razona y no procesa contexto; cualquier uso que requiera esas capacidades queda fuera de su alcance.
- La model card pide citar también el upstream y la infraestructura GiellaLT.

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-giellalt
- Upstream `giellalt/lang-vro`: https://github.com/giellalt/lang-vro
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html
