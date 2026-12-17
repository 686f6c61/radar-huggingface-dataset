# sahenjp/koto-qsa

## Resumen

Koto-QSA es una biblioteca de PyTorch, una CLI de injerto de pesos GGUF y un parche de runtime para `llama.cpp` que implementa indexadores de bloques de atención dispersa (Qwen Sparse Attention, QSA) con conciencia de saliencia morfológica. Lo desarrolla el usuario sahenjp y se publica bajo licencia Apache 2.0 en Hugging Face. No es un modelo de lenguaje en sentido estricto, sino un conjunto de herramientas para acoplar indexadores de atención dispersa entrenables a modelos Transformer causales ya existentes, injertar los pesos entrenados en ficheros GGUF y ejecutar inferencia de contexto largo con atención dispersa en `llama.cpp` sin reentrenar el modelo base.

La propuesta técnica parte del indexador multi-query estándar de QSA (4 cabezas de consulta, 1 cabeza de clave, `head_dim=128`, RMSNorm centrado en cero `1 + w`, RoPE parcial y puntuación de bloque rectificada con ReLU) y le añade tres extensiones inicializadas a cero: pooling de saliencia morfológica basado en clases de caracteres y fronteras de script (orientado a japonés, con Hiragana, Kanji, Katakana y ASCII), convolución residual de claves intra-bloque y una puerta multi-cabeza condicionada por la consulta. Las tres extensiones suman aproximadamente un 0,6 % de parámetros adicionales sobre un indexador QSA estándar y, al inicializarse a cero, un `KotoQSAIndexer` recién creado es matemáticamente idéntico a QSA estándar en el paso 0.

Su relevancia actual radica en que permite reducir el coste de atención en contextos largos sin modificar los pesos del modelo base: los códigos morfológicos se almacenan en un buffer de CPU de 1 byte por celda, sin VRAM adicional en la caché KV de GPU, y el flujo de trabajo cubre desde el entrenamiento del indexador con destilación KL hasta la exportación a safetensors y la ejecución en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Indexador de bloques de atención dispersa QSA (multi-query: 4 cabezas de consulta, 1 cabeza de clave, `head_dim=128`) con tres extensiones: pooling de saliencia morfológica, convolución de claves intra-bloque y puerta multi-cabeza condicionada por consulta |
| Parametros totales | No disponible (las extensiones añaden ~0,6 % sobre un indexador QSA estándar; el total depende del modelo base al que se acopla) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (diseñado para contexto largo; el límite lo fija el modelo base) |
| Tipos de cuantizacion | No disponible (los pesos del indexador se exportan en safetensors; el modelo base en GGUF admite las cuantizaciones de `llama.cpp`) |
| Idiomas soportados | No disponible (la saliencia morfológica está orientada a japonés: Hiragana, Kanji, Katakana y ASCII) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (indexadores exportados) y GGUF (modelo base con indexadores injertados) |

## Arquitectura y entrenamiento

Koto-QSA se construye sobre el indexador multi-query de bloques de QSA: 4 cabezas de consulta y 1 cabeza de clave con `head_dim=128`, normalización RMSNorm centrada en cero (`1 + w`), RoPE parcial y puntuación de bloque rectificada con ReLU. Sobre esa base añade tres componentes inicializados a cero. El primero es el pooling de saliencia morfológica (`k_sal`, `k_koto`): clasifica cada pieza del vocabulario mediante una tabla LUT de clases de caracteres AsymScript-BEG de `kototok` en códigos de token de 4 bits (`[0..15]`), y combina el sesgo a nivel de token (`k_koto`, 9 parámetros aprendidos expandidos a una LUT de 16 entradas) con una proyección de clave aprendida (`k_sal [d]`) para el pooling de bloques ponderado por softmax. La detección de fronteras separa partículas Hiragana de raíces Kanji/Katakana/ASCII posteriores, manteniendo el okurigana Kanji-Hiragana unido a la raíz. En inferencia, los códigos de token residen en un buffer de CPU de 1 byte por celda, sin VRAM adicional en la caché KV de GPU.

El segundo componente es la convolución residual de claves intra-bloque (`k_conv`), que aplica mezcla aprendida de vecinos depthwise (`[2, d]` para posiciones anterior y siguiente dentro de cada bloque) antes del pooling de bloques, inspirada en FlashMoBA. El tercero es la puerta multi-cabeza condicionada por la consulta (`q_gate`), que escala cada puntuación rectificada de cabeza del indexador por `2 * sigmoid(x @ W^T + b) * d^{-1/2}` con pesos `[H, D]` y sesgo `[H]`, inspirada en DeepSeek-V3.2. Al inicializarse todas las extensiones a cero, el indexador recién creado reproduce QSA estándar en el paso 0 (pooling uniforme `1/block_size`, convolución identidad y escalado uniforme `d^{-1/2}`). El entrenamiento se realiza adjuntando los indexadores a un modelo causal de Hugging Face, calculando objetivos de profesor por bloques que preservan la recuperación (`compute_retrieval_preserving_teacher_target`, con soporte GQA) y optimizando con una pérdida de destilación KL completa y restringida a top-k (`koto_qsa_loss`). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Acoplamiento de indexadores de atención dispersa entrenables a modelos Transformer causales de Hugging Face mediante `attach_koto_qsa_indexers`.
- Detección automática de capas de atención completa (no recurrentes) en Transformers híbridos o estándar mediante `detect_full_attention_layer_indices`.
- Construcción de tablas LUT estructurales `kototok` (`uint8`, `[vocab_size]`) a partir de cualquier tokenizador de Hugging Face.
- Codificación de secuencias de IDs de token en códigos Koto-QSA de 4 bits (`[0..15]`).
- Cálculo de objetivos de profesor por bloques que preservan la recuperación, con soporte de GQA.
- Pérdida de destilación KL completa y restringida a top-k para entrenar los indexadores.
- Exportación de todos los indexadores acoplados a un fichero `.safetensors`.
- Injerto de pesos de indexadores entrenados en ficheros GGUF mediante CLI.
- Ejecución de inferencia de contexto largo con atención dispersa en `llama.cpp` mediante parche de runtime, sin reentrenar el modelo base.
- Saliencia morfológica orientada a japonés con separación de partículas Hiragana, raíces Kanji/Katakana/ASCII y okurigana.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes propias del paquete: estas dependen del modelo base al que se acopla.

## Casos de uso

- Extensión de contexto largo en modelos Qwen existentes: acoplar indexadores Koto-QSA a un modelo como `Qwen/Qwen3.5-9B`, entrenar los indexadores con `koto_qsa_loss` y ejecutar inferencia dispersa en `llama.cpp` para procesar documentos largos sin reentrenar el modelo base.
- Procesamiento de documentos jurídicos o técnicos en japonés: la saliencia morfológica separa partículas Hiragana de raíces Kanji/Katakana, lo que permite al indexador priorizar bloques con contenido léxico relevante frente a bloques dominados por partículas funcionales.
- Reducción de VRAM en servidores de inferencia: los códigos morfológicos se almacenan en un buffer de CPU de 1 byte por celda, de modo que la atención dispersa no incrementa la VRAM de la caché KV en GPU, útil en despliegues con presupuesto de memoria ajustado.
- Integración en pipelines de `llama.cpp`: injertar los pesos del indexador en un GGUF existente y aplicar el parche de runtime para habilitar atención dispersa por bloques en despliegues ya basados en `llama.cpp`.
- Investigación en atención dispersa: el diseño de extensiones inicializadas a cero permite comparar QSA estándar y Koto-QSA desde el mismo punto de partida, aislando el efecto de cada componente (`k_sal`, `k_koto`, `k_conv`, `q_gate`).
- Destilación de atención para modelos híbridos: `detect_full_attention_layer_indices` identifica las capas de atención completa en arquitecturas híbridas, permitiendo acoplar indexadores solo donde tiene sentido y mantener las capas recurrentes intactas.
- Análisis de recuperación de contexto: `compute_retrieval_preserving_teacher_target` genera distribuciones de atención por bloques que preservan la recuperación, útil para evaluar qué bloques atiende el modelo en tareas de question answering sobre contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete no incluye pesos de modelo base; el consumo depende del modelo al que se acopla. Los códigos morfológicos ocupan 1 byte por celda en CPU y no añaden VRAM a la caché KV de GPU.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device_map="auto"` con `torch_dtype=torch.bfloat16` sobre `Qwen/Qwen3.5-9B`, lo que requiere una GPU con memoria suficiente para ese modelo en bfloat16.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; depende del modelo base y de la cuantización GGUF empleada en `llama.cpp`.
- Opciones de despliegue: `llama.cpp` (con el parche de runtime de Koto-QSA), GGUF con indexadores injertados, PyTorch con integración de Hugging Face Transformers (extra `.[hf]`) y módulos de indexador en PyTorch (extra `.[torch]`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo / componente | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koto-QSA | Indexador de atención dispersa QSA con extensiones morfológicas | ~0,6 % adicional sobre QSA estándar | No disponible (lo fija el modelo base) | Apache 2.0 | Hugging Face (`sahenjp/koto-qsa`) |
| QSA estándar | Indexador de bloques multi-query (4 cabezas de consulta, 1 de clave, `head_dim=128`) | Base de referencia | No disponible | No disponible | Integrado en el diseño de Koto-QSA |
| FlashMoBA | Inspiración para la convolución de claves intra-bloque | No disponible | No disponible | No disponible | Referencia citada en la model card |
| DeepSeek-V3.2 (puerta multi-cabeza) | Inspiración para `q_gate` | No disponible | No disponible | No disponible | Referencia citada en la model card |

No se dispone de datos de rendimiento comparativo entre Koto-QSA y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La saliencia morfológica está diseñada específicamente para japonés (Hiragana, Kanji, Katakana y ASCII), por lo que su comportamiento en otros sistemas de escritura no está documentado.
- Riesgo de alucinación: no disponible; depende del modelo base al que se acopla el indexador.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados en la model card; la lógica de fronteras de script está orientada a japonés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No se documentan restricciones adicionales.
- Caveats para producción: el proyecto se publica con 0 descargas y 1 like en Hugging Face, sin pipeline declarado, lo que indica un estado muy temprano y sin validación comunitaria. El parche de runtime para `llama.cpp` y la CLI de injerto GGUF implican modificar el flujo de despliegue estándar. El entrenamiento de los indexadores requiere acceso a estados ocultos y tensores Q/K mediante hooks en las capas de atención, lo que añade complejidad de integración. No hay benchmarks publicados que respalden las ganancias de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/koto-qsa
- README en japonés: README.ja.md (referenciado en la model card, sin URL directa disponible)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
