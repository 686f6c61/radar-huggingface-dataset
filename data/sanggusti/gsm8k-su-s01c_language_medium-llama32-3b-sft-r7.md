# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-su-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino (SFT con LoRA) derivado de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo (configuración `s01c_language_medium`, semilla 77). El objetivo es mejorar el razonamiento aritmético en el idioma `su` (sundanés, etiquetado en la model card como `language: [su]` dentro de la familia `indonesian-languages`) sobre el conjunto de datos `sanggusti/gsm8k-su-rft`, una adaptación del benchmark GSM8K a ese idioma.

El modelo es un artefacto de investigación de bajo recurso (low-resource) centrado en un caso concreto: evaluar si el ajuste fino por preferencias y SFT con LoRA sobre una base de 3B parámetros mejora el rendimiento en tareas matemáticas en un idioma con poca representación en los datos de preentrenamiento. No es un modelo generalista pulido para producción, sino un punto de medida dentro de una matriz experimental reproducible (con revisiones de dataset fijadas, hiperparámetros documentados y exports de evaluación).

Su relevancia actual es metodológica: aporta una referencia reproducible (dataset de 390 filas, LoRA r=16 sobre módulos all-linear, 3 épocas) para estudiar transferencia a idiomas de bajos recursos y sirve como línea base para comparar variantes de la serie `s01c_language_medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es de 3B; el checkpoint contiene adaptadores LoRA, sin recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama-3.2-3B-Instruct, no documentada aqui) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | `su` (sundanés) como idioma objetivo del ajuste; herencia multilingue del base no documentada |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros. Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo `k_proj`, `gate_proj`, `o_proj`, `v_proj`, `down_proj`, `q_proj` y `up_proj` (todos los lineales). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `scheduler_num_cycles=0.5`, `max_grad_norm=1.0`, `weight_decay=0.0`, `train_on_inputs=True` y 3 épocas.

Los datos provienen de `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT) dentro del estudio de preference tuning nativo. No se documentan innovaciones de arquitectura adicionales (no hay decodificación especulativa, atención lineal ni cambios estructurales); la aportación es procedimental: fijar revisiones de datos, semilla y matriz de evaluación para permitir reproducibilidad.

## Capacidades

- Generación de texto conversacional (hereda el formato instruct del base).
- Razonamiento aritmético y resolución de problemas de matemáticas de nivel escolar (GSM8K) en idioma `su`.
- Ajuste específico para seguir cadenas de razonamiento numérico con el scorer `numeric_match_locale`.
- Capacidad multilingue heredada del base Llama-3.2-3B-Instruct (no evaluada en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- **Evaluación de transferencia a idiomas de bajos recursos**: usar el checkpoint como punto de medida en experimentos que comparan SFT con LoRA frente a otras estrategias (DPO, RFT, ajuste completo) sobre GSM8K en `su`. Su valor es la reproducibilidad (revisión de dataset, semilla 77, hiperparámetros fijados).
- **Línea base para estudios de preference tuning**: la serie `s01c_language_medium` permite comparar configuraciones con el mismo base y datos; este checkpoint concreto (`sft-r7`) actúa como referencia SFT frente a variantes de preferencias.
- **Investigación en razonamiento matemático multilingue**: analizar errores de razonamiento aritmético en un idioma poco representado, con un scorer determinista (`numeric_match_locale`, temperatura 0.0, 2048 tokens máximos) que facilita la comparación entre experimentos.
- **Prototipado de asistentes educativos en sundanés**: aunque es un artefacto de investigación, puede usarse para generar explicaciones paso a paso de problemas aritméticos escolares en `su` en entornos controlados.
- **Generación de datos sintéticos para aumento de corpus**: emplear el modelo para producir soluciones candidatas en `su` que luego se filtran con verificación numérica, alimentando futuras rondas de ajuste.
- **Validación de pipelines de evaluación**: servir como modelo de prueba para verificar que el pipeline de scoring (`numeric_match_locale`, intervalos de Wilson al 95 %) funciona correctamente antes de escalar a modelos mayores.
- **Estudio de olvido catastrófico**: comparar el rendimiento del base frente al adaptado en tareas generales para medir el coste del ajuste LoRA sobre un dominio estrecho.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| su | native, contrast base | 0.3374 [0.312, 0.363] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale` (primario), decodificación con temperatura 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La model card indica que no hay referencia del base disponible (`Base: ?`, `Delta: ?`) porque las evaluaciones de desarrollo quedan fuera de la matriz del estudio. No se publican resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma verificada. El modelo base es de 3B parámetros y el repo ocupa 6,5 GB, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- **GPU recomendadas**: no documentadas. Por el tamaño del base (3B), cabría esperar ejecución en GPUs de consumo con cuantización, pero no hay datos confirmados en la información proporcionada.
- **Compatibilidad con GPU de consumo**: no confirmada; depende del formato final de pesos (adaptadores LoRA + base) y de la cuantización aplicada, no documentada.
- **Opciones de despliegue**: `transformers` (librería declarada), `text-generation-inference` y `endpoints_compatible` (tags del repo). No se documentan recetas para vLLM, llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`sft-r7`) | Base 3B + LoRA | No disponible | 0.3374 (n=1319) | MIT | Hugging Face (196 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | No documentado aqui | No disponible en la informacion | Llama 3.2 Community License | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | Base 3B + LoRA | No disponible | No disponible | MIT (segun este repo) | No disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- **Artefacto de investigación**: la propia model card lo declara como `Research artifact`; no está pensado para producción sin validación adicional.
- **Rendimiento limitado**: accuracy de 0.3374 en GSM8K-su, con intervalo de confianza [0.312, 0.363]; dos tercios de las respuestas evaluadas no son correctas.
- **Sin referencia del base**: no hay delta frente al modelo original, por lo que no se puede confirmar que el ajuste mejore al base en esta tarea.
- **Idioma muy restringido**: el ajuste se centra en `su` (sundanés); el comportamiento en otros idiomas no está documentado.
- **Datos de entrenamiento pequeños**: 390 filas con cobertura 0.390; riesgo de sobreajuste y de generalización pobre fuera de la distribución del dataset.
- **Riesgo de alucinación**: no se documentan mecanismos de mitigación; en tareas aritméticas los errores de razonamiento pueden producir respuestas plausibles pero incorrectas.
- **Licencia**: el repo declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia comunitaria de Llama 3.2; el uso comercial debe verificar el cumplimiento de ambas.
- **Cuantización y despliegue**: no se documentan formatos cuantizados ni recetas de servido en producción; el repo pesa 6,5 GB, lo que sugiere que incluye pesos completos o artefactos adicionales, sin detalle confirmado.
- **Sesgos**: no se documentan análisis de sesgo; al derivar de un base entrenado con datos web multilingues, es esperable la herencia de sesgos del base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r7
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
