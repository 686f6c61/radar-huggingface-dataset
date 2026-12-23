# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) del modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de «native preference tuning» (configuración s01c_language_medium, semilla 33). El objetivo es mejorar el rendimiento en tareas aritméticas de tipo GSM8K en banjar (bjn), una lengua de Indonesia con pocos recursos, partiendo de un conjunto de 422 pares de preferencia del dataset sanggusti/gsm8k-bjn-rft-pairs.

Se trata de un adaptador LoRA (r=16, alpha=32, todos los módulos lineales) entrenado con KTO durante 3 épocas, con una longitud máxima de 3072 tokens y una tasa de aprendizaje de 5e-06. El checkpoint reporta una precisión del 41,32 % en bjn (frente al 34,50 % del base, +6,82 puntos) y del 79,76 % en inglés (frente al 79,08 %, +0,68), lo que sugiere que la mejora en la lengua de destino no degrada de forma apreciable el rendimiento en inglés.

Es relevante ahora porque documenta de forma reproducible una metodología de ajuste por preferencias para lenguas de bajos recursos sobre modelos pequeños (2B), con evaluación bilingüe y datos de revisión fijados, algo poco habitual en este nicho. Su alcance es de investigación: el propio autor advierte de que el idioma de entrenamiento es provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tipo qwen3_5_text), con adaptador LoRA |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (bjn) como idioma de entrenamiento; inglés evaluado como regresión; resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, out_proj e in_proj_a/b/qkv/z). El ajuste se realiza con KTO (Kahneman-Tversky Optimization), una variante de optimización por preferencias que trabaja con señales binarias de deseabilidad en lugar de pares comparados, con beta=0,1 y loss_type=kto.

Los datos de entrenamiento provienen de sanggusti/gsm8k-bjn-rft-pairs (revisión ef600368cdfda4fadea303c982d21a5baa44e185), con 422 filas y una cobertura de 0,422. Se entrenó durante 3 épocas con batch_size 4, acumulación de gradientes 2, learning rate 5e-06, scheduler coseno con warmup_ratio 0,03, max_grad_norm 1,0, weight_decay 0,0 y train_on_inputs activado. No se mencionan datos sobre volumen total de tokens, composición detallada del dataset ni fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el dominio de problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de varios pasos orientado a respuestas numéricas (evaluado con el scorer numeric_match_locale).
- Capacidad multilingüe limitada: entrenamiento en banjar (bjn) y evaluación de regresión en inglés.
- Hereda las capacidades del modelo base Qwen3.5-2B (no detalladas en la información disponible).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar KTO frente a otros métodos (DPO, ORPO) sobre el mismo dataset y semilla.
- Evaluación de regresión multilingüe: permite medir cuánto se degrada el rendimiento en inglés al especializar un modelo de 2B en banjar, con datos de evaluación fijados (sanggusti/gsm8k-bjn y sanggusti/gsm8k-en).
- Generación de respuestas aritméticas en banjar para prototipos educativos: el modelo puede resolver problemas de suma, resta, multiplicación y división de nivel escolar con una precisión reportada del 41,32 %.
- Estudio de ablaciones de hiperparámetros: la configuración documentada (rango LoRA, beta, épocas, scheduler) permite replicar y variar condiciones dentro de la serie s01c_language_medium.
- Base para destilación o ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse con otros adaptadores o fusionarse para experimentos posteriores.
- Benchmarking de herramientas de inferencia en modelos pequeños: útil para medir latencia y throughput de un modelo de 2B con adaptador LoRA en entornos de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en la misma partición.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4132 [0,387; 0,440] | 1319 | 0,3450 | +6,82 | sanggusti/gsm8k-bjn@87328ed9 |
| en | Regresión en inglés, checkpoint KTO | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 | sanggusti/gsm8k-en@675872dd |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, dato que no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un modelo de transformers con safetensors, es compatible con el ecosistema transformers y con endpoints compatibles; no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio estudio compara el checkpoint con su modelo base Qwen/Qwen3.5-2B en las dos evaluaciones (bjn y en), con los deltas indicados en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Precisión bjn | Precisión en | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | No disponible | No disponible (max_length 3072 en entrenamiento) | 0,4132 | 0,7976 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 | 0,7908 | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento, banjar (bjn), es provisional: el autor indica que queda por debajo del umbral de 0,90 en la detección de idioma (pool_exclude).
- La precisión en bjn es del 41,32 %, insuficiente para uso en producción sin supervisión.
- Riesgo de alucinación en respuestas numéricas: el modelo puede generar razonamientos plausibles con resultados incorrectos, especialmente fuera del dominio GSM8K.
- Cobertura de datos limitada: solo 422 filas de entrenamiento, con una cobertura de 0,422 del dataset.
- El modelo está orientado a investigación; no se documenta su robustez en dominios distintos de la aritmética escolar.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben revisarse antes de un despliegue comercial.
- No se documentan sesgos conocidos, limitaciones de contexto específicas ni caveats adicionales de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
