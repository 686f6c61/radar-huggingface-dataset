# veripazari/Qwen3.8-27B-mret-128k-merged

## Resumen

Qwen3.8-27B-mret-128k-merged es un tokenizer extendido para el modelo Qwen/Qwen3.8-27B, desarrollado originalmente por el usuario egeboy35 y archivado por VeriPazarı. No se trata de un modelo de pesos completos: el repositorio contiene únicamente el tokenizer ampliado con 105.214 tokens nuevos en turco, aprendidos mediante el procedimiento MRET 128K sobre un corpus de 300 millones de palabras. El vocabulario resultante tiene 262.144 entradas, idéntico en tamaño al de la alternativa de canbingol.

El problema que resuelve es la ineficiencia de la tokenización del Qwen3.8-27B base sobre texto turco: el tokenizer original consume aproximadamente 320 tokens por cada 1.000 caracteres, mientras que esta versión reducen la cifra a unos 197,6 en promedio sobre textos independientes de 2026. Además, mejora la segmentación morfológica del turco (F1 de 49,99 frente a 32,55 del base) y la precisión de raíz (51,69 frente a 39,52), lo que se traduce en secuencias más cortas y un mejor ajuste entre raíces y sufijos.

La relevancia actual radica en que el turco es una lengua aglutinante con morfología compleja, y los tokenizers entrenados predominantemente en inglés y chino fragmentan las palabras turcas de forma subóptima. Esta extensión mantiene intactos los identificadores de los tokens base y especiales (sin desplazamientos de ID, a diferencia de la alternativa de canbingol que reporta 33), preserva la plantilla de chat y la configuración del modelo original, y está publicada bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE extendido sobre el de Qwen3.8-27B (modelo base de arquitectura transformer, no incluido en el repo) |
| Parametros totales | no disponible (el repositorio solo contiene el tokenizer, no los pesos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre hace referencia a 128k, pero el repositorio no documenta la ventana de contexto del modelo base) |
| Tipos de cuantizacion | no disponible (no aplica al tokenizer; el modelo base Qwen3.8-27B admitiría las cuantizaciones habituales, no documentadas aquí) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer de transformers (vocabulario BPE); no se incluyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario BPE de Qwen/Qwen3.8-27B, con 248.077 entradas, y lo amplía hasta 262.144 mediante 105.214 tokens turcos nuevos aprendidos con el procedimiento MRET 128K. Para liberar espacio en el vocabulario se eliminan tokens base que nunca aparecen en una muestra de 300 millones de palabras en turco, ni en textos ingleses y de código, ni en documentación de desarrollo (mayoritariamente otros alfabetos); sus identificadores se reutilizan para los nuevos tokens. El resto de tokens base y especiales conservan su ID, de modo que `bos`, `eos`, la plantilla de chat y la configuración siguen siendo las del modelo original.

Las nuevas fusiones (merges) se aprendieron a partir de los caracteres internos de los tokens MRET, sobre recuentos de palabras turcas de 300 millones de palabras con un peso cuatro veces mayor para textos de foros, redes sociales y comentarios. Esto garantiza que un token nuevo nunca contenga una frontera de token MRET en el lugar donde se aprendió. Las nuevas fusiones se colocan antes que las del modelo base, por lo que el texto turco sigue más de cerca la segmentación MRET, mientras que el inglés y el código se tokenizan de forma distinta a la del modelo base. Todos los tokens nuevos son generables: codificar su texto de forma aislada devuelve ese token.

## Capacidades

- Extensión de vocabulario para tokenización turca con 105.214 tokens nuevos y vocabulario de 262.144 entradas.
- Reducción del consumo de tokens en turco: 192,0 tokens por 1.000 caracteres en documentos oficiales de 2026, 216,7 en Wikipedia de 2026 y 184,2 en noticias de 2026, frente a 329,0, 326,9 y 306,3 del tokenizer base.
- Mejora de la segmentación morfológica del turco: F1 de 49,99 y precisión de raíz de 51,69, frente a 32,55 y 39,52 del base.
- Preservación de los identificadores de tokens base y especiales, sin desplazamientos de ID (0 desplazamientos, frente a 33 de la alternativa de canbingol).
- Compatibilidad con la plantilla de chat y la configuración del modelo Qwen3.8-27B.
- Capacidad de inicializar las nuevas filas de embeddings a partir de la media de los embeddings de los tokens base correspondientes, mediante el script de uso incluido en la model card.
- No incluye capacidades de generación, visión, tool calling ni razonamiento por sí mismo: estas dependen del modelo base Qwen3.8-27B sobre el que se aplique el tokenizer.

## Casos de uso

- Adaptación de Qwen3.8-27B al turco en producción: aplicar este tokenizer y continuar el preentrenamiento (continued pretraining) para que el modelo aprenda las nuevas filas de embeddings; el resultado reduce el coste por token en turco aproximadamente un 38 % en promedio, lo que abarata la inferencia y permite procesar más texto dentro de la misma ventana de contexto.
- Sistemas de búsqueda y recuperación aumentada (RAG) sobre corpus turcos: al reducir el número de tokens por documento, se pueden indexar más pasajes en el mismo presupuesto de contexto y disminuir la latencia de codificación.
- Procesamiento de documentos oficiales turcos (Resolución Oficial / Resmî Gazete): el tokenizer muestra 192,0 tokens por 1.000 caracteres en documentos oficiales de 2026, el mejor resultado de la comparativa, lo que lo hace adecuado para pipelines de análisis de legislación y boletines.
- Análisis de redes sociales y foros turcos: el entrenamiento pondera cuatro veces los textos de foros, redes sociales y comentarios, por lo que la segmentación se ajusta al registro informal y a las palabras con sufijos encadenados habituales en esos dominios.
- Investigación en morfología computacional del turco: el tokenizer mejora la F1 de frontera de morfema y la precisión de raíz sobre el conjunto turkish-morph-analysis, útil para tareas de análisis morfológico y etiquetado.
- Desarrollo de modelos multilingües turco-inglés: mantiene los IDs base y la plantilla de chat, lo que facilita combinarlo con el modelo original en pipelines que alternan ambos idiomas, aceptando el cambio de tokenización en inglés y código documentado por el autor.
- Evaluación comparativa de tokenizers: sirve como referencia reproducible para comparar estrategias de extensión de vocabulario (MRET frente a BPE sobre FineWeb) en lenguas aglutinantes.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de tokenización, no a benchmarks de rendimiento del modelo (el repositorio no contiene pesos). Se muestran a continuación:

| Tokenizer | Vocabulario | Tokens nuevos | Oficial 2026 ↓ | Wikipedia 2026 ↓ | Noticias 2026 ↓ | Media independiente ↓ | Split de test ↓ | F1 morfología ↑ | Precisión de raíz ↑ | Tokens vs base, en / py / C++ ↓ | Desplazamientos de ID especiales ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 248.077 | 0 | 329,0 | 326,9 | 306,3 | 320,7 | 323,9 | 32,55 | 39,52 | 1,000 / 1,000 / 1,000 | 0 |
| Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged | 262.144 | 105.214 | 205,0 | 221,5 | 183,7 | 203,4 | 215,3 | 49,17 | 49,50 | 1,163 / 1,207 / 1,155 | 33 |
| Qwen3.8-27B-mret-128k-merged | 262.144 | 105.214 | 192,0 | 216,7 | 184,2 | 197,6 | 208,5 | 49,99 | 51,69 | 1,153 / 1,133 / 1,077 | 0 |

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio contiene únicamente el tokenizer; no requiere VRAM por sí mismo.
- Para usar el tokenizer con el modelo base Qwen3.8-27B es necesario cargar los pesos de dicho modelo, cuyos requisitos de hardware no se detallan en la información disponible.
- El script de la model card usa `torch.bfloat16` para cargar el modelo base y `resize_token_embeddings` para ampliar la matriz de embeddings, lo que implica disponer de memoria suficiente para el modelo en bf16.
- Opciones de despliegue: transformers (librería declarada en el repositorio). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Tokens nuevos | Media independiente ↓ | F1 morfología ↑ | Desplazamientos de ID ↓ | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 248.077 | 0 | 320,7 | 32,55 | 0 | Apache 2.0 |
| canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged | 262.144 | 105.214 | 203,4 | 49,17 | 33 | no disponible en la información |
| veripazari/Qwen3.8-27B-mret-128k-merged (este) | 262.144 | 105.214 | 197,6 | 49,99 | 0 | Apache 2.0 |

El tokenizer de canbingol queda ligeramente por delante en noticias de 2026 (183,7 frente a 184,2), pero este modelo obtiene mejor compresión en documentos oficiales, Wikipedia y en la media independiente, además de evitar los 33 desplazamientos de identificadores especiales.

## Limitaciones y advertencias

- Solo tokenizer: las nuevas filas de embeddings deben aprenderse mediante continued pretraining; el tokenizer por sí solo no mejora las capacidades del modelo.
- El inglés y el código se tokenizan de forma distinta a la del modelo base (factores de 1,153 en inglés, 1,133 en Python y 1,077 en C++ respecto al base), por lo que el modelo debe adaptarse también a esa nueva segmentación.
- Las variantes que preservan la tokenización base de inglés y código (colocando las nuevas fusiones después de las base o eliminando las fusiones que se activan en inglés y código) obtuvieron peor morfología turca en las pruebas del autor; la segunda opción además pierde buena parte de la ganancia de compresión en turco.
- El conjunto de test de morfología no está completamente limpio: se usó en versiones anteriores de MRET, según reconoce el autor.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto derivado del tokenizer de Qwen conviene verificar las condiciones del modelo base.
- El repositorio tiene 35 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de un artefacto reciente y poco contrastado por la comunidad.
- El autor original es egeboy35; VeriPazarı solo ha traducido y archivado la documentación, por lo que la responsabilidad técnica y el soporte recaen en el autor original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Qwen3.8-27B-mret-128k-merged
- Repositorio original del autor: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-128k-merged
- Tokenizer MRET 128K: https://huggingface.co/egeboy35/mret-128k
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Tokenizer alternativo de canbingol: https://huggingface.co/canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged
- Conjunto de datos de morfología turca: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Plataforma VeriPazarı: https://veripazari.com.tr
