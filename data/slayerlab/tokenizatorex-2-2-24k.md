# SlayerLab/tokenizatorex-2.2-24k

## Resumen

TOKENIZATOREX 2.2-24k es un tokenizador entrenado específicamente para polaco, publicado por SlayerLab el 12 de diciembre de 2026. Forma parte de la familia TOKENIZATOREX 2.2, disponible en tres tamaños de vocabulario (16k, 24k y 32k), y está diseñado para modelos pequeños del orden de 50 millones de parámetros con dimensión de embedding 512 (el tamaño 32k se recomienda para modelos de 150M como Ogonek-150M).

No es un modelo de lenguaje, sino un vocabulario y conjunto de reglas de segmentación (algoritmo SuperBPE, 25.743 merges) que determina cuántos tokens consume un texto. Su relevancia radica en que, en modelos pequeños, el embedding del vocabulario puede comerse una fracción enorme del presupuesto de parámetros: con 24.000 tokens y d=512, el embedding ocupa 12,29M de parámetros (24,6% de un modelo de 50M con embeddings atados). Este tamaño es el punto de equilibrio elegido según la regla del autor de alcanzar al menos el 90% de la compresión en bytes por token del vocabulario de 32k sobre el corpus de evaluación BZP (93,6% en el caso de 24k).

La versión 2.2.1 incluida en la paquete incorpora correcciones tras un red team: codificación lineal de cadenas largas de dígitos (100.000 dígitos en ~0,08 s frente a ~14 s), normalización de espacios Unicode a espacio simple y tokens de fecha que reducen las fechas ISO y polacas a 4 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE (BPE en dos etapas: dentro de pre-tokens y a través de espacios, hasta 4 palabras por superword), byte-level sin token UNK |
| Parametros totales | No aplica (vocabulario de 24.000 tokens; el embedding asociado a d=768 supone 18,43M de parámetros y a d=512, 12,29M) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no tiene ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) como idioma objetivo; inglés (en) soportado pero con peor compresión |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (librería `tokenizers`) |

## Arquitectura y entrenamiento

El tokenizador emplea SuperBPE: una primera etapa de BPE convencional dentro de cada pre-token y una segunda etapa que fusiona secuencias a través de espacios, con un máximo de 4 palabras por superword y excluyendo dígitos salvo en los tokens de fecha añadidos en 2.2.1. El total de merges es de 25.743, calculados a partir del `tokenizer.json`. El pre-tokenizador usa el patrón `[^\r\n.!?;:…]+[.!?;:…]*|[.!?;:…]+|[\r\n]+`.

La normalización aplica composición canónica NFC más la conversión de espacios de la categoría Zs distintos de U+0020 (NBSP U+00A0, thin space U+2009, narrow NBSP U+202F, etc.) a espacio simple; no aplica NFKC, no compone ligaduras y no modifica mayúsculas. Tabuladores, saltos de línea y caracteres zero-width permanecen intactos.

Los dígitos se agrupan de tres en tres desde la derecha mediante 2.210 merges forzados (00–99, 000–999 y sus variantes con espacio), y desde 2.2.1 las cadenas largas se cortan primero en bloques de hasta 30 dígitos. Los tokens especiales se limitan a uno solo, `<|endoftext|>` en el ID 23999; no hay PAD, BOS ni EOS, y no contiene token UNK por construcción byte-level. El entrenamiento usó el dataset `SlayerLab/hplt-v3-pl-cleaned`. No se documentan fases de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Segmentación y codificación de texto polaco con compresión de 4,6851 bytes por token sobre el corpus BZP (frente a 5,0041 del tamaño 32k y 4,2983 del 16k).
- Codificación byte-level: cualquier secuencia de bytes puede codificarse, sin token UNK.
- Agrupación de importes, NIP y REGON: un importe como `1 234 567,89 zł` ocupa 6 tokens, un NIP 4 tokens y un REGON de 9 dígitos 3 tokens.
- Fechas en formato ISO y polaco en 4 tokens (tokens `-XX`, `XX.` y ` XX.`).
- Normalización NFC y de espacios Unicode a espacio simple.
- Codificación lineal de cadenas de hasta 100.000 dígitos (~0,08 s).
- Velocidad de codificación en CPU de 1,749 MB/s sobre el corpus BZP (mediana sobre 100 documentos, 3 repeticiones, Intel64).
- Robustez frente a entrada en NFD: factor 1,000× (frente a 1,6223× en la versión V0).
- Round-trip: 711/800 ficheros idénticos byte a byte tras normalización de espacios; 800/800 módulo NFC y espacios Zs.
- No incluye capacidades de generación, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un componente de tokenización.

## Casos de uso

- Preprocesado de corpus polacos para entrenar modelos pequeños: el vocabulario de 24k reduce el coste del embedding a 12,29M parámetros con d=512 (24,6% de un modelo de 50M), permitiendo dedicar más parámetros a las capas transformer.
- Modelos en dispositivos con recursos limitados (móvil, navegador): con un vocabulario de 24.000 entradas, la tabla de embedding cabe en presupuestos de memoria muy reducidos, coherente con el caso de uso declarado de "teléfono/navegador".
- Tokenización de documentos financieros y administrativos polacos: la agrupación de importes en 6 tokens y de identificadores fiscales (NIP en 4, REGON en 3) reduce la longitud de secuencia en facturas y formularios, donde estos campos aparecen repetidamente.
- Normalización de fechas en pipelines de extracción documental: fechas ISO (`2024-01-19`) y polacas (`19.01.2024`) consumen 4 tokens cada una, lo que abarata el entrenamiento y la inferencia sobre documentos con muchas fechas.
- Codificación de logs o datos numéricos masivos: el corte en bloques de 30 dígitos con codificación lineal permite procesar cadenas de hasta 100.000 dígitos en ~0,08 s, adecuado para pipelines de ingesta de registros numéricos.
- Integración en pipelines de tokenización en CPU sin GPU: la velocidad de 1,749 MB/s sobre BZP permite tokenizar corpus de decenas de megabytes en minutos en un portátil.
- Evaluación comparativa de vocabularios: la métrica de bytes por token sobre BZP (4,6851) sirve como referencia para decidir entre 16k, 24k y 32k según el presupuesto de parámetros del modelo.

## Benchmarks y rendimiento

Tabla de mediciones del autor (método `tkx_v22/pomiar.py`, encode de HF con `add_special_tokens=False`, 11–12 de diciembre de 2026, CPU Intel64). BZP: 800 anuncios, 17,53 MB, muestra fuera del entrenamiento del vocabulario. PL general: suma de bytes/token sobre 12 dominios de `tokenizer-tax-pl/data/polish` más sib200-PL. Derecho: `dziennik_ustaw`. EN: sib200-eng (control). Código: ficheros `.py` de la raíz del repositorio (control).

| Tokenizer | Vocabulario | BZP (bytes/token) | PL general | Derecho | EN | Código | Embedding d=768 | Importe/NIP/REGON | CPU MB/s |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| TOKENIZATOREX 2.2-32k | 32.000 | 5,0041 | 4,5112 | 4,1454 | 2,7182 | 1,7711 | 24,58M | 6/4/3 | 1,761 |
| TOKENIZATOREX 2.2-24k | 24.000 | 4,6851 | no disponible | no disponible | no disponible | no disponible | 18,43M | 6/4/3 | 1,749 |
| TOKENIZATOREX 2.2-16k | 16.000 | 4,2983 | no disponible | no disponible | no disponible | no disponible | 12,29M | no disponible | no disponible |

Datos adicionales declarados por el autor: 7,46% de tokens muertos sobre los corpus de evaluación; round-trip 711/800 byte a byte y 800/800 módulo NFC y espacios Zs; robustez NFD de 1,000×.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador en sí; el consumo de memoria relevante es la tabla de embedding del modelo que lo use (18,43M parámetros con d=768, 12,29M con d=512, en pesos de 16 bits ~36,9 MB y ~24,6 MB respectivamente).
- GPU: no requiere GPU; la medición publicada se hizo en CPU Intel64 (portátil).
- GPU de consumo: irrelevante para el tokenizador, que corre en CPU.
- Despliegue: librería `tokenizers` de Hugging Face (verificado con tokenizers 0.23.3 y Python 3.12) cargando `tokenizer.json` mediante `Tokenizer.from_file`. No se ha publicado compatibilidad con vLLM, llama.cpp, Ollama o TGI, porque es un vocabulario para entrenamiento y tokenización previa.
- Latencia y throughput: 1,749 MB/s de mediana en codificación sobre BZP (100 documentos, 3 repeticiones); ~0,08 s para una cadena de 100.000 dígitos.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | BZP (bytes/token) | Embedding d=768 | Idiomas | Licencia |
|---|---:|---:|---:|---|---|
| TOKENIZATOREX 2.2-24k | 24.000 | 4,6851 | 18,43M | pl, en | Apache 2.0 |
| TOKENIZATOREX 2.2-32k | 32.000 | 5,0041 | 24,58M | pl, en | Apache 2.0 |
| TOKENIZATOREX 2.2-16k | 16.000 | 4,2983 | 12,29M | pl, en | Apache 2.0 |

Regla de selección publicada por el autor (PROTOKOL §6): para modelos de ~50M se elige el vocabulario más pequeño que alcance al menos el 90% del rendimiento en bytes por token del de 32k sobre BZP; 24k lo cumple (93,6%) y 16k no (85,9%). Para 150M se elige 32k, porque 24k no llega al 98% del resultado de 32k. No se han publicado en la información disponible comparaciones con tokenizadores externos como los de BERT polaco, Llama o GPT.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite prompts; es un vocabulario para entrenar o tokenizar.
- Vocabulario orientado al polaco: el inglés y el código se codifican con un coste notablemente peor que los tokenizadores globales (la tabla declara 2,7182 bytes/token en EN y 1,7711 en código para el tamaño 32k, ambos por debajo de los valores en polaco).
- El round-trip no es byte a byte en todos los casos: la entrada en NFD devuelve NFC y los espacios Unicode (NBSP, thin space, etc.) se convierten en espacios simples; 711 de 800 ficheros coinciden exactamente.
- 7,46% de tokens muertos en los corpus de evaluación: parte del presupuesto de vocabulario no se usa.
- No se debe sustituir el vocabulario de un modelo ya entrenado sin re-entrenar el embedding: el modelo dejaría de entender los IDs.
- Los resultados de calidad del modelo Ogonek con la versión 2.1 no son aplicables a 2.2, que es un tokenizador distinto.
- Ausencia de tokens PAD, BOS y EOS y de token UNK: el usuario debe añadirlos explícitamente y ampliar el embedding si los necesita.
- En el tamaño 16k faltan los tokens ` 94.` a ` 99.` para fechas, por agotarse la reserva de tokens muertos reutilizados.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación de avisos.
- Cifras de benchmarks limitadas: solo se publican datos comparativos completos para el tamaño 32k; para 24k y 16k únicamente se ofrece bytes/token en BZP y embedding.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/tokenizatorex-2.2-24k
- Dataset de entrenamiento: https://huggingface.co/datasets/SlayerLab/hplt-v3-pl-cleaned
- Tamaño 32k de la familia: https://huggingface.co/SlayerLab/tokenizatorex-2.2-32k (referenciado en la model card)
- Tamaño 16k de la familia: https://huggingface.co/SlayerLab/tokenizatorex-2.2-16k (referenciado en la model card)
- Repositorio de código de la librería: https://github.com/huggingface/tokenizers
