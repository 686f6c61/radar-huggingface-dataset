# SlayerLab/tokenizatorex-2.2-16k

## Resumen

TOKENIZATOREX 2.2-16k es un tokenizador de vocabulario cerrado (16 000 tokens) desarrollado por SlayerLab, disenado especificamente para modelos pequenos de lengua polaca con presupuesto de memoria muy ajustado. No es un modelo de lenguaje: es el componente de tokenizacion (el fichero `tokenizer.json` y sus artefactos asociados) que se usaria para entrenar o servir un modelo de aproximadamente 50 millones de parametros en entornos de CPU, telefono o navegador. Forma parte de la familia TOKENIZATOREX 2.2, que se publica en tres tamanos de vocabulario (16k, 24k y 32k) y cuya version 2.2.1 incorpora correcciones tras un ejercicio de red team.

El problema que aborda es el coste de los embeddings en modelos diminutos: con dimension de embedding d=768, un vocabulario de 16k supone 12,29 millones de parametros, el 8,2 % de un modelo de 150M con embeddings atados (tied). Frente al tamano de 32k de la misma familia, este 16k reduce el vocabulario a la mitad pero empeora la compresion de 5,0041 a 4,2983 bytes por token sobre el corpus de referencia BZP, es decir, un 24,44 % mas de tokens para el mismo texto. El autor lo recomienda solo como opcion de emergencia para modelos de ~50M con un limite duro de RAM.

La relevancia actual es acotada pero concreta: los tokenizadores suelen quedar fuera del foco, y esta ficha documenta con numeros medidos (compresion, resistencia a normalizacion Unicode, velocidad en CPU, porcentaje de tokens muertos) las decisiones de diseno que afectan directamente al coste de entrenamiento e inferencia de modelos pequenos en polaco. La ficha describe el tokenizador, no un modelo generativo, por lo que las secciones de capacidades, benchmarks y hardware se interpretan en ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE en dos etapas (BPE intra-pre-token + merges a traves de espacios, maximo 4 palabras), byte-level, sin UNK |
| Parametros totales | No aplica (tokenizador); el embedding asociado con d=768 es de 12,29M parametros (8,2 % de un modelo de 150M, tied) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (principal) e ingles (soporte debil) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`, verificado con tokenizers 0.23.3 y Python 3.12) |

Datos adicionales medidos por el autor: tamano de vocabulario 16 000 tokens; un unico token especial `<|endoftext|>` con ID 15999; sin PAD, BOS ni EOS; compresion de 4,2983 bytes por token en BZP; 3,84 % de tokens muertos en los corpus de evaluacion; velocidad de codificacion en CPU de 1,786 MB/s sobre BZP.

## Arquitectura y entrenamiento

El tokenizador sigue el esquema SuperBPE ya usado en la version V0 de la familia: una primera etapa de BPE convencional dentro de los pre-tokens y una segunda etapa de merges que atraviesa espacios, con un maximo de cuatro palabras por superword y sin incluir digitos en los superwords (salvo los tokens de fecha anadidos en 2.2.1). El numero exacto de merges y alias se documenta en el `manifest.json` incluido en el paquete; los alias no generan IDs nuevos. El vocabulario se entreno sobre el dataset `SlayerLab/hplt-v3-pl-cleaned`, de tematica polaca.

La normalizacion aplica NFC y convierte cualquier espacio Unicode de la categoria Zs distinto de U+0020 (NBSP U+00A0, thin space U+2009, narrow NBSP U+202F, etc.) en un espacio simple; no aplica NFKC, no compone ligaduras y no modifica mayusculas. Los tabuladores, saltos de linea y caracteres de ancho cero se preservan. La segmentacion de fragmentos usa el patron `[^\r\n.!?;:…]+[.!?;:…]*|[.!?;:…]+|[\r\n]+`. El tratamiento de cifras agrupa digitos de tres en tres desde la derecha con 2210 merges forzados (00-99, 000-999 y variantes con espacio); desde 2.2.1 los flujos largos de digitos se cortan primero en bloques de como maximo 30 cifras, lo que reduce el coste de codificar 100 000 digitos de unos 14 s a unos 0,08 s sin alterar la segmentacion de numeros de hasta 30 cifras. La version 2.2.1 anade ademas tokens de fecha (`-XX`, `XX.`, ` XX.` para XX entre 00 y 99), de modo que `2024-01-19` y `19.01.2024` cuestan 4 tokens; en el tamano 16k faltan los tokens ` 94.` a ` 99.` porque se agoto la reserva de tokens muertos reutilizados.

## Capacidades

- Tokenizacion byte-level sin token UNK: cualquier texto de entrada se puede codificar, incluidos bytes invalidos o secuencias fuera de vocabulario.
- Compresion razonable en polaco general (4,5112 bytes por token) y en textos legales (4,1454), con 4,2983 en el corpus BZP de anuncios.
- Manejo determinista de cifras: importes como `1 234 567,89 zl` se codifican en 6 tokens, NIP en 4 y REGON de 9 digitos en 3.
- Codificacion de fechas ISO y polacas en 4 tokens gracias a los tokens dedicados de 2.2.1.
- Estabilidad ante normalizacion Unicode: factor NFD de 1,000x (frente a 1,6223x en V0) y round-trip de 711 de 800 casos byte a byte tras normalizar espacios, y 800 de 800 modulo NFC y espacios Zs.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un componente de preprocesado.
- Soporte multilingue limitado: el ingles se codifica con un coste claramente peor que el de tokenizadores globales (2,7182 bytes por token) y el codigo Python tambien empeora (1,7711).

## Casos de uso

- Entrenamiento de un modelo de ~50M en polaco con limite duro de RAM: el vocabulario de 16k mantiene el embedding en 12,29M parametros con d=768 (8,2 % del presupuesto de un modelo de 150M atado), lo que permite ajustar el modelo completo en memoria de un dispositivo de gama baja.
- Inferencia en navegador o telefono: al ser un tokenizador byte-level puro con velocidad de 1,786 MB/s en CPU, se puede ejecutar en el cliente sin dependencias de GPU y con un coste de codificacion predecible.
- Preprocesado de textos legales polacos: la compresion de 4,1454 bytes por token en el corpus de derecho y el tratamiento de fechas en 4 tokens lo hacen adecuado para pipelines de documentos administrativos donde las fechas y los identificadores fiscales son frecuentes.
- Normalizacion de datos de entrada con Unicode heterogeneo: la conversion de espacios Zs y la aplicacion de NFC reducen la variabilidad de textos copiados de PDF, web o correo antes de alimentar un modelo.
- Extraccion de entidades numericas: la segmentacion determinista de NIP, REGON e importes permite construir reglas o modelos ligeros de deteccion de identificadores sin ambiguedad de tokenizacion.
- Prototipado de modelos pequenos en entornos con presupuesto de memoria estricto: como opcion de emergencia cuando el tamano de 24k no cabe, aceptando el coste del 24,44 % mas de tokens frente a la variante de 32k.
- Evaluacion comparativa de tokenizadores: sirve como referencia para medir el impacto del tamano de vocabulario en la compresion y en el coste de embedding de modelos pequenos en polaco.

## Benchmarks y rendimiento

El autor publica mediciones propias de compresion y velocidad, no resultados de benchmarks de modelos. La tabla siguiente recoge los datos disponibles del tamano 16k y, cuando se indica, la comparacion con los otros tamanos de la familia.

| Metrica | 16k | 24k | 32k |
|---|---:|---:|---:|
| Vocabulario | 16 000 | 24 000 | 32 000 |
| BZP (bytes/token) | 4,2983 | 4,6851 | 5,0041 |
| Embedding d=768 (M params) | 12,29 | 18,43 | 24,58 |
| Embedding d=512 (M params) | 8,19 | 12,29 | 16,38 |
| Cuota en modelo de 150M (d=768, tied) | 8,2 % | 12,3 % | 16,4 % |
| Cuota en modelo de 50M (d=768, tied) | 24,6 % | 36,9 % | 49,2 % |
| Velocidad CPU (MB/s, BZP) | 1,786 | no disponible | 1,76 |

Otras metricas del 16k reportadas por el autor: polaco general 4,5112 bytes por token, derecho 4,1454, ingles 2,7182, codigo 1,7711; tokens muertos 3,84 % en los corpus de evaluacion; factor NFD 1,000x; round-trip 711/800 byte a byte y 800/800 modulo NFC y espacios Zs; importe, NIP y REGON en 6, 4 y 3 tokens respectivamente. No se han publicado resultados de benchmarks de modelos en la informacion disponible, y el autor advierte que los resultados de calidad de la version 2.1 (BPB de Ogonek) no son aplicables a 2.2 porque el tokenizador es distinto.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador; el consumo lo determina el modelo que lo use. Como referencia, el embedding asociado ocupa 12,29M parametros con d=768, es decir, unos 49 MB en FP32 o unos 25 MB en FP16.
- GPU recomendadas: ninguna especifica; el tokenizador se ejecuta en CPU. Para el modelo que lo acompanie, el autor apunta a telefonos y navegadores como destino.
- GPU de consumo: el tokenizador cabe en cualquier CPU moderna; no requiere GPU. La velocidad medida es de 1,786 MB/s en un Intel64 de portatil.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (verificado con la version 0.23.3 y Python 3.12) mediante `Tokenizer.from_file("tokenizer.json")`; al ser un fichero JSON estandar, es compatible con los pipelines que acepten tokenizadores de Hugging Face.
- Latencia y throughput: la codificacion de 100 000 digitos tarda aproximadamente 0,08 s desde la correccion 2.2.1 (frente a unos 14 s antes); el resto de metricas de latencia no estan disponibles.

## Comparativa con modelos similares

La comparacion natural es con los otros tamanos de la misma familia y con tokenizadores polacos de referencia, para los que no se dispone de mediciones en la informacion proporcionada.

| Tokenizador | Vocabulario | BZP (bytes/token) | Embedding d=768 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| TOKENIZATOREX 2.2-16k | 16 000 | 4,2983 | 12,29M | Apache 2.0 | Hugging Face |
| TOKENIZATOREX 2.2-24k | 24 000 | 4,6851 | 18,43M | Apache 2.0 | Hugging Face |
| TOKENIZATOREX 2.2-32k | 32 000 | 5,0041 | 24,58M | Apache 2.0 | Hugging Face |
| Tokenizadores polacos de referencia (p. ej. HerBERT, Allegro) | no disponible | no disponible | no disponible | no disponible | no disponible |

El propio autor aplica una regla de seleccion: para un modelo de ~50M se elige el vocabulario mas pequeno que alcance al menos el 90 % de los bytes por token del tamano 32k en BZP; el 24k cumple (93,6 %) y el 16k no (85,9 %). Para 150M se elige 32k porque 24k no alcanza el 98 % del resultado de 32k.

## Limitaciones y advertencias

- El vocabulario esta optimizado para polaco: el ingles y el codigo se codifican con un coste claramente peor que el de tokenizadores globales (2,7182 y 1,7711 bytes por token respectivamente).
- No se debe sustituir el vocabulario de un modelo ya entrenado sin reentrenar el embedding: el modelo dejaria de entender los tokens.
- Los resultados de calidad de la version 2.1 no son extrapolables a 2.2, porque el tokenizador es distinto.
- El decodificado no siempre es byte a byte: el texto en NFD vuelve en NFC y los espacios Unicode (NBSP, thin space, etc.) vuelven como espacios simples. Solo 711 de 800 casos se recuperan byte a byte tras normalizar espacios.
- En el tamano 16k faltan los tokens ` 94.` a ` 99.` por agotamiento de la reserva de tokens muertos, lo que puede encarecer algunas fechas.
- No incluye PAD, BOS ni EOS: hay que anadirlos y ampliar el embedding si el modelo los necesita.
- El 3,84 % de tokens muertos en los corpus de evaluacion desperdicia parte del presupuesto de vocabulario.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los medidos.
- Al ser un tokenizador y no un modelo, no hay sesgos de generacion ni riesgo de alucinacion propios; los riesgos dependen del modelo que lo utilice.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-16k
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Repositorio de la familia: no disponible
- Paper o blog tecnico: no disponible
- Demo: no disponible
