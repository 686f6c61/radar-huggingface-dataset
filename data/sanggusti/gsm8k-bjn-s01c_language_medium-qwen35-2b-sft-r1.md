# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas sobre el conjunto `sanggusti/gsm8k-bjn-rft`. El modelo está especializado en razonamiento aritmético en bjn (banjar, una lengua de Indonesia de bajos recursos) y se entrena con el método RFT-SFT (LoRA) sobre 529 filas del dataset citado.

El objetivo del checkpoint es medir cuánto puede mejorar el rendimiento en una lengua de bajos recursos partiendo de un modelo base multilingüe pequeño y ajustándolo con datos de preferencias y SFT. Según la evaluación del autor, el modelo obtiene un 43,21 % de precisión en el split nativo de `gsm8k-bjn` (frente al 34,50 % del base, +8,72 puntos) y un 40,49 % en la re-instanciación `pro1` (+8,87 puntos), a costa de una caída de 3,56 puntos en inglés (75,51 % frente a 79,08 %).

Es relevante para investigadores interesados en adaptación de modelos pequeños a lenguas de bajos recursos, en metodologías RFT/DPO con LoRA y en el análisis del compromiso entre especialización lingüística y olvido catastrófico. El repo ocupa 3,9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, `qwen3_5_text`), con adaptadores LoRA sobre el base |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | bjn (banjar) como idioma de entrenamiento; el base Qwen3.5-2B es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 de aproximadamente 2 000 millones de parámetros, y aplica un ajuste fino con LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `down_proj`, `gate_proj` y los módulos de entrada `in_proj_*`). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0,03`, `weight_decay=0,0`, `max_grad_norm=1,0` y 3 épocas, con `train_on_inputs=True`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-bjn-rft` (revisión `790e44303f8a5037b866f7778e9dc1cc19cb59fa`), con 529 filas y una cobertura de 0,529. El método se denomina RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio más amplio de "native preference tuning" identificado como `s01c_language_medium` y semilla 11. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto conversacional en bjn y en los idiomas del modelo base.
- Razonamiento aritmético y resolución de problemas de matemáticas de tipo GSM8K, con especialización en el dominio bjn.
- Ajuste fino con preferencias (RFT-SFT) orientado a mejorar la precisión numérica en tareas de razonamiento.
- Capacidad multilingüe heredada de Qwen3.5-2B (el entrenamiento específico se centra en bjn).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en adaptación a lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible (semilla 11, hiperparámetros documentados) para estudiar cómo el RFT-SFT con LoRA mejora el rendimiento en bjn sin reentrenar el modelo base completo.
- Evaluación de olvido catastrófico: el autor reporta una caída de 3,56 puntos en inglés, por lo que el modelo es útil como caso de estudio para medir el compromiso entre especialización y retención de capacidades generales.
- Generación de respuestas matemáticas en bjn para aplicaciones educativas locales: el modelo puede resolver problemas aritméticos de primaria en banjar, con una precisión del 43,21 % en el split nativo, adecuada para prototipos de tutores educativos.
- Comparación de métodos de ajuste: al estar etiquetado como `s01c_language_medium` dentro de una serie, permite comparar RFT-SFT frente a otras configuraciones del mismo estudio sobre el mismo dataset y base.
- Pipeline de evaluación de modelos pequeños: el checkpoint se puede cargar con `transformers` y evaluar con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens máximos, integrándose en benchmarks reproducibles.
- Prototipado de asistentes conversacionales en bjn: aunque la precisión es moderada, el modelo puede usarse en demos de chat en banjar con `transformers` y endpoints compatibles, siempre que se documente la limitación del idioma provisional.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede continuar el ajuste con datos adicionales en bjn o en otras lenguas de Indonesia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (scorer `numeric_match_locale`, temperatura 0,0, máx. 2048 tokens, intervalos Wilson 95 %):

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | nativo (idioma de entrenamiento y evaluación coinciden) | 0,4321 [0,406; 0,459] | 1319 | 0,3450 | +8,72 |
| bjn (pro1) | nativo en la re-instanciación pro1 | 0,4049 [0,379; 0,432] | 1319 | 0,3161 | +8,87 |
| en | regresión en inglés (control de olvido) | 0,7551 [0,731; 0,778] | 1319 | 0,7908 | -3,56 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 3,9 GB en safetensors y el recuento de parámetros no está verificado, por lo que no se debe inferir el tamaño de pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible de forma verificada (depende del tamaño real de los pesos, no confirmado).
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento bjn (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | No disponible (base ~2B) | No disponible | 0,4321 (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,3450 (nativo) | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que el pool fue excluido (`pool_exclude`) y que la detección de idioma (LID) está por debajo del umbral de 0,90.
- Riesgo de olvido catastrófico: la evaluación en inglés muestra una caída de 3,56 puntos respecto al base (75,51 % frente a 79,08 %).
- Precisión moderada incluso en el dominio objetivo (43,21 % en bjn nativo), insuficiente para uso en producción sin validación adicional.
- Riesgo de alucinación en razonamiento aritmético: no se documentan mecanismos de verificación de resultados numéricos.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- El recuento de parámetros del repo no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumir su disponibilidad.
- Contexto máximo no documentado; no asumir ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación bjn pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
