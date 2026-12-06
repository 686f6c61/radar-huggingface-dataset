# sahenjp/koto-qsa

## Resumen

Koto-QSA es una librería de PyTorch, una CLI de injerto en GGUF y un parche de runtime para `llama.cpp` orientados a indexadores de atención dispersa QSA (Qwen Sparse Attention) con conciencia de saliencia morfológica. No se trata de un modelo de pesos preentrenados, sino de una infraestructura que permite acoplar indexadores de atención dispersa entrenables a modelos Transformer causales, injertar los pesos entrenados de dichos indexadores en ficheros GGUF y ejecutar inferencia dispersa de contexto largo en `llama.cpp` sin reentrenar el modelo base.

La propuesta se construye sobre el indexador de bloques multi-query estándar de QSA (4 cabezas de consulta, 1 cabeza de clave, `head_dim=128`, RMSNorm centrada en cero `1 + w`, RoPE parcial y puntuación de bloque rectificada con ReLU) y añade tres extensiones inicializadas a cero: pooling de saliencia morfológica basado en el tokenizador `kototok`, convolución residual de claves intra-bloque y una compuerta multi-cabeza condicionada por la consulta. En conjunto, las extensiones suponen aproximadamente un 0,6 % adicional de parámetros sobre un indexador QSA estándar.

El interés actual del proyecto reside en su enfoque de eficiencia de contexto largo: permite convertir modelos densos en modelos con atención dispersa por bloques sin reentrenamiento completo, manteniendo la equivalencia matemática con QSA en el paso 0 gracias a la inicialización a cero de las extensiones. La licencia es Apache 2.0 y el repositorio se publicó en diciembre de 2026 con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con indexadores de atención dispersa por bloques QSA (multi-query: 4 cabezas de consulta, 1 de clave, `head_dim=128`) más extensiones morfológicas, convolucionales y de compuerta |
| Parametros totales | No disponible (depende del modelo base al que se acoplan los indexadores; las extensiones añaden ~0,6 % sobre el indexador QSA estándar) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (diseñado para contexto largo; el ejemplo de la model card usa `max_seq_len` configurable) |
| Tipos de cuantizacion | GGUF (el runtime opera sobre ficheros GGUF); no se detallan niveles concretos |
| Idiomas soportados | No disponibles (el componente `kototok` distingue clases de escritura: Hiragana, Kanji, Katakana, ASCII) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (indexadores exportados) y GGUF (modelo base injertado) |

## Arquitectura y entrenamiento

Koto-QSA extiende el indexador de bloques QSA estándar con tres componentes. El primero es el pooling de saliencia morfológica (`k_sal`, `k_koto`): clasifica cada pieza del vocabulario con una LUT de clases de carácter AsymScript-BEG de `kototok` en códigos de token de 4 bits (`[0..15]`), y combina el sesgo a nivel de token (`k_koto`, 9 parámetros aprendidos expandidos a una LUT de 16 entradas) con una proyección de clave aprendida (`k_sal [d]`) para el pooling de bloques ponderado por softmax. La detección de fronteras separa partículas en Hiragana del contenido en Kanji, Katakana o ASCII posterior, manteniendo el okurigana Kanji-Hiragana unido al radical. En inferencia, los códigos de token residen en un búfer de CPU de 1 byte por celda, sin VRAM adicional en la caché KV de GPU.

El segundo componente es la convolución residual de claves intra-bloque (`k_conv`), que aplica una mezcla de vecinos depthwise aprendida (`[2, d]` para posiciones anterior y siguiente dentro de cada bloque) antes del pooling de bloques, inspirada en FlashMoBA. El tercero es la compuerta multi-cabeza condicionada por la consulta (`q_gate`), que escala cada puntuación de cabeza rectificada del indexador mediante `2 * sigmoid(x @ W^T + b) * d^{-1/2}` con pesos `[H, D]` y sesgo `[H]`, inspirada en DeepSeek-V3.2.

El entrenamiento se realiza por destilación: se calculan objetivos docente de bloque que preservan la recuperación (`compute_retrieval_preserving_teacher_target`, con soporte GQA y distribución `(1 - peak_weight) * head_sum + peak_weight * max_head`) y se optimiza con `koto_qsa_loss`, una KL restringida a top-k. El modelo base permanece congelado (`requires_grad_(False)`) y solo se entrenan los indexadores acoplados. Al inicializarse todas las extensiones a cero, un `KotoQSAIndexer` recién creado es matemáticamente idéntico a QSA estándar en el paso 0 (pooling uniforme `1/block_size`, convolución identidad y escalado de cabeza uniforme `d^{-1/2}`).

## Capacidades

- Acoplamiento de indexadores de atención dispersa entrenables a modelos Transformer causales de Hugging Face, incluyendo detección automática de capas de atención completa en arquitecturas híbridas o estándar.
- Injerto de pesos de indexadores entrenados en ficheros GGUF mediante CLI.
- Ejecución de inferencia dispersa de contexto largo en `llama.cpp` sin reentrenar el modelo base.
- Codificación de secuencias de tokens en códigos morfológicos de 4 bits a partir de cualquier tokenizador de Hugging Face.
- Cálculo de objetivos docente de bloque que preservan la recuperación, con soporte de GQA.
- Entrenamiento por destilación KL completa y restringida a top-k.
- Exportación de indexadores acoplados a safetensors.
- Conciencia de fronteras de escritura (Hiragana, Kanji, Katakana, ASCII) para el pooling de bloques.
- No se documentan capacidades de generación, visión, audio ni tool calling propias, al no ser un modelo de pesos.

## Casos de uso

- Extensión de contexto largo en modelos densos existentes: acoplar indexadores Koto-QSA a un modelo como `Qwen/Qwen3.5-9B` y entrenar solo los indexadores permite habilitar atención dispersa por bloques sin reentrenar el modelo base, reduciendo el coste computacional de la atención en secuencias largas.
- Investigación en atención dispersa: el paquete permite experimentar con variantes de indexadores (pooling morfológico, convolución intra-bloque, compuerta condicionada) manteniendo equivalencia matemática con QSA en el paso 0, lo que facilita ablaciones controladas.
- Despliegue en `llama.cpp` con contexto largo: el injerto de indexadores en GGUF y el parche de runtime permiten ejecutar inferencia dispersa en entornos de producción basados en `llama.cpp`, sin necesidad de infraestructura de entrenamiento.
- Procesamiento de documentos en japonés: la detección de fronteras AsymScript-BEG separa partículas Hiragana de radicales Kanji y mantiene el okurigana unido, lo que resulta adecuado para pooling de bloques en textos japoneses con estructura morfológica marcada.
- Destilación de atención: `compute_retrieval_preserving_teacher_target` y `koto_qsa_loss` permiten destilar el patrón de atención de un modelo denso hacia indexadores dispersos, útil para comprimir modelos con contexto largo.
- Evaluación de eficiencia de VRAM: al almacenar los códigos de token en CPU (1 byte por celda), el enfoque es adecuado para escenarios donde la VRAM de la caché KV es un cuello de botella y se busca minimizar el coste adicional en GPU.
- Integración en pipelines de Hugging Face Transformers: la instalación con `pip install '.[hf]'` y las utilidades `attach_koto_qsa_indexers` e `iter_attached_indexers` permiten incorporar el entrenamiento de indexadores en flujos existentes de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El componente morfológico no añade VRAM a la caché KV de GPU (códigos en búfer de CPU de 1 byte por celda); el coste principal depende del modelo base al que se acoplan los indexadores.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `device_map="auto"`, por lo que se requiere una GPU compatible con bfloat16.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; depende del modelo base y del nivel de cuantización GGUF empleado.
- Opciones de despliegue: `llama.cpp` (runtime parcheado), GGUF, PyTorch con Hugging Face Transformers, exportación a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koto-QSA | Librería de indexadores de atención dispersa + parche de runtime | ~0,6 % sobre indexador QSA estándar | No disponible | Apache 2.0 | Hugging Face (`sahenjp/koto-qsa`) |
| QSA estándar (Qwen Sparse Attention) | Indexador de bloques multi-query | 4 cabezas de consulta, 1 de clave, `head_dim=128` | No disponible | No disponible | Referencia arquitectónica citada en la model card |
| FlashMoBA | Atención dispersa por bloques (inspiración de `k_conv`) | No disponible | No disponible | No disponible | Referencia citada en la model card |
| DeepSeek-V3.2 | Modelo con compuerta de atención (inspiración de `q_gate`) | No disponible | No disponible | No disponible | Referencia citada en la model card |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de pesos preentrenados: requiere un modelo base de Hugging Face y un proceso de entrenamiento de indexadores para obtener resultados útiles.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible, por lo que no es posible evaluar su eficacia frente a QSA estándar.
- La equivalencia matemática con QSA solo garantiza el comportamiento en el paso 0; tras el entrenamiento, el comportamiento depende de la calidad de los objetivos docente y de los datos de destilación.
- La detección de fronteras morfológicas está orientada a escrituras japonesas (Hiragana, Kanji, Katakana) y ASCII; su comportamiento en otros sistemas de escritura no está documentado.
- Riesgo de alucinación y sesgos: no aplica directamente al no ser un modelo generativo, pero los indexadores entrenados heredan las distribuciones del modelo base y de los datos de destilación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base al que se acoplen los indexadores puede tener su propia licencia restrictiva.
- El parche de runtime para `llama.cpp` implica mantener una bifurcación del proyecto, con el coste de mantenimiento asociado.
- No se documentan limitaciones de contexto ni de idioma concretas más allá de las mencionadas.

## Enlaces

- Hugging Face: https://huggingface.co/sahenjp/koto-qsa
- README en japonés: `README.ja.md` (referenciado en la model card, sin URL directa disponible)
- Referencias citadas en la model card: QSA (Qwen Sparse Attention), FlashMoBA, DeepSeek-V3.2, `kototok` (sin URLs directas disponibles en la información proporcionada)
