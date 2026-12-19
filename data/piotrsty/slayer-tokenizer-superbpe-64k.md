# PiotrSty/slayer-tokenizer-superbpe-64k

## Resumen

Slayer Tokenizer SuperBPE-64k es un tokenizador byte-level basado en SuperBPE con un vocabulario de 63 964 tokens, desarrollado por PiotrSty. Forma parte de una familia de tokenizadores de cuatro tamanos (32k, 64k, 128k y 256k) disenados para texto en polaco e ingles, con un corpus de entrenamiento que incluye codigo y JSON de agentes.

El tokenizador emplea una receta en dos etapas: un BPE byte-level sin normalizacion (lossless) con regex cl100k-r2l y los 256 tokens de byte completos, seguido de una etapa SuperBPE con maxlen=32 y max_sym=8. Su principal propuesta de valor es la reversibilidad total (round-trip del 100 %, incluidos saltos de linea, NFD y caracteres NUL) junto con una fertility baja en polaco (1,28) e ingles (1,06), lo que lo hace relevante para pipelines que necesitan tokenizacion exacta y eficiente en entornos multilingues polaco-ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE en dos etapas) |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tokenizador; el repositorio no detalla el formato de los ficheros) |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema SuperBPE en dos etapas. La etapa 1 aplica BPE byte-level sin normalizacion (lossless), usando el patron regex cl100k-r2l y manteniendo los 256 tokens de byte completos. La etapa 2 aplica SuperBPE con maxlen=32 y max_sym=8, lo que permite fusionar secuencias de tokens mas largas que en un BPE estandar y reduce la fertility resultante.

El corpus de entrenamiento tiene la siguiente composicion: polaco 0,40, ingles 0,35, codigo 0,15 y JSON de agentes 0,10. El vocabulario final es de 63 964 tokens. La propiedad lossless se verifica mediante round-trip del 100 % sobre cualquier texto, incluidos NFD y saltos de linea, y se presenta como condicion de entrada al ranking. No se detalla el numero total de tokens del corpus ni si hubo etapas adicionales de ajuste.

## Capacidades

- Tokenizacion byte-level reversible (round-trip del 100 %, lossless), incluidos saltos de linea, NFD y NUL.
- Vocabulario de 63 964 tokens con fertility de 1,28 en polaco y 1,06 en ingles sobre un conjunto held-out de 1341 muestras en PL y 635 en EN.
- Cobertura de los 256 tokens de byte completos, lo que garantiza codificacion de cualquier byte sin fallback.
- Entrenado con mezcla de polaco, ingles, codigo y JSON de agentes, lo que favorece su uso en pipelines de agentes y generacion de codigo.
- Etiquetado como `token-classification` en el pipeline de Hugging Face.
- No es un modelo generativo: no dispone de capacidades de razonamiento, tool calling ni agentes por si mismo.

## Casos de uso

- Tokenizacion de texto polaco en produccion: la fertility de 1,28 reduce el numero de tokens por palabra frente a tokenizadores multilingues genericos, lo que abarata el coste por token en APIs de inferencia.
- Pipelines bilingues polaco-ingles: la combinacion de fertility baja en ambos idiomas (1,28 y 1,06) permite usar un unico tokenizador sin degradar la eficiencia en ninguna de las dos lenguas.
- Serializacion de JSON para agentes: el 10 % del corpus de entrenamiento es JSON de agentes, por lo que las estructuras de tool calling y mensajes de agente se tokenizan de forma compacta.
- Generacion y analisis de codigo: el 15 % del corpus es codigo, lo que mejora la compresion de identificadores y sintaxis en comparacion con tokenizadores centrados solo en texto natural.
- Verificacion de integridad en pipelines de datos: el round-trip del 100 % permite tokenizar y detokenizar sin perdida, util en procesos de auditoria, anonimizacion reversible o almacenamiento comprimido de texto.
- Investigacion en tokenizacion comparativa: al existir la familia 32k/64k/128k/256k, sirve para estudiar el efecto del tamano de vocabulario en fertility y en coste computacional.
- Procesamiento de texto con caracteres especiales: la cobertura de NFD, NUL y saltos de linea sin normalizacion lo hace adecuado para corpus que no deben alterarse.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility PL | 1,28 |
| Fertility EN | 1,06 |
| Round-trip | 100 % (lossless), incluidos saltos de linea, NFD y NUL |
| Vocabulario | 63 964 tokens |
| Conjunto de evaluacion | Held-out: 1341 muestras PL + 635 EN |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; al tratarse de un tokenizador, esas metricas no aplican directamente.

## Requisitos de hardware

- No requiere GPU: es un tokenizador, no un modelo neuronal.
- Consumo de memoria despreciable (unos pocos MB para la tabla de vocabulario de 63 964 tokens).
- Despliegue en CPU en cualquier maquina; latencia del orden de microsegundos a milisegundos por secuencia segun implementacion.
- Integrable en bibliotecas de tokenizacion (por ejemplo, tokenizers de Hugging Face) y en pipelines de preprocesado en Python.
- No aplica cuantizacion ni opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, que estan pensadas para modelos generativos.
- Throughput estimado: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Round-trip lossless | Licencia |
|---|---|---|---|---|
| Slayer SuperBPE-64k | 63 964 | pl, en | Si (100 %) | Apache-2.0 |
| Slayer SuperBPE-32k / 128k / 256k | 32k / 128k / 256k | pl, en | Si (segun la familia) | Apache-2.0 |
| Tokenizadores BPE multilingues genericos (p. ej. cl100k) | ~100k | multilingue | No garantizado | segun proveedor |

La comparativa detallada con tokenizadores concretos (cl100k, Llama, etc.) no esta disponible en la informacion proporcionada; solo se confirma la existencia de la familia 32k/64k/128k/256k del mismo autor.

## Limitaciones y advertencias

- Solo cubre polaco e ingles de forma optimizada; el rendimiento en otros idiomas no esta documentado y previsiblemente sera peor.
- La fertility se ha medido sobre un conjunto held-out concreto (1341 PL + 635 EN); puede variar en dominios distintos a los del corpus de entrenamiento.
- No es un modelo generativo: no puede usarse para tareas de generacion, razonamiento ni agentes por si mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos del corpus de entrenamiento (no detallados en la model card).
- El formato exacto de los ficheros del tokenizador no se especifica en la informacion disponible; habra que inspeccionar el repositorio antes de integrarlo en produccion.
- El pipeline declarado es `token-classification`, lo que puede resultar confuso si se espera un pipeline de tokenizacion; conviene revisar la configuracion al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-64k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
