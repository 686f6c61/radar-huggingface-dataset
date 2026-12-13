# nesicn/nc-turkce-bpe-128k-qwen3.8-27b

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un **tokenizer** para turco: una extensión del vocabulario del tokenizer de Qwen3.8-27B con el diccionario turco de NC-128k, un BPE byte-level entrenado desde cero sobre corpus turco por el mismo autor (nesicn). El objetivo es reducir el coste en tokens del turco, un idioma con morfología aglutinante que el tokenizer original de Qwen fragmenta en exceso. Según la model card, el resultado es una reducción del 36,4 % en tokens para turco (de 312,5 a 197,6 tokens por 1.000 caracteres) y una mejora del F1 de frontera morfológica de 32,55 a 57,31, a cambio de un aumento del 4,3 % en inglés y una reducción del 3,0 % en código.

El tokenizer mantiene el tamaño de vocabulario original (248.077) y los IDs de los tokens especiales. Los 103.136 tokens del diccionario NC sustituyen a los 103.136 tokens de mayor ID del tokenizer de Qwen3.8-27B; el resto de IDs no cambia. Se aplicó además una "reparación de accesibilidad" sobre la lista de merges: 27.234 reglas adicionales (de 256.186 a 283.420) para que 37.816 tokens de Qwen que habían quedado inalcanzables vuelvan a poder construirse, mitigando el impacto en inglés y código.

Es relevante para quien entrene o ajuste modelos Qwen en turco y quiera mejorar la eficiencia por token, pero **no es un modelo utilizable directamente**: los nuevos tokens ocupan IDs cuyos embeddings en el modelo original corresponden a otros tokens, y no están entrenados. El autor lo advierte de forma explícita y proporciona `merged-to-original-token-ids.json` para inicializar embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE byte-level (extensión de vocabulario sobre Qwen3.8-27B) |
| Parametros totales | no disponible (no es un modelo de pesos; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo Qwen3.8-27B al que se asocie) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, merged-to-original-token-ids.json |

| Parametro adicional | Valor |
|---|---|
| Tamano de vocabulario | 248.077 (igual que Qwen3.8-27B) |
| Tokens NC insertados | 103.136 (sustituyen a los 103.136 IDs mas altos de Qwen) |
| Reglas de merge | 283.420 (256.186 originales del merge + 27.234 de reparacion) |
| Clase de tokenizer | PreTrainedTokenizerFast (en lugar de Qwen2Tokenizer) |
| Compatibilidad transformers | 5.22.2 (carga como TokenizersBackend o Qwen3_5Tokenizer) |

## Arquitectura y entrenamiento

El componente es un tokenizer BPE byte-level. El proceso de construccion, descrito en la model card, parte del `tokenizer.json` de NC-128k, que se convierte al formato de texto que espera la herramienta `bpe-tokenizer-editor` 0.2.0 (token byte a texto, espacio a `▁`, byte suelto a `<0xXX>`). Se descartaron 163 tokens de NC que eran fragmentos UTF-8 incompletos y no podian convertirse a texto. Despues se ejecuta `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=248077)`, de modo que las reglas de merge de NC se anteponen a las del tokenizer de Qwen.

No se conservan los tokens de un solo caracter, los de formato `<…>`/`[…]`, los especiales, los ya presentes en NC ni los fragmentos UTF-8 incompletos de los caracteres base de NC. El resto se rellena por orden de ID y se descartan los de ID mas alto. La innovacion tecnica destacable es la reparacion de accesibilidad: como las reglas de NC se aplican primero, 37.816 tokens de Qwen dejaban de poder construirse desde sus propios caracteres; se anadieron 27.234 reglas al final de la lista (por ejemplo, `tur` + `n` → `turn`) para restaurar esas rutas. Se descarto usar `ignore_merges=true` porque `transformers`, al cargar con `Qwen3_5Tokenizer`, ignora ese ajuste y produciria segmentaciones distintas segun el cargador.

No hay entrenamiento de pesos ni de embeddings: el repositorio solo contiene artefactos de tokenizacion. No se dispone de datos sobre corpus de entrenamiento de NC-128k mas alla de que es un BPE turco entrenado desde cero, ni sobre el modelo Qwen3.8-27B (arquitectura, tokens de entrenamiento, RLHF/DPO), que no forma parte de esta informacion.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas: `decode(encode(x)) == x` en todos los textos de prueba y sin generar `<unk>`.
- Reduccion del coste en tokens para turco: 197,6 frente a 312,5 tokens por 1.000 caracteres (−36,4 %).
- Mejora de la segmentacion morfologica del turco: F1 de frontera de 32,55 a 57,31.
- Segmentacion mas natural de palabras turcas derivadas: `evlerimizden` → `ev · lerimizden`, `ogretmenlerimize` → `ogretmen · lerimize`, `Cumhurbaskanligi` como token unico.
- Mantenimiento del ingles y el codigo con impacto controlado: +4,3 % tokens en ingles y −3,0 % en codigo.
- Conservacion de los IDs de tokens especiales y del tamano de vocabulario original.
- Normalizador, pre-tokenizador, decoder, plantilla y plantilla de chat identicos a los del tokenizer de destino.
- No incluye capacidades de generacion, tool calling, agentes, vision ni audio: es exclusivamente un tokenizer.

## Casos de uso

- **Ajuste fino de Qwen3.8-27B para turco con menor coste por token**: al reducir un 36,4 % los tokens de entrada y salida en turco, se abaratan las fases de preentrenamiento continuado y fine-tuning, y se aprovecha mejor la ventana de contexto del modelo para el mismo texto.
- **Inferencia en turco con menor latencia y coste de API**: al necesitar menos tokens por prompt y por respuesta, se reduce el tiempo de generacion y el gasto en servicios de inferencia que facturan por token, siempre que se haya reentrenado el modelo con el nuevo vocabulario.
- **Sistemas de recuperacion (RAG) sobre documentacion turca**: los indices de embeddings de texto tokenizado y los recortes de contexto se benefician de una representacion mas compacta del mismo contenido, lo que permite incluir mas pasajes en la ventana del modelo.
- **Procesamiento de lenguaje natural turco clasico**: analisis morfologico, etiquetado y segmentacion de palabras derivadas, donde la mejora de F1 de frontera morfologica (32,55 → 57,31) se traduce en unidades mas limpias para modelos downstream.
- **Investigacion sobre extension de vocabulario multilingue**: sirve como caso reproducible de sustitucion de los IDs mas altos de un tokenizer y de reparacion de merges, con scripts y criterios de aceptacion documentados.
- **Evaluacion comparativa de tokenizers para turco**: util para medir tokens por 1.000 caracteres, fertility y F1 morfologico frente al tokenizer original de Qwen y frente a NC-128k puro en un mismo corpus de prueba.
- **Preprocesado de pipelines de traduccion turco-ingles**: permite cuantificar el equilibrio de coste entre ambos idiomas (+4,3 % en ingles, −36,4 % en turco) antes de decidir el vocabulario de un modelo bilingue.

## Benchmarks y rendimiento

La model card proporciona metricas de tokenizacion, no benchmarks de modelos. Se recogen a continuacion tal como se publican (la tabla original queda truncada en el material disponible, por lo que algunas celdas no se pueden reproducir).

| Metrica | Qwen3.8-27B | Este tokenizer | Variacion |
|---|---|---|---|
| Tokens turco por 1.000 caracteres | 312,5 | 197,6 | −36,4 % |
| F1 de frontera morfologica (turco) | 32,55 | 57,31 | +24,76 puntos |
| Tokens ingles | referencia | +4,3 % | empeora |
| Tokens codigo | referencia | −3,0 % | mejora |
| Tokens ingles (sin reparacion de merges) | referencia | +13,7 % | empeora |
| Tokens codigo (sin reparacion de merges) | referencia | +3,9 % | empeora |
| Perdida en decodificacion | — | ninguna (`decode(encode(x)) == x`) | — |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene pesos de modelo (0.0 GB); la carga del tokenizer es practicamente instantanea y no requiere GPU.
- El coste real de hardware depende del modelo Qwen3.8-27B al que se asocie el tokenizer, cuyas especificaciones no estan en la informacion disponible.
- Para reentrenar los embeddings de los 103.136 tokens nuevos hace falta el modelo completo y recursos de entrenamiento proporcionales a su tamano; no se dispone de estimaciones de VRAM.
- Opciones de despliegue del tokenizer: `transformers` (AutoTokenizer), y por extension los servidores que lo consumen (vLLM, TGI, llama.cpp) siempre que acepten el `tokenizer.json` y el modelo haya sido reentrenado con el nuevo vocabulario.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Turco (tok/1.000) | F1 morfologico | Ingles | Codigo | Licencia |
|---|---|---|---|---|---|---|
| Este tokenizer (NC + Qwen3.8-27B) | 248.077 | 197,6 | 57,31 | +4,3 % | −3,0 % | apache-2.0 |
| Qwen3.8-27B (original) | 248.077 | 312,5 | 32,55 | referencia | referencia | segun Qwen (no disponible aqui) |
| NC-128k (BPE turco puro) | 128k (segun nombre) | mejor que Qwen en turco | mejor que Qwen en turco | peor | peor | no disponible |

No se dispone de datos de otros tokenizers comparables (por ejemplo, tokenizers turcos de otros proyectos) en la informacion proporcionada.

## Limitaciones y advertencias

- **No usar directamente con los pesos originales de Qwen3.8-27B**: los tokens nuevos ocupan IDs cuyos embeddings pertenecen a otros tokens en el modelo original; sin inicializar y entrenar esos embeddings, el modelo no funciona correctamente con este tokenizer. El propio autor lo advierte en la model card.
- El tokenizer solo cubre turco e ingles; el resto de idiomas del vocabulario original pierde los 103.136 tokens de ID mas alto, lo que puede degradar la segmentacion en otras lenguas.
- El ingles empeora un 4,3 % en numero de tokens incluso tras la reparacion; sin ella, el empeoramiento era del 13,7 % en ingles y del 3,9 % en codigo.
- 5.420 tokens de Qwen siguen sin ruta de construccion desde tokens del diccionario (por ejemplo, `␣struct`); no se anadieron tokens nuevos para resolverlo.
- La lista de merges crece de 256.186 a 283.420 reglas, lo que anade un coste de computo en la tokenizacion, no cuantificado en la informacion disponible.
- El tokenizer se carga como `PreTrainedTokenizerFast` en lugar de `Qwen2Tokenizer`, y la compatibilidad depende de la version de `transformers` (probado con 5.22.2); versiones distintas pueden segmentar de forma diferente.
- Riesgo de alucinacion y sesgos: no aplica al tokenizer en si, sino al modelo con el que se combine; no hay informacion al respecto.
- Licencia apache-2.0 para el tokenizer; el uso comercial del modelo base queda sujeto a la licencia de Qwen3.8-27B, no disponible en esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-128k-qwen3.8-27b
- Tokenizer NC-128k (vocabulario turco de origen): https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
- Mapa de IDs al tokenizer original: `merged-to-original-token-ids.json` (incluido en el repositorio)
