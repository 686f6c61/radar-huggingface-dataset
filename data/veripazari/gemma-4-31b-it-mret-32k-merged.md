# veripazari/gemma-4-31B-it-mret-32k-merged

## Resumen

`veripazari/gemma-4-31B-it-mret-32k-merged` es un repositorio de tokenizer, no un modelo completo. Consiste en el tokenizer de `google/gemma-4-31B-it` ampliado con 21.875 tokens turcos aprendidos mediante el método MRET 32K, manteniendo el tamano de vocabulario original de 262.144 entradas. El autor original del trabajo es egeboy35, y VeriPazari (veripazari) lo ha rearchivado y traducido su documentacion al turco como contribucion a la comunidad de IA turca.

El problema que aborda es la ineficiencia de los tokenizers multilingues genericos sobre turco, una lengua aglutinante con morfologia compleja donde el tokenizer base de Gemma fragmenta las palabras en exceso. La propuesta reduce el numero de tokens necesarios por caracter en textos turcos (de 304,3 a 206,4 en promedio sobre textos independientes de 2026) y mejora la alineacion entre raiz y sufijo. El repositorio tiene un tamano de 0.0 GB, confirmando que solo contiene artefactos de tokenizer y no pesos del modelo.

Es relevante ahora porque demuestra una via de adaptacion linguistica de bajo coste: en lugar de reentrenar el modelo, se sustituye el tokenizer y se inicializan las nuevas filas de embedding por media de los subtokens base, dejando el ajuste fino posterior al usuario. El modelo base asociado es un modelo multimodal image-text-to-text de 31B parametros con ventana de contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE sobre modelo base transformer multimodal (image-text-to-text) |
| Parametros totales | No disponible (el repositorio no contiene pesos; el modelo base es de 31B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun el nombre del repositorio y el tokenizer MRET 32K) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene tokenizer) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tokenizer y ficheros de configuracion de transformers; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario BPE de `google/gemma-4-31B-it` (262.144 entradas) y anade 21.875 tokens turcos aprendidos con MRET 32K. Para mantener el tamano de vocabulario se eliminan tokens base que, en una muestra de 300 millones de palabras turcas, no aparecen nunca en ingles, codigo ni documentacion de desarrollo (mayoritariamente escrituras de otros alfabetos); sus identificadores se reutilizan para los nuevos tokens. Todos los demas tokens base y los tokens especiales (`bos`, `eos`, plantilla de chat, ids de configuracion) conservan su identificador original, por lo que la compatibilidad con el modelo base se preserva a nivel de configuracion.

Las nuevas fusiones (merges) se aprendieron sobre conteos de 300 millones de palabras turcas en la mezcla original del pre-tokenizer base (texto web con peso 4x), a partir de caracteres contenidos en tokens MRET, de modo que un token nuevo nunca incluye un limite de token MRET en el punto donde se aprendio. Las nuevas fusiones se colocan antes de las fusiones base, lo que hace que el texto turco se aproxime mas a la segmentacion MRET, pero altera tambien la tokenizacion de ingles y codigo respecto al modelo base (0,990 / 0,966 / 0,932 tokens relativos en ingles, Python y C++). Cada token nuevo es generable de forma directa: codificar su texto aislado produce ese token.

El repositorio incluye codigo de ejemplo para inicializar las nuevas filas de embedding como media de los subtokens base correspondientes, y advierte de que esas filas deben seguir entrenandose mediante continued pretraining. No se documenta RLHF, DPO ni datos de alineacion, al tratarse solo del tokenizer.

## Capacidades

- Tokenizacion BPE optimizada para turco con 21.875 tokens nuevos y vocabulario de 262.144 entradas.
- Reduccion de tokens por caracter en turco: 206,4 de media en textos independientes de 2026 frente a 304,3 del tokenizer base.
- Mejora de morfologia turca: F1 de frontera de 50,84 y precision de raiz de 58,65, frente a 33,31 y 41,48 del base.
- Compatibilidad de identificadores con el modelo base: tokens especiales, plantilla de chat y configuracion sin desplazamientos (0 shifts).
- Soporte de los idiomas tr y en, con impacto medido tambien en tokenizacion de codigo Python y C++.
- Capacidades del modelo base (generacion de texto, razonamiento, vision image-text-to-text, tool calling) no documentadas en esta ficha por tratarse de un repositorio de tokenizer.
- No se documenta soporte explicito de agentes, thinking mode ni audio en la informacion disponible.

## Casos de uso

- Adaptacion linguistica de Gemma 4 31B al turco: se carga el tokenizer, se redimensionan las embeddings con `resize_token_embeddings` y se inicializan las filas nuevas por media de subtokens base, como paso previo a continued pretraining sobre corpus turco.
- Reduccion de coste de inferencia en turco: al necesitar menos tokens por caracter (206,4 frente a 304,3), se reduce el numero de tokens procesados por peticion y, con ello, el coste de computo y la latencia en servicios de generacion en turco.
- Procesamiento de documentos oficiales turcos: el tokenizer rinde mejor en textos del Boletin Oficial de 2026 (208,3 tokens por 1000 caracteres frente a 310,3 del base), adecuado para pipelines de analisis de legislacion y administracion publica.
- Analisis morfologico y busqueda lexica en turco: la mejor alineacion raiz-sufijo (F1 50,84) facilita tareas de stemming, indexacion y recuperacion de informacion sobre corpus turcos aglutinantes.
- Investigacion en tokenizers multilingues: sirve como referencia reproducible para comparar estrategias de expansion de vocabulario (MRET frente a BPE sobre FineWeb) con metricas de tokens por caracter y morfologia.
- Archivado y preservacion de artefactos de la comunidad: al estar rehospedado por VeriPazari con documentacion en turco, facilita el acceso y la citacion del trabajo original de egeboy35 en proyectos locales.
- Evaluacion de impacto en codigo e ingles: util para medir la degradacion de tokenizacion en Python y C++ (0,966 y 0,932 tokens relativos) antes de decidir si compensa adoptar el tokenizer en un pipeline mixto.

## Benchmarks y rendimiento

Resultados publicados en la model card (tokens por 1000 caracteres en turco, menor es mejor; F1 y precision de raiz, mayor es mejor):

| Tokenizer | Vocab | Tokens nuevos | Official 2026 | Wikipedia 2026 | News 2026 | Media independiente | Test propio | Morph F1 | Root acc. | Tokens vs base en/py/C++ | Shifts de ids especiales |
|---|---|---|---|---|---|---|---|---|---|---|---|
| google/gemma-4-31B-it (base) | 262.144 | 0 | 310,3 | 310,4 | 292,2 | 304,3 | 309,4 | 33,31 | 41,48 | 1,000 / 1,000 / 1,000 | 0 |
| gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged | 262.144 | 21.875 | 227,3 | 217,7 | 192,8 | 212,6 | 221,0 | 49,24 | 53,95 | 1,000 / 0,980 / 0,943 | 0 |
| gemma-4-31B-it-mret-32k-merged | 262.144 | 21.875 | 208,3 | 215,2 | 195,7 | 206,4 | 212,9 | 50,84 | 58,65 | 0,990 / 0,966 / 0,932 | 0 |

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un repositorio de tokenizer sin pesos.

## Requisitos de hardware

- El repositorio no contiene pesos, por lo que no requiere VRAM para su uso como tokenizer.
- Para usar el modelo base `google/gemma-4-31B-it` en bfloat16 se estiman aproximadamente 62 GB de VRAM, no confirmado en la informacion disponible.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB o configuraciones multi-GPU; en consumer GPU de 24 GB (RTX 4090) solo cabria con cuantizacion agresiva, dato no documentado en la fuente.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocab | Tokens nuevos | Media independiente (turco) | Morph F1 | Root acc. | Licencia | Estado |
|---|---|---|---|---|---|---|---|
| gemma-4-31B-it-mret-32k-merged (este) | 262.144 | 21.875 | 206,4 | 50,84 | 58,65 | Apache 2.0 | Publico en HF |
| gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged (canbingol) | 262.144 | 21.875 | 212,6 | 49,24 | 53,95 | No disponible | Publico en HF |
| google/gemma-4-31B-it (tokenizer base) | 262.144 | 0 | 304,3 | 33,31 | 41,48 | Apache 2.0 | Publico en HF |

## Limitaciones y advertencias

- Solo contiene el tokenizer: las nuevas filas de embedding deben aprenderse mediante continued pretraining; sin ese paso el modelo no aprovechara los tokens nuevos.
- La tokenizacion de ingles y codigo difiere de la del modelo base (0,990 / 0,966 / 0,932 tokens relativos), por lo que el modelo debe adaptarse tambien a esa segmentacion.
- El autor indica que las variantes que preservan la tokenizacion base de ingles y codigo obtuvieron peores resultados de morfologia turca en sus pruebas.
- El conjunto de test de morfologia no es completamente virgen: se uso en versiones anteriores de MRET, segun advierte la propia model card.
- La seleccion de hiperparametros se fijo con reglas escritas antes de puntuar a los candidatos, pero parte de los datos de 2026 se reservo para ajuste, no solo para evaluacion.
- Riesgo de sesgos y alucinacion del modelo base no evaluado en esta ficha; no hay datos de alineacion ni de evaluacion de sesgos en la informacion disponible.
- Licencia Apache 2.0 declarada en el repositorio; conviene verificar los terminos del modelo base de Google antes de uso comercial combinado.
- El repositorio no incluye pesos, por lo que no es desplegable por si mismo; requiere descargar `google/gemma-4-31B-it` por separado.
- El autor original es egeboy35 y esta version es un rearchivado de VeriPazari; para citacion academica debe referenciarse el repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/gemma-4-31B-it-mret-32k-merged
- Repositorio original del autor: https://huggingface.co/egeboy35/gemma-4-31B-it-mret-32k-merged
- Tokenizer MRET 32K: https://huggingface.co/egeboy35/mret-32k
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer alternativo comparado: https://huggingface.co/canbingol/gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged
- Dataset de morfologia turca: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Plataforma del rearchivado: https://veripazari.com.tr
