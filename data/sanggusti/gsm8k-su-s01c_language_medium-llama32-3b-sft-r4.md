# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (identificado en la model card como `s01c_language_medium`). El modelo está orientado a razonamiento aritmético en el idioma `su` (código ISO 639-1 del sundanés), un escenario de bajos recursos, y se entrena con el método RFT-SFT sobre el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas, revisión fijada).

La relevancia de este checkpoint es fundamentalmente investigadora: forma parte de una matriz experimental que compara configuraciones de ajuste (idioma, método, semilla) sobre un modelo base pequeño (3B parámetros) para medir el impacto del ajuste en tareas de matemáticas de nivel escolar (GSM8K) en un idioma de bajos recursos. El autor lo etiqueta explícitamente como "research artifact", sin pretensión de uso en producción.

El repositorio ocupa 6,5 GB, emplea la librería `transformers` con pesos en `safetensors` y se distribuye bajo licencia MIT, aunque el modelo base subyacente (`meta-llama/Llama-3.2-3B-Instruct`) tiene su propia licencia de Llama que debe respetarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; el modelo base soporta multilingüe según Llama 3.2, pero no se detalla |
| Licencia | MIT (con las restricciones heredadas de la licencia de Llama 3.2 del modelo base) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos entrenables `all-linear` (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, programador coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y 3 épocas, con `train_on_inputs=True`. La semilla empleada es 44.

El conjunto de entrenamiento es `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y una cobertura de 0,390. El método se denomina RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning, según la nomenclatura del autor) y se enmarca en un estudio de "native preference tuning". No se detallan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el idioma `su` (sundanés), heredando la naturaleza instruct del modelo base.
- Razonamiento aritmético de nivel escolar: el checkpoint está específicamente ajustado sobre GSM8K traducido al sundanés, por lo que su tarea objetivo es resolver problemas matemáticos de primaria en ese idioma.
- Capacidad multilingüe residual del modelo base Llama 3.2-3B-Instruct (no verificada para este checkpoint concreto).
- Soporte de conversación multi-turno (formato chat heredado del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en ajuste de modelos para idiomas de bajos recursos: el checkpoint sirve como punto de comparación dentro de la matriz experimental `s01c_language_medium` para medir el efecto del ajuste LoRA en tareas aritméticas en sundanés.
- Evaluación de métodos de ajuste (RFT-SFT frente a otras variantes): permite reproducir y contrastar resultados con la métrica `numeric_match_locale` sobre `sanggusti/gsm8k-su`.
- Reproducibilidad de experimentos académicos: al fijar revisión de dataset, semilla e hiperparámetros, el checkpoint es útil para replicar resultados en estudios de preference tuning.
- Línea base para ablaciones de idioma: al variar la configuración de idioma en la serie `s01c`, este modelo actúa como referencia para cuantificar cuánto aporta el ajuste específico en `su`.
- Prototipado de asistentes educativos en sundanés: aunque no es un modelo de producción, puede emplearse en demos internas de resolución de problemas matemáticos escolares en ese idioma.
- Generación de datos sintéticos para aumentar el corpus `gsm8k-su-rft`: el modelo puede producir soluciones candidatas que luego se filtran por coincidencia numérica para ampliar el conjunto de entrenamiento en iteraciones posteriores.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0,3108 [0,286; 0,336] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificación 0,0 y máximo de 2048 tokens. No hay referencia del modelo base disponible en la matriz ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora respecto al punto de partida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (6,5 GB) incluye los pesos del adaptador y artefactos, y no debe usarse para inferir el tamaño del modelo base ni la VRAM necesaria.
- GPU recomendadas: no disponible. Al estar construido sobre un modelo base de 3B parámetros, cabría esperar que quepa en GPUs de consumo (por ejemplo, RTX 3090/4090) con cuantización adecuada, pero este dato no está confirmado en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag del repositorio) y `endpoints_compatible`. No se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4` (este) | No disponible (base 3B) | No disponible | 0,3108 en `gsm8k-su` (n=1319) | MIT | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nombre del modelo) | No disponible | No evaluado en la matriz (dev evals fuera de la matriz) | Licencia Llama 3.2 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente ("Research artifact; see the study reports for scope"). No está pensado para uso en producción.
- Riesgo de alucinación: al ser un ajuste sobre un modelo de 3B parámetros con un dataset de solo 390 filas, la fiabilidad en problemas matemáticos fuera de la distribución de entrenamiento es limitada (precisión de 0,3108 en la evaluación publicada).
- Cobertura de idioma restringida: el ajuste se realiza únicamente en `su`; el rendimiento en otros idiomas no está verificado para este checkpoint.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero el modelo base Llama 3.2 puede arrastrar sesgos conocidos de su entrenamiento.
- Restricciones de licencia: aunque el repositorio se publica bajo MIT, el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyas condiciones deben cumplirse para cualquier uso derivado.
- Sin referencia del modelo base: la evaluación no incluye la línea base, por lo que no se puede atribuir la precisión observada al ajuste frente al modelo original.
- Tamaño de muestra de entrenamiento muy reducido (390 filas) y cobertura parcial (0,390), lo que limita la generalización.
- No se documentan tipos de cuantización soportados ni requisitos de hardware, lo que dificulta el despliegue sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r4
- Dataset de entrenamiento: `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`)
- Dataset de evaluación: `sanggusti/gsm8k-su` (revisión `f1708e79`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de referencia del estudio (configuración, pines de datos, ledger de experimentos): no se proporciona URL en la información disponible.
