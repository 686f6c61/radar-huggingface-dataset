# tejes49/indic-old-font-fixer

## Resumen

Old Tamil and Hindi font fixer es un modelo de clasificacion de tokens de muy pequeno tamano (890.130 parametros) desarrollado por el usuario tejes49, publicado en Hugging Face bajo licencia Apache 2.0. Resuelve un problema muy concreto: el texto copiado de PDF antiguos escritos con fuentes pre-Unicode (Bamini, Kruti Dev y otras) aparece como caracteres sin sentido, y este modelo identifica en que fuente se escribio cada palabra y aplica despues una tabla de conversion fija para obtener texto Unicode real. El modelo no genera texto: solo etiqueta tokens y delega la conversion a tablas.

Es relevante para equipos que procesan documentos oficiales, administrativos o editoriales de India (tamil y hindi) y necesitan recuperar texto legible de PDFs heredados sin recurrir a OCR ni a reglas manuales fragiles. La arquitectura se distribuye en formato ONNX y safetensors, con un pipeline de token-classification, y soporta tamil, hindi e ingles como idiomas, incluyendo texto mixto y "Tanglish" (tamil escrito con caracteres latinos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de token-classification para identificar fuente por token/palabra) |
| Parametros totales | 890.130 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y safetensors) |
| Idiomas soportados | ta (tamil), hi (hindi), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer ni el proceso de preentrenamiento. Si indica el diseño funcional: el modelo actua como clasificador por token o por palabra que decide si una palabra fue escrita en una fuente heredada (Bamini, Kruti Dev y otras) o si debe dejarse intacta; la conversion efectiva se realiza con tablas fijas, no con generacion de texto, lo que elimina el riesgo de alucinacion en la salida.

Las tablas de conversion proceden de open-tamil (MIT) y de krutidev-unicode (MIT). El texto de entrenamiento proviene de Tamil Wikisource (via KaniyamFoundation/open_tamil_texts), Mozilla, ethereum.org, opensource.guide, traducciones de Kubernetes y christos-c/bible-corpus; para las palabras inglesas se usaron FrequencyWords y NameDatabases. El autor no indica numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

Las fuentes heredadas cubiertas son: bamini, vanavil, webulagam, tam, tab, tscii, shreelipi, dinamani, softview, dinathanthy, oldvikatan, boomi, anjal, anu, indica, indoweb y krutidev. Las variantes muy parecidas se agrupan bajo un mismo nombre.

## Capacidades

- Clasificacion de tokens/palabras para detectar en que fuente heredada se escribio cada termino.
- Conversion de texto antiguo tamil y hindi a Unicode real mediante tablas fijas (sin generacion libre de texto).
- Preservacion de palabras en ingles, "Tanglish" y texto Unicode normal sin alterarlas.
- Manejo de lineas mixtas con palabras en fuente heredada y palabras en ingles.
- Deteccion de lineas solo con texto antiguo, lineas con una o dos palabras antiguas, y lineas sin fuente heredada.
- Pipeline oficial: token-classification (via ONNX).
- Libreria de inferencia: ONNX Runtime; el autor incluye un modulo Python `fontfix` en el repositorio.
- No soporta generacion abierta, tool calling ni agentes: es un corrector de texto especializado.

## Casos de uso

- Digitalizacion de documentos administrativos: el modelo detecta las palabras en fuentes antiguas tamil o hindi en PDFs oficiales y, junto con las tablas, produce texto Unicode utilizable para indexacion o archivo historico.
- Extraccion de texto de boletines y gazetas: al copiar texto de PDFs que usan Bamini o Kruti Dev, la salida es normalmente ilegible; este modelo clasifica cada palabra y permite pasarla a Unicode para integrarla despues en una base de datos documental.
- Correccion en pipelines de scraping documental: dado un corpus de PDFs antiguos, se aplica como paso de normalizacion previa a un pipeline de NLP o de busqueda full-text.
- Preservacion editorial: editoriales que reimprimen material en tamil o hindi a partir de PDFs pre-Unicode pueden usar el modelo para reconstruir texto editable y revisar manuscritos.
- Procesamiento de documentos oficiales bilingues: cuando el texto mezcla ingles con tamil o hindi antiguo, el modelo separa que palabras requieren conversion y cuales deben quedarse como estan, con una tasa del 99,7 % en la tarea "other words left alone" en lineas mixtas segun la tabla del autor.
- Normalizacion de bases de datos heredadas: bases de datos con campos que almacenan texto en Kruti Dev o Bamini pueden convertirse in situ antes de migrar a un sistema Unicode.
- Revision humana asistida: como paso previo a revision manual en documentos legales o sanitarios, marcando probablemente-require-conversion frente a probablemente-ya-corregido.

## Benchmarks y rendimiento

Resultados publicados en el README del autor sobre el dataset tejes49/indic-old-font-test (3.500 lineas generadas, con texto y palabras inglesas no usadas en entrenamiento). Comparativa contra "Rules", reglas manuales del autor (no otra herramienta publicada). Valores en porcentaje:

| Lineas | Medida | Rules | Model |
|---|---|---|---|
| Solo fuente antigua | palabras antiguas corregidas | 93,3 | 99,5 |
| Solo fuente antigua | otras palabras sin tocar | 99,5 | 100,0 |
| Solo fuente antigua | linea completa correcta | 78,2 | 98,2 |
| Fuente antigua mezclada con ingles | palabras antiguas corregidas | 93,3 | 99,4 |
| Fuente antigua mezclada con ingles | otras palabras sin tocar | 94,7 | 99,7 |
| Fuente antigua mezclada con ingles | linea completa correcta | 64,8 | 96,0 |
| Una o dos palabras en fuente antigua | palabras antiguas corregidas | 87,4 | 96,5 |
| Una o dos palabras en fuente antigua | otras palabras sin tocar | 100,0 | 100,0 |
| Una o dos palabras en fuente antigua | linea completa correcta | 84,4 | 95,4 |
| Solo ingles | otras palabras sin tocar | 99,3 | 99,9 |
| Solo ingles | linea completa correcta | 94,6 | 99,6 |
| Tanglish | otras palabras sin tocar | 99,2 | 100,0 |
| Tanglish | linea completa correcta | 97,6 | 100,0 |
| Tamil o hindi normal | otras palabras sin tocar | 99,9 | 100,0 |
| Tamil o hindi normal | linea completa correcta | 98,8 | 100,0 |
| Una palabra ordinaria | otras palabras sin tocar | 98,4 | 99,8 |
| Una palabra ordinaria | linea completa correcta | 98,4 | 99,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 890.130 parametros, el modelo cabe practicamente en cualquier entorno. El requisito dominante es ONNX Runtime y la memoria para cargar tablas de conversion (del orden de decenas de MB, no disponible el dato exacto).
- GPU recomendada: no requiere GPU; es viable en CPU. Si se usa GPU, cualquier tarjeta consumer reciente es sobrada (RTX 3060, RTX 4090, etc.), aunque el cuello de botella no sera la inferencia.
- Cabe en consumer GPU: si, y también en CPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (oficial, via modulo `fontfix` del repo), y en general cualquier runtime compatible con ONNX; vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponible. Dado el tamano, el autor no reporta cifras; el coste practico sera dominado por I/O y por la conversion mediante tablas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tejes49/indic-old-font-fixer | 890.130 | no disponible | Clasificacion de fuente heredada tamil/hindi + conversion via tablas | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| open-tamil (tablas) | n/a | n/a | Conversiones tamil pre-Unicode (sin modelo) | MIT | GitHub |
| krutidev-unicode | n/a | n/a | Conversion Kruti Dev a Unicode (libreria) | MIT | PyPI |
| Reglas manuales del autor (baseline) | n/a | n/a | Deteccion y conversion por reglas | no disponible | Solo como comparativa en el README |

No se dispone de otros modelos publicados equivalentes en la informacion proporcionada; la unica comparativa publicada es frente a reglas manuales hechas ad hoc para el benchmark del autor.

## Limitaciones y advertencias

- Las puntuaciones publicadas son sobre lineas generadas, no sobre PDFs reales; en PDFs reales pueden perderse letras o partir palabras, por lo que la tasa de error esperada es mayor.
- Palabras cortas que parecen inglesas pueden no detectarse como fuente heredada.
- Solo cubre las fuentes listadas (bamini, vanavil, webulagam, tam, tab, tscii, shreelipi, dinamani, softview, dinathanthy, oldvikatan, boomi, anjal, anu, indica, indoweb, krutidev); otras fuentes pueden convertirse incorrectamente.
- Las paginas escaneadas no tienen texto que corregir; requieren OCR previo.
- El autor recomienda revisar la salida antes de uso oficial.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de exactitud en documentos legales, oficiales o medicos.
- El modelo no genera texto: si se le pide otra cosa que clasificar, no responde con generacion libre.
- Riesgo de alucinacion bajo en la salida (no genera), aunque puede clasificar mal un token y producir una conversion incorrecta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano reportado de 0,0 GB; el proyecto es nuevo y poco validado por la comunidad.
- No se documentan sesgos especificos del modelo; al depender del corpus de entrenamiento (Wikisource, Mozilla, Kubernetes, Biblia, etc.), la cobertura lexica puede estar sesgada hacia esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tejes49/indic-old-font-fixer
- Dataset de evaluacion: https://huggingface.co/datasets/tejes49/indic-old-font-test
- open-tamil (tablas tamil, MIT): https://github.com/Ezhil-Language-Foundation/open-tamil
- krutidev-unicode (conversion Kruti Dev, MIT): https://pypi.org/project/krutidev-unicode/
- open_tamil_texts (origen de texto de entrenamiento): https://huggingface.co/KaniyamFoundation/open_tamil_texts (referenciado en la model card)
- christos-c/bible-corpus: https://github.com/christos-c/bible-corpus (referenciado en la model card)
