# SlayerLab/tokenizatorex-2.2-16k

## Resumen

TOKENIZATOREX 2.2-16k es un tokenizador de la familia TOKENIZATOREX 2.2, publicado por SlayerLab el 12 de diciembre de 2026, disenado especificamente para modelos pequenos en polaco y entornos con limitaciones estrictas de memoria (telefono, navegador, CPU). No es un modelo de lenguaje en si, sino el vocabulario y las reglas de segmentacion que usaria un modelo de aproximadamente 50M de parametros con un limite duro de RAM. Su vocabulario de 16 000 tokens reduce el coste del embedding a 12,29M de parametros con d=768 (8,2% de un modelo de 150M y 24,6% de uno de 50M, con embeddings atados).

La propuesta tecnica es un tokenizador SuperBPE de dos etapas (BPE dentro de pre-tokenos y fusiones a traves de espacios, hasta 4 palabras) con normalizacion NFC, agrupacion de digitos de tres en tres desde la derecha, soporte de fechas ISO y polacas con 6 tokens, y codificacion lineal de secuencias largas de digitos. La version 2.2.1 incorpora correcciones tras un ejercicio de red team: espaciado Unicode tratado como espacio normal, fechas en 4 tokens y delimitacion de bloques de hasta 30 digitos.

Es relevante ahora porque permite construir modelos polacos ultraligeros con un coste de embedding minimo, a cambio de una peor compresion que los tamanos mayores de la misma familia (4,2983 bytes por token en el corpus BZP frente a 5,0041 en la variante de 32k). Ademas, documenta de forma inusualmente detallada metricas de compresion, robustez a NFD y velocidad en CPU (1,786 MB/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (byte-level BPE en dos etapas: BPE intra-pre-token y fusiones a traves de espacios, max. 4 palabras) |
| Parametros totales | No aplica (vocabulario de 16 000 tokens; embedding asociado de 12,29M parametros con d=768 y embeddings atados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador); no disponible |
| Tipos de cuantizacion | No aplica (tokenizador) |
| Idiomas soportados | Polaco (objetivo principal) e ingles (soporte secundario, con peor compresion) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (libreria tokenizers de Hugging Face) |
| Tamano de vocabulario | 16 000 tokens |
| Numero de merges | 17 743 (calculado desde tokenizer.json) |
| Token especial | Exactamente uno: `<\|endoftext\|>` (ID 15999); sin PAD/BOS/EOS/UNK |
| Normalizacion | NFC y sustitucion de espacios Unicode (categoria Zs) por espacio U+0020; sin NFKC ni cambio de mayusculas |
| Compresion BZP (bytes/token) | 4,2983 |
| Tokenos muertos | 3,84% en los corpus de evaluacion |
| Velocidad de codificacion (CPU) | 1,786 MB/s en BZP |
| Dataset de entrenamiento | SlayerLab/hplt-v3-pl-cleaned |

## Arquitectura y entrenamiento

El tokenizador aplica un esquema SuperBPE en dos fases. La primera ejecuta BPE clasico dentro de los pre-tokenos; la segunda realiza fusiones a traves de espacios para construir superpalabras de hasta cuatro palabras, sin digitos, salvo los tokens de fecha anadidos en la version 2.2.1. El total de merges registrado en `tokenizer.json` es de 17 743, que incluye BPE intra-pre-token, fusiones entre espacios y alias sin nuevos IDs.

La segmentacion de digitos agrupa grupos de tres desde la derecha mediante 2210 merges forzados (00-99, 000-999 y sus variantes con espacio), con una misma regla aplicada en entrenamiento, en el codificador de Python y en Hugging Face. Desde la 2.2.1 las cadenas de digitos se cortan primero en bloques de hasta 30 digitos y los grupos se calculan dentro del bloque, lo que convierte el coste de codificar 100 000 digitos de unos 14 s a unos 0,08 s sin alterar la segmentacion de numeros de hasta 30 digitos. Los fragmentos se segmentan con una expresion regular que separa por signos de puntuacion y saltos de linea.

En cuanto a los datos, la model card cita `SlayerLab/hplt-v3-pl-cleaned` como conjunto de entrenamiento del vocabulario. Las mediciones de calidad del vocabulario se hicieron sobre textos fuera del entrenamiento: 800 anuncios (17,53 MB) del corpus BZP, el conjunto `tokenizer-tax-pl/data/polish` en 12 dominios, sib200-PL, `dziennik_ustaw` para texto legal, sib200-eng como control de ingles y archivos `.py` de la raiz del repositorio como control de codigo. No se describen RLHF ni DPO porque no aplica a un tokenizador. La version 2.2.1 incorpora correcciones derivadas de un ejercicio de red team: normalizacion de espacios Unicode, fechas en 4 tokens y codificacion lineal de secuencias de digitos.

## Capacidades

- Codificacion byte-level: cualquier texto puede codificarse sin UNK por construccion.
- Compresion de texto polaco: 4,2983 bytes/token en el corpus BZP y 4,5112 en polaco general (12 dominios mas sib200-PL).
- Compresion de texto legal: 4,1454 bytes/token sobre `dziennik_ustaw`.
- Agrupacion de importes, NIP y REGON con coste predecible: una cantidad como `1 234 567,89 zl` ocupa 6 tokens, un NIP 4 y un REGON de 9 cifras 3.
- Fechas ISO y polacas en 4 tokens: `2024-01-19` y `19.01.2024` cuestan 4 tokens, igual que la version V0. En el tamano de 16k faltan los tokens `␣94.` a `␣99.` porque se agoto la reserva de tokens muertos sustituidos.
- Normalizacion robusta: NFC y conversion de espacios Unicode (NBSP U+00A0, thin space U+2009, narrow NBSP U+202F, etc.) a espacio ordinario; el tabulador, el salto de linea y los caracteres de anchura cero se conservan.
- Resistencia a formas NFD: factor de 1,000x (frente a 1,6223x en V0).
- Round-trip: 711 de 800 casos byte a byte tras normalizar espacios, y 800 de 800 modulo NFC y espacios Zs.
- Un unico token especial `<|endoftext|>` en el ID 15999; sin PAD, BOS ni EOS.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso: es un tokenizador, no un modelo generativo.

## Casos de uso

- Modelos de lenguaje polacos ultraligeros en el movil o el navegador: el vocabulario de 16 000 tokens deja el embedding en 12,29M de parametros (d=768), lo que permite modelos de entorno a 50M dentro de un limite estricto de RAM.
- Preprocesado de anuncios y clasificados en polaco: los corpus BZP son el dominio de evaluacion principal, con 4,2983 bytes/token de compresion, adecuado para pipelines de clasificacion o extraccion sobre listados cortos.
- Procesamiento de documentos legales polacos: 4,1454 bytes/token sobre `dziennik_ustaw`, util en sistemas de busqueda o resumen de legislacion en CPU.
- Extraccion de importes, NIP, REGON y fechas: el coste fijo de 6, 4, 3 y 4 tokens respectivamente permite ingenieria de prompts y presupuestos de contexto precisos en tareas contables o de facturacion.
- Tokenizacion en entornos sin GPU: la velocidad medida de 1,786 MB/s en CPU sobre BZP permite procesar corpus pequenos en portatiles Intel64 sin aceleracion.
- Prototipado de modelos pequenos antes de escalar: permite estimar el coste de embedding (8,2% en un modelo de 150M, 24,6% en uno de 50M, con embeddings atados) y decidir si conviene subir a los tamanos 24k o 32k.
- Sanitizacion de texto antes de entrenamiento: la normalizacion NFC y la sustitucion de espacios Unicode reducen variantes de representacion, aunque a costa de no preservarlas en la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona metricas de compresion, robustez y velocidad propias, recogidas en la tabla siguiente.

| Metrica | TOKENIZATOREX 2.2 32k | TOKENIZATOREX 2.2 24k | TOKENIZATOREX 2.2 16k |
|---|---|---|---|
| Vocabulario | 32 000 | 24 000 | 16 000 |
| BZP (bytes/token) | 5,0041 | 4,6851 | 4,2983 |
| PL general (bytes/token) | 4,5112 | no disponible | no disponible |
| Texto legal (bytes/token) | 4,1454 | no disponible | no disponible |
| Ingles (bytes/token) | 2,7182 | no disponible | no disponible |
| Codigo Python (bytes/token) | 1,7711 | no disponible | no disponible |
| Embedding d=768 (atado, % sobre 150M / 50M) | 24,58M (16,4% / 49,2%) | 18,43M (12,3% / 36,9%) | 12,29M (8,2% / 24,6%) |
| Embedding d=512 (atado, % sobre 150M / 50M) | 16,38M (10,9% / 32,8%) | 12,29M (8,2% / 24,6%) | 8,19M (5,5% / 16,4%) |
| Cantidad / NIP / REGON (tokens) | 6 / 4 / 3 | no disponible | 6 / 4 / 3 |
| Velocidad de codificacion en CPU (MB/s, BZP) | 1,761 | no disponible | 1,786 |

Metricas adicionales del tamano de 16k: 3,84% de tokens muertos en los corpus de evaluacion, factor NFD de 1,000x (frente a 1,6223x en V0) y round-trip de 711/800 byte a byte tras normalizar espacios, 800/800 modulo NFC y espacios Zs. Segun la regla documentada del protocolo del autor, el tamano de 16k cubre el 85,9% de los bytes/token de 32k en BZP, por debajo del 90% que exigiria la regla para elegir el vocabulario minimo; el 24k alcanza el 93,6%.

## Requisitos de hardware

- No requiere GPU: es un tokenizador ejecutable en CPU; todos los tiempos documentados se midieron en un Intel64 de portatil.
- Memoria: el repositorio ocupa 0,0 GB; el coste en disco y RAM es minimo (tokenizer.json y assets).
- Velocidad de codificacion medida: 1,786 MB/s en la muestra BZP (100 documentos, 3 repeticiones, mediana). Un fichero de 100 MB tardaria del orden de un minuto en un solo nucleo.
- Codificacion de digitos: lineal tras la correccion 2.2.1; 100 000 digitos en aproximadamente 0,08 s frente a unos 14 s antes de la correccion.
- Despliegue: libreria `tokenizers` de Hugging Face (verificado con tokenizers 0.23.3 y Python 3.12); integrable en vLLM, llama.cpp u Ollama como vocabulario asociado, aunque la informacion disponible no documenta adaptaciones concretas.
- Escalado a modelo: con embeddings atados y d=768, el tokenizador consume 12,29M parametros de un modelo de 150M (8,2%) o de uno de 50M (24,6%); con embeddings no atados se duplica.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | BZP (bytes/token) | Embedding d=768 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TOKENIZATOREX 2.2-16k | 16 000 | 4,2983 | 12,29M | Apache 2.0 | Hugging Face (SlayerLab/tokenizatorex-2.2-16k) |
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | 18,43M | Apache 2.0 | Hugging Face, misma familia |
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 24,58M | Apache 2.0 | Hugging Face, misma familia |
| TOKENIZATOREX V0-32k | 32 000 | 5,3488 | no disponible | no disponible | referencia interna del autor, citada en la model card |

Las metricas de los tres tamanos de la familia 2.2 provienen de la misma metodologia y los mismos textos. No se dispone de comparativas con tokenizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario esta optimizado para polaco: el ingles (2,7182 bytes/token) y el codigo Python (1,7711 bytes/token) se codifican con una eficiencia muy inferior a la de tokenizadores generalistas.
- Compresion por debajo del umbral recomendado: 16k cubre el 85,9% de los bytes/token de 32k en BZP, menos del 90% que fija el protocolo del autor, de modo que el 24k es la opcion preferida para modelos de unos 50M salvo limite duro de RAM.
- No sustituir el vocabulario en un modelo entrenado sin volver a entrenar el embedding: el modelo dejaria de interpretar los tokens.
- Los resultados de calidad del modelo registrados para la version 2.1 (BPB de Ogonek) no son validos para la 2.2: es un tokenizador distinto.
- La decodificacion devuelve texto NFC aunque la entrada fuese NFD, y convierte espacios Unicode (NBSP, thin space, etc.) en espacios ordinarios; no siempre hay round-trip byte a byte (711/800 en la prueba del autor).
- Faltan los tokens `␣94.` a `␣99.` en este tamano, porque la reserva de tokens muertos agotada se sustituyo por tokens de fecha.
- Un unico token especial (`<|endoftext|>`): si el pipeline necesita PAD, BOS o EOS hay que anadirlos y ampliar el embedding, con el coste de parametros correspondiente.
- No presenta UNK por diseno, pero las cadenas de numeros superiores a 30 digitos se cortan en bloques y la segmentacion entre bloques puede diferir de la de numeros cortos.
- NO se dispone de datos sobre sesgos, alucinacion ni comportamiento de decodificacion coherente, porque no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero conserva la clausula de patentes y las obligaciones de atribucion; no es aplicable a los datos de entrenamiento (SlayerLab/hplt-v3-pl-cleaned) sin revisar su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-16k
- Dataset citado: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio del autor (referenciado en la model card como origen de los archivos de medida `tkx_v22/pomiar.py` y de los controles de codigo): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
