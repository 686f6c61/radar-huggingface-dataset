# sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) construido sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo denominado `s01a_language_medium`, con semilla 11 y centrado en el idioma minangkabau (`min`), una lengua de Indonesia con recursos limitados.

El objetivo del experimento es evaluar si el ajuste por preferencias con LoRA sobre un modelo de 2B parámetros puede mejorar el rendimiento en razonamiento aritmético (tarea GSM8K) en un idioma de bajos recursos, manteniendo al mismo tiempo un rendimiento razonable en inglés. El checkpoint se entrenó con el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas) y se publica como un artefacto de investigación, no como un modelo listo para producción.

El modelo es relevante para quienes investigan transferencia cross-lingüe en modelos pequeños, ajuste por preferencias con presupuesto computacional reducido y evaluación de modelos en lenguas de bajos recursos. Su tamaño de repo (3.9 GB) y su naturaleza de checkpoint de desarrollo lo sitúan como material de estudio más que como candidato de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5_text`; probablemente transformer de la familia Qwen3.5, sin detalle en la model card) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | min (minangkabau) según la model card; inglés evaluado en el estudio |
| Licencia | MIT (según el frontmatter de la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | KTO con LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Dataset de entrenamiento | sanggusti/gsm8k-min-rft-pairs (revisión 1294e188107fd28a43e02ba1e38356f1cab8009e, 329 filas) |
| Tamano del repo | 3.9 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5_text`, que apunta a un modelo de texto de la familia Qwen3.5. El checkpoint se obtiene mediante ajuste por preferencias con KTO (Kahneman-Tversky Optimization) aplicado con LoRA sobre el modelo `Qwen/Qwen3.5-2B`. Los módulos entrenables son lineales (`all-linear`) e incluyen `down_proj`, `up_proj`, `gate_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`, así como `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`, lo que sugiere la presencia de capas con proyecciones de estado (posible componente híbrido o SSM) en el modelo base, aunque no se detalla en la información disponible.

Los hiperparámetros registrados son: batch size 4, learning rate 2e-4, LoRA r=16 y alpha=32, dropout 0.05, 3 épocas, scheduler coseno con 0.5 ciclos, warmup ratio 0.03, weight decay 0.0, max grad norm 1.0, min lr ratio 0.0 y `train_on_inputs=True`. El conjunto de entrenamiento tiene 329 filas con cobertura 0.329 sobre el dataset de pares RFT. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura 0.0 y máximo de 2048 tokens, con intervalos de confianza Wilson al 95 %. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de las filas indicadas.

## Capacidades

- Generación de texto en minangkabau (`min`) e inglés, según las evaluaciones realizadas en el estudio.
- Razonamiento aritmético orientado a problemas de tipo GSM8K, con evaluación numérica mediante `numeric_match_locale`.
- Ajuste por preferencias (KTO) que, en principio, alinea las respuestas con pares de preferencia del dataset de entrenamiento.
- Capacidad multilingüe limitada: el estudio evalúa `min` e `en`, pero no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias con presupuesto reducido: el checkpoint sirve como punto de partida reproducible (semilla 11, hiperparámetros documentados) para comparar KTO frente a otros métodos como DPO o RFT en modelos de 2B.
- Evaluación cross-lingüe en lenguas de bajos recursos: permite medir la transferencia de capacidades aritméticas del inglés al minangkabau usando el split de desarrollo de `sanggusti/gsm8k-min`.
- Estudio de degradación por ajuste fino: al comparar el rendimiento en `min` (0.2798) frente a `en` (0.7945), el modelo es útil para analizar cuánto rendimiento en inglés se conserva tras el ajuste en un idioma de bajos recursos.
- Reproducción de experimentos: los pines de revisión del dataset y del split de evaluación permiten replicar exactamente las condiciones del estudio en un entorno de investigación.
- Generación de datos sintéticos para minangkabau: el modelo puede emplearse para producir respuestas candidatas en tareas aritméticas que luego se filtren y se usen como pares de preferencia en iteraciones posteriores.
- Análisis de calibración y alucinación en modelos pequeños: con temperatura 0.0 y evaluación numérica estricta, el checkpoint es adecuado para estudiar tasas de acierto y errores sistemáticos en problemas matemáticos de primaria.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0.2798 [0.256, 0.305] | 1319 | ? | ? | sanggusti/gsm8k-min@d468efb6 |
| en | dev eval (fuera de la matriz) | 0.7945 [0.772, 0.815] | 1319 | ? | ? | sanggusti/gsm8k-en@7b1298ef |

Los intervalos son Wilson al 95 %. El rendimiento del modelo base y el delta no están registrados en la información disponible (aparecen como `?` en la model card). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que el recuento de parámetros no está verificado. El tamaño del repo (3.9 GB) sugiere pesos en precisión de 16 bits o similar, pero no se debe inferir VRAM a partir de él según la propia advertencia de la fuente.
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia 2B, en principio cabría en GPUs de consumo como RTX 3090 o RTX 4090 en cuantizaciones de 4-8 bits, pero esto es una estimación no confirmada por la documentación.
- Cabe en GPU de consumo: probablemente sí en cuantización, pero no confirmado.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1 | no disponible (base Qwen3.5-2B) | no disponible | min 0.2798, en 0.7945 en GSM8K dev | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | no disponible en la información | no disponible en la información | Hugging Face |
| Alternativas de 2B para ajuste por preferencias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa detallada con modelos equivalentes.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card advierte de que es un artefacto de investigación y no un modelo de producción.
- Hiperparámetros no registrados en el repo más allá del nombre de la ejecución; la reproducibilidad depende de los archivos de configuración del estudio, no del propio repositorio.
- Rendimiento bajo en minangkabau (0.2798 de precisión en GSM8K dev), muy inferior al rendimiento en inglés (0.7945), lo que refleja la brecha de recursos entre idiomas.
- El delta respecto al modelo base no está publicado, por lo que no se puede confirmar que el ajuste KTO haya mejorado el rendimiento.
- Riesgo de alucinación en problemas aritméticos: con precisión del 28 % en `min`, es esperable que el modelo produzca respuestas plausibles pero incorrectas.
- Licencia MIT declarada en el frontmatter, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas soportados limitados a `min` e `en` según el estudio; no hay evidencia de generalización a otros idiomas.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluación de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Split de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Split de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
