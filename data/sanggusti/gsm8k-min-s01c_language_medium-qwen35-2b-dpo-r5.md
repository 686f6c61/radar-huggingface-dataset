# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

El modelo `gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5`, publicado por el usuario sanggusti, es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization, variante sigmoid) sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de investigación sobre ajuste por preferencias en entornos de bajos recursos ("native-preference-tuning study", configuración s01c_language_medium, semilla 55), centrado en la lengua min (minangkabau) y en la tarea de razonamiento aritmético del conjunto GSM8K.

El ajuste se ha realizado con LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs`, con un máximo de 3072 tokens de longitud y 3 épocas. El resultado es un artefacto de investigación orientado a medir el efecto del DPO en una lengua de bajos recursos sin degradar el rendimiento en inglés.

Su relevancia es metodológica más que de producto: documenta de forma reproducible hiperparámetros, revisiones de dataset y evaluación con intervalos de confianza de Wilson, lo que lo convierte en una referencia útil para investigadores que trabajan en alineación multilingüe con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles de atención no disponibles |
| Parametros totales | No disponible (el recuento no está verificado; no debe inferirse del tamaño del repo, 3,9 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto de inferencia; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Min (minangkabau) como lengua objetivo del ajuste; evaluación también en inglés |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de aproximadamente 2.000 millones de parámetros según la nomenclatura del modelo base. El ajuste se aplica mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que incluyen proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de módulos de proyección de entrada/salida propios de la arquitectura del base (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`).

El entrenamiento usa DPO con función de pérdida sigmoid, beta 0,1, learning rate 5e-06, scheduler coseno con warmup del 3 %, 3 épocas, batch efectivo de 16 (batch 4 × acumulación 4), `max_grad_norm` 1,0, `weight_decay` 0,0, truncamiento `keep_end` y `train_on_inputs=True`. El conjunto de datos son 329 filas (cobertura 0,329) de `sanggusti/gsm8k-min-rft-pairs`, revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`. No se documenta número de tokens de entrenamiento, composición completa del dataset ni si hubo fases previas de SFT o RLHF adicionales.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas matemáticos de enunciado en lenguaje natural).
- Ajuste específico para la lengua min (minangkabau), con evaluación nativa en ese idioma.
- Evaluación de regresión en inglés para medir el olvido catastrófico tras el ajuste.
- Capacidad de seguir el formato de respuesta evaluado por el scorer `numeric_match_locale` (respuesta numérica con coincidencia por locale).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en alineación de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, configuración s01c_language_medium) para medir el efecto de DPO sigmoid sobre un modelo de 2B en una lengua con pocos datos, usando las métricas y revisiones fijadas en el estudio.
- Evaluación de olvido catastrófico: comparar la precisión en inglés (0,8082) frente a la del base (0,7908) permite cuantificar si el ajuste en min degrada o mejora el rendimiento general del modelo.
- Línea base para experimentos de preferencias: al documentar hiperparámetros completos (beta, LoRA, scheduler, truncamiento), se puede replicar el ajuste con otros datasets o lenguas y aislar el efecto de cada variable.
- Generación de respuestas numéricas en min: para tareas de aritmética escolar en minangkabau, el modelo produce respuestas evaluables con `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens.
- Estudio de transferencia entre lenguas: el par de evaluaciones (en/min) permite analizar la transferencia positiva o negativa del ajuste entre inglés y min.
- Docencia y reproducción de pipelines DPO: el repositorio incluye referencias a configuraciones de serie, revisiones de dataset y exportaciones de evaluación, lo que facilita usarlo como ejemplo práctico de ajuste con LoRA y DPO en `transformers`.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Evaluación | Condición | Precisión | n | Base | Delta (pp) | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint nativo DPO-sigmoid | 0,3071 [0,283; 0,332] | 1319 | 0,2775 | +2,96 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repo es de 3,9 GB en safetensors. No debe inferirse el número de parámetros ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles en la documentación. Por el nombre del modelo base (Qwen3.5-2B) cabría esperar despliegue en GPU de gama media, pero no hay confirmación en la ficha.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: el modelo se carga con la librería `transformers` (pipeline `text-generation`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (gsm8k-min DPO Qwen3.5-2B) | No disponible (base ~2B según nombre) | No disponible (max_length de entrenamiento 3072) | GSM8K en 0,8082; min 0,3071 | MIT | Hugging Face, 41 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B según nomenclatura | No disponible en esta ficha | GSM8K en 0,7908; min 0,2775 (referencia del estudio) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (s01c_language_medium) | No disponible | No disponible | No disponible | MIT (según configuración de serie) | No disponible en esta ficha |

No se dispone de datos suficientes para comparar con alternativas de otras familias (por ejemplo, modelos ajustados para minangkabau de otros autores).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no está pensado para uso en producción.
- Precisión baja en la lengua objetivo: 0,3071 en GSM8K-min, lo que limita su uso real en tareas aritméticas en minangkabau.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el ajuste DPO sobre 329 pares puede sobreajustar al formato de preferencia del dataset.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se evalúan inglés y min; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- Contexto: `max_length` de entrenamiento de 3072 tokens; no se especifica la ventana de contexto nativa del modelo base.
- Datos de parámetros no verificados: la ficha advierte explícitamente de que el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
