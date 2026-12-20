# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

Checkpoint de ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración s01c_language_medium, semilla 88). El modelo se entrena con RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el dataset sanggusti/gsm8k-id-rft, orientado a razonamiento matemático de nivel escolar en indonesio (idioma `id`) y con evaluación cruzada en varias lenguas regionales de Indonesia (bjn, jv, min, su).

El problema que aborda es el bajo rendimiento de modelos pequeños en tareas aritméticas y de razonamiento en idiomas de bajos recursos. El resultado es un adaptador LoRA que mejora la precisión en indonesio un +3,79 puntos porcentuales respecto al base (0,6998 frente a 0,6619) sin degradación en inglés (delta +0,00), lo que sugiere que el ajuste no induce olvido catastrófico en la lengua de alto recurso.

Es relevante como artefacto de investigación reproducible: publica hiperparámetros completos, revisiones fijadas de datasets y métricas con intervalos de confianza de Wilson al 95 %, lo que permite auditar y replicar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del hub es sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `id` (indonesio) como lengua de entrenamiento; evaluación en bjn, jv, min, su, en |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`all-linear`, incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*`/`out_proj` del bloque, lo que sugiere componentes híbridos en el base). El entrenamiento usa 3 épocas, batch size 4, tasa de aprendizaje 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0 y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-id-rft` (revisión fijada `d5054fad…`), con 807 filas y cobertura 0,807. El método declarado es RFT-SFT: generación de respuestas candidatas y selección por preferencia (rejection fine-tuning) antes del SFT supervisado. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos de decodificación.

## Capacidades

- Generación de texto conversacional en indonesio (tag `conversational`, `text-generation`).
- Razonamiento matemático de nivel GSM8K: problemas aritméticos de varios pasos con respuesta numérica verificable.
- Transferencia parcial a lenguas regionales de Indonesia (banjar, javanés, minangkabau, sundanés) sin entrenamiento específico en ellas.
- Mantenimiento del rendimiento en inglés como comprobación de olvido.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de transferencia entre lenguas de bajos recursos: usar el checkpoint como referencia para medir cuánto de la mejora en indonesio se traslada a bjn, jv, min o su, comparando con el base fijado en las mismas particiones.
- Tutoría matemática escolar en indonesio: el modelo resuelve problemas aritméticos de varios pasos y devuelve una respuesta numérica, adecuado para un asistente de ejercicios con verificación automática por `numeric_match_locale`.
- Investigación en alineación con preferencias: sirve como punto de comparación reproducible (semilla 88, hiperparámetros públicos) frente a otros métodos de ajuste sobre el mismo dataset.
- Generación de datos sintéticos en indonesio: producir soluciones paso a paso etiquetadas para ampliar un corpus de entrenamiento de razonamiento.
- Línea base para experimentos de cuantización: al ser un adaptador pequeño sobre un base de 2B, permite medir el impacto de cuantizar el base en la precisión aritmética en indonesio.
- Detección de olvido lingüístico: usar la partición en inglés como test de regresión al aplicar nuevos ajustes sobre el mismo base.

## Benchmarks y rendimiento

Scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos. Intervalos de Wilson al 95 %, n = 1319 en todas las particiones.

| Evaluación | Condición | Precisión | Base | Delta (pp) |
|---|---|---|---|---|
| bjn | pivote indonesio (entrenado en id) | 0,3904 [0,364; 0,417] | 0,3450 | +4,55 |
| en | regresión en inglés (olvido) | 0,7908 [0,768; 0,812] | 0,7908 | +0,00 |
| id | nativo (entrenamiento y evaluación coinciden) | 0,6998 [0,674; 0,724] | 0,6619 | +3,79 |
| id (pro1) | nativo en la reinstanciación pro1 | 0,6528 [0,627; 0,678] | 0,6096 | +4,32 |
| jv | pivote indonesio | 0,3086 [0,284; 0,334] | 0,2350 | +7,35 |
| min | pivote indonesio | 0,3222 [0,298; 0,348] | 0,2775 | +4,47 |
| su | pivote indonesio | 0,2699 [0,247; 0,295] | 0,2441 | +2,58 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo ocupa 3,9 GB, pero el tamaño exacto de los pesos no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica como adaptador LoRA en safetensors para la librería `transformers`; requiere cargar el base Qwen/Qwen3.5-2B y aplicar el adaptador. No se documentan exportaciones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. La única referencia directa es el modelo base Qwen/Qwen3.5-2B, frente al que se reportan las deltas de la tabla de benchmarks.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como tal y remite a los informes del estudio para el alcance.
- Precisión absoluta baja en lenguas regionales: entre 0,27 y 0,39 en su, jv, min y bjn, insuficiente para uso en producción sin verificación humana.
- Precisión en indonesio de 0,6998: un 30 % de respuestas numéricas incorrectas en GSM8K.
- Riesgo de alucinación en la cadena de razonamiento: el scorer solo valida la respuesta numérica, no la corrección del procedimiento intermedio.
- Sesgo de dominio: entrenado exclusivamente en problemas aritméticos de GSM8K en indonesio; no hay evidencia de generalización a otras tareas.
- Idiomas: solo `id` está declarado como lengua de entrenamiento; el resto son evaluaciones de transferencia.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse al distribuirlo.
- Sin datos de contexto máximo, cuantización ni requisitos de despliegue: cualquier decisión de producción requiere verificarlos contra el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Datasets de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id, https://huggingface.co/datasets/sanggusti/gsm8k-en, https://huggingface.co/datasets/sanggusti/gsm8k-bjn, https://huggingface.co/datasets/sanggusti/gsm8k-jv, https://huggingface.co/datasets/sanggusti/gsm8k-min, https://huggingface.co/datasets/sanggusti/gsm8k-su, https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
