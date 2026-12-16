# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA y SFT (RFT-SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 88). El objetivo declarado es mejorar el rendimiento del modelo en tareas de razonamiento aritmético (GSM8K) en un idioma de bajos recursos: el minangkabau, identificado en la model card como `min`.

El checkpoint se ha entrenado con 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 épocas, con LoRA de rango 16 sobre todos los módulos lineales de la arquitectura. Los resultados reportados muestran una mejora de +9,63 puntos porcentuales en precisión sobre el idioma nativo (de 0,2775 a 0,3738) a costa de una degradación de -5,76 puntos en la regresión en inglés. Es un artefacto de investigación de bajo perfil (34 descargas, 0 likes) orientado a estudiar el olvido catastrófico y el ajuste de preferencias en lenguas de bajos recursos, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo de modelo `qwen3_5_text`) |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | `min` (minangkabau) segun la model card; el base Qwen3.5-2B es multilingue pero no se detalla la lista |
| Licencia | MIT (segun la model card; el campo de licencia de HF aparece como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con el identificador de arquitectura `qwen3_5_text`. El adaptador LoRA se aplica sobre todos los módulos lineales con rango `r=16`, `alpha=32`, dropout 0,05 y los módulos objetivo `down_proj`, `up_proj`, `in_proj_qkv`, `k_proj`, `in_proj_z`, `q_proj`, `o_proj`, `v_proj`, `out_proj`, `gate_proj`, `in_proj_a` e `in_proj_b` (los nombres `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b` sugieren componentes de tipo SSM o híbridos dentro del bloque, aunque la model card no lo detalla).

El entrenamiento se realizó con `batch_size=4`, tasa de aprendizaje 2e-4, scheduler coseno con `num_cycles=0.5`, warmup ratio 0,03, 3 épocas, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. Los datos provienen de `sanggusti/gsm8k-min-rft` (revisión `96d00c7c…`, 427 filas, cobertura 0,427). No se indica número de tokens de entrenamiento, composición detallada del dataset ni si hubo RLHF/DPO; la metodología es RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) con LoRA.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K.
- Ajuste específico para el idioma minangkabau (`min`), con mejora medida en evaluación nativa.
- Capacidad multilingüe heredada del base Qwen3.5-2B, aunque degradada en inglés tras el ajuste.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- El scorer de evaluación es `numeric_match_locale` con temperatura 0,0 y máximo 2048 tokens, lo que indica capacidad de generar respuestas numéricas largas.

## Casos de uso

- Investigación sobre olvido catastrófico en lenguas de bajos recursos: el checkpoint sirve para reproducir el experimento `s01c_language_medium` y medir el intercambio entre precisión nativa (+9,63 pp) y regresión en inglés (-5,76 pp) usando los splits fijados (`gsm8k-min`, `gsm8k-min-pro1`, `gsm8k-en`).
- Evaluación de metodologías RFT-SFT con LoRA: permite comparar hiperparámetros (rango 16, alpha 32, 3 épocas) frente a otras configuraciones de la serie y validar el pipeline de scoring `numeric_match_locale`.
- Generación de respuestas aritméticas en minangkabau para prototipos educativos: con 0,3738 de precisión en el split nativo, es adecuado para estudios de caso y demostraciones, no para uso en producción.
- Benchmark de referencia para futuros ajustes en `min`: el checkpoint y sus splits fijados (`d468efb6`, `8734bdeb`, `7b1298ef`) sirven como línea base reproducible en experimentos posteriores.
- Análisis de transferencia entre idiomas: la caída de 5,76 puntos en inglés cuantifica el coste de especializar un modelo de 2B en una lengua de bajos recursos, útil para diseñar estrategias de mitigación (p. ej. mezcla de datos).
- Validación de pipelines de entrenamiento LoRA sobre arquitecturas Qwen3.5: los módulos objetivo listados permiten verificar la compatibilidad de PEFT con los bloques `in_proj_*` del base.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 por condición:

| Eval | Condición | Precisión | n | Base | Delta (pp) |
|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7331 [0,709; 0,756] | 1319 | 0,7908 | -5,76 |
| min | Nativo (train y eval en `min`) | 0,3738 [0,348; 0,400] | 1319 | 0,2775 | +9,63 |
| min (pro1) | Nativo en re-instanciación `pro1` | 0,3260 [0,301; 0,352] | 1319 | 0,2418 | +8,42 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión de 16 bits o similar, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el base es de 2B según el nombre del checkpoint, lo que en principio cabría en GPU de consumo con cuantización, pero no hay datos verificados.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El checkpoint pertenece a una serie de experimentos (`s01c_language_medium`) con configuraciones y semillas distintas sobre el mismo base `Qwen/Qwen3.5-2B`; la comparación natural es contra el base sin ajustar, cuyos resultados se incluyen en la tabla de benchmarks (base: 0,2775 en `min`, 0,7908 en `en`).

| Modelo | Parámetros | Contexto | Precisión `min` | Precisión `en` | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (LoRA r8) | No disponible | No disponible | 0,3738 | 0,7331 | MIT |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2775 | 0,7908 | No disponible en la información |

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance.
- Olvido catastrófico: la precisión en inglés cae 5,76 puntos porcentuales respecto al base, lo que limita su uso en contextos multilingües.
- Precisión nativa moderada: 0,3738 en `min` y 0,3260 en la re-instanciación `pro1`, insuficiente para aplicaciones de producción sensibles a la exactitud.
- Dataset pequeño: solo 427 filas de entrenamiento, con cobertura 0,427, lo que aumenta el riesgo de sobreajuste y de alucinación en dominios no vistos.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta `min`; no hay lista completa de idiomas soportados ni evaluación en otros idiomas distintos del inglés.
- Sin datos de contexto máximo, cuantizaciones ni requisitos de hardware verificados; no se debe asumir compatibilidad con despliegues de producción sin validación previa.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación nativo: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación `pro1`: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de regresión en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
