# TigreGotico/opus-mt-pt-mwl

## Resumen

`opus-mt-pt-mwl` es un modelo de traducción automática neuronal que traduce de portugués europeo (`pt`) a mirandés (`mwl`), una lengua románica minoritaria hablada en el noreste de Portugal. Lo desarrolla TigreGotico como un ajuste fino (fine-tuning) del modelo Marian de 64 millones de parámetros `Helsinki-NLP/opus-mt-itc-itc`, especializado originalmente en lenguas itálicas.

El modelo resuelve un problema concreto: la ausencia de herramientas de traducción automática de calidad para el mirandés, una lengua con muy pocos recursos digitales. Para ello combina pares nativos (oraciones en mirandés escritas por humanos con su traducción al portugués generada por máquina) con pares literarios alineados de Wikisource, y un preentrenamiento previo sobre casi un millón de pares sintéticos generados por un traductor basado en reglas.

Es relevante ahora porque demuestra que es posible construir traducción neuronal funcional para lenguas de bajos recursos con presupuestos reducidos, y porque publica de forma transparente sus datos de entrenamiento, sus conjuntos de evaluación y sus resultados con intervalos de confianza. El modelo se distribuye en formatos ONNX y safetensors bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian |
| Parametros totales | 62.887.107 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y safetensors) |
| Idiomas soportados | Portugues europeo (`pt`) como origen, mirandes (`mwl`) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un Marian transformer encoder-decoder de 64 millones de parámetros, la arquitectura estándar de la familia OPUS-MT de Helsinki-NLP. Se parte del checkpoint `Helsinki-NLP/opus-mt-itc-itc` (lenguas itálicas) y se ajusta para la dirección portugués a mirandés. La traducción se controla mediante el token de destino `>>mwl<<` antepuesto a la frase de entrada.

El entrenamiento tiene dos fases. Primero, dos épocas sobre 986.878 pares sintéticos: el lado portugués proviene de `TigreGotico/portuguese_diacritized_text` y el lado mirandés es la salida del traductor basado en reglas `pt2mirandese 0.3.5a2`. Después, el ajuste fino sobre pares nativos: 56.589 pares de `native_backtranslated.tsv` (oraciones en mirandés escritas por humanos, traducidas al portugués con `claude-haiku-5-5`) y 5.006 pares literarios alineados de Wikisource. Se aplicó un filtro de solapamiento con los conjuntos de test que eliminó 828 pares nativos, 535 literarios y 27 de preentrenamiento. El conjunto de desarrollo es un 2 % aleatorio de los pares nativos, usado para early stopping. Hiperparámetros: learning rate 5e-5, batch efectivo 32, precisión fp16, hasta 10 épocas con paciencia 2, y beam search de 5 en inferencia. No se usó texto de la Wikipedia en mirandés, que el autor describe como traducción automática de baja calidad.

## Capacidades

- Traducción de texto de portugués europeo a mirandés, en modalidad frase a frase.
- Control de idioma de destino mediante el token `>>mwl<<`.
- Generación con beam search (el autor evalúa con beam 5).
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo multimodal: no procesa visión ni audio.
- No tiene modo de razonamiento ni etiquetas think.
- Capacidad multilingüe limitada estrictamente al par `pt` → `mwl`.
- Salida normalizada según la Convención Ortográfica de 1999 del mirandés.

## Casos de uso

- Traducción de documentación administrativa local: el modelo puede traducir avisos, formularios y comunicaciones municipales del portugués al mirandés para municipios de la Tierra de Miranda, con un coste de inferencia muy bajo al ser un modelo de 64M de parámetros.
- Subtitulado y doblaje de contenido audiovisual: traducción de guiones y subtítulos del portugués al mirandés en producciones locales, usando beam search para mejorar la fluidez de las frases cortas típicas de subtítulos.
- Digitalización de patrimonio literario: el modelo se entrenó con pares de Wikisource, por lo que es adecuado para traducir obras literarias portuguesas al mirandés y ampliar el corpus digital disponible en esta lengua.
- Enseñanza de la lengua: generación de ejercicios y materiales didácticos bilingües portugués-mirandés para cursos de mirandés, aprovechando que el modelo sigue la ortografía estándar de la Convención de 1999.
- Traducción de contenido web y blogs: integración en CMS o pipelines de publicación para ofrecer versiones en mirandés de artículos escritos en portugués, con un modelo lo bastante pequeño para ejecutarse en CPU.
- Investigación en lenguas de bajos recursos: el modelo sirve como línea base reproducible para experimentos de traducción automática de lenguas minoritarias, ya que publica datos, filtros anti-solapamiento y métricas con intervalos bootstrap.
- Traducción de señalética y textos breves en tiempo real: al ser un modelo de 64M de parámetros, puede desplegarse en dispositivos con recursos limitados para traducir frases cortas en aplicaciones de atención al visitante.

## Benchmarks y rendimiento

Métricas chrF con intervalos de confianza bootstrap al 95 % (sacrebleu, 1.000 muestras), según los datos publicados por el autor:

| Conjunto de test | Pares | Origen | pt2mirandese 0.2.5a2 (reglas) | Modelo base | Este modelo |
|---|---:|---|---:|---:|---:|
| Sendim sentences | 86 | Traducciones de un autor nativo | 72.4 [69.0, 76.0] | 63.8 | 74.7 [70.8, 78.9] |
| Sendim vocabulary | 254 | Glosario del mismo curso | 62.4 | 48.2 | 64.1 [58.8, 69.1] |
| Tatoeba | 35 | Humano | 62.7 | 54.4 | 61.9 [54.6, 75.6] |

El autor advierte de que la puntuación de 89.2 chrF sobre la muestra de Wikisource no es una evaluación justa, porque otras líneas de las mismas obras están en los datos de entrenamiento. También señala que los conjuntos de test son pequeños y que las diferencias inferiores a unos 5 puntos chrF quedan dentro de los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16 para los 62,9M de parámetros (aproximadamente 126 MB de pesos, más overhead de activaciones y beam search).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en GPUs de consumo como GTX 1650, RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con latencias razonables para frases cortas.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (ejemplo oficial del autor), ONNX Runtime (el repo incluye pesos ONNX), y cualquier runtime compatible con modelos Marian exportados.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigreGotico/opus-mt-pt-mwl | 62,9M | pt → mwl | No disponible | Apache-2.0 | Hugging Face (ONNX, safetensors) |
| TigreGotico/opus-mt-mwl-pt | No disponible | mwl → pt | No disponible | No disponible | Hugging Face |
| Helsinki-NLP/opus-mt-itc-itc | 64M (aproximado) | Multiples lenguas italicas | No disponible | Apache-2.0 | Hugging Face |
| pt2mirandese 0.2.5a2 (reglas) | No aplica (basado en reglas) | pt → mwl | No aplica | No disponible | GitHub (TigreGotico/pt2mirandese) |

El modelo supera al modelo base en los tres conjuntos de evaluación (por ejemplo, 74.7 frente a 63.8 chrF en Sendim sentences) y mejora al traductor de reglas en los conjuntos de Sendim, aunque queda ligeramente por debajo en Tatoeba (61.9 frente a 62.7). El modelo inverso `opus-mt-mwl-pt` cubre la dirección contraria.

## Limitaciones y advertencias

- El lado portugués de la mayoría de los pares de entrenamiento es generado por máquina, por lo que entradas en portugués con un estilo alejado de ese dominio pueden producir peores traducciones.
- Los conjuntos de test son pequeños (86, 254 y 35 pares) y las diferencias inferiores a unos 5 puntos chrF quedan dentro de los intervalos de confianza.
- El mirandés tiene variantes regionales (Central, Raiano, Sendinese); el modelo escribe el estándar de la Convención Ortográfica, no las variantes.
- El filtro anti-solapamiento no revisó todos los conjuntos: según el autor, 28 de los 1.489 pares de `wikimedia_test.tsv`, 10 de los 493 de `wikimedia_dev.tsv` y 1 fila de `convencao.tsv` están presentes en los datos de entrenamiento, por lo que las puntuaciones sobre esos ficheros no son estrictamente held-out.
- No se usó texto de la Wikipedia en mirandés, descrito por un hablante nativo como traducción automática de baja calidad.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento tienen licencias mixtas; conviene revisar la model card de `TigreGotico/mwl-text` antes de un uso comercial.
- Riesgo de alucinación y sesgos: no se han documentado análisis específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/opus-mt-pt-mwl
- Modelo inverso (mwl → pt): https://huggingface.co/TigreGotico/opus-mt-mwl-pt
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-itc-itc
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/TigreGotico/mwl-text
- Repositorio del traductor basado en reglas pt2mirandese: https://github.com/TigreGotico/pt2mirandese
