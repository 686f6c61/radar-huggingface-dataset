# veripazari/Qwen3.8-27B-mret-32k-merged

## Resumen

`veripazari/Qwen3.8-27B-mret-32k-merged` es un repositorio de solo tokenizer: no contiene pesos del modelo. Se trata del tokenizer del modelo base `Qwen/Qwen3.8-27B` ampliado con 22.775 tokens turcos adicionales aprendidos mediante el método MRET 32K, hasta alcanzar un vocabulario de 262.144 entradas. El repositorio está archivado por VeriPazarı a partir del trabajo original de `egeboy35`, con documentación traducida al turco.

El objetivo es reducir el coste de tokenización del turco (un idioma con morfología aglutinante y, por tanto, penalizado en tokenizers entrenados mayoritariamente en inglés y chino) sin romper la compatibilidad con el modelo base. Para ello se eliminan y reutilizan identificadores de tokens base que no aparecen en un corpus de 300 millones de palabras turcas, inglesas o de código, y se preservan las identidades de los tokens especiales (`bos`, `eos`, plantilla de chat y configuración).

Su relevancia es práctica: permite adaptar un modelo multimodal de 27B al turco con un vocabulario más eficiente (hasta un 33 % menos de tokens por cada 1.000 caracteres en textos oficiales de 2026) manteniendo intactos los identificadores críticos, algo que otras propuestas de tokenizers extendidos no consiguen (el tokenizer comparable de `canbingol` presenta 33 desplazamientos de identificadores de tokens especiales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo contiene tokenizer; el modelo base es Qwen3.8-27B de tipo transformer) |
| Parametros totales | no disponible (el modelo base se denomina 27B; el repositorio no incluye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la referencia "32k" del nombre alude al tamaño del vocabulario MRET, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (no hay pesos en el repositorio) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (solo ficheros de tokenizer; no hay safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que extiende el vocabulario del tokenizer de `Qwen/Qwen3.8-27B` de 248.077 a 262.144 entradas (22.775 tokens nuevos). Los tokens nuevos se aprenden con MRET 32K a partir de caracteres dentro de tokens MRET, usando recuentos sobre un corpus de 300 millones de palabras turcas (con el texto web ponderado ×4) y segmentando con el pre-tokenizer base, de modo que ningún token nuevo cruza un límite de token MRET. Las fusiones se penalizan según la fórmula `puntuación = recuento interno − cruces − 5 × cruces de raíz`, con especial énfasis en los límites de raíz (indicadores de morfema). Las fusiones nuevas se insertan antes de las fusiones base, por lo que el texto turco sigue más de cerca la segmentación MRET.

Para liberar espacio en el vocabulario se retiran tokens base que no aparecen en el corpus de 300 millones de palabras (ni en inglés, ni en código, ni en documentación de desarrollo) y se reutilizan sus identificadores. El resto de tokens base y todos los tokens especiales conservan su identificador, de modo que `bos`, `eos`, la plantilla de chat y la configuración son idénticos a los del modelo base. El autor indica que cada token nuevo es producible: codificar su texto de forma aislada devuelve ese token. La model card incluye un script de inicialización de embeddings que inicializa las filas nuevas con la media de los embeddings de los subtokens base correspondientes; esas filas deben entrenarse después mediante preentrenamiento continuado.

## Capacidades

- Tokenización de texto turco e inglés con un vocabulario de 262.144 entradas y 22.775 tokens nuevos orientados a morfología turca.
- Compatibilidad de identificadores con el modelo base: tokens especiales, `bos`, `eos`, plantilla de conversación y configuración sin cambios.
- Segmentación más alineada con límites de raíz y sufijo en turco (F1 morfológico de 58,84 frente a 32,55 del base).
- Reducción del número de tokens por 1.000 caracteres en turco: 216,0 en documentos oficiales de 2026, 243,4 en Wikipedia de 2026 y 209,9 en titulares de noticias de 2026 (frente a 329,0, 326,9 y 306,3 del base).
- Repositorio etiquetado como `image-text-to-text` y `conversational`, heredado del pipeline del modelo base; el tokenizer en sí no aporta capacidades de visión, tool calling ni agentes.
- No incluye pesos, por lo que no genera texto por sí solo: debe combinarse con `Qwen/Qwen3.8-27B` y un proceso de adaptación.

## Casos de uso

- Adaptación de `Qwen3.8-27B` al turco: cargar el tokenizer, redimensionar los embeddings con `resize_token_embeddings(len(tok))`, inicializar las filas nuevas con la media de los subtokens base y continuar el preentrenamiento con corpus turco. El ahorro de hasta un 33 % de tokens en documentos oficiales reduce coste de entrenamiento e inferencia.
- Inferencia en turco con menor coste por token: al necesitar menos tokens para el mismo texto, se reduce el tiempo de prefill y el consumo de memoria de la caché KV en despliegues con vLLM o TGI, siempre que el modelo se haya adaptado a los nuevos embeddings.
- Procesamiento de documentos legales y administrativos turcos (por ejemplo, boletines oficiales): el tokenizer rinde mejor en ese dominio (216,0 tokens por 1.000 caracteres frente a 329,0 del base), lo que abarata pipelines de resumen y extracción sobre textos formales.
- Indexación y búsqueda semántica en turco: la reducción del número de tokens permite indexar más documentos dentro de la misma ventana de contexto del modelo base, mejorando la cobertura de recuperación en RAG.
- Análisis morfológico y preprocesamiento lingüístico: la segmentación más fiel a raíz y sufijo (68,10 % de precisión de raíz frente a 39,52 % del base) resulta útil para tareas de etiquetado morfológico, lematización y análisis de sufijos en pipelines de NLP turco.
- Evaluación comparativa de tokenizers: el repositorio documenta métricas reproducibles (tokens por 1.000 caracteres, F1 morfológico, precisión de raíz, desplazamientos de identificadores) que sirven como referencia para comparar estrategias de extensión de vocabulario en lenguas aglutinantes.
- Integración en entornos `transformers`: al usar la librería estándar y mantener la plantilla de chat del base, puede sustituir al tokenizer original en código existente sin cambiar la lógica de conversación, una vez adaptado el modelo.

## Benchmarks y rendimiento

Datos de tokenización publicados en la model card (menos tokens por 1.000 caracteres es mejor; F1 y precisión de raíz, más alto es mejor):

| Tokenizer | Vocabulario | Tokens nuevos | Oficial 2026 ↓ | Wikipedia 2026 ↓ | Noticias 2026 ↓ | Media independiente ↓ | Test propio ↓ | F1 morfología ↑ | Precisión de raíz ↑ | Tokens vs base (en / py / C++) ↓ | Desplazamientos de IDs especiales ↓ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 248.077 | 0 | 329,0 | 326,9 | 306,3 | 320,7 | 323,9 | 32,55 | 39,52 | 1,000 / 1,000 / 1,000 | 0 |
| Qwen3.8-27B-tr-bpe-fineweb-alan30-32k-merged | 262.144 | 22.775 | 236,1 | 245,6 | 207,4 | 229,7 | 241,7 | 49,33 | 54,44 | 1,249 / 1,272 / 1,220 | 33 |
| Qwen3.8-27B-mret-32k-merged | 262.144 | 22.775 | 216,0 | 243,4 | 209,9 | 223,1 | 233,6 | 58,84 | 68,10 | 1,345 / 1,310 / 1,193 | 0 |

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el repositorio no contiene pesos.

## Requisitos de hardware

- VRAM para inferencia: no disponible para este repositorio, porque no incluye pesos. Los requisitos vendrán determinados por el modelo base `Qwen/Qwen3.8-27B` y la cuantización elegida al desplegarlo.
- GPU recomendadas: no disponible en la información proporcionada; dependen del modelo base.
- GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: el tokenizer es compatible con `transformers` (`AutoTokenizer.from_pretrained`). Para servir el modelo adaptado se aplicarían las opciones habituales del base (vLLM, TGI, llama.cpp u Ollama), aunque ninguna se documenta en esta ficha.
- Latencia y throughput: no disponibles. Como referencia indirecta, la reducción del número de tokens por texto en turco (hasta un 33 % en documentos oficiales) se traduce en menos tokens de prefill y menor tamaño de caché KV en igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Vocabulario | Tokens nuevos | Media independiente (tokens/1.000 car.) ↓ | F1 morfología ↑ | Precisión de raíz ↑ | Desplazamientos de IDs especiales ↓ | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (tokenizer base) | 248.077 | 0 | 320,7 | 32,55 | 39,52 | 0 | no disponible |
| Qwen3.8-27B-tr-bpe-fineweb-alan30-32k-merged (canbingol) | 262.144 | 22.775 | 229,7 | 49,33 | 54,44 | 33 | no disponible |
| Qwen3.8-27B-mret-32k-merged (egeboy35 / veripazari) | 262.144 | 22.775 | 223,1 | 58,84 | 68,10 | 0 | apache-2.0 |

Frente al tokenizer base, la versión MRET reduce los tokens necesarios en todas las categorías medidas y mejora de forma clara la segmentación morfológica. Frente al tokenizer de `canbingol`, con el mismo tamaño de vocabulario y el mismo número de tokens nuevos, MRET obtiene mejor media independiente (223,1 frente a 229,7), mejor F1 morfológico y mejor precisión de raíz, y evita los 33 desplazamientos de identificadores de tokens especiales; en cambio, en noticias de 2026 el tokenizer de `canbingol` es ligeramente mejor (207,4 frente a 209,9).

## Limitaciones y advertencias

- Solo tokenizer: no hay pesos; las filas nuevas de embedding deben aprenderse mediante preentrenamiento continuado antes de usar el modelo en producción.
- El texto en inglés y en código se tokeniza de forma distinta al base (1,310× y 1,193× tokens respecto al base en Python y C++), por lo que el modelo debe adaptarse también a esa nueva segmentación; el autor menciona variantes que preservan la tokenización base de inglés y código, pero no están descritas en la información disponible.
- La eliminación y reutilización de identificadores de tokens base implica que cualquier modelo adaptado deja de ser intercambiable con el base a nivel de embeddings; hay que redimensionar y reinicializar correctamente.
- El conjunto de evaluación morfológica no es completamente independiente: se usó en versiones anteriores de MRET, según reconoce el autor.
- Las métricas de 2026 provienen de mitades de fuentes reservadas para ajuste y para test; los resultados pueden variar en otros dominios.
- El repositorio es un archivo de terceros (VeriPazarı) del trabajo original de `egeboy35`; la licencia declarada es apache-2.0, pero no se detallan restricciones adicionales del modelo base.
- Riesgo de alucinación y sesgos: no evaluables a partir de este repositorio, al no incluir el modelo entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Qwen3.8-27B-mret-32k-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Tokenizer MRET 32K original: https://huggingface.co/egeboy35/mret-32k
- Repositorio original del tokenizer: https://huggingface.co/egeboy35/Qwen3.8-27B-mret-32k-merged
- Tokenizer comparable de canbingol: https://huggingface.co/canbingol/Qwen3.8-27B-tr-bpe-fineweb-alan30-32k-merged
- Plataforma que archiva el repositorio: https://veripazari.com.tr
- Dataset de análisis morfológico turco: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
