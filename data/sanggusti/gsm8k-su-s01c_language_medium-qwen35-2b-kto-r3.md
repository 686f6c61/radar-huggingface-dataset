# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) desarrollado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas denominado `s01c_language_medium`, orientado a mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en idioma sundanés (`su`), un idioma de bajos recursos.

El modelo se ha entrenado con LoRA (r=16, alpha=32, todos los módulos lineales) sobre 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs`, con 3 épocas, tasa de aprendizaje de 5e-6 y longitud máxima de 3072 tokens. El resultado es un artefacto de investigación que reporta una mejora de +7,66 puntos de exactitud en sundanés (0,3207 frente a 0,2441 del base) y +2,12 puntos en inglés (0,8120 frente a 0,7908), sin degradación apreciable en el idioma de regresión.

Su relevancia radica en que documenta de forma reproducible una metodología de ajuste por preferencias para idiomas de bajos recursos, con métricas de evaluación, hiperparámetros y linaje de datos completamente especificados, lo que permite auditar y replicar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo de texto `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo; inglés (`en`) evaluado como regresión |
| Licencia | MIT (según la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con módulo de texto `qwen3_5_text`. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren todas las proyecciones lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`).

El método de optimización es KTO (Kahneman-Tversky Optimization) con `beta=0.1`, `loss_type=kto`, tasa de aprendizaje 5e-6 con scheduler coseno (0,5 ciclos, warmup 0,03), weight decay 0,0, `max_grad_norm=1.0`, batch efectivo de 4 (batch por dispositivo 2, acumulación de gradientes 2) y 3 épocas. Se entrenó sobre 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con `train_on_inputs=True` y `max_length=3072`. La semilla utilizada fue 33.

La innovación metodológica destacable es el uso de KTO sobre pares de preferencia generados por RFT (Rejection Fine-Tuning) para un idioma de bajos recursos, con evaluación dual (sundanés nativo e inglés de regresión) y métrica `numeric_match_locale` con decodificación greedy (temperatura 0,0, máximo 2048 tokens).

## Capacidades

- Generación de texto en sundanés e inglés, orientada a razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Resolución de problemas matemáticos con respuesta numérica verificable (evaluación mediante `numeric_match_locale`).
- Ajuste por preferencias para alinear respuestas en el idioma objetivo sin degradar el idioma de regresión.
- Capacidad multilingüe limitada: el entrenamiento se centra en `su` y la evaluación de regresión en `en`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar el efecto de KTO con LoRA sobre un modelo de ~2B en sundanés, gracias a que la model card documenta hiperparámetros, dataset y métricas de evaluación.
- Evaluación comparativa de métodos de alineación: puede utilizarse como baseline en experimentos que comparen KTO frente a DPO o SFT sobre el mismo dataset `gsm8k-su-rft-pairs`, ya que el linaje de datos y la semilla están fijados.
- Generación de respuestas matemáticas en sundanés para conjuntos de evaluación: el modelo puede emplearse para producir respuestas de referencia en tareas GSM8K traducidas al sundanés, con una exactitud reportada del 32,07 % en el split de evaluación.
- Regresión multilingüe en pipelines de evaluación: al mantener un 81,20 % de exactitud en inglés, puede integrarse en suites de evaluación que verifiquen que el ajuste en un idioma de bajos recursos no degrada el rendimiento en inglés.
- Docencia y formación en NLP de bajos recursos: el checkpoint y su model card detallada permiten ilustrar un flujo completo de ajuste LoRA + KTO con evaluación estadística (intervalos de Wilson al 95 %).
- Reproducción de experimentos de alineación: al especificarse semilla, revisión del dataset y configuración de entrenamiento, el checkpoint sirve para validar la reproducibilidad de estudios de prefer tuning en modelos pequeños.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 por condición:

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8120 [0,790, 0,832] | 1319 | 0,7908 | +2,12 |
| su | KTO nativo en sundanés | 0,3207 [0,296, 0,346] | 1319 | 0,2441 | +7,66 |

Datos de evaluación: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-su@f1708e79`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y pesos en `safetensors`; no se documentan opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se construye sobre `Qwen/Qwen3.5-2B`, pero no se han publicado en la información disponible métricas de ese base ni de alternativas comparables más allá de la línea base reportada en la propia evaluación (0,7908 en inglés y 0,2441 en sundanés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción sin validación adicional.
- Exactitud limitada en sundanés: 0,3207 de exactitud en GSM8K en sundanés, lo que implica que aproximadamente dos de cada tres problemas no se resuelven correctamente.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; en tareas matemáticas, las respuestas incorrectas pueden presentarse con formato plausible.
- Cobertura de idiomas restringida: el ajuste se centra en sundanés con regresión en inglés; no hay datos sobre otros idiomas.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia antes de uso comercial.
- Tamaño del dataset de entrenamiento reducido (345 filas), lo que limita la generalización más allá de la distribución de `gsm8k-su-rft-pairs`.
- Sin datos de cuantización, contexto máximo efectivo ni requisitos de hardware documentados, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
