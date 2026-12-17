# zhagaramlabs/qwen3.5-ta-32k

## Resumen

`zhagaramlabs/qwen3.5-ta-32k` es un **tokenizer extendido** para tamil, no un modelo de lenguaje completo. Desarrollado por Zhagaram Labs (un laboratorio sin ánimo de lucro dedicado al tamil), amplía el vocabulario de Qwen3.5 añadiendo 32.000 tokens nuevos aprendidos sobre texto web y literario en tamil, con el objetivo de reducir drásticamente la fragmentación de tokens en ese idioma.

El problema que resuelve es concreto y medible: el tokenizer original de Qwen3.5 consume 4,13 tokens por palabra en tamil, mientras que esta versión consume 1,53 tokens por palabra en texto web reservado, una reducción del 63%. Además, baja del 63,2% al 7,8% la proporción de palabras tamil con una frontera de token dentro de una letra, lo que mejora la coherencia de las representaciones.

Es relevante porque los modelos base de Qwen3.5 tienen un rendimiento pobre en tamil debido a la tokenización ineficiente; este tokenizer permite construir modelos tamil más eficientes en contexto, latencia y coste. Los IDs 0 a 248.076 son idénticos a los de Qwen3.5 original, y los nuevos tokens ocupan los IDs 248.077 a 280.076. No se publican los pesos entrenados con este tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (extensión del tokenizer de Qwen3.5) |
| Parametros totales | no disponible (es un tokenizer, no un modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo al que se acople) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizer) |
| Idiomas soportados | ta, en |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer de transformers (vocabulario y merges BPE) |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario original de Qwen3.5 (248.077 tokens, incluidos 33 tokens añadidos como `<|endoftext|>` y `<|im_start|>`), conservando sus 247.587 merges en el mismo orden y con los mismos flags especiales. Sobre esa base se añadieron 32.000 merges nuevos aprendidos sobre palabras tamil, que se concatenan después de los merges de Qwen para que estos últimos mantengan prioridad.

El proceso de aprendizaje consistió en dividir texto web en tamil usando el pre-tokenizer de Qwen3.5, quedarse con las palabras que son más de la mitad tamil y continuar el BPE de Qwen sobre los tokens de esas palabras. La normalización es NFC y el pre-tokenizer es el de Qwen3.5. Cualquier texto decodifica de vuelta a su forma NFC.

Un detalle técnico destacable: todos los tokens nuevos, salvo uno (`Delhi`, ID 273.964), solo pueden coincidir con texto que contenga tamil, de modo que el texto sin tamil recibe exactamente los mismos IDs que en Qwen3.5 original. La model card incluye además instrucciones detalladas para acoplar el tokenizer a un modelo Qwen3.5: redimensionar los embeddings con `pad_to_multiple_of=128` (para mantener la alineación de GEMMs en Tensor Cores Hopper), inicializar las filas nuevas como la media de los embeddings de los tokens de Qwen que reemplazan, y aplicar un paso de optimizador 10 veces mayor a las filas nuevas con `weight_decay=0.0`.

## Capacidades

- Tokenización de texto tamil con una reducción del 63% en tokens por palabra respecto a Qwen3.5 original (1,535 frente a 4,132 en `fresh.web`).
- Tokenización de inglés con IDs idénticos a los de Qwen3.5 original (0,2246 tokens por byte, sin cambios).
- Tokenización de tamil romanizado con IDs idénticos a los de Qwen3.5 (0,3745 tokens por byte).
- Tokenización de código con ligera mejora (0,2720 frente a 0,2901 tokens por byte en un conjunto de 27 ficheros, 17 de ellos con tamil).
- Compatibilidad con el chat template y los tokens especiales de Qwen3.5-0.8B-Base.
- Carga sin código remoto en transformers 4.46.3, 4.57.1 y 5.22.1.
- No es un modelo generativo: no tiene capacidades de razonamiento, tool calling, agentes ni visión por sí mismo.

## Casos de uso

- **Entrenamiento de modelos tamil sobre Qwen3.5**: el caso principal. Se acopla el tokenizer a un modelo Qwen3.5 (por ejemplo, 0.8B-Base), se redimensionan los embeddings y se continúa el preentrenamiento. La reducción de tokens por palabra se traduce directamente en menor coste de entrenamiento y mayor contexto efectivo para el mismo número de tokens.
- **Ajuste fino (fine-tuning) de modelos tamil**: para tareas como clasificación de texto, resumen o traducción en tamil, usar este tokenizer reduce la longitud de las secuencias de entrada y, por tanto, la VRAM y el tiempo de entrenamiento.
- **Evaluación de modelos tamil**: al comparar modelos sobre corpus tamil, la fragmentación de tokens afecta a las métricas de perplejidad y a la longitud efectiva de contexto; este tokenizer permite evaluaciones más justas y con menos tokens desperdiciados.
- **Procesamiento de corpus literario tamil**: en `D4.literature` (líneas de Project Madurai) reduce de 4,344 a 1,934 tokens por palabra (−55%), lo que facilita el análisis de textos clásicos con ventanas de contexto limitadas.
- **Sistemas de búsqueda y recuperación en tamil**: al tokenizar consultas y documentos con menos tokens y con menos fronteras dentro de letras, mejora la calidad de los índices invertidos y de los embeddings de recuperación.
- **Pipelines de código con comentarios en tamil**: la mejora en tokens por byte en código (0,2720 frente a 0,2901) beneficia a repositorios con documentación o comentarios en tamil.
- **Investigación sobre extensión de vocabulario**: la model card documenta el procedimiento completo (inicialización de embeddings, padding alineado, tasas de aprendizaje diferenciadas), lo que lo convierte en una referencia reproducible para otros idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados de tokenización publicados en la model card (menos es mejor):

| Prueba | Qwen3.5 original | Este tokenizer |
|---|---|---|
| fresh.web, tokens por palabra | 4,132 | 1,535 (−63%) |
| D4.web, tokens por palabra | 4,276 | 1,670 (−61%) |
| D4.literature, tokens por palabra | 4,344 | 1,934 (−55%) |
| fresh.web, palabras tamil con frontera dentro de una letra | 63,2% | 7,8% |
| Inglés, tokens por byte | 0,2246 | 0,2246 (mismos IDs) |
| Tamil romanizado, tokens por byte | 0,3745 | 0,3745 (mismos IDs) |
| Código, tokens por byte (27 ficheros, 17 con tamil) | 0,2901 | 0,2720 |

Comparación con otros tokenizers tamil en `fresh.web` (según la tabla de la model card de Ezhuthu): 1,532 para Agaram 64k, 1,656 para Ezhuthu 64k y 1,535 para este tokenizer, que además tiene más de cuatro veces el vocabulario de ambos.

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no se liberan los pesos entrenados.

## Requisitos de hardware

- El tokenizer en sí no requiere GPU; se ejecuta en CPU con la librería `transformers`.
- Para usarlo con un modelo Qwen3.5 acoplado, la VRAM depende del modelo base elegido (por ejemplo, Qwen3.5-0.8B-Base en float32 ocupa aproximadamente 3,2 GB solo de pesos).
- El vocabulario ampliado añade 32.000 filas a la matriz de embeddings; en modelos pequeños como 0.8B esto supone un incremento no trivial del tamaño de la matriz, aunque moderado en términos absolutos.
- La model card advierte de que redimensionar a la dimensión impar 280.077 provocó una ralentización del 43% por paso en H200; se recomienda usar `pad_to_multiple_of=128` para mantener la alineación de Tensor Cores en GPUs Hopper (H100, H200).
- Opciones de despliegue: `transformers` (probado en 4.46.3, 4.57.1 y 5.22.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Tokens/palabra en fresh.web (tamil) | Licencia |
|---|---|---|---|
| zhagaramlabs/qwen3.5-ta-32k | 280.077 | 1,535 | apache-2.0 |
| Agaram 64k | ~64.000 | 1,532 | no disponible |
| Ezhuthu 64k | ~64.000 | 1,656 | no disponible |
| Qwen3.5 original | 248.077 | 4,132 | apache-2.0 |

Este tokenizer ofrece un rendimiento en tokens por palabra comparable al de Agaram 64k y superior al de Ezhuthu 64k, pero con un vocabulario más de cuatro veces mayor, lo que permite mantener compatibilidad total con los IDs de Qwen3.5 y con el texto en inglés.

## Limitaciones y advertencias

- **No es un modelo**: es solo un tokenizer. Los pesos de Qwen3.5 no tienen filas entrenadas para los IDs nuevos; a partir de 248.320 quedan fuera de la matriz de embeddings original. Es imprescindible redimensionar y entrenar antes de usarlo.
- **No se liberan los pesos entrenados** con este tokenizer; solo se documenta el procedimiento seguido con Qwen3.5-0.8B-Base.
- **Excepción en texto sin tamil**: el token `Delhi` (ID 273.964) puede aparecer en texto sin tamil en contextos como inicio de texto o línea, tras un dígito, comilla doble o la mayoría de signos de puntuación, produciendo un único token en lugar de dos. Con espacio delante (` Delhi`), tras guion, barra, apóstrofo o paréntesis, el comportamiento es idéntico al de Qwen3.5.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; el vocabulario se aprendió sobre texto web en tamil, por lo que puede reflejar la distribución de ese corpus.
- **Riesgo de alucinación**: no aplica directamente al tokenizer, pero sí al modelo que se entrene con él.
- **Licencia**: Apache 2.0, permisiva para uso comercial, siempre que se cumplan las condiciones de atribución.
- **Compatibilidad**: requiere el pre-tokenizer de Qwen3.5; no se garantiza su funcionamiento con otros modelos base.
- **Advertencia de rendimiento**: redimensionar sin `pad_to_multiple_of=128` degrada el rendimiento en GPUs Hopper; es un caveat importante para producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhagaramlabs/qwen3.5-ta-32k
- Zhagaram Labs: https://zhagaramlabs.com
- Model card de Ezhuthu 64k (referencia comparativa): https://huggingface.co/zhagaramlabs/ezhuthu-64k
- Modelo base de referencia: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
