# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 44). El modelo está especializado en razonamiento aritmético de tipo GSM8K en indonesio (`id`) y se entrenó con el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada), usando RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre adaptadores LoRA.

El objetivo del checkpoint es mejorar el rendimiento en problemas matemáticos de nivel escolar en indonesio y evaluar la transferencia a lenguas relacionadas del archipiélago (banjar `bjn`, javanés `jv`, minangkabau `min`, sundanés `su`) sin degradar el inglés. Es relevante porque documenta de forma reproducible el efecto de un ajuste LoRA de bajo rango (r=16, alpha=32) sobre un modelo de 2B en un escenario de bajos recursos, con intervalos de confianza Wilson al 95 % y comparación frente al modelo base en el mismo split.

Se trata de un artefacto de investigación con licencia MIT, publicado en Hugging Face con 96 descargas y sin likes, y con un tamaño de repositorio de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parámetros del checkpoint no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación en `bjn`, `jv`, `min`, `su` y `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre todos los módulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos, warmup ratio 0,03), weight decay 0,0, max_grad_norm 1,0 y dropout LoRA de 0,05. Se entrenó con `train_on_inputs=True` sobre 807 filas del dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`, cobertura 0,807).

La innovación metodológica es el uso de RFT-SFT (Rejection Fine-Tuning seguido de SFT) dentro de un estudio de preferencias nativas, con evaluación controlada mediante el scorer `numeric_match_locale` (temperatura 0,0, max tokens 2048) e intervalos de confianza Wilson al 95 %. El entrenamiento se realizó en indonesio y se midió la transferencia cross-lingüe a lenguas relacionadas y la regresión en inglés.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas matemáticos de nivel escolar) en indonesio.
- Transferencia cross-lingüe a lenguas del archipiélago indonesio (banjar, javanés, minangkabau, sundanés).
- Evaluación de regresión en inglés (forgetting check) con mejora de +1,52 puntos sobre el base.
- Formato conversacional (`conversational`), apto para pipelines de chat.
- Compatible con `transformers` y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación sobre transferencia cross-lingüe en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible para medir cómo un ajuste LoRA en indonesio afecta a `bjn`, `jv`, `min` y `su`, con deltas de +4,62, +6,37, +1,36 y +7,35 puntos respectivamente.
- Evaluación de olvido catastrófico (catastrophic forgetting): permite verificar que el ajuste en indonesio no degrada el inglés, con una mejora observada de +1,52 puntos en `gsm8k-en`.
- Reproducción de experimentos de RFT-SFT: el checkpoint incluye hiperparámetros completos (r=16, alpha=32, 3 épocas, lr=2e-4) y revisión fijada del dataset, lo que facilita replicar el pipeline.
- Punto de partida para ajustes adicionales en lenguas indonesias: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como base para SFT posterior en otras tareas o lenguas.
- Banchmarking de modelos de 2B en razonamiento matemático multilingüe: los resultados con intervalos Wilson (por ejemplo, 0,6869 [0,661, 0,711] en `id`) permiten comparar frente a otros modelos del mismo tamaño.
- Docencia y formación en ajuste fino con LoRA: el repositorio documenta linaje completo (config de serie, pins de datos, exports de evaluación, ledger de experimentos) útil como ejemplo didáctico de trazabilidad experimental.

## Benchmarks y rendimiento

Scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, n=1319 en todos los conjuntos. Intervalos Wilson al 95 %. Delta en puntos de accuracy respecto al modelo base en el mismo split.

| Eval | Condicion | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0,3912 [0,365, 0,418] | 1319 | 0,3450 | +4,62 |
| en | Regresion en ingles (forgetting check) | 0,8059 [0,784, 0,826] | 1319 | 0,7908 | +1,52 |
| id | Nativo (idioma de train y eval coinciden) | 0,6869 [0,661, 0,711] | 1319 | 0,6619 | +2,50 |
| id (pro1) | Nativo sobre la reinstanciacion pro1 | 0,6603 [0,634, 0,685] | 1319 | 0,6096 | +5,08 |
| jv | Pivote indonesio (entrenado en id) | 0,2987 [0,275, 0,324] | 1319 | 0,2350 | +6,37 |
| min | Pivote indonesio (entrenado en id) | 0,2911 [0,267, 0,316] | 1319 | 0,2775 | +1,36 |
| su | Pivote indonesio (entrenado en id) | 0,3177 [0,293, 0,343] | 1319 | 0,2441 | +7,35 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es Qwen/Qwen3.5-2B y el repositorio ocupa 3,9 GB, pero no se especifica el tamaño real de los pesos ni el formato de cuantización.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible (no se confirma el tamaño de pesos del checkpoint).
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (tag `endpoints_compatible`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de referencia documentado es el propio modelo base Qwen/Qwen3.5-2B, frente al que se reportan los deltas de la tabla de benchmarks.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para uso en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; se trata de un modelo de 2B ajustado en un dominio acotado (aritmética GSM8K en indonesio).
- Limitaciones de contexto e idioma: el idioma de entrenamiento es únicamente indonesio (`id`); el rendimiento en `bjn`, `jv`, `min` y `su` es bajo en términos absolutos (0,29-0,39 de accuracy), aunque mejora respecto al base.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque la naturaleza de artefacto de investigación desaconseja su despliegue directo sin validación adicional.
- Caveats para producción: no se documentan longitudes de contexto, cuantizaciones soportadas ni requisitos de hardware; el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del tamaño del repositorio.
- El checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B; su uso requiere cargar el modelo base junto con los adaptadores.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación (id): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (id pro1): https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (jv): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
