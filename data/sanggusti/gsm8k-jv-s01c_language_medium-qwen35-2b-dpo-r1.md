# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de investigación publicado por el usuario sanggusti en Hugging Face, resultado de un ajuste por preferencias con DPO (variante sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`. El objetivo declarado es mejorar el rendimiento en tareas aritméticas de GSM8K en javanés (`jv`), un idioma de bajos recursos, dentro de un estudio más amplio de ajuste por preferencias nativo.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint completo en formato safetensors para la librería `transformers`, con una licencia MIT permisiva. Su relevancia radica en que documenta de forma reproducible (semilla, hiperparámetros, revisiones de dataset y evaluación con intervalos de confianza) el efecto de DPO sobre un modelo pequeño de 2B en un idioma de bajos recursos, y muestra que el ajuste no degrada el rendimiento en inglés: de hecho, la precisión en inglés sube 1,82 puntos y en javanés 3,26 puntos respecto al base.

No obstante, se trata de un artefacto de investigación con métricas absolutas bajas (26,76 % en javanés), pensado para estudiar metodologías de ajuste y no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); el checkpoint incorpora un adaptador LoRA |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B, pero el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma objetivo; el modelo base Qwen3.5-2B soporta multilingüismo, aunque el autor solo declara `jv` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5. Sobre él se aplicó un ajuste por preferencias con DPO de pérdida sigmoid (`loss_types: ['sigmoid']`), con un adaptador LoRA de rango 16 (`lora_r: 16`), `lora_alpha: 32` y dropout 0,05, aplicado a todas las capas lineales (`all-linear`), incluyendo módulos de proyección de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, y proyecciones `in_proj_*`).

El conjunto de datos de entrenamiento es `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a...`), con 325 filas y una cobertura de 0,325. Los hiperparámetros registrados incluyen `learning_rate: 5e-06`, `beta: 0.1`, 3 épocas, `batch_size: 4` con acumulación de gradientes de 4, `max_length: 3072`, scheduler coseno con `warmup_ratio: 0.03`, `weight_decay: 0.0`, `max_grad_norm: 1.0` y `train_on_inputs: True`. La semilla es 11 y la configuración de la serie es `s01c_language_medium`.

## Capacidades

- Generación de texto conversacional en javanés y, por herencia del base, en otros idiomas.
- Resolución de problemas aritméticos de estilo GSM8K, con mejora medible sobre el base en javanés (+3,26 puntos) e inglés (+1,82 puntos).
- Razonamiento numérico evaluado con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos.
- Capacidad multilingüe heredada de Qwen3.5-2B (el autor solo declara `jv`).
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, hiperparámetros y revisiones fijadas) para estudiar el efecto de DPO sigmoid sobre modelos de 2B en javanés.
- Evaluación de regresión multilingüe: permite medir si el ajuste en javanés degrada el rendimiento en inglés, algo que el autor documenta explícitamente (inglés sube de 0,7908 a 0,8089).
- Experimentos de aritmética elemental en javanés: útil como base para estudiar por qué el rendimiento absoluto en `jv` sigue siendo bajo (26,76 %) y qué datos o métodos lo mejorarían.
- Reproducción de pipelines de DPO con LoRA: los hiperparámetros y la configuración de la serie (`s01c_language_medium`) permiten replicar el entrenamiento sobre otros datasets o idiomas.
- Análisis de calibración y métricas con intervalos de confianza: el autor publica intervalos Wilson al 95 %, lo que facilita estudios estadísticos sobre la fiabilidad de las mejoras.
- Prototipado educativo de modelos pequeños multilingües: con 3,9 GB de repo y base de 2B, es viable en entornos de investigación con una sola GPU consumer para experimentos de ajuste fino.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale` (primario), temperatura 0,0, máximo 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8089 [0,787, 0,829] | 1319 | 0,7908 | +1,82 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoid nativo | 0,2676 [0,244, 0,292] | 1319 | 0,2350 | +3,26 | `sanggusti/gsm8k-jv@2b92d78b` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se deben inferir requisitos de VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible (el base es de 2B, pero no se confirma el tamaño efectivo del checkpoint ni su cuantización).
- Opciones de despliegue: `transformers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +1,82 puntos en inglés y +3,26 puntos en javanés según la tabla de evaluación del autor.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente ("Research artifact; see the study reports for scope"), por lo que no está pensado para producción.
- Rendimiento absoluto bajo en javanés: 26,76 % de precisión en GSM8K-jv, insuficiente para uso real en tareas aritméticas.
- Cobertura de datos limitada: el dataset de entrenamiento tiene solo 325 filas con cobertura 0,325, lo que restringe la generalización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial, aunque el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- Idiomas: el autor solo declara `jv`; el multilingüismo depende del base y no está verificado en este checkpoint.
- Longitud de contexto: no disponible; el entrenamiento usó `max_length: 3072`, pero la ventana efectiva del modelo no se documenta.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-en y https://huggingface.co/datasets/sanggusti/gsm8k-jv
