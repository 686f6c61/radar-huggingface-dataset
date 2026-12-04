# zephel01/DeepSeek-V4-Flash-0731-DGX-Spark-GGUF

## Resumen

DeepSeek-V4-Flash-0731 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por DeepSeek, publicado bajo licencia MIT y con un total de 284.334.567.511 parámetros. Esta ficha describe la cuantización GGUF publicada por el usuario zephel01 bajo el identificador `zephel01/DeepSeek-V4-Flash-0731-DGX-Spark-GGUF`, pensada específicamente para ejecutar el modelo completo en un único NVIDIA DGX Spark (arquitectura GB10, 128 GB de memoria unificada).

La cuantización emplea una mezcla de tipos (L97) con un promedio de 2,64 bits por peso y conserva la totalidad de los 256 expertos, sin poda. El archivo final ocupa 96,8 GB repartido en tres shards, lo que permite mantener el modelo entero en memoria unificada y dejar espacio para contexto (hasta 65.536 tokens según la configuración de ejemplo). Es una publicación en estado BETA que, según el autor, aún no se ha ejecutado en un DGX Spark real.

El interés de esta ficha radica en que demuestra la viabilidad de servir un modelo MoE de casi 284.000 millones de parámetros en hardware de escritorio de gama alta con memoria unificada, manteniendo todos los expertos y una calidad cercana al original (KL de 0,150 frente a 0,186 de la referencia de igual tamaño de unsloth). Incluye además soporte para decodificación especulativa mediante un drafter DSpark y compatibilidad con llama.cpp (arquitectura `deepseek4`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); arquitectura llama.cpp `deepseek4` |
| Parámetros totales | 284.334.567.511 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens en la configuración de ejemplo del autor |
| Tipos de cuantización | Mezcla L97: IQ2_XS 41%, IQ3_XXS 39%, IQ2_S 18%, MXFP4 2% (por bytes); 2,64 bits por peso de media, aproximadamente equivalente a IQ2_M |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 96,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 284.334.567.511 parámetros totales y 256 expertos por capa, según la información de la model card. La cuantización conserva todos los expertos sin poda, lo que la distingue de otras cuantizaciones que eliminan expertos para reducir tamaño. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las fases de RLHF o DPO del modelo original no están disponibles en la información proporcionada.

La innovación técnica de esta publicación reside en el proceso de cuantización y en el motor de inferencia Abyss, que permite generar un "pack" compatible con BF16 mediante la herramienta `iq_pack.py`. El autor reporta compatibilidad con llama.cpp (upstream `ac8e1694d` del 29 de octubre de 2026), verificado en una RTX 5090 con respuestas correctas en inglés y japonés. Adicionalmente, se documenta el uso de un drafter DSpark (decodificación especulativa) de 6,5 GB que, en un DGX Spark, no supone coste adicional de memoria porque todo el modelo cabe en memoria unificada.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento de múltiples pasos y respuesta a preguntas.
- Generación de código (se incluye una secuencia de código en la evaluación KL).
- Capacidades multilingües limitadas a inglés y japonés según los tags del modelo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de decodificación especulativa mediante el drafter DSpark en el motor Abyss.
- Ejecución en memoria unificada de un único dispositivo GB10 sin lectura desde SSD.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamaño en un DGX Spark: el modelo completo cabe en los 128 GB de memoria unificada, de modo que se evita la lectura desde SSD y se puede mantener una sesión conversacional con hasta 65.536 tokens de contexto.
- Asistencia conversacional en japonés e inglés: con el system prompt "日本語で答えてください。" se reduce drásticamente la tasa de respuestas en chino (de 16/48 a 1/48 según las mediciones del autor), lo que lo hace adecuado para atención al usuario en entornos bilingües.
- Generación de código en flujos de desarrollo: la evaluación KL incluye una secuencia de código y el modelo se ejecuta en llama.cpp, por lo que puede integrarse en pipelines locales de revisión o generación de código sin depender de la nube.
- Experimentación e investigación en cuantización: el repositorio sirve como referencia para estudiar el impacto de mezclas de tipos IQ2/IQ3 sobre la calidad (KL 0,150 frente a 0,186 de la referencia), útil para investigadores que evalúan técnicas de compresión.
- Despliegue en estaciones de trabajo con 32 GB de GPU y 96 GB de RAM: el mismo archivo L97 está disponible en el repositorio `DeepSeek-V4-Flash-0731-IQ2_M-32G96G-GGUF`, lo que permite servir el modelo en hardware más modesto con idéntica calidad.
- Evaluación de decodificación especulativa: el uso del drafter DSpark en un Spark permite medir el impacto de la decodificación especulativa cuando toda la memoria es unificada, un escenario relevante para optimizar latencia en producción.
- Pruebas de robustez lingüística: el comportamiento documentado de responder en chino a preguntas en japonés (presente también en los pesos originales) lo convierte en un caso de estudio para evaluar la fidelidad idiomática en modelos multilingües.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de divergencia KL frente a la cuantización UD-Q8_K_XL de unsloth (expertos MXFP4 originales), medidas con 12 secuencias de 1.024 tokens (8 en inglés, 1 de código, 3 en japonés) en el motor Abyss:

| Métrica | L97 (este repo) | unsloth UD-Q2_K_XL (referencia) |
|---|---|---|
| Tamaño de descarga | 96,8 GB | 96,8 GB |
| Expertos | todos (sin poda) | todos |
| KL (12 secuencias) | 0,150 | 0,186 |
| KL en japonés (3 secuencias) | 0,145 | 0,219 |
| Mismo token superior | 84,1% | 81,5% |

Además, la comprobación `--check` de Abyss en una RTX 5090 reporta 10 de 11 pruebas superadas (el fallo corresponde a una explicación en japonés respondida en chino). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 96,8 GB de pesos; en un DGX Spark (128 GB de memoria unificada) el modelo completo reside en memoria y deja espacio para contexto.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) es el objetivo principal; también se ha verificado en una RTX 5090 con llama.cpp.
- Cabe en GPU de consumo: sí, en configuraciones con suficiente memoria; para 32 GB de GPU más 96 GB de RAM existe el repositorio `DeepSeek-V4-Flash-0731-IQ2_M-32G96G-GGUF` con los mismos archivos.
- Opciones de despliegue: motor Abyss (backend CUDA, `strata`) con pack generado por `iq_pack.py`; llama.cpp con arquitectura `deepseek4` (upstream `ac8e1694d`); decodificación especulativa con el drafter DSpark (`bleysg/DeepSeek-V4-Flash-DSpark-drafter-GGUF`).
- Latencia y throughput: no disponibles; el autor indica que la publicación es BETA y que aún no se ha ejecutado en un DGX Spark real, por lo que no hay cifras de rendimiento en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731 L97 (este repo) | 284,3 B (MoE, todos los expertos) | hasta 65.536 tokens (config. de ejemplo) | 0,150 (12 seqs); 0,145 (japonés) | MIT | GGUF, 96,8 GB, 3 shards |
| unsloth UD-Q2_K_XL (referencia) | 284,3 B (MoE, todos los expertos) | no disponible | 0,186 (12 seqs); 0,219 (japonés) | MIT (modelo base) | GGUF, 96,8 GB |
| DeepSeek-V4-Flash-0731 IQ2_M-32G96G (mismo autor) | 284,3 B (MoE) | no disponible | misma que L97 (mismos archivos) | MIT | GGUF, 96,8 GB |

No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Estado BETA: el autor indica explícitamente que el archivo no se ha ejecutado todavía en un DGX Spark real; las cifras de rendimiento en ese hardware están pendientes.
- Riesgo de cambio de idioma: el modelo responde ocasionalmente en chino a preguntas en japonés (16 de 48 respuestas sin system prompt; 1 de 48 con el system prompt "日本語で答えてください。"). Este comportamiento también aparece en los pesos originales.
- El perfil de idioma por sí solo (por ejemplo, `STRATA_LANG=ja-en`) no es suficiente: el modelo escribe chino con kanji japoneses en 12 de 48 casos.
- Cuantización agresiva de 2,64 bits por peso: aunque conserva todos los expertos, la mezcla IQ2/IQ3 introduce divergencia respecto al original (KL 0,150), lo que puede afectar a tareas sensibles a la precisión.
- Idiomas soportados limitados a inglés y japonés según los tags; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes del ecosistema (motor Abyss, drafter DSpark) por separado.
- La comprobación `--check` en RTX 5090 falla 1 de 11 pruebas (explicación en japonés respondida en chino), lo que debe tenerse en cuenta en producción multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/DeepSeek-V4-Flash-0731-DGX-Spark-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Mismo archivo para PC con 32 GB de GPU y 96 GB de RAM: https://huggingface.co/zephel01/DeepSeek-V4-Flash-0731-IQ2_M-32G96G-GGUF
- Versión para 16 GB de GPU y 64 GB de RAM: https://huggingface.co/zephel01/DeepSeek-V4-Flash-0731-IQ1_S-16G64G-GGUF
- Versión para 32 GB de GPU y 64 GB de RAM: https://huggingface.co/zephel01/DeepSeek-V4-Flash-0731-IQ2_XXS-32G64G-GGUF
- Motor Abyss: https://github.com/zephel01/Abyss
- Documentación de Abyss para DGX Spark: https://github.com/zephel01/Abyss/blob/main/docs/DGX-SPARK.md
- Formulario para reportar resultados de benchmarks: https://github.com/zephel01/Abyss/issues/new?template=bench.md&title=Bench:+DeepSeek-V4-Flash-0731+DGX-Spark+L97+on+GB10
- Drafter DSpark: https://huggingface.co/bleysg/DeepSeek-V4-Flash-DSpark-drafter-GGUF
