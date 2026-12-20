# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen
Checkpoint experimental de ajuste fino por preferencias (DPO con función de pérdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración s01c_language_medium, semilla 77). El objetivo declarado es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en idioma min, una lengua de Indonesia con muy pocos recursos, partiendo de un conjunto de 329 pares de preferencia generados por RFT.

Es un artefacto de investigación, no un modelo de producción: se distribuye como adaptador LoRA fusionado o checkpoint derivado del base, con licencia MIT y pensado para reproducir experimentos de alineamiento en lenguas de bajos recursos. Su relevancia radica en documentar de forma transparente hiperparámetros, datos y evaluación (con intervalos de Wilson) para estudiar cómo el DPO afecta al rendimiento multilingüe y si degrada el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (lengua de Indonesia); evaluación adicional en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El checkpoint parte de Qwen/Qwen3.5-2B y aplica un ajuste DPO con pérdida sigmoide (beta 0.1) mediante LoRA de rango 16, alpha 32 y dropout 0.05 sobre todos los módulos lineales (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj y los módulos in_proj_a/b/qkv/z del bloque de atención). El entrenamiento usó 3 épocas, batch efectivo de 16 (batch_size 4 con acumulación de gradientes 4), learning rate 5e-06 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, max_grad_norm 1.0, truncation_mode keep_end y train_on_inputs activado. La longitud máxima de secuencia fue de 3072 tokens.

Los datos provienen del dataset sanggusti/gsm8k-min-rft-pairs (revisión 1294e188), con 329 filas y cobertura 0.329. No se informa del número de tokens de entrenamiento ni de la composición completa del dataset más allá de esa tabla. La evaluación se realizó con el scorer numeric_match_locale, temperatura 0.0 y máximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %.

## Capacidades
- Generación de texto conversacional (tag conversational) en el idioma min.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos), evaluado con coincidencia numérica.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en min.
- Evaluación de regresión en inglés para medir el impacto del ajuste multilingüe.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso
- Investigación en alineamiento de lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, hiperparámetros documentados) para estudiar el efecto del DPO sigmoide sobre el rendimiento en min frente al base.
- Evaluación de regresión multilingüe: permite medir si el ajuste en min degrada el rendimiento en inglés (delta de +1.97 puntos en la evaluación en inglés), útil para diseñar estrategias de ajuste que no dañen otros idiomas.
- Banco de pruebas de DPO: al incluir la configuración LoRA completa (target_modules, r, alpha, beta), se puede replicar o variar el experimento en pipelines de investigación.
- Generación de respuestas matemáticas en min para prototipos educativos: con una precisión del 31.69 % en GSM8K-min, es adecuado solo para experimentación y análisis de errores, no para uso final.
- Estudio de conjuntos de preferencia sintéticos: el dataset gsm8k-min-rft-pairs (329 pares) puede reutilizarse para entrenar otros adaptadores y comparar métodos de pérdida.
- Análisis de calibración y truncación: el uso de truncation_mode keep_end y max_length 3072 permite estudiar cómo afecta el truncado de secuencias largas al razonamiento matemático.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0.8105 [0.788, 0.831] | 1319 | 0.7908 | +1.97 |
| min | Checkpoint DPO-sigmoide nativo | 0.3169 [0.292, 0.343] | 1319 | 0.2775 | +3.94 |

Los intervalos son de Wilson al 95 %. La evaluación se hizo con temperatura 0.0, máximo 2048 tokens y scorer numeric_match_locale. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma fiable; el tamaño del repo es de 3.9 GB y el recuento de parámetros no está verificado, por lo que no se debe inferir VRAM a partir de esos datos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo base es de 2B, pero no se aportan requisitos de memoria del checkpoint.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag endpoints_compatible); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7 | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0.3169 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del base) | No disponible | 0.2775 | No disponible | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base, con una mejora de +3.94 puntos en min y +1.97 en inglés. No se dispone de alternativas comparables documentadas en la información proporcionada.

## Limitaciones y advertencias
- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Precisión baja en la tarea objetivo: 31.69 % en GSM8K-min, insuficiente para uso en producción.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el ajuste por preferencias puede incrementar la confianza en respuestas incorrectas.
- Sesgos: no se informa de análisis de sesgos; el dataset es pequeño (329 pares) y de un único idioma de bajos recursos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que no se detallan aquí.
- Cobertura limitada: la cobertura del dataset es 0.329, lo que sugiere que solo una fracción del conjunto original se utilizó.
- No se documentan requisitos de hardware ni cuantizaciones probadas, lo que dificulta su despliegue en entornos reales.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
