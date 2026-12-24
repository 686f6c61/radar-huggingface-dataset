# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

Checkpoint experimental de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de "preference tuning nativo" (configuración s01c_language_medium, semilla 44). El modelo se ha entrenado en inglés con el conjunto sanggusti/gsm8k-en-rft (914 filas, revisión 5c8d0bac27dd53837dab067dc344a30ebf727b77) y se distribuye como adaptador LoRA en formato safetensors para la librería transformers, con licencia MIT.

Su relevancia radica en que forma parte de una serie de ablaciones que miden cómo el ajuste fino en un idioma de altos recursos (inglés) transfiere capacidades aritméticas a idiomas de bajos recursos del archipiélago indonesio (ban, bjn, id, jv, min, su). En la evaluación del autor, el checkpoint mejora la precisión del base en todas las variantes evaluadas: +0,61 puntos en inglés nativo (0,7968 frente a 0,7908), +4,17 en indonesio (id) y hasta +4,25 en javanés (jv), siempre con puntuación numeric_match_locale y decodificación greedy.

Es un artefacto de investigación, no un modelo listo para producción: el propio autor lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance. Aun así, su tamaño (base de 2B parámetros) y su licencia permisiva lo hacen útil como punto de partida reproducible para experimentos de transferencia multilingüe y para comparar estrategias de ajuste fino en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo qwen3_5_text) con adaptador LoRA sobre modelo base |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (entrenamiento); evaluado tambien en ban, bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA), libreria transformers |

## Arquitectura y entrenamiento

El checkpoint se construye sobre Qwen/Qwen3.5-2B, un modelo de texto de 2 mil millones de parámetros de la familia Qwen (la model card lo clasifica como qwen3_5_text). El ajuste se realiza con LoRA de rango 16 y alpha 32, dropout 0,05 y módulos lineales completos: down_proj, k_proj, in_proj_b, gate_proj, in_proj_a, in_proj_qkv, in_proj_z, o_proj, up_proj, v_proj, out_proj y q_proj. Se entrenan 3 épocas con batch size 4, tasa de aprendizaje 0,0002, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0 y max_grad_norm 1,0, con train_on_inputs activado.

Los datos de entrenamiento provienen de sanggusti/gsm8k-en-rft (914 filas, cobertura 0,914), un conjunto derivado de GSM8K en inglés destinado a razonamiento aritmético de varios pasos; el método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT). La model card no detalla la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO más allá del etiquetado "preference-tuning" del estudio. Tampoco se documentan innovaciones técnicas específicas en la decodificación o la atención.

## Capacidades

- Generación de texto conversacional en inglés con foco en razonamiento aritmético de varios pasos (el dominio de GSM8K).
- Resolución de problemas matemáticos de primaria/secundaria expresados en lenguaje natural, con respuesta final numérica evaluable mediante numeric_match_locale.
- Transferencia multilingüe demostrada en evaluación: el modelo responde a problemas evaluados en ban, bjn, id, jv, min y su, aunque el entrenamiento se realizó únicamente en inglés.
- Uso como adaptador LoRA cargable sobre el base Qwen/Qwen3.5-2B en pipelines de transformers.
- Capacidades heredadas del base (tool calling, agentes, visión, thinking mode) no verificadas en la información proporcionada; la model card no las documenta para este checkpoint.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en el checkpoint.

## Casos de uso

- Estudio de transferencia multilingüe: usar el checkpoint para reproducir la comparación entre el base y el ajustado en los splits en/id/jv/ban/bjn/min/su, midiendo el delta de exactitud con el scorer numeric_match_locale. Es adecuado por el diseño controlado de la serie (semilla 44, misma config) y por los datos de evaluación públicos enlazados.
- Ajuste fino sobre modelos pequeños de razonamiento aritmético: partir de este adaptador o de su receta LoRA (r=16, alpha=32, all-linear) para replicar el experimento con otros conjuntos RFT en inglés o en lenguas de bajos recursos, aprovechando que la configuración está documentada.
- Evaluación de estereotipos de idioma en modelos 2B: medir cuánto del rendimiento aritmético en inglés se degrada al cambiar de idioma, usando este checkpoint como condición "trained on en" frente a un modelo entrenado en el idioma destino.
- Punto de partida para anotación asistida en lenguas minorizadas del archipiélago indonesio: en el split "round-trip" (bjn 0,6452; jv 0,6914; id 0,7362) el modelo acierta la mayoría de los problemas, lo que permite usarlo como preetiquetador de respuestas a revisar por hablantes nativos.
- Reproducibilidad de investigaciones: publicar resultados sobre GSM8K en inglés con una referencia base fijada (Qwen/Qwen3.5-2B) y 1319 ejemplos por split, evitando la varianza de evaluaciones con prompt propio.
- Benchmark de cuantización y despliegue de adaptadores LoRA: comparar la carga del adaptador en transformers frente a fusionarlo en el base y medir el impacto en exactitud aritmética con temperatura 0,0 y max tokens 2048.

## Benchmarks y rendimiento

Evaluación del autor con scorer numeric_match_locale, temperatura 0,0, max tokens 2048, n=1319 por split, intervalos de Wilson al 95 %. Delta calculado como exactitud del checkpoint menos la del base en el mismo split.

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | nativo (train y eval en ingles) | 0,7968 [0,774; 0,818] | 0,7908 | +0,61 |
| en (pro1) | nativo sobre reinstanciacion pro1 | 0,7582 [0,734; 0,780] | 0,7460 | +1,21 |
| id | ancla en ingles | 0,7036 [0,678; 0,728] | 0,6619 | +4,17 |
| id (rt) | round-trip | 0,7362 [0,712; 0,759] | ? | ? |
| jv | ancla en ingles | 0,2775 [0,254; 0,302] | 0,2350 | +4,25 |
| jv (rt) | round-trip | 0,6914 [0,666; 0,716] | ? | ? |
| su | ancla en ingles | 0,2782 [0,255; 0,303] | 0,2441 | +3,41 |
| su (rt) | round-trip | 0,6854 [0,660; 0,710] | ? | ? |
| bjn | ancla en ingles | 0,3730 [0,347; 0,399] | 0,3450 | +2,81 |
| bjn (rt) | round-trip | 0,6452 [0,619; 0,671] | ? | ? |
| min | ancla en ingles | 0,2980 [0,274; 0,323] | 0,2775 | +2,05 |
| min (rt) | round-trip | 0,6406 [0,614; 0,666] | ? | ? |
| ban | ancla en ingles | 0,2055 [0,185; 0,228] | 0,1827 | +2,27 |
| ban (rt) | round-trip | 0,5633 [0,536; 0,590] | ? | ? |

No se han publicado resultados de benchmarks en la informacion disponible distintos de esta evaluación de GSM8K; no hay MMLU, HumanEval ni otros.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 3,9 GB, pero el autor advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible; requeriría medir la carga del adaptador sobre Qwen/Qwen3.5-2B (dato no aportado).
- Opciones de despliegue: transformers (librería declarada en tags y pipeline text-generation); el adaptador LoRA debe cargarse sobre el base Qwen/Qwen3.5-2B. No se documentan formatos GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada solo incluye comparativas frente al propio base Qwen/Qwen3.5-2B (deltas de exactitud en la tabla de benchmarks) y no aporta datos de modelos alternativos de la misma categoría (otros adaptadores de la serie o modelos 2B comparables).

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo etiqueta explícitamente como "Research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Sesgos: no disponibles en la información proporcionada; el conjunto de entrenamiento (914 filas de GSM8K en inglés) puede inducir sesgos de dominio y de registro propios de ese corpus.
- Riesgo de alucinación: no cuantificado. Los modelos de razonamiento aritmético de 2B suelen fallar de forma convincente en problemas fuera de la distribución de GSM8K; las exactitudes en lenguas de bajos recursos (ban 0,2055; jv 0,2775; su 0,2782 en el split de ancla) muestran un rendimiento bajo fuera de inglés e indonesio, con intervalos de Wilson amplios (aprox. ±0,025).
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se realizó solo en inglés y la evaluación se hizo a 2048 tokens máximos con temperatura 0,0, por lo que otros regímenes de decodificación no están medidos.
- Licencia MIT, sin restricción declarada de uso comercial, aunque el estado experimental del checkpoint aconseja no usarlo como componente crítico sin validación propia.
- Los deltas son pequeños en inglés (+0,61 en el split nativo) y se solapan parcialmente con los intervalos de Wilson; las mejoras grandes en otras lenguas (+2 a +4,25) se refieren a configuraciones de evaluación concretas del estudio, no a un uso general.
- Hay valores ausentes en la tabla de benchmarks (base "?" para los splits round-trip), por lo que no se puede derivar el delta en esos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluacion citados en la model card: sanggusti/gsm8k-ban, gsm8k-ban-rt, gsm8k-bjn, gsm8k-bjn-rt, gsm8k-en, gsm8k-en-pro1, gsm8k-id, gsm8k-id-rt, gsm8k-jv, gsm8k-jv-rt, gsm8k-min, gsm8k-min-rt, gsm8k-su, gsm8k-su-rt (todos bajo el perfil de Hugging Face sanggusti).
