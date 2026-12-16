# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

Checkpoint de ajuste fino mediante LoRA y RFT-SFT sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` dentro de un estudio de ajuste de preferencias nativas denominado `s01b_language_medium`. El objetivo del experimento es adaptar un modelo de 2B parámetros a razonamiento aritmético en lengua `min` (minangkabau, lengua regional de Indonesia) usando el conjunto `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0,427).

El modelo resuelve un problema concreto de investigación: medir cuánto mejora el rendimiento en una lengua de bajos recursos tras un ajuste fino ligero (LoRA, rango 16) y cuantificar el olvido catastrófico en inglés que provoca. Los resultados publicados muestran una ganancia de +8,64 puntos en la evaluación nativa en `min` (0,3639 frente a 0,2775 del base) a costa de una pérdida de −3,64 puntos en inglés (0,7544 frente a 0,7908 del base).

Se trata de un artefacto de investigación, no de un modelo listo para producción. El repo ocupa 3,9 GB y usa el formato safetensors con la arquitectura `qwen3_5_text`. La licencia declarada en la model card es MIT, aunque el campo de licencia de Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible en la información proporcionada (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; inglés evaluado como referencia de regresión |
| Licencia | MIT (según la model card); campo de licencia de HF no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Datos de entrenamiento | `sanggusti/gsm8k-min-rft` (427 filas, cobertura 0,427) |
| Semilla | 11 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto. Sobre él se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, además de `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`, lo que indica que el bloque base incluye capas de atención lineal o híbrida con proyecciones de estado). El entrenamiento es RFT-SFT (rejection fine-tuning seguido de supervisión) con 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0 y `train_on_inputs=True`.

El conjunto de datos tiene solo 427 filas, lo que sitúa el ajuste en el régimen de baja cobertura (0,427) y explica el compromiso observado entre la mejora en `min` y la regresión en inglés. No se menciona RLHF, DPO ni etapas de alineación adicionales. El estudio se enmarca en una serie denominada `s01b_language_medium` con configuración `configs/series/s01b_language_medium.yaml`, revisiones de datos fijadas en `data/dataset_revisions.json` y registro de experimentos en `docs/experiments.md`.

## Capacidades

- Generación de texto y razonamiento aritmético en minangkabau (`min`), evaluado con GSM8K traducido.
- Razonamiento matemático de nivel escolar (GSM8K) con emparejamiento numérico (`numeric_match_locale`).
- Capacidad residual de razonamiento matemático en inglés (0,7544 de precisión sobre GSM8K-en), aunque degradada respecto al base.
- Decodificación determinista con temperatura 0,0 y hasta 2048 tokens de salida en las evaluaciones publicadas.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de medida para cuantificar la ganancia en `min` (+8,64 puntos) y la regresión en inglés (−3,64 puntos) frente al base.
- Evaluación comparativa de métodos de ajuste ligero: al fijar semilla (11), datos y configuración, permite reproducir el experimento y comparar con otras variantes de la serie `s01b`.
- Análisis de olvido catastrófico: la pareja de evaluaciones en `en` y `min` con intervalos de Wilson al 95 % permite medir el compromiso entre idiomas tras el ajuste.
- Punto de partida para ajustes posteriores en lenguas regionales de Indonesia: el LoRA entrenado sobre `min` puede servir de inicialización para nuevas rondas con más datos.
- Validación de pipelines de evaluación multilingüe: el uso del scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens de salida es reproducible en entornos de CI para comparar checkpoints.
- Docencia y demostración de ajuste LoRA: el repositorio documenta hiperparámetros completos (rango, alpha, módulos objetivo, scheduler) y permite reproducir el flujo en un modelo de 2B parámetros con recursos modestos.

## Benchmarks y rendimiento

Los resultados publicados en la model card, con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens e intervalos de Wilson al 95 %:

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7544 [0,730, 0,777] | 1319 | 0,7908 | −3,64 |
| min | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,3639 [0,338, 0,390] | 1319 | 0,2775 | +8,64 |
| min (pro1) | Nativo sobre la reinstanciacion pro1 | 0,3336 [0,309, 0,359] | 1319 | 0,2418 | +9,17 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el recuento de parámetros no está verificado y el repo ocupa 3,9 GB en safetensors (lo que da una cota inferior del espacio en disco, no de VRAM).
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; por el tamaño del repo (3,9 GB) y el modelo base de 2B parámetros, es plausible en GPUs de 8-16 GB en cuantización, pero no hay datos verificados.
- Opciones de despliegue: librería `transformers` declarada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1`) | No verificado (base 2B) | No disponible | MIT (model card) | Ajuste LoRA RFT-SFT sobre Qwen3.5-2B para `min`; 61 descargas, 0 likes |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | No disponible | Modelo base sin ajuste; referencia de las evaluaciones (0,2775 en `min`, 0,7908 en `en`) |
| Otras variantes de la serie `s01b_language_medium` | No disponible | No disponible | No disponible | No se detallan en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría (ajuste de modelos de 2B a lenguas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Regresión en inglés: −3,64 puntos en GSM8K-en respecto al base, con intervalos de Wilson que no se solapan claramente con el base (0,730-0,777 frente a 0,7908).
- Cobertura de datos baja: 427 filas y cobertura 0,427; el ajuste puede no generalizar fuera de la distribución de GSM8K-min.
- Precisión absoluta modesta en `min`: 0,3639, lejos de utilidad práctica para producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo `min` está declarado; el soporte multilingüe más allá de inglés y minangkabau no está documentado.
- Contexto máximo: no disponible; no se puede planificar despliegue con ventanas largas sin verificar la configuración del modelo base.
- Recuento de parámetros sin verificar: no se debe inferir tamaño de pesos ni VRAM a partir del campo de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación pro1: https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
