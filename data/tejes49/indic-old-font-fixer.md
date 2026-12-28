# tejes49/indic-old-font-fixer

## Resumen

El modelo `indic-old-font-fixer`, publicado por el usuario `tejes49`, es un clasificador de tokens en formato ONNX que resuelve un problema muy concreto de los PDFs indios antiguos: el texto copiado de documentos escritos con fuentes no Unicode (Bamini, Kruti Dev, TSCII y otras) aparece como cadenas ilegibles. El modelo no genera texto; identifica qué fuente histórica corresponde a cada palabra y deja que una tabla de conversión determinista haga la transliteración al tamil o hindi Unicode.

Es un modelo pequeño: los metadatos del Hub indican 890.130 parámetros de pesos completos, y la ficha se publica en safetensors y ONNX. Soporta tamil (`ta`), hindi (`hi`) e inglés (`en`), con licencia Apache-2.0. La relevancia práctica está en su enfoque híbrido: un clasificador ligero que decide la fuente por palabra y un conversor basado en reglas que evita alucinaciones de generación.

Actualmente cuenta con 60 descargas y ningún like, lo que indica un proyecto reciente (creado el 25 de diciembre de 2026) y orientado a un nicho concreto: digitalización de archivos gubernamentales, prensa y literatura clásica india.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador transformer de tokens (token-classification), exportado a ONNX; arquitectura interna no detallada por el autor |
| Parametros totales | 890.130 (según metadatos del Hub) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en ONNX y safetensors; no se especifican cuantizaciones) |
| Idiomas soportados | Tamil (`ta`), hindi (`hi`), inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens que, en lugar de generar texto, etiqueta cada token con la fuente original en la que fue escrita (o con la etiqueta "dejar como está"). Una vez identificada la fuente por palabra, un conjunto de tablas de conversión —construidas a partir de `open-tamil` (MIT) para las fuentes tamiles y de `krutidev-unicode` (MIT) para Kruti Dev— realiza la transliteración a Unicode. El autor indica que "close copies of a layout are joined under one name", es decir, varias fuentes con el mismo mapa de glifos se agrupan bajo una misma etiqueta.

Las fuentes cubiertas incluyen bamini, vanavil, webulagam, tam, tab, tscii, shreelipi, dinamani, softview, dinathanthy, oldvikatan, boomi, anjal, anu, indica, indoweb y krutidev. Los datos de entrenamiento provienen de Tamil Wikisource (a través de `KaniyamFoundation/open_tamil_texts`), Mozilla, `ethereum.org`, `opensource.guide`, traducciones de Kubernetes, `christos-c/bible-corpus` y listas de palabras inglesas de `FrequencyWords` y `NameDatabases`. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO; el dataset de evaluación asociado es `tejes49/indic-old-font-test`.

## Capacidades

- Clasificación por token de la fuente histórica de cada palabra (bamini, vanavil, webulagam, tam, tab, tscii, shreelipi, dinamani, softview, dinathanthy, oldvikatan, boomi, anjal, anu, indica, indoweb, krutidev).
- Conversión de texto en fuentes legadas a tamil o hindi Unicode mediante tablas deterministas.
- Preservación de palabras en inglés dentro de líneas mixtas (old-font + English), según las métricas reportadas.
- Manejo de líneas "Tanglish" (tamil escrito en alfabeto latino) sin conversión errónea, según la tabla de resultados del autor.
- Detección de palabras que parecen inglesas pero son de fuente antigua (limitación reconocida para palabras cortas).
- No soporta OCR: las páginas escaneadas carecen de texto extraíble y quedan fuera del alcance del modelo.
- No genera texto propio: la salida es siempre resultado de aplicar tablas de conversión.

## Casos de uso

- Digitalización de boletines y gacetas oficiales en tamil: copiar texto de PDFs generados con Bamini o TSCII, clasificar cada palabra y obtener Unicode para alimentar un índice o un motor de búsqueda.
- Normalización de textos de prensa clásica (Dinamani, Dinathanthy, Old Vikatan, Boomi) antes de subirlos a repositorios digitales como Wikisource, evitando la transcripción manual.
- Procesamiento de documentos gubernamentales en hindi escrito en Kruti Dev, donde la conversión a Unicode es un requisito previo para cualquier pipeline de NLP posterior.
- Limpieza de corpus mixtos (old-font + inglés) en pipelines de investigación en PLN índico: el modelo separa qué palabras estaban en fuentes legadas y cuáles ya estaban en inglés, para no corromper las segundas.
- Integración en herramientas de escritorio o servicios web de corrección de portapapeles: obtener el texto copiado de un PDF y devolverlo en Unicode legible, con OCR activado solo si el PDF viene de un escaneo.
- Enriquecimiento de archivos documentales en bibliotecas y archivos universitarios: aplicar la conversión sobre lotes de PDFs, marcando los casos dudosos para revisión humana.

## Benchmarks y rendimiento

El autor publica resultados porcentuales sobre `tejes49/indic-old-font-test` (3.500 líneas generadas con palabras y términos ingleses no usados en entrenamiento). La columna "Rules" corresponde a reglas hechas a mano por el autor para la comparación, no a una herramienta publicada.

| Líneas | Medida | Rules | Model |
|---|---|---|---|
| Solo fuente antigua | palabras antiguas corregidas | 93,3 | 99,5 |
| Solo fuente antigua | otras palabras intactas | 99,5 | 100,0 |
| Solo fuente antigua | línea completa correcta | 78,2 | 98,2 |
| Fuente antigua + inglés | palabras antiguas corregidas | 93,3 | 99,4 |
| Fuente antigua + inglés | otras palabras intactas | 94,7 | 99,7 |
| Fuente antigua + inglés | línea completa correcta | 64,8 | 96,0 |
| Una o dos palabras en fuente antigua | palabras antiguas corregidas | 87,4 | 96,5 |
| Una o dos palabras en fuente antigua | otras palabras intactas | 100,0 | 100,0 |
| Una o dos palabras en fuente antigua | línea completa correcta | 84,4 | 95,4 |
| Solo inglés | otras palabras intactas | 99,3 | 99,9 |
| Solo inglés | línea completa correcta | 94,6 | 99,6 |
| Tanglish | otras palabras intactas | 99,2 | 100,0 |
| Tanglish | línea completa correcta | 97,6 | 100,0 |
| Tamil o hindi normales | otras palabras intactas | 99,9 | 100,0 |
| Tamil o hindi normales | línea completa correcta | 98,8 | 100,0 |
| Una palabra ordinaria | otras palabras intactas | 98,4 | 99,8 |
| Una palabra ordinaria | línea completa correcta | 98,4 | 99,8 |

Los resultados son sobre líneas generadas sintéticamente, no sobre PDFs reales; el propio autor advierte que en documentos reales las palabras pueden aparecer partidas o con letras perdidas.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 890.130 parámetros en ONNX/safetensors, la inferencia cabe con holgura en cualquier GPU consumer; no se publican cifras exactas de VRAM. Como orientación, un modelo de menos de un millón de parámetros ocupa unos pocos megabytes en memoria de pesos en precisión completa, y el consumo adicional viene del runtime ONNX y de los buffers de entrada/salida.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU consumer (GTX 1060 o superior, RTX 2060, RTX 3060, RTX 4090) es más que suficiente. También es viable la ejecución en CPU con `onnxruntime`.
- Cabe en GPU consumer: sí, ampliamente, por el tamaño reducido.
- Opciones de despliegue: el código de la model card utiliza `onnxruntime` y `huggingface_hub.snapshot_download`; también se distribuyen pesos en safetensors, por lo que es posible cargarlos con `transformers` y `token-classification`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a herramientas de conversión de fuentes legadas como `krutidev-unicode` o `open-tamil` en la información disponible; el autor compara únicamente contra reglas hechas a mano para la evaluación. Dado que el modelo delega la conversión en esas mismas librerías, la comparación relevante sería frente a pipelines basados solo en reglas.

| Modelo / enfoque | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tejes49/indic-old-font-fixer` | 890.130 | No disponible | Clasificador de fuente por token + tablas deterministas | Apache-2.0 | Hugging Face (ONNX, safetensors) |
| Reglas manuales (comparativa del autor) | No procede | No procede | Reglas hechas a mano | No aplica | No es un modelo publicado |
| `krutidev-unicode` | No procede | No procede | Conversión por tabla fija, sin detección de idioma/fuente | MIT | PyPI |
| `open-tamil` | No procede | No procede | Tablas de fuentes tamiles, sin detección automática | MIT | GitHub (Ezhil-Language-Foundation) |

## Limitaciones y advertencias

- Las métricas se han medido sobre líneas generadas; en PDFs reales las palabras pueden aparecer partidas o con letras perdidas, por lo que la tasa de acierto será menor.
- Las palabras cortas que se parecen a términos ingleses pueden no detectarse como fuente antigua.
- Las fuentes que no aparecen en la lista no están soportadas y su texto puede convertirse de forma errónea.
- En texto Kruti Dev, las comillas tipográficas pueden representar `श` o `ष`; la desambiguación se hace con una lista de palabras hindi, por lo que palabras raras y nombres propios pueden quedar mal.
- Las páginas escaneadas no contienen texto extraíble: requieren OCR previo.
- El autor recomienda revisar el resultado antes de usarlo en documentos oficiales.
- No hay datos sobre sesgos, alineación ni comportamiento fuera de las fuentes cubiertas; el modelo no es un generador, así que el riesgo de alucinación es limitado, aunque un error de clasificación puede producir una conversión incorrecta silenciosa.

## Enlaces

- Hugging Face: https://huggingface.co/tejes49/indic-old-font-fixer
- Dataset de evaluación: https://huggingface.co/datasets/tejes49/indic-old-font-test
- `open-tamil` (tablas de fuentes tamiles, MIT): https://github.com/Ezhil-Language-Foundation/open-tamil
- `krutidev-unicode` (tablas Kruti Dev, MIT): https://pypi.org/project/krutidev-unicode/
- Corpus de entrenamiento `open_tamil_texts`: GitHub KaniyamFoundation/open_tamil_texts
- Corpus bíblico multilingüe: GitHub christos-c/bible-corpus
- Listas de palabras inglesas: FrequencyWords y NameDatabases
