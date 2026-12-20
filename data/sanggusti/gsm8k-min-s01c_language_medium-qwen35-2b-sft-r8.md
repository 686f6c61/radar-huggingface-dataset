# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA (SFT con preferencias, RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como artefacto de investigación. El objetivo declarado es mejorar el rendimiento en razonamiento aritmético (formato GSM8K) en el idioma `min` (minangkabau, una lengua regional de Indonesia), un escenario de bajos recursos con solo 427 filas de entrenamiento.

El modelo se presenta como parte de un estudio de «native-preference-tuning» (serie `s01c_language_medium`, semilla 88) que compara el ajuste en el idioma nativo frente a la regresión en inglés. Los resultados reportados muestran una ganancia de +9,63 puntos de precisión en `min` respecto al base (0,3738 frente a 0,2775) a costa de una pérdida de 5,76 puntos en inglés (0,7331 frente a 0,7908), lo que ilustra el compromiso entre adaptación lingüística y olvido catastrófico.

Por su tamaño (repo de 3,9 GB, base de 2B parámetros) y su licencia MIT, es relevante para investigadores que trabajan en adaptación de modelos multilingües a lenguas de bajos recursos y en metodologías de ajuste con preferencias sobre modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `Qwen/Qwen3.5-2B`, tipo `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; tags incluyen `indonesian-languages`; el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA ajustado sobre `Qwen/Qwen3.5-2B`. La configuración de entrenamiento documentada incluye: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos entrenables `all-linear` con `target_modules` que abarcan `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b` (estos últimos sugieren componentes de atención lineal o híbrida en el base, aunque no se detalla). Se usó `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 épocas y `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con 427 filas y una cobertura declarada de 0,427. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) con LoRA, dentro de un estudio de ajuste con preferencias nativas. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF/DPO explícito.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento aritmético en formato GSM8K, con evaluación mediante `numeric_match_locale` a temperatura 0,0 y `max_tokens=2048`.
- Adaptación específica al idioma `min` (minangkabau) para problemas matemáticos de tipo GSM8K.
- Capacidad multilingüe heredada del base `Qwen/Qwen3.5-2B` (inglés verificado en la evaluación de regresión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el formato GSM8K implica cadenas de razonamiento, pero no se documenta un modo agente.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación en adaptación a lenguas de bajos recursos: usar este checkpoint como referencia reproducible para medir cuánto mejora un modelo de 2B en minangkabau con solo 427 filas de SFT, comparando directamente con el base y con la métrica de regresión en inglés.
- Evaluación de olvido catastrófico: el par de métricas (min +9,63 / en -5,76) permite estudiar el compromiso entre especialización lingüística y retención de capacidades generales en pipelines de ajuste con preferencias.
- Generación de problemas matemáticos escolares en minangkabau: el modelo puede resolver problemas aritméticos de tipo GSM8K en ese idioma, útil para materiales educativos o prototipos de tutores locales.
- Reproducción de experimentos de RFT-SFT: la model card documenta hiperparámetros, revisión del dataset y semilla (88), lo que facilita replicar el entrenamiento con LoRA sobre `Qwen/Qwen3.5-2B` en entornos de investigación con pocos recursos de cómputo.
- Base para ajustes posteriores: al ser un adaptador LoRA de bajo rango sobre un modelo de 2B, puede servir como punto de partida para experimentos de ajuste en otras lenguas regionales de Indonesia con presupuestos reducidos.
- Estudio comparativo de metodologías de preferencias: el linaje (`configs/series/s01c_language_medium.yaml`, `docs/experiments.md`) permite integrar este checkpoint en un banco de pruebas de métodos de ajuste (RFT-SFT frente a otras variantes) sobre el mismo dataset.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones del propio autor con el scorer `numeric_match_locale` (temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %):

| Evaluación | Condición | Precisión | n | Base | Delta (pp) | Dataset de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7331 [0,709, 0,756] | 1319 | 0,7908 | -5,76 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3738 [0,348, 0,400] | 1319 | 0,2775 | +9,63 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciación pro1 | 0,3260 [0,301, 0,352] | 1319 | 0,2418 | +8,42 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repo ocupa 3,9 GB en safetensors; el recuento de parámetros no está verificado y no se infiere VRAM a partir del tamaño de pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo?: no disponible de forma verificada; el modelo base se etiqueta como 2B, pero el tamaño real de pesos y la VRAM necesaria no están confirmados.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (tag `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas directas publicadas en la información proporcionada. La única referencia interna es el propio modelo base `Qwen/Qwen3.5-2B`, frente al que se reportan los deltas de la tabla de benchmarks. Otras alternativas de la misma categoría (modelos de 2B ajustados para lenguas de bajos recursos) no están documentadas en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente «Research artifact; see the study reports for scope», por lo que no está pensado para uso en producción sin validación adicional.
- Regresión en inglés: se observa una caída de 5,76 puntos de precisión en la evaluación de regresión en inglés respecto al base, lo que indica olvido catastrófico parcial.
- Precisión absoluta baja en `min`: 0,3738 de precisión (frente a 0,2775 del base) sigue siendo un rendimiento modesto para tareas aritméticas; el intervalo de Wilson [0,348, 0,400] refleja la incertidumbre con n=1319.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; el formato GSM8K con `numeric_match_locale` solo valida la coincidencia numérica final, no la corrección del razonamiento intermedio.
- Cobertura de datos limitada: solo 427 filas de entrenamiento (cobertura 0,427), lo que restringe la generalización a otros dominios o formatos de problema.
- Idiomas: solo se declara `min`; el resto de idiomas soportados no está documentado. La evaluación en inglés muestra degradación.
- Licencia MIT: permite uso comercial, pero al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de desplegar.
- Contexto y cuantizaciones no documentados: no se puede planificar el despliegue en producción sin confirmar la longitud de contexto efectiva y los formatos de cuantización disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-en, https://huggingface.co/datasets/sanggusti/gsm8k-min, https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Repositorio del estudio (referenciado en la model card, sin URL directa): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`
