# veripazari/gemma-4-31B-it-mret-32k-merged

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un tokenizer extendido para `google/gemma-4-31B-it`. El autor original es egeboy35 y VeriPazarı lo archiva en su cuenta de Hugging Face preservando la documentación original. El tokenizer parte del vocabulario del modelo base Gemma 4 de 31B parámetros (orientado a instrucciones y a entradas de imagen y texto) y le añade 21.875 tokens turcos aprendidos con el algoritmo MRET 32K, manteniendo el tamano de vocabulario en 262.144 entradas.

El objetivo es reducir el coste en tokens del turco: el tokenizer base de Gemma 4 segmenta el turco de forma ineficiente porque no fue entrenado con ese idioma en profundidad. Este tokenizer recorta el numero de tokens por cada 1.000 caracteres de turco de 304,3 a 206,4 en promedio sobre textos independientes de 2026, una mejora superior al 32 %. Ademas mejora la morfologia (F1 de fronteras de 33,31 a 50,84 y precision de raiz de 41,48 a 58,65) frente al tokenizer base.

Es relevante porque el turco es una lengua aglutinante con alta productividad morfologica, y un tokenizer adaptado reduce coste de inferencia, longitud efectiva de contexto consumida y latencia en aplicaciones reales. El repositorio esta etiquetado como `image-text-to-text` y `transformers`, con licencia Apache 2.0, pero el tamano del repo es 0,0 GB: solo incluye ficheros de tokenizer, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (Byte Pair Encoding) extendido; modelo base subyacente no especificado en la informacion disponible (Gemma 4 31B, presumiblemente transformer, no confirmado) |
| Parametros totales | No disponible (el repositorio no contiene pesos; el modelo base es de 31B segun su nombre) |
| Parametros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | No disponible (el sufijo 32k se refiere a los tokens turcos aprendidos por MRET, no al contexto del modelo) |
| Tipos de cuantizacion | No disponible (no aplica al tokenizer; depende del modelo base) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio solo de tokenizer: ficheros de tokenizer de `transformers`, sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente entregado es un tokenizer BPE construido en dos capas. Primero se parte del vocabulario del tokenizer de `google/gemma-4-31B-it`, con 262.144 entradas. Sobre ese vocabulario se anaden 21.875 tokens turcos aprendidos con MRET 32K a partir de un corpus de 300 millones de palabras en turco con mezcla de dominios original (texto web ponderado 4x). Para hacer sitio a los nuevos tokens se eliminan tokens base que no aparecen en ese corpus ni en texto ingles, codigo o documentos de desarrollo (principalmente otros alfabetos), reutilizando sus identificadores.

Los nuevos merges se aprenden a partir de caracteres dentro de tokens MRET y se colocan antes de los merges base, de modo que el texto turco sigue mas de cerca la segmentacion de MRET. Todos los tokens base restantes y todos los tokens especiales conservan su identificador, incluidos `bos`, `eos`, la plantilla de chat y los identificadores de configuracion. Esto significa que la plantilla conversacional y los identificadores especiales del modelo base siguen siendo validos sin cambios.

El tokenizer no incluye embeddings: la model card indica explicitamente que las nuevas filas de embedding deben inicializarse (por ejemplo, promediando los embeddings de los subtokens base que corresponden a cada token nuevo) y despues aprenderse mediante preentrenamiento continuado. El autor documenta que las variantes que preservan la tokenizacion base de ingles y codigo obtuvieron peor morfologia turca en sus pruebas, por lo que acepto el coste de que ingles y codigo se tokenicen de forma distinta al modelo base.

## Capacidades

- Tokenizacion de texto turco con mayor compresion que el tokenizer base de Gemma 4 (206,4 frente a 304,3 tokens por 1.000 caracteres en promedio independiente de 2026).
- Mejora de la segmentacion morfologica del turco: F1 de fronteras de morfemas de 50,84 frente a 33,31 del base, y precision de raiz de 58,65 frente a 41,48.
- Preservacion de todos los identificadores de tokens especiales y de la plantilla de chat del modelo base, lo que permite reutilizar el pipeline conversacional de Gemma 4 sin reconfiguracion.
- Soporte de los mismos tokens base para ingles y codigo, aunque con una segmentacion distinta a la del tokenizer original (0,990 / 0,966 / 0,932 tokens relativos al base en ingles, Python y C++).
- Compatibilidad con `transformers` (probado con transformers 5.x y tokenizers 0.23.3) y con el pipeline `image-text-to-text` del modelo base.
- No incluye capacidades de generacion, vision, tool calling ni agentes por si mismo: esas capacidades dependen del modelo base `google/gemma-4-31B-it`, sobre el que este tokenizer debe aplicarse.
- Capacidad de producir cada token nuevo de forma aislada: codificar el texto de un token nuevo devuelve ese mismo token.

## Casos de uso

- Reduccion de coste en inferencia en turco: al recortar aproximadamente un tercio los tokens necesarios para el mismo texto, se reduce el coste por token de API y el consumo de contexto en aplicaciones de produccion con mucho texto turco.
- Ampliacion efectiva de la ventana de contexto en turco: con la misma longitud de contexto del modelo base, caben mas documentos turcos reales, lo que resulta util en recuperacion aumentada (RAG) sobre corpus legales, administrativos o periodisticos.
- Procesamiento de boletines oficiales y documentacion administrativa: el tokenizer se evalua especificamente sobre documentos del Boletin Oficial turco de agosto a noviembre de 2026, con 208,3 tokens por 1.000 caracteres, el mejor resultado de la comparativa.
- Analisis morfologico y busqueda lexica en turco: la mejora en fronteras de morfemas y precision de raiz facilita tareas de stemming, indexacion y coincidencia de terminos con sufijos.
- Atencion al cliente automatizada en turco: al integrarse en el modelo base Gemma 4, permite conversaciones multi-turno con menos tokens por turno, lo que abarata el despliegue y reduce latencia.
- Investigacion en adaptacion de tokenizers: sirve como referencia reproducible para estudiar el impacto de extender vocabularios en lenguas aglutinantes, con una comparativa directa frente a otra propuesta (canbingol) y frente al base.
- Archivado y preservacion de recursos linguisticos: VeriPazarı mantiene el repositorio como archivo comunitario con la documentacion original y los metadatos intactos, util para citar y reproducir resultados.

## Benchmarks y rendimiento

Los datos publicados son de tokenizacion, no de calidad de modelo. Tokens por 1.000 caracteres (menos es mejor) y metricas morfologicas:

| Tokenizer | Vocab | Tokens nuevos | Oficial 2026 | Wikipedia 2026 | Noticias 2026 | Media indep. | Test propio | F1 morf. | Prec. raiz | Tokens vs base en/py/C++ | Desplaz. ids especiales |
|---|---|---|---|---|---|---|---|---|---|---|---|
| google/gemma-4-31B-it (base) | 262.144 | 0 | 310,3 | 310,4 | 292,2 | 304,3 | 309,4 | 33,31 | 41,48 | 1,000 / 1,000 / 1,000 | 0 |
| gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged | 262.144 | 21.875 | 227,3 | 217,7 | 192,8 | 212,6 | 221,0 | 49,24 | 53,95 | 1,000 / 0,980 / 0,943 | 0 |
| gemma-4-31B-it-mret-32k-merged | 262.144 | 21.875 | 208,3 | 215,2 | 195,7 | 206,4 | 212,9 | 50,84 | 58,65 | 0,990 / 0,966 / 0,932 | 0 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, porque el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM para el tokenizer: despreciable (ficheros de tokenizer de pocos MB; el repo reporta 0,0 GB).
- VRAM para el modelo base: no disponible en la informacion proporcionada. Como referencia, un modelo de 31B en bfloat16 requiere aproximadamente 62 GB solo para pesos, sin contar cache KV ni activaciones, pero este dato no lo aporta la model card.
- GPU recomendadas: no disponibles. Dependen del modelo base `google/gemma-4-31B-it`, no del tokenizer.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: el tokenizer es compatible con `transformers` (AutoTokenizer). El despliegue del modelo en vLLM, llama.cpp, Ollama o TGI no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles. La unica metrica indirecta es la reduccion de tokens en turco, que se traduce en menor coste computacional por caracter procesado.

## Comparativa con modelos similares

Comparativa de tokenizers para el mismo modelo base:

| Tokenizer | Vocab | Tokens nuevos | Media indep. turco | F1 morf. | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-4-31B-it-mret-32k-merged (este) | 262.144 | 21.875 | 206,4 | 50,84 | Apache 2.0 | Hugging Face |
| canbingol/gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged | 262.144 | 21.875 | 212,6 | 49,24 | No disponible | Hugging Face |
| google/gemma-4-31B-it (tokenizer base) | 262.144 | 0 | 304,3 | 33,31 | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos completos alternativos (por ejemplo, otros LLM de 30B con soporte de turco) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo tokenizer: no incluye pesos ni embeddings. Las nuevas filas de embedding deben inicializarse y entrenarse mediante preentrenamiento continuado; sin ese paso el modelo no aprovechara los tokens nuevos.
- Ingles y codigo se tokenizan de forma distinta al modelo base (0,990 / 0,966 / 0,932 tokens relativos), por lo que el modelo debe adaptarse a esa nueva segmentacion, lo que puede degradar ligeramente el rendimiento en esos dominios.
- Se eliminan tokens base (principalmente de otros alfabetos) que ya no estan disponibles para el modelo; esto puede afectar a textos en escrituras distintas del latin.
- La evaluacion morfologica uso un conjunto que ya se habia empleado en versiones anteriores de MRET, por lo que no es un conjunto intacto.
- En noticias de 2026 el tokenizer de canbingol obtiene mejor compresion (192,8 frente a 195,7), aunque este modelo gana en la media independiente y en documentos oficiales.
- Riesgo de sesgo: el corpus de 300 millones de palabras es mayoritariamente texto web (ponderado 4x), lo que puede infrarrepresentar registros formales o tecnicos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; depende del modelo base y del entrenamiento posterior.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; no se documentan restricciones adicionales, pero conviene verificar la licencia del modelo base Gemma 4 para uso comercial.
- El repositorio reporta 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que puede estar incompleto o que solo contiene ficheros de tokenizer; conviene verificar los ficheros antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/gemma-4-31B-it-mret-32k-merged
- Repositorio original del autor: https://huggingface.co/egeboy35/gemma-4-31B-it-mret-32k-merged
- Tokenizer MRET 32K: https://huggingface.co/egeboy35/mret-32k
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Tokenizer alternativo comparado: https://huggingface.co/canbingol/gemma-4-31B-it-tr-bpe-fineweb-alan30-32k-merged
- Dataset de analisis morfologico turco: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Plataforma que aloja el archivo: https://veripazari.com.tr
