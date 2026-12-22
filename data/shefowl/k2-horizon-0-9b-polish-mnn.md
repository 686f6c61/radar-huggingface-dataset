# shefowl/K2-Horizon-0.9B-Polish-MNN

## Resumen

K2-Horizon-0.9B-Polish-MNN es la versión cuantizada a 4 bits en formato MNN del modelo K2-Horizon-0.9B-Polish, una adaptación al polaco del modelo de razonamiento compacto K2-Horizon-0.9B de IFM (originalmente entrenado en inglés y chino). El autor, shefowl, ha creado esta variante para su despliegue en dispositivos móviles y CPUs, con un tamaño total de 0,85 GB y capacidad de ejecutarse en teléfonos Android mediante el runtime de Alibaba MNN.

El modelo resuelve el problema de ejecutar generación de texto en polaco con un modelo de menos de 1.000 millones de parámetros en hardware sin GPU dedicada. La adaptación al polaco añade 8.000 tokens al vocabulario (reduciendo el número de tokens por palabra de 3,27 a 1,82 en FLORES polaco) y aplica 100 millones de tokens de preentrenamiento continuado seguido de SFT sobre datos sintéticos evaluados. Esta versión MNN emplea cuantización 4-bit HQQ con bloque de 32, que según el autor es imprescindible para no degradar la salida.

Es relevante ahora porque demuestra que es viable adaptar modelos de razonamiento pequeños a idiomas distintos del inglés con presupuesto de cómputo reducido, y porque la cuantización HQQ en MNN permite inferencia en CPU de móvil con latencias de 0,8 a 1,7 segundos por corrección de frase en un Pixel 10a.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base K2-Horizon-0.9B, adaptado a razonamiento) |
| Parametros totales | 0,9B (900 millones, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit HQQ con bloque 32 (pesos); embeddings en BF16; activaciones con `dynamic_option: 2` |
| Idiomas soportados | pl (polaco), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn.weight`, `llm.mnn`, `embeddings_bf16.bin`, `tokenizer.mtok`) |

## Arquitectura y entrenamiento

El modelo base K2-Horizon-0.9B es un transformer compacto de razonamiento entrenado en inglés y chino. La adaptación al polaco realizada por shefowl sigue tres fases: primero se añaden 8.000 merges al tokenizador BPE original entrenados sobre texto polaco (con inicialización de embeddings de entrada por alineación de estados ocultos con la tokenización antigua y calentamiento de las filas de salida con el cuerpo congelado); después se aplica preentrenamiento continuado con 100 millones de tokens (FineWeb-2 Polish y FineWeb-Edu English), con LR 2e-5 (1e-4 para filas nuevas) y 65.000 tokens por paso; finalmente se realiza SFT durante 2 épocas con LR 1e-5 y reasoning effort low, seguido de una ronda adicional de SFT sobre 2.972 respuestas propias corregidas con ediciones mínimas por Mistral Large más 1.500 filas de replay (1 época, LR 5e-6).

La cuantización MNN usa 4-bit HQQ con bloque de 32, que según el autor es crítica: una exportación 4-bit estándar rompe visiblemente el modelo. También indica que debe mantenerse `"dynamic_option": 2` en `config.json`, porque la cuantización de activaciones por defecto de MNN degrada la salida incluso con pesos de 8 bits. El resultado ocupa 0,85 GB en total: 621 MB de pesos, 222 MB de embeddings en BF16, 0,2 MB de grafo y 2 MB de tokenizador.

## Capacidades

- Generación de texto en polaco e inglés, con especial atención al polaco cotidiano y a la escritura de uso diario.
- Razonamiento de un solo paso con modo de esfuerzo de razonamiento bajo (reasoning effort low) configurado en la plantilla de chat.
- Razonamiento multi-paso limitado: el modelo base es de razonamiento, pero el tamaño de 0,9B restringe la profundidad.
- Capacidad de corrección de texto en polaco: restaura letras polacas ausentes en frases cortas, aunque con fiabilidad parcial (24 de 30 frases corregidas en una prueba de humo, 4 dañadas).
- Multilingüe limitado a polaco e inglés; el autor advierte que el alemán y sobre todo el checo empeoran porque los nuevos tokens polacos también se activan en texto checo.
- No se menciona soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Procesamiento de texto en polaco en dispositivos móviles Android: el modelo está empaquetado en formato MNN (0,85 GB) y puede ejecutarse en CPU de teléfono mediante el runtime MNN, ideal para aplicaciones que necesitan generación de texto sin conexión a la nube.
- Autocompletado y asistencia de escritura en polaco en aplicaciones de teclado o edición: la reducción del 44% en tokens por pasaje (229,6 a 128,1 en FLORES-200) acelera la generación y permite mantener más contexto en memoria.
- Corrección de letras polacas ausentes en textos informales: el autor reporta que en una prueba de humo de 30 frases cotidianas corrigió 24 y dañó 4, por lo que puede usarse como asistente con verificación humana.
- Prototipado de aplicaciones de chat en polaco en entornos con recursos limitados: el modelo cabe en 0,85 GB y se ejecuta con `llm_demo` de MNN, adecuado para demos y pruebas de concepto.
- Investigación sobre adaptación de modelos pequeños a idiomas de recursos medios: el modelo documenta una receta reproducible (tokenizador extendido, CPT con 100M tokens, SFT sintético, autocorrección) que sirve como referencia metodológica.
- Evaluación comparativa de cuantización HQQ frente a cuantización estándar: el autor documenta que HQQ es imprescindible y que `dynamic_option: 2` evita la degradación por cuantización de activaciones, lo que lo convierte en un caso de estudio para pipelines de cuantización en MNN.

## Benchmarks y rendimiento

El autor publica resultados en `polish-writing-eval` (454 prompts de escritura cotidiana, decodificación greedy, juez Mistral Large, diciembre de 2026). Los errores se miden por 100 palabras, tanto sobre todas las respuestas como sobre respuestas sin bucles.

| Modelo | Errores/100 palabras (todas) | Errores/100 palabras (sin bucles) | Fluidez (1-5) | Tarea (1-5) | Bucles |
|---|---:|---:|---:|---:|---:|
| Ministral 3B | 1,26 | 1,25 | 3,85 | 4,02 | 5% |
| Aion-1.0-Instruct-2.3B-Polish | 1,18 | 1,47 | 3,65 | 3,24 | 29% |
| Dory1.0-4B-Polish | 1,63 | 1,90 | 3,70 | 3,72 | 18% |
| Este modelo (0,9B) | 1,18 | 1,98 | 3,16 | 2,83 | 31% |
| K2-Horizon-0.9B original | 2,10 | 4,53 | 1,84 | 1,38 | 57% |

Resultados en FLORES-200 devtest (nats por pasaje, menor es mejor): polaco 588 → 421, inglés 289 → 300, alemán 394 → 464, checo 611 → 866.

Progreso por etapas de la receta (errores/100 palabras sin bucles, bucles): original 4,53 y 57%; tras tokenizador + CPT 100M tokens 2,27 y 66%; tras SFT 2,38 y 28%; tras SFT sobre respuestas propias corregidas 1,98 y 31%.

El autor advierte que estos resultados se midieron sobre los pesos originales, no sobre esta versión cuantizada a 4 bits.

## Requisitos de hardware

- VRAM estimada: no aplica para GPU; el modelo está pensado para CPU. Tamaño en disco y memoria: 0,85 GB (621 MB de pesos, 222 MB de embeddings, 2 MB de tokenizador).
- GPU recomendadas: no aplica; el formato MNN está orientado a CPU y dispositivos móviles. No se proporcionan datos para GPU.
- Cabe en consumer GPU: sí, por tamaño (0,9B en 4 bits), pero el formato MNN no está pensado para GPU de escritorio; el autor no documenta despliegue en GPU.
- Opciones de despliegue: runtime MNN (compilado con `-DMNN_BUILD_LLM=ON`), probado con MNN master del 18 de diciembre de 2026 (commit `13a0794`); se usa `llm_demo` con `config.json` y un archivo de prompt por línea. No se menciona vLLM, llama.cpp, Ollama ni TGI para esta versión MNN.
- Latencia y throughput: en un Pixel 10a (CPU), corregir una frase tarda 0,8-1,7 s según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Errores/100 palabras (sin bucles) | Fluidez | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (0,9B, MNN 4-bit) | 0,9B | no disponible | 1,98 | 3,16 | 2,83 | Apache 2.0 | Hugging Face (MNN) |
| K2-Horizon-0.9B original | 0,9B | no disponible | 4,53 | 1,84 | 1,38 | no disponible | Hugging Face (IFM) |
| Aion-1.0-Instruct-2.3B-Polish | 2,3B | no disponible | 1,47 | 3,65 | 3,24 | no disponible | Hugging Face (shefowl) |
| Dory1.0-4B-Polish | 4B | no disponible | 1,90 | 3,70 | 3,72 | no disponible | Hugging Face (shefowl) |
| Ministral 3B | 3B | no disponible | 125 | 3,85 | 4,02 | no disponible | no disponible |

La comparativa se limita a los datos de `polish-writing-eval` publicados por el autor; el contexto y las licencias de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Bucles en aproximadamente una de cada tres respuestas con decodificación greedy; el autor recomienda mantener `max_new_tokens` moderado.
- Errores gramaticales de aproximadamente uno cada 50 palabras en respuestas sin bucles.
- Sigue instrucciones peor que modelos más grandes (puntuación de tarea 2,83 sobre 5).
- Otros idiomas empeoran: alemán y especialmente checo, porque los nuevos tokens polacos también se activan en texto checo.
- Los hechos son débiles, como es esperable en este tamaño.
- No funciona como corrector de texto fiable: corrige el 25% de errores de carácter en erratas sintéticas, pero empeora ligeramente los errores reales de modelo (-6,5%) y copia la mitad de las entradas sin cambios; puede cambiar el significado (por ejemplo, convertir el masculino "chcialem" en el femenino "chciałabym"), por lo que hay que revisar las ediciones antes de aplicarlas automáticamente.
- La cuantización 4-bit estándar rompe el modelo; es obligatorio usar HQQ con bloque 32 y mantener `"dynamic_option": 2` en `config.json`.
- Los benchmarks publicados se midieron sobre los pesos originales, no sobre esta versión MNN cuantizada.
- Solo se ha probado con MNN master del 18 de diciembre de 2026 (commit `13a0794`); versiones anteriores no están testadas.
- Es una adaptación no oficial, no afiliada a IFM.
- La model card se interrumpe en la sección de limitaciones ("Only reason"), por lo que puede haber advertencias adicionales no visibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish-MNN
- Modelo base (pesos originales): https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish
- Versión GGUF: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish-GGUF
- Modelo original de IFM: https://huggingface.co/IFM/K2-Horizon-0.9B
- Runtime MNN: https://github.com/alibaba/MNN
- Dataset de evaluación: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset de SFT sintético: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Modelo comparativo Aion-1.0-Instruct-2.3B-Polish: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Modelo comparativo Dory1.0-4B-Polish: https://huggingface.co/shefowl/Dory1.0-4B-Polish
