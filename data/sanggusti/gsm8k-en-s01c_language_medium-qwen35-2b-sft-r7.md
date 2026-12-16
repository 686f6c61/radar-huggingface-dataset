# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

Checkpoint de ajuste fino LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`, semilla 77). El modelo se ha entrenado con RFT-SFT (LoRA) sobre el conjunto de datos `sanggusti/gsm8k-en-rft` (914 filas), orientado a la resolución de problemas matemáticos de tipo GSM8K en inglés y a evaluar la transferencia a idiomas de bajos recursos (indonesio, javanés, minangkabau, sundanés, banjar).

Se trata de un artefacto de investigación con 62 descargas y sin likes, publicado en diciembre de 2026. Su relevancia es metodológica: documenta de forma reproducible el efecto de un ajuste LoRA sobre un modelo de 2B en una tarea concreta (GSM8K) y mide la transferencia cruzada a cinco idiomas de Indonesia mediante dos condiciones de evaluación (anclaje en inglés y round-trip). El repositorio ocupa 3,9 GB y el recuento de parámetros no está verificado.

La arquitectura declarada en los tags es `qwen3_5_text` (familia Qwen 3.5 de texto), con pesos en formato safetensors y librería `transformers`. El modelo está pensado exclusivamente para generación de texto y evaluación de razonamiento aritmético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 de texto (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (recuento sin verificar; nombre del checkpoint indica 2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (declarado en la model card); evaluación en bjn, id, jv, min, su |
| Licencia | MIT (model card); el campo de licencia de Hugging Face figura como no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05) |
| Dataset de entrenamiento | sanggusti/gsm8k-en-rft (914 filas, revision 5c8d0bac) |
| Semilla | 77 |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino LoRA sobre Qwen/Qwen3.5-2B. Los módulos entrenables son todas las capas lineales (`all-linear`), con los siguientes target modules declarados: `gate_proj`, `in_proj_z`, `q_proj`, `in_proj_b`, `up_proj`, `down_proj`, `v_proj`, `in_proj_qkv`, `in_proj_a`, `k_proj`, `o_proj` y `out_proj`. La presencia de módulos `in_proj_*` sugiere componentes de atención lineal o híbrida en el modelo base, aunque la model card no detalla la arquitectura interna.

Hiperparámetros de entrenamiento: batch size 4, learning rate 2e-4, LoRA r=16, alpha=32, dropout 0,05, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max grad norm 1,0, `train_on_inputs=True`. El método se denomina RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) y el conjunto de datos tiene 914 filas con cobertura 0,914. El estudio pertenece a la serie `s01c_language_medium` y se documenta en `docs/experiments.md` (sección 3) del repositorio del autor.

## Capacidades

- Generación de texto en inglés y, por transferencia, en idiomas de Indonesia (banjar, indonesio, javanés, minangkabau, sundanés).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K (problemas de varios pasos con solución numérica).
- Evaluación mediante scorer `numeric_match_locale` con decodificación greedy (temperatura 0,0) y máximo 2048 tokens.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada y no entrenada explícitamente: las métricas en idiomas de Indonesia se obtienen por transferencia desde el entrenamiento en inglés.

## Casos de uso

- Investigación sobre transferencia multilingüe: el checkpoint sirve para medir cuánto mejora un ajuste SFT en inglés sobre tareas matemáticas evaluadas en banjar, indonesio, javanés, minangkabau y sundanés, comparando las condiciones de anclaje en inglés y round-trip.
- Reproducción de experimentos de preferencias: al fijar semilla 77, dataset y revisión, permite replicar el resultado del estudio `s01c_language_medium` y comparar contra otros checkpoints de la misma serie.
- Evaluación de técnicas LoRA en modelos pequeños: útil para analizar el efecto de r=16 y alpha=32 sobre un modelo de 2B en una tarea acotada, con métricas de accuracy e intervalos de Wilson.
- Generación de soluciones aritméticas en inglés: puede emplearse para producir cadenas de razonamiento paso a paso sobre problemas de GSM8K con una precisión del 80,74 % en el split nativo.
- Línea base para ajustes posteriores: al ser un checkpoint LoRA ya entrenado, puede servir como punto de partida para experimentos adicionales de SFT o DPO sobre el mismo dominio.
- Análisis de degradación por idioma: útil para estudiar la caída de precisión entre el inglés nativo (0,8074) y los idiomas de bajos recursos en condición de anclaje (0,2790-0,6929).

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, n=1319 por split, intervalos de Wilson al 95 %. La columna Base es la referencia del modelo base en el mismo split; Delta en puntos de accuracy.

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | Nativo (entrenamiento y evaluación en inglés) | 0,8074 [0,785, 0,828] | 0,7908 | +1,67 |
| en (pro1) | Nativo en la reinstanciación pro1 | 0,7536 [0,730, 0,776] | 0,7460 | +0,76 |
| bjn | Anclaje en inglés | 0,3723 [0,347, 0,399] | 0,3450 | +2,73 |
| bjn (rt) | Round-trip | 0,6482 [0,622, 0,674] | no disponible | no disponible |
| id | Anclaje en inglés | 0,6929 [0,668, 0,717] | 0,6619 | +3,11 |
| id (rt) | Round-trip | 0,7309 [0,706, 0,754] | no disponible | no disponible |
| jv | Anclaje en inglés | 0,2942 [0,270, 0,319] | 0,2350 | +5,91 |
| jv (rt) | Round-trip | 0,6816 [0,656, 0,706] | no disponible | no disponible |
| min | Anclaje en inglés | 0,3116 [0,287, 0,337] | 0,2775 | +3,41 |
| min (rt) | Round-trip | 0,6497 [0,624, 0,675] | no disponible | no disponible |
| su | Anclaje en inglés | 0,2790 [0,255, 0,304] | 0,2441 | +3,49 |
| su (rt) | Round-trip | 0,6770 [0,651, 0,702] | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros figura como no verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él. Como referencia cualitativa, el nombre del checkpoint indica 2B y el repositorio ocupa 3,9 GB en safetensors.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: librería `transformers` (declarada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7 | No disponible (nombre indica 2B) | No disponible | 0,8074 en split en nativo | MIT | Hugging Face (62 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible en la informacion | No disponible | 0,7908 en split en nativo | No disponible | Hugging Face |
| Otros checkpoints de la serie s01c | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo califica como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Sesgo de dominio: entrenado únicamente sobre 914 filas de GSM8K en inglés; no se espera buen rendimiento fuera de problemas aritméticos de ese formato.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de calibración; el scorer es de coincidencia numérica, no de corrección del razonamiento intermedio.
- Limitación idiomática: la precisión en idiomas de Indonesia en condición de anclaje cae hasta 0,2790 (sundanés) y 0,2942 (javanés), frente a 0,8074 en inglés nativo.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Recuento de parámetros sin verificar: no debe inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Sin datos de contexto máximo, cuantizaciones soportadas ni despliegue en producción.
- El checkpoint es un adaptador o modelo ajustado con LoRA; no se especifica si los pesos publicados son fusionados o requieren cargar el adaptador sobre el modelo base.
- Fecha de creación y actualización (diciembre de 2026) y ausencia de likes sugieren un artefacto de uso interno del autor, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluación: sanggusti/gsm8k-en@7b1298ef, sanggusti/gsm8k-en-pro1@aea87643, sanggusti/gsm8k-bjn@87328ed9, sanggusti/gsm8k-bjn-rt@48154ba2, sanggusti/gsm8k-id@4123fdb5, sanggusti/gsm8k-id-rt@8f456925, sanggusti/gsm8k-jv@2b92d78b, sanggusti/gsm8k-jv-rt@7412f485, sanggusti/gsm8k-min@d468efb6, sanggusti/gsm8k-min-rt@32a21140, sanggusti/gsm8k-su@f1708e79, sanggusti/gsm8k-su-rt@83cd9ad4 (todos bajo https://huggingface.co/datasets/)
- Repositorio del estudio (referencias citadas en la model card): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3); URL no disponible.
