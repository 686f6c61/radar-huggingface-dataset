# sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de ajuste fino derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo (denominado `s01a_language_medium`). El modelo aplica RFT-SFT con LoRA sobre el modelo base para mejorar el rendimiento en razonamiento aritmetico en javanes (`jv`), un idioma de bajos recursos, utilizando el conjunto de datos `sanggusti/gsm8k-jv-rft` (395 filas).

Se trata de un checkpoint de desarrollo (pilot/smoke run) con 52 descargas y sin likes, orientado a investigacion sobre ajuste de preferencias en lenguas indonesias de bajos recursos. El modelo usa la arquitectura `qwen3_5_text` y se distribuye en formato `safetensors` con un tamano de repositorio de 3,9 GB. No cuenta con model card completa en terminos de especificaciones de inferencia, licencia declarada en los metadatos de Hugging Face ni idiomas oficialmente soportados fuera del ambito de entrenamiento.

La relevancia de este checkpoint es metodologica: documenta un flujo reproducible de RFT-SFT con LoRA sobre un modelo de 2B para evaluar si el ajuste en javanes mejora la precision aritmetica en ese idioma sin degradar el rendimiento en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de Hugging Face) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; ingles (`en`) evaluado; no se declaran otros |
| Licencia | MIT (segun frontmatter de la model card); no disponible en los metadatos de la ficha de Hugging Face |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) usando LoRA. Los hiperparametros registrados son: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, modulos objetivo `all-linear` (incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), `batch_size=4`, `learning_rate=2e-4`, `n_epochs=3`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-jv-rft` en la revision `a3b0e16186670095c6ac4dccea555bd194ee2491`, con 395 filas y una cobertura declarada de 0.395. La semilla utilizada es 11. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las filas indicadas. La model card no describe innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en javanes (`jv`) e ingles (`en`), con enfasis en resolucion de problemas aritmeticos tipo GSM8K.
- Razonamiento numerico y matematico de nivel escolar, evaluado con el scorer `numeric_match_locale` (coincidencia numerica con normalizacion locale).
- Ajuste por preferencias (RFT) orientado a mejorar la calidad de las respuestas frente al modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada a los idiomas declarados (`jv` como idioma de entrenamiento, `en` evaluado); no se declaran otros idiomas.

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar RFT-SFT con LoRA frente al modelo base `Qwen/Qwen3.5-2B` en tareas aritmeticas en javanes.
- Evaluacion de transferencia entre idiomas: permite medir si el ajuste en javanes degrada o mantiene el rendimiento en ingles (0,7657 de precision en el split de desarrollo en `en`), util para estudiar interferencia linguistica.
- Generacion de respuestas aritmeticas en javanes para prototipos educativos: el modelo puede resolver problemas de matematicas escolares en javanes con una precision del 30,02 % en el split de desarrollo, adecuado para experimentos de tutoria automatica en fase temprana.
- Banco de pruebas para pipelines de evaluacion: el scorer `numeric_match_locale` y las exportaciones de evaluacion (`logs/<series>/<benchmark>/<lang>/<condition>/`) permiten integrar el checkpoint en harness de evaluacion reproducibles.
- Punto de partida para ajuste adicional (continuar SFT/LoRA) sobre el mismo dataset o ampliarlo con mas filas, dado que el checkpoint es un pilot/smoke run con hiperparametros documentados.
- Analisis de calibracion y fiabilidad de modelos pequenos (2B) en tareas de razonamiento: util para estudiar tasas de acierto y alucinacion en un dominio acotado como GSM8K en javanes.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a evaluacion con `numeric_match_locale`, temperatura de decodificacion 0.0 y `max_tokens=2048`. Los intervalos son Wilson al 95 %. La referencia base no esta disponible (`?`).

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0.3002 [0.276, 0.326] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| en | dev eval (fuera de la matriz) | 0.7657 [0.742, 0.788] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (3,9 GB), que puede incluir pesos en precision completa o artefactos de entrenamiento.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; no se dispone de datos de cuantizacion ni de pesos GGUF publicados.
- Opciones de despliegue: el modelo usa la libreria `transformers` y el pipeline `text-generation`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1` | no disponible (base Qwen3.5-2B) | no disponible | jv 0.3002, en 0.7657 (dev eval, n=1319) | MIT (model card) | Hugging Face, 52 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | referencia no publicada en esta ficha | no disponible | Hugging Face |
| Alternativas de 2B en javanes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia directa es el modelo base `Qwen/Qwen3.5-2B`, cuyos resultados en el mismo split no estan registrados en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparametros mas alla del nombre de la ejecucion no estan registrados en el repositorio, lo que limita la reproducibilidad completa.
- Precision baja en javanes (0.3002) frente a ingles (0.7657), lo que sugiere una brecha de rendimiento entre idiomas que debe considerarse en cualquier uso en produccion.
- Riesgo de alucinacion: no se han publicado analisis de fiabilidad ni de tasas de error fuera del scorer `numeric_match_locale`.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; los idiomas declarados se limitan a `jv` (entrenamiento) y `en` (evaluacion).
- Restricciones de licencia: la model card declara MIT, pero los metadatos de la ficha de Hugging Face no indican licencia; conviene verificar antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- No se documentan soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-rft-s01a-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion (javanes): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
