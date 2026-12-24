# SlayerLab/tokenizatorex-2.2-32k

## Resumen

TOKENIZATOREX 2.2-32k es un tokenizador byte-level de vocabulario de 32.000 tokens diseñado por SlayerLab específicamente para polaco, orientado a modelos pequenos (la familia Ogonek-150M y modelos de 50M o menos) que deben ejecutarse en CPU, telefono o navegador. No es un modelo de lenguaje: es un artefacto de tokenizacion (libreria `tokenizers`, formato `tokenizer.json`) que define la segmentacion de texto, el vocabulario y la normalizacion de entrada/salida de un modelo.

Resuelve un compromiso concreto: los tokenizadores globales (GPT-4o, Llama, Qwen) gastan entre 15.000 y 30.000 tokens en polaco, lo que destroza la compresion y multiplica el coste de atencion; los tokenizadores polacos demasiado pequenos degradan la compression y penalizan cifras, fechas y NIPs. Este vocabulario de 32k logra 5,0041 bytes/token en el corpus polaco BZP y codifica importes en 6 tokens y NIPs en 4, mientras que los embeddings a d=768 ocupan 24,58 millones de parametros (el 16,4% de un modelo de 150M con embeddings atados).

El repositorio se publico el 12 de diciembre de 2026 (actualizado el 17) con 0 descargas y 0 likes en el momento de la consulta, y aun no tiene modelo asociado publicado: es una pieza de infraestructura reutilizable. Su relevancia ahora es que permite entrenar y desplegar modelos polacos de 150M con vocabulario propio sin pagar el impuesto de un tokenizador multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE byte-level (BPE dentro de pre-tokenos + BPE a traves de espacios, max. 4 palabras); 33.743 merges |
| Parametros totales | No aplica (vocabulario de 32.000 tokens). Embedding occupancy: 24,58 M a d=768; 16,38 M a d=512 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (tokenizador sin ventana de contexto propia; para modelos de 150M y 50M) |
| Tipos de cuantizacion | No disponible (no es un modelo de pesos) |
| Idiomas soportados | Polaco (principal), ingles (soporte secundario) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria Hugging Face `tokenizers`, verificado con 0.23.3 y Python 3.12) |

## Arquitectura y entrenamiento

El algoritmo es SuperBPE en dos etapas: la etapa 1 aplica BPE dentro de pre-tokenos generados por el patron `[^\r\n.!?;:…]+[.!?;:…]*|[.!?;:…]+|[\r\n]+`; la etapa 2 aplica merges a traves de espacios, con un maximo de 4 palabras por unidad. El vocabulario contiene 33.743 merges contados directamente desde `tokenizer.json`, lo que incluye BPE interno, BPE a traves de espacios y alias sin nuevos IDs. El corpus de entrenamiento del vocabulario es `SlayerLab/hplt-v3-pl-cleaned`.

Hay dos innovaciones que dominan las metricas. La primera es el tratamiento de cifras: se codifican en grupos de tres (forzados 2.210 merges para 00-99, 000-999 y versiones con espacio), de modo que un importe como `1 234 567,89 zl` cuesta 6 tokens, un NIP 4 y un REGON9 3; desde 2.2.1 los cifras se cortan previamente en bloques de maximo 30 digitos, lo que convierte el coste de codificar 100.000 digitos de ~14 s a ~0,08 s (codificacion lineal) sin cambiar la segmentacion de numeros de 30 digitos o menos. La segunda es la normalizacion NFC mas la sustitucion de espacios Unicode con categoria Zs (NBSP U+00A0, thin space U+2009, narrow NBSP U+202F, etc.) por U+0020; no se aplica NFKC, no se combinan ligaduras y no se altera mayusculas/minusculas.

El tokenizador incorpora la correccion 2.2.1 tras red team: fechas como `2024-01-19` y `19.01.2024` cuestan 4 tokens (antes 6) con tokens adicionales `-XX`, `XX.` y `␣XX.`. La normalizacion NFD devuelve NFC al decodificar, con una tasa de 1,000x (V0 era 1,6223x) y round-trip de 711/800 en byte a byte tras normalizar espacios, y 800/800 modulo NFC y espacios Zs. No hay token UNK por construccion (byte-level); hay exactamente un token especial, `<|endoftext|>` (ID 31999), sin PAD/BOS/EOS: el bloque de 64 tokens especiales de v2.1-R2 se omitio intencionadamente para no gastar presupuesto de embedding.

## Capacidades

- Codificacion y decodificacion lossless byte-level: cualquier cadena de bytes es codificable, sin UNK.
- Normalizacion NFC y unificacion de espacios Unicode tipo Zs a espacio ASCII.
- Codificacion eficiente de cifras en grupos de tres y de fechas ISO/PL en 4 tokens.
- Tratamiento de importes, NIP (4 tokens) y REGON9 (3 tokens) con coste de tokenizacion acotado.
- Compresion alta en polaco: 5,0041 bytes/token en BZP, 4,5112 en polaco general, 4,1454 en textos legales.
- Rendimiento en CPU de 1,761 MB/s en BZP (mediana de 100 documentos, 3 repeticiones).
- Soporte para modelos pequenos con embeddings atados (150M a d=768: 16,4%; 50M a d=512: 36,9%).
- No incluye tool calling, capacidades de agente ni razonamiento: el tokenizador no genera texto.
- Absorcion de NFD e incidencias Unicode sin romper la decodificacion.
- Compatible con la libreria `tokenizers` (0.23.3 verificado).

## Casos de uso

- Alimentacion de un modelo polaco de ~150M (familia Ogonek-150M) con d=768: el vocabulario de 32k minimiza las perdidas de compresion (5,0041 bytes/token en BZP) y los 24,58 M de parametros de embedding solo son el 16,4% del presupuesto total con embeddings atados, un equilibrio mejor que 24k para ese tamano (menos del 98% del resultado de 32k).
- Inferencia en movil o navegador para modelos de 150M o menores: el tokenizador procesa 1,761 MB/s en CPU y no necesita ni GPU ni libreria estricta, de modo que la etapa de tokenizacion no es cuello de botella frente a un modelo de 150M en CPU.
- Preprocesado de documentos legales en polaco (por ejemplo el corpus `dziennik_ustaw`): 4,1454 bytes/token recomiendo apenas sobrecarga de contexto en entradas largas de normativa.
- Procesamiento de datos tabularios o fiscalizacion en polaco: importes (6 tokens), NIPs (4) y REGON9 (3) se tokenizan de forma compacta y predecible, lo que permite atacar tareas de extraccion y validacion con modelos diminutos.
- Sistemas de busqueda o clasificacion sobre articulos de noticias polacas: el vocabulario ajustado al polaco da un ahorro significativo de tokens frente a tokenizadores multilingues, util cuando el techo es una ventana pequena en un modelo de 50M-150M.
- Canales conversacionales de bajo coste en polaco con contexto acotado: la ausencia de tokens especiales adicionales deja el presupuesto de embedding intacto y reduce parametros por vocabulario en modelos de menos de 100M.
- Tareas de re-tokenizacion y analisis de vocabulario: el artefacto expone 33.743 merges y permite auditar el 11,93% de tokens muertos sobre corpus de evaluacion, util para depurar vocabularios propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el repositorio no contiene un modelo entrenado. Si existen metricas internas del tokenizador publicadas en la model card:

| Metrica | TOKENIZATOREX 2.2-32k | TOKENIZATOREX 2.2-24k | TOKENIZATOREX 2.2-16k | V0-32k |
|---|---:|---:|---:|---:|
| Vocabulario (tokens) | 32.000 | 24.000 | 16.000 | 32.000 |
| BZP bytes/token | 5,0041 | 4,6851 | 4,2983 | 5,3488 |
| Polaco general bytes/token | 4,5112 | 4,3007 | no disponible | no disponible |
| Legal bytes/token | 4,1454 | no disponible | no disponible | no disponible |
| Ingles bytes/token | 2,7182 | no disponible | no disponible | no disponible |
| Codigo bytes/token | 1,7711 | no disponible | no disponible | no disponible |
| Embedding d=768 | 24,58 M | 18,43 M | 12,29 M | no disponible |
| Importe / NIP / REGON9 (tokens) | 6/4/3 | 6/4/3 | 6/4/3 | no disponible |
| Velocidad CPU (MB/s BZP) | 1,761 | no disponible | no disponible | no disponible |
| Tasa NFD | 1,000x | no disponible | no disponible | 1,6223x |

Datos adicionales de la model card: 11,93% de tokens muertos en corpus de evaluacion; round-trip 711/800 byte a byte tras normalizar espacios y 800/800 modulo NFC y espacios Zs. La regla de seleccion del protocolo §6 decide 24k para modelos de ~50M (93,6% del resultado de 32k) y 32k para 150M.

## Requisitos de hardware

- VRAM: no aplica al tokenizador; el artefacto ocupa ~0 GB en disco segun el tamano del repo (0.0 GB).
- CPU minima: cualquier x86-64 o ARM con 1 core; la medicion publicada intel es de una CPU Intel64 de portatil.
- GPU recomendadas: no aplica; funciona sin GPU en telefonos y navegadores. Compatible con cualquier entorno que ejecute la libreria `tokenizers` (0.23.3).
- Cabida en GPU consumer: innecesaria; el tokenizador no consume VRAM.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face en Python (verificado con Python 3.12), integracion en pipelines/serving de modelos que lo usen (no se enumeran otras opciones en la informacion disponible).
- Latencia y rendimiento: 1,761 MB/s (mediana de 100 documentos de BZP, 3 repeticiones, CPU); codificacion lineal de cifras con 100.000 digitos en ~0,08 s frente a ~14 s antes de 2.2.1.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | BZP | PL general | Ingles | Codigo | Embedding d=768 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| TOKENIZATOREX 2.2-32k (este) | 32.000 | 5,0041 | 4,5112 | 2,7182 | 1,7711 | 24,58 M | Apache-2.0 | HF, 0 descargas, 0 likes |
| TOKENIZATOREX 2.2-24k | 24.000 | 4,6851 | 4,3007 | no disponible | no disponible | 18,43 M | Apache-2.0 | misma familia, publicado 2026-12-12 |
| TOKENIZATOREX 2.2-16k | 16.000 | 4,2983 | no disponible | no disponible | no disponible | 12,29 M | Apache-2.0 | misma familia |
| V0-32k (anterior) | 32.000 | 5,3488 | no disponible | no disponible | no disponible | no disponible | no disponible | version anterior de la familia |

Frente a alternativas globales (tokenizadores de Llama, Qwen o GPT-4o), la model card no publica comparativa de bytes/token: no se han dispuesto datos. El unico contraste comun es que los tokenizadores globales penalizan el polaco y multicodifican el codigo y el ingles con mas eficiencia; los numeros concretos de esos tokenizadores no aparecen en la informacion disponible.

## Limitaciones y advertencias

- El vocabulario esta optimizado para polaco: ingles (2,7182 bytes/token) y codigo (1,7711) se codifican mucho peor que polaco; no es adecuado para modelos que escriban codigo o ingles como idioma principal.
- No se puede sustituir el vocabulario de un modelo ya entrenado sin re-entrenar los embeddings: el modelo dejaria de entender los tokens.
- Los resultados de calidad del modelo (BPB de Ogonek) publicados para la version 2.1 no son aplicables a 2.2: son tokenizadores distintos.
- La decodificacion no es exacta byte a byte: texto en NFD vuelve en NFC y los espacios Unicode tipo Zs vuelven como espacio ASCII. Round-trip 711/800 byte a byte tras normalizar espacios, 800/800 modulo NFC y espacios Zs.
- El 11,93% del vocabulario son tokens muertos sobre corpus de evaluacion; la afinacion habria mejorado la compresion.
- Solo hay un token especial (`<|endoftext|>`), sin PAD/BOS/EOS: hay que anadirlos manualmente y ampliar el embedding.
- En 16k faltan `␣94.` a `␣99.` porque se agoto la reserva de tokens muertos sustitutos.
- Licencia Apache-2.0, que permite uso comercial; no obstante, el tokenizador se publico con 0 descargas y 0 likes, sin modelo asociado todavia.
- Riesgo de alucinacion: no aplica al artefacto, pero si al modelo que lo consuma; este tokenizador no limita el riesgo de alucinacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k
- Dataset citado en la model card: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio de benchmark de tokenizacion (mencionado en la card): `tokenizer-tax-pl/data/polish` (sin URL publicada)
- Infografia de seleccion de tamano: `assets/ktory_rozmiar.png` dentro del repositorio del modelo
