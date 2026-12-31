# tianyulu/PinyinLM

## Resumen

PinyinLM es una familia de modelos de lenguaje de caracteres (character language models) desarrollada por el autor independiente tianyulu para la conversión de pinyin a chino de frase completa dentro del motor de entrada Rime. Incluye tres variantes de una arquitectura transformer decoder-only con 4 o 12 capas, orientadas a ejecutarse íntegramente en local mediante el plugin librime-lua (en Lua 5.4 o LuaJIT) con un número fijo de pasos por pulsación. El modelo no genera texto de forma autónoma: puntúa las frases que Rime compone a partir de la segmentación del pinyin y de su diccionario, por lo que no es necesario reentrenar el modelo cuando se añaden palabras nuevas al diccionario.

El aspecto más relevante en términos técnicos es su compresión agresiva: la variante mayor ocupa 58,6 MB (con tabla n-gram) y la menor apenas 7,2 MB, lo que permite integrarla en un input method de escritorio o incluso en una página web. Incorpora innovaciones como la normalización self-normalised con logits usados directamente como log-probabilidades, pesos int8 con 75% de sparsity y una tabla n-gram tras la primera capa inspirada en Engram.

La licencia Apache-2.0 y su arquitectura mínima hacen que sea un objeto de estudio replicable para quien quiera construir modelos on-device con criterios de eficiencia extrema, más que un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only sobre caracteres chinos (RoPE, RMSNorm, ReLU² FFN sin sesgos) |
| Parámetros totales | no disponible (el autor publica tamaño de archivo, no conteo paramétrico) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 63 tokens más `<\|start\|>` (64 posiciones) |
| Tipos de cuantización | int8 con una escala por fila; matrices de bloque 75% sparse |
| Idiomas soportados | chino simplificado (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pinyinlm-4x384-ngram.safetensors`, `pinyinlm-12x512.safetensors`, `pinyinlm-4x384.safetensors`) |

Variantes publicadas:

| Archivo | Capas × hidden | Cabezas (q / kv) | Tabla n-gram | Tamaño | Runtime |
|---|---|---|---|---|---|
| `pinyinlm-4x384-ngram.safetensors` | 4 × 384 | 6 / 2 | Sí, 51 MB | 58,6 MB | librime-lua con Lua 5.4 |
| `pinyinlm-12x512.safetensors` | 12 × 512 | 8 / 2 | No | 22,1 MB | librime-lua con LuaJIT |
| `pinyinlm-4x384.safetensors` | 4 × 384 | 6 / 2 | No | 7,2 MB | librime-lua con Lua 5.4 |

## Arquitectura y entrenamiento

Los modelos son transformers decoder-only con bloques ReLU² de cuatro veces el tamaño hidden, RoPE, RMSNorm y sin biases. El vocabulario contiene 9.959 tokens: los 8.105 caracteres de la Tabla de Caracteres Chinos Estándar Generales, 1.851 caracteres adicionales vistos al menos 300 veces, más newline, `<|start|>` y `<|unknown|>`. La salida se normaliza mediante una pérdida self-normalised (loss + 0.1·(log Z)², Devlin et al. 2014), de modo que los logits brutos sirven directamente como log-probabilidades y cada estado solo computa los logits correspondientes a los caracteres que la lattice necesita.

La variante 4 × 384 con tabla n-gram añade, tras la primera capa, una tabla inspirada en Engram (Cheng et al. 2026) que consulta el carácter actual, el anterior y el anteanterior, cada uno con cuatro hashes, produciendo 8 filas de 32 valores int8 por estado y combinándose a través de dos proyecciones y una puerta. Los pesos son matrices de bloque 75% sparse almacenadas fila a fila en int8 con una escala por fila.

El entrenamiento parte de un profesor 12 × 768 afinado durante 20.000 pasos sobre FineWeb-2 (dominio `cmn_Hani`, con un 3,65% de secuencias de chat), y cada modelo estudiante se inicializa aleatoriamente y se entrena durante 24.000 pasos con destilación (peso 0,8 sobre la distribución del profesor) y pruning de magnitud hasta 75% de sparsity según el schedule de Zhu & Gupta 2017. La composición del batch incluye 3,65% de chat, 6,25% de líneas precedidas por una línea no relacionada, entre 5,21% y 8,07% de filas de PinyinLM-50K, y el resto texto web. Una etapa final de 3.000 pasos (learning rate 0,0003) aumenta la proporción de chat hasta el 60% y añade una penalización sobre las filas de PinyinLM-50K. Datos: FineWeb-2 (ODC-By 1.0 + términos de Common Crawl), WildChat-4.8M y WildChat-1M (ODC-By 1.0, solo turnos del usuario) y PinyinLM-50K (CC BY 4.0, split `train`). Se excluyen conversaciones con ventanas de 14 caracteres compartidas con cualquier conjunto de test.

## Capacidades

- Puntuación de frases candidatas de caracteres chinos producidas por la lattice de palabras de Rime, no generación libre de texto.
- Conversión whole-sentence de pinyin a chino simplificado integrada en el motor de entrada Rime.
- Inferencia on-device en Lua puro dentro del plugin librime-lua, sin GPU.
- Número fijo de pasos por pulsación de tecla, adecuado para latencia de input method.
- Manejo de contexto no relacionado con lo tecleado (líneas precedentes que el modelo ignora).
- Soporte de pinyin completo (evaluación completa) y de doble pinyin Xiaohe y pinyin difuso (evaluación en muestra).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; sus etiquetas de prompt se reducen a `<|start|>` y `<|unknown|>`.
- No dispone de thinking mode ni de generación multi-turno.

## Casos de uso

- **Input method de escritorio en Rime**: el caso principal y único soportado por el diseño. Se instala el plugin desde el repositorio y se elige la variante según el runtime (LuaJIT o Lua 5.4), obteniendo conversión whole-sentence de pinyin a chino a partir de la segmentación que hace Rime.
- **Input method embebido en web (PLIME)**: la variante 4 × 384 sin tabla n-gram ocupa 7,2 MB, lo que permite distribuirla en una página y ejecutar la puntuación en cliente. El autor advierte que el primer candidato acierta 2,85 puntos menos en texto web y 1,19 puntos menos en chat que la variante con tabla.
- **Integración en teclados móviles o extensiones de navegador**: el tamaño reducido y la dependencia exclusiva de Lua permiten empaquetar el scoring dentro de wasm/lua o runtimes embebidos sin GPU.
- **Extensión natural de diccionarios de Rime**: al no depender del diccionario durante el entrenamiento, los usuarios pueden añadir vocabulario especializado (jerga médica, jurídica, videojuegos) y aprovechar el modelo sin reentrenamiento.
- **Investigación sobre modelos de lenguaje con destilación y sparsity extrema**: los pesos int8 75% sparse, la pérdida self-normalised y la tabla n-gram estilo Engram sirven como referencia reproducible en experimentos con modelos de menos de 100 MB.
- **Evaluación académica de scoring en lattice**: útil para comparar estrategias de rescoring sobre word lattices frente a modelos estadísticos n-gram en motores de input methods.
- **Prototipos de input method para idiomas con segmentación ambigua**: la arquitectura de scoring sobre candidatos de diccionario es transferible a otros idiomas que ya multipliquen teclas en composición (coreano, japonés), aunque no hay modelos publicados de este tipo.

## Benchmarks y rendimiento

Único dato publicado en la model card: la variante 4 × 384 sin tabla n-gram acierta el primer candidato 2,85 puntos porcentuales menos en texto web y 1,19 puntos menos en chat que la variante con tabla (4 × 384 n-gram). El resto de cifras cuantitativas de evaluación (MMLU, HumanEval, GSM8K, etc.) no están disponibles porque los modelos no son de propósito general y no se han publicado resultados numéricos de los conjuntos de test web y chat más allá de la comparación entre variantes.

## Requisitos de hardware

- **VRAM**: no aplica; los modelos corren en CPU mediante Lua, sin ocupar VRAM dedicada.
- **Memoria**: la variante con tabla n-gram ronda los 58,6 MB de archivo más overhead de Lua; la 12 × 512 unos 22,1 MB; la 4 × 384 sin tabla 7,2 MB. RAM en decenas o pocos cientos de MB.
- **GPU recomendadas**: n/a. No requiere GPU; ninguna configuración de A100, H100 o RTX 4090 es necesaria.
- **Consumer GPU**: irrelevante; el modelo está pensado para CPU, también en equipos modestos.
- **Opciones de despliegue**: exclusivamente plugin librime-lua (Rime) y el input method derivado PLIME; no hay integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: según el autor, bajo LuaJIT un paso de inferencia es unas 7 veces más rápido que bajo Lua 5.4, por lo que la variante 12 × 512 mantiene la misma latencia percibida. No hay cifras absolutas de milisegundos por tecla en la información disponible; el diseño fija un número constante de pasos de modelo por pulsación.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PinyinLM 4×384-ngram | Character LM para scoring de frases | 58,6 MB | 63 tokens | Apache-2.0 | Hugging Face + GitHub |
| PinyinLM 4×384 | Idem sin tabla n-gram | 7,2 MB | 63 tokens | Apache-2.0 | Hugging Face + GitHub |
| PinyinLM 12×512 | Idem, requiere LuaJIT | 22,1 MB | 63 tokens | Apache-2.0 | Hugging Face + GitHub |
| Modelos n-gram estadísticos de Rime | N-gram clásicos | no disponible | limitado por orden | dependiente | ampliamente disponible |

No se han identificado en la información proporcionada modelos comparables de redes neuronales para conversión whole-sentence de pinyin con estas restricciones de tamaño.

## Limitaciones y advertencias

- Solo se evalúa chino simplificado; chino tradicional queda fuera de la evaluación.
- El pinyin completo se evalúa exhaustivamente, pero el doble pinyin Xiaohe y el pinyin difuso solo en muestra.
- Las frases que contengan una palabra ausente del diccionario de Rime no pueden producirse.
- Los conjuntos de evaluación usan pinyin convertido desde texto, no pinyin de usuarios reales escribiendo, lo que puede sobreestimar el rendimiento en uso real.
- FineWeb-2 anonimiza solo correos electrónicos e IP públicas; pueden aparecer nombres reales en los datos de entrenamiento. Los modelos solo puntúan frases, por lo que no reproducen texto, pero hay que ser consciente del corpus.
- Los modelos no generan texto autónomamente: cualquier uso fuera del scoring de frases sobre lattice no está soportado.
- Licencia Apache-2.0 permite uso comercial, pero el corpus FineWeb-2 está además sujeto a los términos de uso de Common Crawl.
- La integración depende del ecosistema Rime y de librime-lua; no hay bindings para otros motores de input.
- Bajo Lua 5.4 la latencia es 7 veces mayor que bajo LuaJIT, lo que obliga a elegir runtime según la variante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tianyulu/PinyinLM
- Repositorio de código: https://github.com/lutianyu2001/PinyinLM
- Input method con el modelo integrado (PLIME): https://github.com/lutianyu2001/PLIME
- Dataset PinyinLM-50K: https://huggingface.co/datasets/tianyulu/PinyinLM-50K
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
