# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`). El objetivo declarado es mejorar el rendimiento en razonamiento aritmético de nivel escolar (GSM8K) en idioma min, una lengua de Indonesia de bajos recursos, sin degradar significativamente el rendimiento en inglés.

El modelo se distribuye en formato `safetensors` con arquitectura `qwen3_5_text` y un tamaño de repositorio de 3,9 GB. Se entrenó con 427 filas del dataset `sanggusti/gsm8k-min-rft` durante 3 épocas, con LoRA de rango 16 sobre todos los módulos lineales. Es un artefacto de investigación con 33 descargas y sin likes, orientado a validar metodologías de ajuste fino en lenguas de bajos recursos más que a un despliegue productivo generalista.

Su relevancia radica en que documenta de forma reproducible una mejora de +8,72 puntos porcentuales en precisión nativa en min (de 0,2775 a 0,3647) con una pérdida de solo -0,61 puntos en inglés, lo que ilustra el compromiso entre especialización multilingüe y olvido catastrófico en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`, familia Qwen 3.5) |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Min (declarado en la model card); inglés evaluado como control de regresión |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5, y se ajusta mediante SFT con adaptadores LoRA. La configuración de LoRA emplea rango 16, alpha 32, dropout 0,05 y módulos objetivo que incluyen todas las proyecciones lineales del bloque de atención y del MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) además de los módulos de proyección internos del mecanismo de atención (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`), lo que sugiere una arquitectura con proyecciones internas específicas en la atención.

El entrenamiento usa 427 filas del dataset `sanggusti/gsm8k-min-rft` (revisión `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`), con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, `max_grad_norm` 1,0 y `train_on_inputs=True`. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales; el nombre "RFT-SFT" sugiere rechazo de muestras o filtrado previo (rejection fine-tuning) seguido de SFT, pero el detalle no está en la información disponible.

La evaluación se realizó con el scorer `numeric_match_locale`, decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en idioma min.
- Razonamiento matemático de varios pasos, evaluado con el scorer `numeric_match_locale`.
- Capacidad multilingüe limitada: el entrenamiento se centra en min, con inglés como control de regresión.
- Ajuste fino específico para tareas de resolución de problemas numéricos en formato GSM8K.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación en ajuste fino de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudios que comparan métodos de SFT/LoRA sobre modelos pequeños en idiomas como el min, gracias a la trazabilidad de hiperparámetros y datasets pineados.
- Evaluación de olvido catastrófico: permite medir el compromiso entre mejora en el idioma objetivo (+8,72 puntos en min) y regresión en inglés (-0,61 puntos) usando el mismo split de evaluación.
- Benchmarking de razonamiento aritmético multilingüe: útil para comparar metodologías de ajuste en tareas GSM8K con scorer numérico y decodificación greedy.
- Reproducción de experimentos de preference tuning: la configuración de serie (`s01c_language_medium`) y el ledger de experimentos permiten replicar el pipeline completo.
- Desarrollo de asistentes educativos en min: el modelo puede emplearse como base para tutoría matemática en ese idioma, aunque con precisión limitada (36,47 % en el split evaluado).
- Validación de pipelines de entrenamiento LoRA: los módulos objetivo y hiperparámetros documentados sirven como referencia para configurar adaptadores en arquitecturas Qwen 3.5.
- Estudio de transferencia entre idiomas: el par de evaluaciones (min nativo y min pro1) permite analizar la robustez del ajuste ante re-instanciaciones del dataset.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7847 [0,762; 0,806] | 1319 | 0,7908 | -0,61 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,3647 [0,339; 0,391] | 1319 | 0,2775 | +8,72 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la re-instanciación pro1 | 0,3343 [0,309; 0,360] | 1319 | 0,2418 | +9,25 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

Los intervalos son de Wilson al 95 %. El delta se expresa en puntos de precisión respecto al modelo base evaluado sobre el mismo split. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repositorio (3,9 GB) sugiere pesos en precisión completa o mixta, pero no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; un modelo de la familia 2B suele caber en GPU de consumo con cuantización, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5` | No disponible (base 2B) | No disponible | 0,3647 en min; 0,7847 en en | MIT | Hugging Face (33 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre) | No disponible | 0,2775 en min; 0,7908 en en | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otros checkpoints de ajuste en lenguas de bajos recursos ni con modelos de tamaño similar fuera del par base/ajustado documentado.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para uso productivo generalista.
- Precisión limitada en el idioma objetivo: 0,3647 en min nativo, lejos de niveles utilizables en producción para tareas matemáticas críticas.
- Regresión en inglés: pérdida de -0,61 puntos en el control de olvido, pequeña pero documentada.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado en la información disponible; el scorer `numeric_match_locale` solo mide coincidencia numérica.
- Restricciones de licencia: MIT según la model card, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se detalla en la información proporcionada; conviene verificar compatibilidad antes de uso comercial.
- Idiomas: solo se documenta min e inglés; no hay evidencia de soporte en otros idiomas.
- Contexto: longitud de contexto no documentada; no se recomienda asumir ventanas largas.
- Integración: solo se declara compatibilidad con `transformers`; no hay artefactos GGUF ni recetas de cuantización publicadas.
- Reproducibilidad: los hiperparámetros y revisiones de dataset están pineados, pero el código de entrenamiento y los informes del estudio no se enlazan directamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación min pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
