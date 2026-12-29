# PiotrSty/HIP-turkish-superbpe-128k

## Resumen

HIP-turkish-superbpe-128k es un tokenizador SuperBPE de dos etapas para turco, desarrollado por PiotrSty y publicado en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje sino un componente de tokenizacion basado en BPE a nivel de byte con fusiones entre palabras ("superword merges") aprendidas sobre un vocabulario base de 98.048 tokens, lo que eleva el vocabulario final a 130.816 entradas.

El problema que resuelve es la baja eficiencia de los tokenizadores multilingues genericos sobre turco, una lengua aglutinante con palabras muy largas. Segun la model card, el tokenizador alcanza una fertilidad de 1,3775 en el split de validacion de `allenai/c4` en turco, frente a 1,4443 de la version HIP-turkish-128k v2, 1,5058 de BERTurk 128k y 2,3610 del tokenizador o200k de GPT-4o.

Es relevante porque la reduccion de fertilidad se traduce directamente en menos tokens por documento, menor coste de inferencia y mayor longitud efectiva de contexto para modelos entrenados con este tokenizador. El proyecto se publico el 29 de diciembre de 2026 y, en el momento de la consulta, no registraba descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (SuperBPE, dos etapas) |
| Parametros totales | no disponible (no es un modelo neuronal; 130.816 entradas de vocabulario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), `tokenizer_config.json` |

Datos adicionales de la model card: vocabulario de 130.816 entradas (130.597 fusiones mas alfabeto de bytes), `byte_fallback=true`, `normalizer: null`, prefijos de Split + ByteLevel.

## Arquitectura y entrenamiento

El tokenizador sigue la receta SuperBPE en dos fases. La etapa 1 es un BPE a nivel de byte convencional con `normalizer: null` y `byte_fallback=true`, que produce un vocabulario base de 98.048 entradas con el mismo pre-tokenizador Split + ByteLevel que HIP-turkish-128k. La etapa 2 aprende 32.768 fusiones entre palabras como BPE a nivel de caracter sobre el flujo de tokens de la etapa 1, restringido a fragmentos superword de como maximo 8 tokens o 32 caracteres, mediante entrenamiento con simbolos marcadores de posicion.

Los datos de entrenamiento son `train_mix_200M.txt`: 100 millones de caracteres de Wikipedia turca (version del 1 de noviembre de 2023) mas 100 millones de caracteres de la parte turca de `allenai/c4`. No se menciona uso de RLHF, DPO ni ajuste por preferencias, al no tratarse de un modelo generativo.

La innovacion tecnica principal son precisamente esas fusiones entre palabras: los fragmentos multi-palabra se aprenden sobre el vocabulario base de 98.000 tokens, y la model card atribuye a esta etapa la bajada de fertilidad de 1,44 a 1,38. El tokenizador es sin perdidas (100 % round-trip), verificado con 200 de 200 documentos aleatorios de validacion, casos limite (emoji, codigo, numeros, NFD, cadenas vacias, tabuladores y saltos de linea) y bytes latin-1 en bruto.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas de texto turco a nivel de byte.
- Fusiones entre palabras (superwords) que reducen el numero de tokens por documento en turco.
- Manejo de cualquier secuencia de bytes gracias a `byte_fallback=true`, incluidos caracteres fuera del alfabeto turco y emoji.
- Robustez ante entrada ya normalizada en NFD, con una penalizacion de eficiencia del +52,5 % (sigue siendo sin perdidas).
- Integracion con la libreria `tokenizers` (`Tokenizer.from_file`) y con `transformers` via `PreTrainedTokenizerFast`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es exclusivamente un tokenizador.
- No se documenta comportamiento de "modo pensamiento" ni etiquetas think.

## Casos de uso

- Entrenamiento desde cero de LLMs en turco: usar el tokenizador en el pipeline de datos para reducir el numero de tokens por documento un 4,6 % respecto a HIP-turkish-128k v2 (fertilidad 1,3775 frente a 1,4443) y ampliar la ventana efectiva de contexto con el mismo presupuesto de tokens.
- Adaptacion de modelos existentes al turco: sustituir el tokenizador en un modelo que se va a preentrenar de nuevo o a reajustar en turco, aprovechando las fusiones entre palabras para palabras aglutinantes largas como `Çekoslovakyalılaştıramadıklarımızdanmışsınız`, que se codifica en 7 tokens.
- Reduccion de costes de inferencia en produccion: en tareas de clasificacion, extraccion de entidades o resumen en turco, un tokenizador con 6,025 bytes/token frente a 3,515 de o200k implica aproximadamente un 41 % menos de tokens para el mismo texto, lo que reduce el coste por peticion y la latencia cuando el backend cobra por token.
- Indexacion y busqueda semantica en turco: al reducir el numero de chunks necesarios para cubrir un corpus, mejora la densidad de informacion en indices vectoriales y en sistemas RAG sobre documentacion turca.
- Preprocesado de pipelines NLP clasicos: entrenamiento de modelos de embeddings, NER o analisis de sentimiento sobre texto turco con menos secuencias truncadas.
- Evaluacion comparativa de tokenizadores: el repositorio incluye `REPORT.md` y `benchmark_results_superbpe_128k.json` con las metricas medidas, utiles como referencia para investigadores que comparen fertilidad y bytes/token entre tokenizadores turcos.
- Procesado de texto mixto turco-ingles en foros o redes sociales: al ser byte-level sin perdidas, no rompe con emoji, codigo, numeros ni caracteres fuera del inventario turco.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre `allenai/c4` `tr` de validacion, primeras 4.000 lineas (112.180 palabras):

| Tokenizador | Vocabulario | Fertilidad (menor es mejor) | Bytes/token (mayor es mejor) | Palabra famosa (menor es mejor) |
|---|---:|---:|---:|---:|
| HIP-turkish-superbpe-128k | 130.816 | 1,3775 | 6,025 | 7 |
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | 5,746 | 6 |
| HIP-turkish-128k (v1) | 128.000 | 1,4445 | 5,745 | 8 |
| BERTurk 128k | 128.000 | 1,5058 | 5,511 | 8 |
| NC-128k | 128.000 | 1,5226 | 5,450 | 9 |
| HIP-turkish-superbpe-64k | 63.488 | 1,5494 | 5,356 | 8 |
| Bilge-9B 144k | 144.000 | 1,6347 | 5,077 | 10 |
| TURNA 32k | 32.000 | 1,7268 | 4,806 | 10 |
| o200k (GPT-4o) | 200.019 | 2,3610 | 3,515 | 18 |

Otras metricas reportadas: penalizacion en NFD del +52,5 % (HIP-turkish-128k +49,2 %; Bilge +71,2 %) y verificacion de round-trip en 200 de 200 documentos de validacion.

## Requisitos de hardware

- VRAM para inferencia: no disponible; no es un modelo neural y no requiere GPU. El proceso de tokenizacion es de CPU y memoria compartida (tabla de vocabulario de 130.816 entradas, del orden de megabytes).
- GPU recomendadas: ninguna. El tokenizador puede ejecutarse en CPU, incluso en un portatil o en un contenedor sin acelerador.
- Cabe en cualquier consumer GPU por uso indirecto: la VRAM la determina el modelo de lenguaje que utilice el tokenizador, no el tokenizador.
- Opciones de despliegue: libreria `tokenizers` (Rust/Python), `transformers` con `PreTrainedTokenizerFast`, y potencialmente backends en otros lenguajes que carguen `tokenizer.json` (no verificado en la model card).
- Latencia y throughput: no disponibles. Al ser BPE a nivel de byte con vocabulario de 130k, la tokenizacion es O(longitud de texto) y muy rapida, pero no se han publicado cifras.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad en turco | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| HIP-turkish-superbpe-128k | 130.816 | 1,3775 | Apache-2.0 | Hugging Face (repositorio propio) |
| HIP-turkish-128k (v2) | 128.068 | 1,4443 | no disponible en la informacion | Hugging Face (misma familia) |
| BERTurk 128k | 128.000 | 1,5058 | no disponible en la informacion | referenciado en la benchmark card |
| Bilge-9B 144k | 144.000 | 1,6347 | no disponible en la informacion | asociado al modelo Bilge-9B |
| o200k (GPT-4o) | 200.019 | 2,3610 | propietaria | cerrado, solo via API |

Diferencia clave frente a las alternativas: HIP-turkish-superbpe-128k es la unica de la familia SuperBPE de 128k con fusiones entre palabras, lo que le da la mejor fertilidad de la tabla, a costa de un vocabulario ligeramente mayor (130.816 frente a 128.000) y de una penalizacion en NFD algo superior a HIP-turkish-128k (+52,5 % frente a +49,2 %).

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni se le pueden pedir tareas; debe combinarse con un modelo entrenado con el mismo vocabulario.
- Solo cubre turco; el uso con otros idiomas no esta documentado y el entrenamiento se limito a Wikipedia tr y C4 tr.
- La penalizacion en NFD (+52,5 %) indica perdida de eficiencia si la entrada no esta normalizada en NFC; conviene normalizar antes de tokenizar.
- La verificacion de sin perdidas se realizo sobre 200 documentos y casos limite; no se documenta una evaluacion exhaustiva con alfabetos no turcos.
- Las cifras de fertilidad proceden de un unico conjunto de evaluacion (4.000 lineas de C4-tr, 112.180 palabras); el comportamiento en dominios especializados (legal, medicina, codigo) no esta medido.
- La licencia Apache-2.0 del tokenizador no dice nada sobre los derechos de los datos de entrenamiento (Wikipedia y C4); la responsabilidad sobre la procedencia del corpus recae en quien lo reutilice.
- El repositorio tiene 0 descargas y 0 likes y se publico el mismo dia de la consulta: no hay validacion comunitaria ni uso en produccion documentado.
- No se publican datos de robustez frente a texto mal formado, ataques de tokenizacion ni longitudes extremas.
- La version `tokenizer_config.json` y los scripts SuperBPE incluidos en el repositorio deben revisarse antes de integrarlos en un pipeline de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-superbpe-128k
- Dataset de evaluacion: https://huggingface.co/datasets/allenai/c4
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
- Archivos citados en la model card: `tokenizer.json`, `tokenizer_config.json`, `REPORT.md`, `benchmark_results_superbpe_128k.json`, `superbpe.py`, `train_superbpe.py`, `train_superbpe_stage2.py`
- Paper de SuperBPE y resto de enlaces de referencia: no disponible en la informacion proporcionada
