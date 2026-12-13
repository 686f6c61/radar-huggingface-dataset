# nesicn/nc-turkce-bpe-64k-qwen3.8-27b

## Resumen

`nc-turkce-bpe-64k-qwen3.8-27b` es un tokenizer publicado por el usuario nesicn en Hugging Face, no un modelo de lenguaje completo. Consiste en el tokenizer original de Qwen3.8-27B enriquecido con el vocabulario turco de NC-64k, un BPE de nivel de byte entrenado desde cero sobre corpus turco. El objetivo es reducir el coste en tokens del turco sin degradar el inglés o el código.

La relevancia técnica está en el método: mantiene intacto el tamaño del vocabulario (248.077) y los IDs de los tokens especiales, sustituyendo los 49.401 tokens de mayor ID del tokenizer de Qwen3.8-27B por 49.401 tokens turcos de NC-64k. Además, aplica una reparación de accesibilidad sobre la lista de merges que añade 36.168 reglas nuevas para que los tokens originales de inglés y código sigan siendo construibles.

Los resultados declarados por el autor son una reducción del 33,3 % de tokens en turco (de 312,5 a 207,1 tokens por 1.000 caracteres), una mejora del F1 de frontera morfológica de 32,55 a 57,14, un aumento del 5,7 % en inglés y una reducción del 2,5 % en código. Es un artefacto de tokenización, no un modelo entrenado: no puede usarse directamente con los pesos originales de Qwen3.8-27B sin inicializar y entrenar los embeddings de los nuevos tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (el repositorio no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (heredada del modelo destino Qwen3.8-27B, no especificada en la informacion) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, merges/vocab en formato Hugging Face; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un tokenizer de nivel de byte con codificacion BPE, construido mediante la herramienta `bpe-tokenizer-editor` 0.2.0 y su metodo `merge_from` sobre el tokenizer de Qwen3.8-27B con `max_vocab_size=248077`. Las reglas de merge de NC-64k se colocan antes que las del tokenizer original; los tokens de un solo caracter, los tokens especiales y los duplicados se preservan, y el resto se rellena por orden de ID hasta que los 49.401 tokens de mayor ID del tokenizer original quedan desplazados. Se descartaron 73 tokens de NC que eran fragmentos UTF-8 incompletos.

La innovacion principal es la reparacion de accesibilidad: al anteponer las reglas turcas, 55.084 tokens del tokenizer original dejaban de ser construibles desde sus caracteres, lo que inflaba el ingles un 22,4 % y el codigo un 7,8 %. El autor añade 36.168 reglas de merge al final de la lista (de 252.110 a 288.278 reglas) que reconstruyen esos tokens con prioridad minima, sin alterar los tokens ya construibles. Para 7.673 tokens no existe camino en el vocabulario y se dejan sin reparar. Se descarta `ignore_merges` porque `transformers` lo ignora al cargar con la clase `Qwen3_5Tokenizer`.

## Capacidades

- Tokenizacion de texto turco e ingles con vocabulario BPE de nivel de byte de 248.077 entradas.
- Reduccion del 33,3 % en el numero de tokens para turco respecto al tokenizer original de Qwen3.8-27B.
- Mejora del F1 de frontera morfologica de 32,55 a 57,14 en turco.
- Tokenizacion sin perdida: `decode(encode(x)) == x` en todos los textos de prueba y sin generar `<unk>`.
- Mantiene los IDs de los tokens especiales originales y el tamano del vocabulario.
- Compatibilidad con la libreria `transformers` (carga como `PreTrainedTokenizerFast` o como `TokenizersBackend`/`Qwen3_5Tokenizer` segun la version).
- No incluye capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Extension del vocabulario para ajuste fino de Qwen3.8-27B en turco: se inicializan los embeddings de los nuevos tokens (usando `merged-to-original-token-ids.json` para mapear cada ID a sus fragmentos originales) y se entrena el modelo con este tokenizer para reducir coste por secuencia.
- Reduccion de coste de inferencia en produccion turca: al necesitar un 33,3 % menos de tokens para el mismo texto, baja el coste por peticion y se aprovecha mejor la ventana de contexto en tareas de resumen o RAG sobre documentos turcos.
- Preprocesamiento de corpus turcos para entrenamiento: permite tokenizar grandes volumenes de texto turco con mayor eficiencia y mejor segmentacion morfologica, util para pipelines de datos.
- Evaluacion comparativa de tokenizers: sirve como referencia para medir fertility y F1 morfologico frente a otros tokenizers multilingues en tareas de analisis morfologico del turco.
- Sistemas de busqueda y recuperacion sobre texto turco: una tokenizacion mas fiel a la morfologia mejora la calidad de indices invertidos y de coincidencias lexicas en motores de busqueda.
- Analisis linguistico y NLP academico: el F1 de frontera morfologica de 57,14 lo hace util para tareas de segmentacion de morfemas y estudios de aglutinacion en turco.
- Integracion en pipelines de CI/CD para validacion de tokenizers: las comprobaciones de no perdida y de igualdad entre `transformers` y `tokenizer.json` permiten usarlo como caso de prueba de regresion.

## Benchmarks y rendimiento

| Metrica | Este tokenizer | Qwen3.8-27B (original) | NC-64k |
|---|---|---|---|
| Tokens turco por 1.000 caracteres | 207,1 | 312,5 | no disponible en la informacion |
| Variacion turco | -33,3 % | referencia | no disponible |
| F1 frontera morfologica | 57,14 | 32,55 | no disponible |
| Variacion ingles | +5,7 % | referencia | no disponible |
| Variacion codigo | -2,5 % | referencia | no disponible |
| Perdida en decodificacion | ninguna | ninguna | no disponible |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: es un tokenizer y su inferencia es de CPU.
- Tamano del repositorio: 0,0 GB segun Hugging Face, por lo que cabe en cualquier equipo.
- Despliegue mediante `transformers` con `AutoTokenizer.from_pretrained`.
- Compatible con cualquier framework que consuma `tokenizer.json` (tokenizers, vLLM, TGI) siempre que se respete la lista de merges reparada.
- Latencia y throughput: no disponibles en la informacion, aunque al ser un tokenizer BPE la latencia es del orden de microsegundos por secuencia corta.
- Para usar con pesos reales se necesita ademas el modelo Qwen3.8-27B y recursos de entrenamiento para inicializar y ajustar los nuevos embeddings.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Turco (tok/1.000 car.) | F1 morfologico | Ingles | Licencia |
|---|---|---|---|---|---|
| nc-turkce-bpe-64k-qwen3.8-27b | 248.077 | 207,1 | 57,14 | +5,7 % | Apache 2.0 |
| Qwen3.8-27B original | 248.077 | 312,5 | 32,55 | referencia | no disponible en la informacion |
| NC-64k | 64k (segun nombre) | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de otros tokenizers comparables (por ejemplo, Turkish-BPE o tokenizers multilingues de Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni puede usarse para inferencia sin un modelo de lenguaje asociado.
- No debe usarse directamente con los pesos originales de Qwen3.8-27B: los nuevos tokens ocupan IDs cuyos embeddings originales corresponden a tokens descartados; es imprescindible inicializar y entrenar esos embeddings.
- 7.673 tokens del tokenizer original no son construibles con este vocabulario (por ejemplo, `struct` se fragmenta como `st · ru · ct`), lo que puede inflar ligeramente el conteo en algunos fragmentos de codigo.
- El ingles empeora un 5,7 % en numero de tokens, por lo que no es adecuado para cargas predominantemente inglesas.
- Solo cubre turco e ingles; no hay soporte declarado para otros idiomas.
- Riesgo de sesgo y alucinacion: no aplica al tokenizer, pero se hereda del modelo con el que se combine.
- La licencia Apache 2.0 permite uso comercial del tokenizer, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- La fecha de creacion indicada (2026-11-19) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-64k-qwen3.8-27b
- Tokenizer NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo destino Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta bpe-tokenizer-editor: https://github.com/malibayram/bpe-tokenizer-editor
