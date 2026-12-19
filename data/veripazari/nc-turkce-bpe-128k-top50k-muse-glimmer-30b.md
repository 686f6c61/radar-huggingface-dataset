# veripazari/nc-turkce-bpe-128k-top50k-muse-glimmer-30b

## Resumen

`nc-turkce-bpe-128k-top50k-muse-glimmer-30b` es un tokenizer para el modelo Muse-Glimmer-30B al que se le han añadido 50.000 tokens seleccionados del vocabulario turco NC-128k (un BPE byte-level entrenado desde cero en turco). El objetivo es reducir la fragmentación del turco en el tokenizador original de Muse-Glimmer-30B, que parte las palabras turcas en muchos subtokens. La selección se hizo por frecuencia de uso en el corpus de entrenamiento de NC-128k, tomando tokens de al menos 4 caracteres (sin contar el espacio inicial) junto con sus ancestros BPE.

El resultado declarado por el autor es una reducción del 27,6 % en el número de tokens para texto turco (de 275,4 a 198,1 tokens por 1.000 caracteres), una mejora del F1 en fronteras morfológicas de 36,20 a 57,24, y un coste de +2,9 % en inglés y +1,0 % en código. El vocabulario total (202.048) y los IDs de tokens especiales se mantienen idénticos: los nuevos tokens ocupan los IDs de los 50.000 tokens de mayor ID de Muse-Glimmer-30B, que se descartan.

Es relevante porque aborda un problema clásico de los tokenizadores multilingües: la ineficiencia en lenguas aglutinantes como el turco. Sin embargo, no es un modelo entrenado, sino un artefacto de tokenización: los nuevos tokens carecen de embeddings entrenados y no puede usarse directamente con los pesos originales de Muse-Glimmer-30B sin inicializar y entrenar esos embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (extensión de vocabulario sobre Muse-Glimmer-30B) |
| Parametros totales | no disponible (artefacto de tokenización, no modelo de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Muse-Glimmer-30B) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizer) |
| Idiomas soportados | tr, en |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (librería transformers); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

El artefacto es un tokenizer byte-level BPE construido por extensión de vocabulario. Se parte del tokenizer de Muse-Glimmer-30B (vocabulario de 202.048 tokens) y se sustituyen los 50.000 tokens de mayor ID por 50.000 tokens seleccionados de NC-128k, un BPE byte-level entrenado desde cero en turco. La selección de candidatos se restringió a tokens de NC-128k de al menos 4 caracteres (sin contar el espacio inicial), ordenados por su frecuencia de uso en el corpus de entrenamiento de NC-128k; los textos de test no se usaron en ninguna fase de la selección.

Cada token seleccionado arrastra sus ancestros BPE para que pueda construirse a partir de sus piezas; por eso 1.383 de los tokens NC añadidos son tokens intermedios de menos de 4 caracteres, y el 97,2 % restante tiene 4 o más caracteres (media de 7,4). El presupuesto final es de exactamente 50.000 tokens nuevos (49.995 tokens NC más 5 piezas puente añadidas por la herramienta), con 76.213 reglas de merge de NC-128k en total. Los 26.056 tokens NC que ya existían en Muse-Glimmer-30B no cuentan contra el presupuesto.

Se probó un segundo método (añadir todo NC-128k y podar los tokens menos usados del corpus de entrenamiento); ambos métodos coinciden en el 94,8 % de los tokens añadidos. La elección entre métodos estaba fijada de antemano por una regla basada en la diferencia de tokens en una porción del corpus no usada en la selección: la poda dio −0,0005 %, por debajo del umbral del 0,1 %, y se eligió el método más simple (selección por frecuencia). El normalizador, la pre-tokenización, el decoder, la plantilla y la plantilla de chat son idénticos a los del tokenizer objetivo.

## Capacidades

- Tokenización y detokenización sin pérdida: `decode(encode(x)) == x` en todos los textos de prueba, sin generar el token `<unk>`.
- Reducción de la fragmentación del turco: −27,6 % de tokens en el mismo texto (275,4 → 198,1 tokens por 1.000 caracteres).
- Mejora de la segmentación morfológica: F1 de fronteras morfológicas de 36,20 a 57,24.
- Preservación razonable del inglés (+2,9 % de tokens) y del código (+1,0 % de tokens) frente al tokenizer original.
- Compatibilidad con la librería `transformers` (cargable con `AutoTokenizer.from_pretrained`); con `transformers` 5.22.2 el repo se carga como `TokenizersBackend` y produce los mismos tokens que `tokenizer.json`.
- Soporte de plantilla de chat y tokens especiales con los mismos IDs que Muse-Glimmer-30B.
- No es un modelo generativo: no tiene capacidades de razonamiento, código, visión ni tool calling propias.

## Casos de uso

- Adaptación de Muse-Glimmer-30B al turco: usar este tokenizer como base para continuar el preentrenamiento o hacer fine-tuning del modelo con un vocabulario más eficiente en turco, inicializando los embeddings de los nuevos tokens a partir de `merged-to-original-token-ids.json` y entrenándolos.
- Reducción de coste de inferencia en turco: al necesitar un 27,6 % menos de tokens para el mismo texto, se reduce el coste por petición y se amplía el texto efectivo que cabe en la ventana de contexto del modelo base.
- Sistemas de búsqueda y recuperación (RAG) en turco: la tokenización más compacta y con mejores fronteras morfológicas mejora la calidad de los índices y de las puntuaciones de relevancia basadas en tokens.
- Análisis morfológico y procesamiento de lengua turca: el aumento del F1 de fronteras morfológicas (36,20 → 57,24) lo hace útil como componente de pipelines de segmentación y etiquetado morfológico.
- Evaluación comparativa de tokenizadores: sirve como referencia reproducible para medir el impacto de la extensión de vocabulario en turco frente a inglés y código, con metodología documentada (selección por frecuencia, presupuesto fijo, regla de decisión predefinida).
- Clasificación y etiquetado de textos turcos con modelos basados en este tokenizer: la menor longitud de secuencia reduce el consumo de memoria y el tiempo de entrenamiento en tareas supervisadas.
- Integración en pipelines de `transformers`: su compatibilidad con `AutoTokenizer` permite sustituir el tokenizer en flujos existentes sin cambiar el código de carga.

## Benchmarks y rendimiento

| Metrica | Este tokenizer | Muse-Glimmer-30B | NC-128k |
|---|---|---|---|
| Tokens en turco (por 1.000 caracteres) | 198,1 | 275,4 | no disponible |
| Variación de tokens en turco | −27,6 % | referencia | no disponible |
| F1 de fronteras morfológicas | 57,24 | 36,20 | no disponible |
| Variación de tokens en inglés | +2,9 % | referencia | +4,9 % (con NC-128k completo) |
| Variación de tokens en código | +1,0 % | referencia | +2,6 % (con NC-128k completo) |
| Pérdida en decodificación | sin pérdida (`decode(encode(x)) == x`) | sin pérdida | sin pérdida |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el artefacto es un tokenizer y no un modelo de pesos.

## Requisitos de hardware

- El artefacto es un tokenizer (repo de 0,0 GB); no requiere GPU ni VRAM para su uso.
- El coste de cómputo en CPU es despreciable; puede ejecutarse en cualquier máquina con Python y `transformers`.
- Para usar el tokenizer con Muse-Glimmer-30B (30.000 millones de parámetros, según el nombre) sí se necesita hardware para el modelo base; los requisitos concretos de VRAM no están disponibles en la información proporcionada.
- Opciones de despliegue del tokenizer: cualquier entorno con `transformers`; no aplica vLLM, llama.cpp, Ollama ni TGI para el tokenizer en sí.
- Latencia y throughput del tokenizer: no disponibles; para el modelo base, no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Tokens en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (top50k sobre Muse-Glimmer-30B) | 202.048 | tr, en | 198,1 / 1.000 caracteres | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (original) | 202.048 | no disponible | 275,4 / 1.000 caracteres | no disponible | Hugging Face |
| NC-128k | no disponible | tr | no disponible | no disponible | Hugging Face |
| nc-turkce-bpe-128k-top60k-muse-glimmer-30b | no disponible | tr, en | no disponible | no disponible | Hugging Face |
| nc-turkce-bpe-128k-muse-glimmer-30b (NC-128k completo, 100.567 tokens nuevos) | no disponible | tr, en | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No usar directamente con los pesos originales de Muse-Glimmer-30B: los nuevos tokens ocupan los IDs de los tokens descartados y sus embeddings no están entrenados; es necesario inicializarlos y entrenarlos antes de usar el modelo con este tokenizer.
- `merged-to-original-token-ids.json` proporciona el mapeo de cada ID al tokenizer original (para los tokens nuevos, sus piezas originales) y puede usarse en la inicialización.
- El inglés y el código sufren una ligera penalización (+2,9 % y +1,0 % de tokens respectivamente); si se añadiera NC-128k completo, la penalización sería mayor (+4,9 % y +2,6 %).
- Solo cubre turco e inglés; no hay información sobre otros idiomas.
- La selección de tokens se basa en frecuencias del corpus de entrenamiento de NC-128k; el rendimiento en dominios muy alejados de ese corpus no está medido.
- El artefacto no incluye pesos ni resultados de evaluación del modelo base; no hay datos de benchmarks de tareas.
- La model card indica que el tokenizer original fue desarrollado por nesicn y archivado por VeriPazarı con documentación traducida al turco; conviene verificar la versión original para detalles técnicos.
- Licencia Apache 2.0 declarada en el repo; el uso comercial está permitido según esa licencia, pero no hay información sobre la licencia del modelo base Muse-Glimmer-30B.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/veripazari/nc-turkce-bpe-128k-top50k-muse-glimmer-30b
- Repo original del tokenizer: https://huggingface.co/nesicn/nc-turkce-bpe-128k-top50k-muse-glimmer-30b
- Modelo base Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Vocabulario NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Versión con NC-128k completo: https://huggingface.co/nesicn/nc-turkce-bpe-128k-muse-glimmer-30b
- Versión top60k: https://huggingface.co/nesicn/nc-turkce-bpe-128k-top60k-muse-glimmer-30b
- Plataforma VeriPazarı: https://veripazari.com.tr
