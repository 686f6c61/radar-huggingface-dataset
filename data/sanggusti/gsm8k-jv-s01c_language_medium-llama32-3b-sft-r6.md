# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino (LoRA + SFT) publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de *native preference tuning* (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el javanés (`jv`), y se ha entrenado sobre el conjunto `sanggusti/gsm8k-jv-rft` (395 filas), una adaptación al javanés del benchmark GSM8K de problemas aritméticos.

El modelo resuelve un problema concreto: mejorar el razonamiento matemático en javanés de un modelo de 3B parámetros que, de serie, está optimizado para inglés. Es relevante porque demuestra que el ajuste fino con LoRA sobre un dataset pequeño y específico de idioma puede producir mejoras medibles en tareas numéricas en lenguas de bajos recursos, con un coste de entrenamiento bajo.

Se trata de un artefacto de investigación, no de un modelo listo para producción: la model card lo etiqueta explícitamente como *research artifact* y no publica comparativa frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado con LoRA |
| Parametros totales | No disponible (el modelo base es de 3B; el recuento del adaptador no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe según Llama 3.2, aunque no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. Sobre él se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) en todos los módulos lineales (`k_proj`, `down_proj`, `q_proj`, `up_proj`, `v_proj`, `o_proj`, `gate_proj`), con `train_on_inputs=True`.

El entrenamiento usa SFT con preferencias nativas (RFT-SFT) sobre `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`, 395 filas, cobertura 0.395). Hiperparámetros: `batch_size=4`, `learning_rate=0.0002`, 3 épocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0`, semilla 66. No se documenta número de tokens de entrenamiento ni composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en javanés, heredada del ajuste sobre el modelo instruct.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K en javanés (objetivo principal del ajuste).
- Soporte de conversaciones multi-turno (formato *conversational* según los tags).
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto, razonamiento básico e instrucciones generales, aunque no se evalúan en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: sirve como punto de comparación en estudios sobre ajuste fino de modelos pequeños para javanés, gracias a su configuración reproducible (semilla, hiperparámetros y revisión del dataset documentados).
- Resolución de problemas matemáticos en javanés: el modelo está ajustado específicamente para responder preguntas aritméticas de GSM8K en este idioma, con una precisión medida del 34,04 % sobre 1319 ejemplos.
- Generación de material educativo en javanés: puede usarse para producir explicaciones paso a paso de problemas numéricos en contextos de docencia o divulgación, siempre con revisión humana.
- Experimentos de ablación sobre preferencias nativas: al pertenecer a una serie (`s01c_language_medium`) con múltiples configuraciones, permite comparar métodos de ajuste (RFT-SFT frente a otras variantes) sobre el mismo modelo base.
- Prototipado de asistentes conversacionales en javanés: su formato conversacional permite integrarlo en demos de chat para validar calidad lingüística antes de escalar a modelos mayores.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct, puede servir como punto de partida para nuevos ajustes en tareas relacionadas con javanés o matemáticas.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0.3404 [0.315, 0.366] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0.0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. No hay referencia del modelo base en la matriz de evaluación, por lo que no se puede calcular la mejora neta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 6,5 GB, pero no se detalla el desglose entre pesos base y adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (el modelo base es de 3B, lo que sugiere que podría caber en GPUs de consumo con cuantización, pero no se documenta).
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags `text-generation-inference` y `endpoints_compatible`). No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en javanés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6 | 3B (base) + LoRA | No disponible | 0.3404 en GSM8K-jv (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible | No evaluado en la información | Llama 3.2 Community License | Hugging Face |
| Otros modelos de 3B ajustados a javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como *research artifact* y remite a los informes del estudio para conocer su alcance.
- Sin referencia del modelo base: no se publica el rendimiento de `Llama-3.2-3B-Instruct` en el mismo benchmark, por lo que no se puede confirmar la mejora neta del ajuste.
- Riesgo de alucinación: como cualquier modelo de 3B parámetros, puede generar respuestas plausibles pero incorrectas en problemas matemáticos; la precisión medida (34,04 %) indica un margen de error elevado.
- Cobertura limitada del entrenamiento: solo 395 filas del dataset `gsm8k-jv-rft` (cobertura 0.395), lo que restringe la generalización a dominios distintos de GSM8K.
- Idioma: el ajuste se centra en javanés; el comportamiento en otros idiomas no está evaluado en esta ficha.
- Licencia: MIT para el checkpoint, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License), cuyos términos pueden aplicar al uso derivado.
- Uso en producción: no recomendado sin validación adicional; no se documentan cuantizaciones, latencias ni pruebas de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
