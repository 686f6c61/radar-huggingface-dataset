# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste por preferencias nativo (serie `s01c_language_medium`, semilla 77). El modelo está especializado en razonamiento aritmético de tipo GSM8K en lengua banjar (`bjn`), un idioma de Indonesia con pocos recursos, y se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-bjn-rft`.

El problema que aborda es la mejora del rendimiento en un idioma de bajos recursos sin degradar en exceso el rendimiento en inglés. Según la evaluación del autor, el checkpoint mejora la precisión en banjar en +10,01 puntos porcentuales respecto al modelo base (0,4450 frente a 0,3450), con una regresión de -1,67 puntos en inglés (0,7741 frente a 0,7908). Es relevante como ejemplo reproducible de adaptación lingüística de bajo coste mediante LoRA sobre un modelo de 2B de parámetros, con datos, hiperparámetros y métricas documentados de forma transparente.

Se trata de un adaptador LoRA de investigación, no de un modelo de producción: el propio autor advierte de que el idioma de entrenamiento `bjn` es provisional y que el identificador de idioma (LID) queda por debajo del umbral de 0,90.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés evaluado como comprobación de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Dataset de entrenamiento | `sanggusti/gsm8k-bjn-rft` (revisión `790e4430`, 529 filas) |
| Tamano del repo | 3,9 GB |
| Semilla | 77 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05` y módulos objetivo que incluyen las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de proyecciones internas del bloque (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`). El entrenamiento usa `batch_size=4`, tasa de aprendizaje 0,0002 con scheduler coseno (`scheduler_num_cycles=0,5`), `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0` y 3 épocas, con `train_on_inputs=True`.

El método es RFT-SFT (Rejection Fine-Tuning seguido de SFT) sobre el dataset `sanggusti/gsm8k-bjn-rft`, con 529 filas y una cobertura de 0,529. La evaluación se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las filas indicadas.

## Capacidades

- Generación de texto conversacional en formato de chat (tag `conversational`).
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, especialmente en banjar.
- Capacidad multilingüe limitada: entrenado en `bjn` y evaluado también en inglés para medir olvido.
- Ajuste por preferencias y SFT documentado, con hiperparámetros reproducibles.
- Compatible con endpoints (`endpoints_compatible`) y con la librería `transformers`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en adaptación de modelos a idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar el equilibrio entre mejora en banjar y olvido en inglés, con métricas y semilla documentadas.
- Evaluación comparativa de métodos de ajuste (RFT-SFT frente a otras variantes): al pertenecer a una serie con configuraciones y revisiones fijadas, permite comparar condiciones experimentales de forma controlada.
- Generación de respuestas matemáticas en banjar para entornos educativos locales: el modelo puede resolver problemas aritméticos de primaria en ese idioma, con la advertencia de que el idioma de entrenamiento es provisional.
- Prototipado de asistentes conversacionales en banjar: el formato conversacional y la licencia MIT permiten integrarlo en pruebas de concepto de atención al cliente o tutoría en esa lengua.
- Base para ajustes posteriores: al ser un adaptador LoRA de bajo coste, puede servir como punto de partida para experimentos adicionales de SFT o DPO en la misma serie.
- Análisis de regresión lingüística: útil para medir cuánto olvido en inglés introduce el ajuste en banjar, con datos de evaluación públicos y revisiones fijadas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluación coinciden) | 0,4450 [0,418, 0,472] | 1319 | 0,3450 | +10,01 |
| bjn (pro1) | nativo sobre la reinstanciación pro1 | 0,4132 [0,387, 0,440] | 1319 | 0,3161 | +9,70 |
| en | regresión en inglés (comprobación de olvido) | 0,7741 [0,751, 0,796] | 1319 | 0,7908 | -1,67 |

Los datos de evaluación proceden de `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-bjn-pro1@7133d325` y `sanggusti/gsm8k-en@7b1298ef`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible (base 2B) | No disponible | bjn 0,4450; en 0,7741 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | No disponible | bjn 0,3450; en 0,7908 | No disponible | Hugging Face |
| Otras variantes de la serie s01c_language_medium | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el identificador de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`).
- Regresión documentada en inglés de -1,67 puntos porcentuales respecto al modelo base, lo que indica cierto olvido.
- Es un checkpoint de investigación, no un modelo de producción; no se documentan garantías de robustez ni de seguridad.
- Riesgo de alucinación no evaluado en la información disponible.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de lo indicado.
- La licencia MIT permite uso comercial, pero el estado provisional del idioma de entrenamiento desaconseja su uso en producción sin validación adicional.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
