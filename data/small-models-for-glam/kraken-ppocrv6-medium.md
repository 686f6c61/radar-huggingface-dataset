# small-models-for-glam/kraken-ppocrv6-medium

## Resumen

kraken-ppocrv6-medium es un modelo de reconocimiento de texto por línea (image-to-text) basado en la arquitectura PP-OCRv6, adaptado para su uso con la librería kraken. Lo desarrolla Benjamin Kiessling (ALMAnaCH, Inria Paris) y este repositorio de Hugging Face es un espejo del release canónico publicado en Zenodo. Resuelve el problema del reconocimiento de texto manuscrito e impreso (HTR/OCR) en documentos históricos y contemporáneos, con especial orientación a colecciones patrimoniales digitalizadas.

Se trata de un reconocedor CTC convencional de aproximadamente 15,92 millones de parámetros, con un backbone convolucional ligero y un cuello de modelado de secuencia no recurrente. Está entrenado desde cero sobre un corpus muy diverso que cubre 44 idiomas y 10 sistemas de escritura (árabe, armenio, cirílico, etíope, georgiano, griego, hebreo, latino, malabar y siríaco), combinando material manuscrito, impreso contemporáneo y documentos nativos digitales.

Su relevancia actual radica en que ofrece una alternativa de alto rendimiento y sin alucinaciones frente a los reconocedores basados en modelos de lenguaje visual (VLM), con un throughput muy superior y un tamaño reducido. La variante medium es la que obtiene mejores puntuaciones en el conjunto de prueba, mientras que las variantes tiny y small sacrifican precisión a cambio de velocidad y menor huella de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PP-OCRv6, reconocedor CTC de líneas con backbone convolucional ligero y cuello de modelado de secuencia no recurrente |
| Parámetros totales | ~15,92 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (reconocimiento por línea de imagen; altura de línea de 128 px y ancho/label budget CTC sin límite) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 44 idiomas: ara, cat, ces, chu, cos, dan, deu, dum, eng, fas, fin, fra, frm, gez, gle, grc, heb, hun, ita, kat, lat, lav, lit, mal, mul, nld, nor, oci, ota, pcd, pol, por, ron, rus, slk, slv, spa, srp, swe, syr, ukr, urd, xcl, yid |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`medium.safetensors`) |

## Arquitectura y entrenamiento

PP-OCRv6 es un reconocedor de líneas basado en CTC formado por un backbone convolucional ligero y un cuello de modelado de secuencia no recurrente. La arquitectura original publicada en PaddlePaddle fue adaptada para ATR histórico mediante tres cambios: el aumento de la altura de línea a 128 px, la eliminación del límite en el ancho de línea y en el presupuesto de etiquetas CTC, y la sustitución del optimizador por Adam más Muon. El modelo se entrenó desde cero con datos de línea que incluyen línea base y polígono delimitador.

El corpus de entrenamiento mezcla conjuntos públicos y privados (los privados no son redistribuibles) e incluye material histórico, contemporáneo y nativo digital, tanto manuscrito como impreso. Parte de los idiomas se aumentaron con datos sintéticos generados con la herramienta pangoline, limitada a aproximar texto moderno impreso a máquina. Los conjuntos de evaluación citados en la model card son once colecciones de Riksarkivet (Göteborgs poliskammare före 1900, Svea hovrätt, Krigshovrättens domböcker, Bergskollegium, Frihetstidens utskottshandlingar, Carl Fredrik Pahlmans resejournaler, Trolldomskommissionen, Göta hovrätt, Bergmästaren i Nora, Älvsborgs lösen y Jönköpings rådhusrätt och magistrat). El texto se normalizó a Unicode NFD y se normalizaron los espacios en blanco durante entrenamiento y evaluación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) e impreso (OCR) a nivel de línea de imagen.
- Cobertura multilingüe de 44 idiomas en 10 sistemas de escritura: Arab, Armn, Cyrl, Ethi, Geor, Grek, Hebr, Latn, Mlym y Syrc.
- Procesamiento de documentos históricos con grafías y convenciones de transcripción diversas.
- Salida determinista basada en CTC, sin generación autoregresiva y, por tanto, sin alucinaciones de texto.
- Modelo base pensado para fine-tuning sobre dominios o colecciones específicas.
- Integración con el pipeline de kraken para segmentación (`segment -bl`) y reconocimiento (`ocr -m`).
- Throughput elevado en comparación con reconocedores basados en VLM, según la model card.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente image-to-text.

## Casos de uso

- Digitalización masiva de archivos históricos: procesar colecciones de documentos manuscritos de los siglos XVI a XIX con el pipeline de kraken, segmentando líneas y reconociendo texto en lote; el modelo está entrenado sobre corpus de archivos suecos y europeos similares.
- Transcripción de libros de actas y registros judiciales: su entrenamiento con series como las de Riksarkivet lo hace adecuado para protocolos notariales y expedientes judiciales manuscritos con escritura cursiva.
- OCR de prensa y documentación impresa contemporánea: al incluir material nativo digital e impreso, puede emplearse para digitalizar publicaciones y formularios con alta velocidad de inferencia.
- Proyectos multilingües de patrimonio documental: permite abordar colecciones con mezcla de latín, francés medio, alemán, neerlandés, griego antiguo, hebreo, árabe o siríaco con un único modelo base.
- Punto de partida para fine-tuning: al ser un modelo base, se puede ajustar sobre un corpus propio con pocos datos para reducir la tasa de error en idiomas o manos concretas.
- Extracción de texto para pipelines de búsqueda y humanidades digitales: la salida de texto por línea se puede indexar en motores de búsqueda o alimentar herramientas de análisis lingüístico y de entidades.
- Procesamiento por lotes en servidores sin GPU de gran capacidad: con ~15,92 M de parámetros, el modelo es ligero y apto para ejecución en CPU o GPU modestas dentro de flujos de digitalización.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba:

| Métrica | Valor |
|---|---|
| CER | 3,91 |
| WER | 14,98 |
| CER macro | 4,93 |
| WER macro | 19,07 |

No se han publicado en la información disponible resultados comparativos por benchmark estándar (MMLU, HumanEval, GSM8K u otros), ya que no aplican a un modelo de reconocimiento de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~15,92 M de parámetros en safetensors, el peso de los pesos es del orden de decenas de MB, por lo que la huella es muy reducida.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna es suficiente y el modelo también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; no se detallan modelos concretos.
- Opciones de despliegue: kraken (>= 7.1.0) como librería principal, con descarga de pesos vía `huggingface_hub`; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La model card afirma un throughput "vastamente superior" al de reconocedores basados en VLM, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas/scripts | Licencia | Notas |
|---|---|---|---|---|
| kraken-ppocrv6-medium | ~15,92 M | 44 idiomas, 10 scripts | Apache 2.0 | Mejor precisión de la familia PP-OCRv6 de kraken |
| kraken-ppocrv6-small | no disponible | misma familia | Apache 2.0 | Variante de la familia que prioriza velocidad sobre precisión |
| kraken-ppocrv6-tiny | no disponible | misma familia | Apache 2.0 | Variante más pequeña de la familia, menor huella y menor precisión |

No se dispone en la información proporcionada de datos comparativos con otros reconocedores HTR/OCR de terceros (por ejemplo, modelos basados en TrOCR o VLM) más allá de la afirmación cualitativa de la model card sobre precisión y throughput.

## Limitaciones y advertencias

- El corpus está fuertemente sesgado hacia unos pocos idiomas de altos recursos (inglés, francés, alemán, latín, neerlandés, francés medio), por lo que los idiomas con poco material real presentan tasas de error notablemente superiores y requerirán fine-tuning.
- Los idiomas cubiertos solo con datos sintéticos (armenio clásico, ge'ez) y, en menor medida, los que comparten escritura latina (irlandés, letón, lituano, rumano, serbio, esloveno) probablemente tengan una precisión limitada en el mundo real.
- No se normalizaron las convenciones de transcripción de las fuentes: el corpus mezcla criterios, por lo que es esperable una salida inconsistente, especialmente en manuscritos europeos de escritura latina que combinan CATMuS y TRIDIS.
- El modelo puede resolver abreviaturas o expandir glifos de forma impredecible debido a la inconsistencia de las convenciones de transcripción.
- Al ser un reconocedor CTC, no genera texto libre y no alucina en el sentido de los modelos generativos, pero puede producir errores de sustitución, omisión o inserción de caracteres.
- Licencia Apache 2.0, que permite uso comercial; conviene verificar las condiciones de los conjuntos de datos de entrenamiento privados no redistribuibles, que no afectan a la licencia de los pesos pero sí a su reproducibilidad.
- Requiere kraken >= 7.1.0; no se documentan otros formatos de pesos ni rutas de despliegue alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Release canónico en Zenodo: https://doi.org/10.5281/zenodo.21788410
- Variantes de la familia en Zenodo: https://doi.org/10.5281/zenodo.21788403 y https://doi.org/10.5281/zenodo.21788405
- Documentación de kraken: https://kraken.re
- ORCID del autor: https://orcid.org/0000-0001-9543-7827
- Corpus de evaluación Riksarkivet: https://huggingface.co/datasets/Riksarkivet/goteborgs_poliskammare_fore_1900_lines, https://huggingface.co/datasets/Riksarkivet/svea_hovratt_lines, https://huggingface.co/datasets/Riksarkivet/krigshovrattens_dombocker_lines, https://huggingface.co/datasets/Riksarkivet/bergskollegium_relationer_och_skrivelser_lines, https://huggingface.co/datasets/Riksarkivet/frihetstidens_utskottshandlingar_lines, https://huggingface.co/datasets/Riksarkivet/carl_fredrik_pahlmans_resejournaler_lines, https://huggingface.co/datasets/Riksarkivet/trolldomskommissionen_lines, https://huggingface.co/datasets/Riksarkivet/gota_hovratt_lines, https://huggingface.co/datasets/Riksarkivet/bergmastaren_i_nora_htr_lines, https://huggingface.co/datasets/Riksarkivet/alvsborgs_losen_lines, https://huggingface.co/datasets/Riksarkivet/jonkopings_radhusratt_och_magistrat_lines
