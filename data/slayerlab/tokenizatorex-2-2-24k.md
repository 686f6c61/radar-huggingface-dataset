# SlayerLab/tokenizatorex-2.2-24k

## Resumen

TOKENIZATOREX 2.2-24k es un tokenizador de vocabulario fijo (24 000 tokens) disenado especificamente para el idioma polaco y orientado a modelos pequenos (en torno a 50M de parametros con dimension de embedding d=512). Lo desarrolla SlayerLab y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenizacion que acompana a una familia de modelos pequenos que corren en CPU, telefono o navegador. Su relevancia radica en que reduce el coste de embedding (18,43M de parametros con d=768, un 12,3% de un modelo de 150M con embeddings atados) a cambio de una compresion de texto algo peor que la de vocabularios mayores.

Forma parte de la familia TOKENIZATOREX 2.2, que se ofrece en tres tamanos (16k, 24k y 32k). El tamano de 24k se recomienda para modelos de aproximadamente 50M de parametros con d=512, siguiendo una regla interna del proyecto: para un modelo de ~50M se elige el vocabulario mas pequeno que alcance al menos el 90% de los bytes por token del tamano de 32k sobre el corpus BZP. El 24k cumple ese criterio (93,6%), mientras que el 16k no lo alcanza (85,9%).

La version 2.2 incorpora correcciones de la revision 2.2.1 tras un red team: codificacion lineal de cadenas largas de digitos, tratamiento de espacios Unicode como espacio normal y codificacion de fechas en 4 tokens. La model card advierte que el vocabulario esta optimizado para polaco y que el ingles y el codigo se codifican con peor coste que con tokenizadores globales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (byte-level BPE en dos etapas: BPE dentro de pre-tokens y BPE a traves de espacios, max. 4 palabras) |
| Parametros totales | No aplica (tokenizador); vocabulario de 24 000 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo SuperBPE en dos etapas. La primera aplica BPE convencional dentro de los pre-tokens; la segunda realiza merges a traves de espacios, permitiendo superpalabras de hasta 4 palabras (sin digitos, salvo los tokens de fecha anadidos en 2.2.1). El numero exacto de merges y alias se documenta en el `manifest.json` de la propia release. La normalizacion aplica composicion canonica NFC y convierte los caracteres de espacio Unicode de categoria Zs distintos de U+0020 (NBSP, thin space, narrow NBSP, etc.) en espacio normal; no aplica NFKC, no compone ligaduras y no altera mayusculas. Tabuladores, saltos de linea y caracteres de ancho cero se conservan.

El tratamiento de digitos agrupa cifras de tres en tres desde la derecha mediante 2210 merges forzados (00–99, 000–999 y variantes con espacio), con la misma regla en entrenamiento, codificador Python y Hugging Face. Desde 2.2.1 las cadenas de digitos se cortan primero en bloques de como maximo 30 cifras, lo que hace la codificacion lineal (100 000 digitos en torno a 0,08 s frente a unos 14 s antes) manteniendo la segmentacion identica para numeros de hasta 30 cifras. Se anaden tokens de fecha `-XX`, `XX.` y `␣XX.` para que `2024-01-19` y `19.01.2024` cuesten 4 tokens. El vocabulario no tiene token UNK (es byte-level, todo texto es codificable) y contiene un unico token especial, `<|endoftext|>` (ID 23999); no incluye PAD, BOS ni EOS. El dataset de referencia citado es `SlayerLab/hplt-v3-pl-cleaned`.

## Capacidades

- Tokenizacion byte-level sin token UNK: cualquier texto puede codificarse.
- Compresion de 4,6851 bytes por token en el corpus BZP (800 anuncios, 17,53 MB).
- Compresion de 4,5112 bytes por token en polaco general (12 dominios de `tokenizer-tax-pl` mas sib200-PL).
- Compresion de 4,1454 bytes por token en textos legales (dziennik_ustaw).
- Codificacion de cantidades monetarias en 6 tokens (`1 234 567,89 zl`), NIP en 4 y REGON de 9 digitos en 3.
- Codificacion de fechas ISO y polacas en 4 tokens.
- Robustez a NFD: factor 1,000x (frente a 1,6223x de la version V0).
- Round-trip de 711/800 casos byte a byte tras normalizacion de espacios; 800/800 modulo NFC y espacios Zs.
- Velocidad de codificacion en CPU de 1,749 MB/s sobre BZP.
- Soporte de polaco e ingles (este ultimo con peor compresion: 2,7182 bytes por token).

## Casos de uso

- Entrenamiento de modelos pequenos en polaco: el vocabulario de 24k mantiene el coste de embedding en 12,29M de parametros con d=512 (8,2% de un modelo de 50M), lo que deja mas presupuesto para capas transformer en modelos que deben caber en telefono o navegador.
- Inferencia en CPU y dispositivos de bajos recursos: la velocidad de 1,749 MB/s y el vocabulario reducido encajan con despliegues sin GPU donde el coste de embedding y de softmax de salida domina.
- Procesamiento de documentos administrativos y legales polacos: la compresion de 4,1454 bytes por token en textos legales y la codificacion eficiente de NIP, REGON y fechas lo hacen adecuado para pipelines de extraccion de datos fiscales.
- Normalizacion de texto de entrada en produccion: la conversion de espacios Unicode y la composicion NFC reducen variantes de entrada antes de alimentar un modelo, util en scrapers y formularios web.
- Preprocesado de anuncios y clasificados: la compresion medida sobre el corpus BZP (4,6851 bytes por token) esta calibrada sobre ese tipo de texto, lo que resulta util para tareas de moderacion o clasificacion de anuncios.
- Tokenizacion de cantidades y numeros financieros: la agrupacion de digitos de tres en tres y la codificacion de importes en 6 tokens facilitan tareas de extraccion de entidades numericas en facturas o extractos.
- Prototipado de modelos multilingues pl/en: al soportar ambos idiomas permite construir modelos bilingues pequenos, asumiendo peor compresion en ingles.

## Benchmarks y rendimiento

Los datos publicados son de compresion y velocidad del propio tokenizador, no de calidad de modelo. La model card advierte que los resultados de calidad (BPB de Ogonek) corresponden a la version 2.1 y no aplican a 2.2.

| Tokenizador | Vocabulario | BZP (bytes/token) | PL general | Legal | EN | Codigo | Emb. d=768 | Importe/NIP/REGON | CPU MB/s |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 4,5112 | 4,1454 | 2,7182 | 1,7711 | 24,58M | 6/4/3 | 1,761 |
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | no disponible | no disponible | no disponible | no disponible | 18,43M | 6/4/3 | 1,749 |
| TOKENIZATOREX 2.2-16k | 16 000 | 4,2983 | no disponible | no disponible | no disponible | no disponible | 12,29M | no disponible | no disponible |

Datos adicionales del 24k: 7,46% de tokens muertos sobre los corpus de evaluacion; robustez NFD 1,000x; round-trip 711/800 byte a byte y 800/800 modulo NFC y espacios Zs. La model card solo detalla las metricas completas para el tamano de 32k; para 24k y 16k unicamente se publica BZP y el coste de embedding.

## Requisitos de hardware

- No requiere GPU: es un tokenizador de CPU; la model card reporta 1,749 MB/s de codificacion sobre BZP en un Intel64 de portatil.
- El coste de memoria es despreciable (vocabulario de 24 000 entradas); el impacto real esta en el modelo que lo use.
- Para un modelo de ~50M con d=512 y embeddings atados, el embedding ocupa 12,29M de parametros (8,2% del total); con embeddings no atados se duplica.
- Despliegue mediante la libreria `tokenizers` (verificado con la version 0.23.3 y Python 3.12); el fichero `tokenizer.json` es compatible con los pipelines de Hugging Face.
- No se publican datos de latencia o throughput mas alla de la velocidad de codificacion en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | BZP (bytes/token) | Emb. d=768 | Idiomas | Licencia |
|---|---:|---:|---:|---|---|
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | 18,43M | pl, en | Apache 2.0 |
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 24,58M | pl, en | Apache 2.0 |
| TOKENIZATOREX 2.2-16k | 16 000 | 4,2983 | 12,29M | pl, en | Apache 2.0 |

La model card no ofrece comparacion con tokenizadores de terceros (por ejemplo, los de Llama o Mistral); esos datos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario optimizado para polaco: el ingles se codifica con 2,7182 bytes por token y el codigo con 1,7711, costes claramente peores que los de tokenizadores globales.
- El texto en forma NFD se devuelve en forma NFC tras el decodificado, y los espacios Unicode (NBSP, thin space, etc.) vuelven como espacios normales; el round-trip no es siempre byte a byte (711/800 exactos).
- Un 7,46% de tokens muertos sobre los corpus de evaluacion, lo que reduce la eficiencia efectiva del vocabulario.
- No incluye tokens PAD, BOS ni EOS: hay que anadirlos manualmente y ampliar el embedding en consecuencia.
- No se debe sustituir el vocabulario de un modelo ya entrenado sin reentrenar el embedding; el modelo dejaria de entender los tokens.
- Los resultados de calidad de la version 2.1 no son extrapolables a 2.2, al tratarse de un tokenizador distinto.
- En el tamano de 16k faltan los tokens `␣94.` a `␣99.` por agotamiento de la reserva de tokens muertos; en 24k no se reporta esta incidencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar la procedencia del dataset `hplt-v3-pl-cleaned`.
- No se publican datos de sesgo, alucinacion ni evaluaciones de calidad de modelo, ya que no es un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-24k
- Dataset de referencia: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
