# veripazari/Qwen3.8-27B-mret-128k-merged

## Resumen

Qwen3.8-27B-mret-128k-merged es un tokenizer extendido para el modelo Qwen/Qwen3.8-27B, desarrollado originalmente por el usuario egeboy35 y archivado por la plataforma VeriPazarı. No se trata de un modelo de pesos completos, sino exclusivamente del vocabulario y las reglas de segmentación (tokenizer) del modelo base, ampliados con 105.214 tokens turcos aprendidos mediante el método MRET 128K. El repositorio no contiene pesos del modelo; el pipeline declarado es image-text-to-text heredado del modelo base.

El objetivo del proyecto es mejorar la eficiencia de tokenización del turco, un idioma con morfología aglutinante que el tokenizer original de Qwen3.8-27B segmenta de forma ineficiente. El vocabulario resultante es de 262.144 tokens, el mismo tamaño que el del tokenizer combinado de canbingol, pero con mejoras medibles en compresión de texto turco y en el ajuste a fronteras morfológicas. Los identificadores de los tokens base y especiales se preservan, lo que permite reutilizar la plantilla de chat y la configuración del modelo original.

La relevancia de esta ficha es acotada: es una pieza de infraestructura de tokenización, no un modelo desplegable de forma autónoma. Para usarlo en producción es necesario partir de Qwen3.8-27B y reinicializar las filas de embedding correspondientes a los nuevos tokens, que además deben entrenarse mediante preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (byte-pair encoding) combinado con segmentación MRET; no incluye pesos de modelo |
| Parametros totales | No aplica (solo tokenizer); el modelo base Qwen3.8-27B no publica desglose en la información disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 128.000 tokens (según el nombre del repositorio y el método MRET 128K); contexto efectivo del modelo base no disponible |
| Tipos de cuantizacion | No aplica al tokenizer; el modelo base admitiría cuantizaciones estándar (no detalladas) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No contiene pesos; el repositorio aloja ficheros de tokenizer (vocab, merges, tokenizer_config, special_tokens_map) |
| Vocabulario | 262.144 tokens (248.077 base + 105.214 nuevos, con reutilización de ids de tokens base eliminados) |
| Tokens nuevos | 105.214 |
| Creador original | egeboy35 |
| Plataforma de archivo | VeriPazarı (veripazari.com.tr) |
| Librería | transformers |
| Versiones medidas | tokenizers 0.23.3, transformers 5.x |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario BPE de Qwen3.8-27B y añade 105.214 tokens turcos aprendidos con MRET 128K. Los nuevos merges se aprenden a partir de caracteres dentro de tokens MRET, sobre recuentos de un corpus de 300 millones de palabras en turco (foro, redes sociales y comentarios ponderados 4x), dividido por el pre-tokenizer base. Los nuevos merges se colocan antes de los merges base, de forma análoga a los tokenizers combinados de canbingol, lo que hace que el texto turco siga más de cerca la segmentación MRET.

Para mantener el tamaño de vocabulario en 262.144, se eliminan tokens base que no aparecen en la muestra turca, en texto inglés y de código, ni en los documentos de desarrollo (principalmente otros alfabetos), reutilizando sus identificadores. Todos los demás tokens base y todos los tokens especiales conservan su id, de modo que bos, eos, la plantilla de chat y los ids de configuración son los del modelo base. Cada nuevo token es productivo: codificar su texto de forma aislada devuelve ese mismo token.

No se detalla en la información disponible ningún proceso de RLHF, DPO ni preentrenamiento continuado sobre los pesos; el autor indica explícitamente que las nuevas filas de embedding deben aprenderse mediante preentrenamiento continuado y que, si el modelo no comparte embeddings de entrada y salida, las nuevas filas de salida deben inicializarse del mismo modo.

## Capacidades

- Tokenización eficiente de turco: reduce el número de tokens por cada 1.000 caracteres frente al tokenizer base en textos oficiales, enciclopédicos, informales y de noticias de 2026.
- Mejor ajuste morfológico: mejora la F1 de fronteras y la precisión de raíz en análisis morfológico turco (49,99 y 51,69 frente a 32,55 y 39,52 del base).
- Compatibilidad con el modelo base: conserva ids de tokens especiales, plantilla de chat y configuración, por lo que puede sustituir al tokenizer original sin cambiar la lógica de conversación.
- Soporte de inglés y código: mantiene la tokenización de inglés y código, aunque con diferencias respecto al base (ratios de 1,153 en inglés, 1,133 en Python y 1,077 en C++ frente al base).
- Productividad de tokens nuevos: cada nuevo token puede generarse codificando su texto de forma aislada.
- No incluye capacidades de generación, visión, tool calling ni razonamiento por sí mismo: esas capacidades residen en el modelo base Qwen3.8-27B, no en este repositorio.

## Casos de uso

- Preentrenamiento continuado de Qwen3.8-27B para turco: usar este tokenizer al inicializar el modelo y entrenar las nuevas filas de embedding, reduciendo el coste por documento al disminuir el número de tokens por carácter.
- Ajuste fino supervisado en turco: emplear el tokenizer para tareas de clasificación, extracción o generación en turco con menor longitud de secuencia y, por tanto, menor coste de atención.
- Sistemas de recuperación aumentada (RAG) en turco: indexar y trocear documentos con una segmentación más eficiente, lo que permite incluir más contenido en la misma ventana de contexto.
- Análisis morfológico y procesamiento lingüístico: aprovechar la mejora en fronteras y raíces para pipelines de lematización, etiquetado y búsqueda morfológica en turco.
- Atención al cliente automatizada en turco: al reducir tokens por consulta, se amplía el número efectivo de turnos que caben en la ventana de 128.000 tokens del modelo base.
- Procesamiento de noticias y textos oficiales turcos: usar la compresión medida (192,0 tokens por 1.000 caracteres en textos oficiales de 2026 frente a 329,0 del base) para abaratar el procesamiento por lotes.
- Evaluación comparativa de tokenizers: servir como referencia reproducible para comparar estrategias de extensión de vocabulario (MRET frente a BPE sobre FineWeb) en turco.

## Benchmarks y rendimiento

Resultados de tokenización publicados por el autor. Menos tokens por 1.000 caracteres es mejor (↓); F1 y precisión de raíz, mayor es mejor (↑). Los textos de 2026 son independientes y no se usaron para construir MRET ni el tokenizer.

| Tokenizer | Vocab | Tokens nuevos | Oficial 2026 ↓ | Wikipedia 2026 ↓ | Noticias 2026 ↓ | Media independiente ↓ | Test propio ↓ | F1 morfológica ↑ | Precisión raíz ↑ | Tokens vs base en / py / C++ ↓ | Cambios de id en tokens especiales ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 248.077 | 0 | 329,0 | 326,9 | 306,3 | 320,7 | 323,9 | 32,55 | 39,52 | 1,000 / 1,000 / 1,000 | 0 |
| canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged | 262.144 | 105.214 | 205,0 | 221,5 | 183,7 | 203,4 | 215,3 | 49,17 | 49,50 | 1,163 / 1,207 / 1,155 | 33 |
| veripazari/Qwen3.8-27B-mret-128k-merged | 262.144 | 105.214 | 192,0 | 216,7 | 184,2 | 197,6 | 208,5 | 49,99 | 51,69 | 1,153 / 1,133 / 1,077 | 0 |

No se han publicado resultados de benchmarks de rendimiento del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible, porque el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM: no aplica al tokenizer, que es un conjunto de ficheros de vocabulario y merges de tamaño reducido (del orden de megabytes).
- GPU: no se requiere GPU para usar el tokenizer; el modelo base Qwen3.8-27B, con 27.000 millones de parámetros, necesitaría varias GPU de 80 GB en bf16 o cuantización agresiva en consumer, pero esos datos no se detallan en la información disponible.
- Consumer GPU: el tokenizer cabe en cualquier equipo; el modelo base no se evalúa en esta ficha.
- Despliegue: uso mediante `transformers` (`AutoTokenizer.from_pretrained`) y `tokenizers` 0.23.3 o superior; integrable en vLLM, TGI o llama.cpp solo tras adaptar el modelo base con las nuevas filas de embedding.
- Latencia y throughput: no disponibles; la mejora de tokens por carácter reduce el coste computacional por documento, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Tokens nuevos | Media independiente (tokens/1.000 car.) | F1 morfológica | Cambios de id especiales | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 248.077 | 0 | 320,7 | 32,55 | 0 | Apache 2.0 |
| canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged | 262.144 | 105.214 | 203,4 | 49,17 | 33 | No disponible en la información |
| veripazari/Qwen3.8-27B-mret-128k-merged | 262.144 | 105.214 | 197,6 | 49,99 | 0 | Apache 2.0 |

## Limitaciones y advertencias

- Solo tokenizer: no contiene pesos; las nuevas filas de embedding deben aprenderse mediante preentrenamiento continuado antes de usar el vocabulario extendido.
- El inglés y el código se tokenizan de forma distinta al base, por lo que el modelo debe adaptarse también a esa segmentación; las variantes que preservan la tokenización base de inglés y código obtuvieron peor morfología turca en las pruebas del autor.
- Los tokens base eliminados (principalmente de otros alfabetos) dejan de estar disponibles para el modelo, lo que puede degradar el rendimiento en idiomas distintos del turco y del inglés.
- La evaluación morfológica usó un conjunto que ya se había empleado en versiones anteriores de MRET, por lo que no está completamente libre de contaminación.
- Los resultados se midieron con tokenizers 0.23.3 y transformers 5.x; versiones distintas pueden alterar el comportamiento.
- Riesgo de sesgo: el corpus de recuento pondera 4x foro, redes sociales y comentarios, lo que puede sobrerrepresentar registros informales.
- No se han publicado datos de rendimiento del modelo base ni de benchmarks de generación en esta información, por lo que no debe inferirse calidad de respuesta a partir de las métricas de tokenización.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor original es egeboy35 y el repositorio es un archivo de VeriPazarı; conviene verificar la procedencia antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Qwen3.8-27B-mret-128k-merged
- Repositorio original de egeboy35: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-128k-merged
- Tokenizer MRET 128K: https://huggingface.co/egeboy35/mret-128k
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Tokenizer combinado de canbingol: https://huggingface.co/canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-128k-merged
- Dataset de análisis morfológico turco: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Plataforma VeriPazarı: https://veripazari.com.tr
