# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r3` es un checkpoint de ajuste fino (LoRA SFT tras RFT) publicado por el usuario `sanggusti` sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el razonamiento aritmético en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`.

El modelo resuelve el problema de la baja competencia en tareas de matemáticas de nivel escolar en indonesio en modelos pequeños: con solo 3B parámetros, se buscaba una mejora mediante SFT con LoRA (r=16, alpha=32) sobre 807 filas del dataset, con 3 épocas y un LR de 2e-4. El checkpoint reporta una precisión de 0.6755 (IC 95% de Wilson: 0.650-0.700, n=1319) en la evaluación `id` con el scorer `numeric_match_locale`, temperatura 0.0 y 2048 tokens máximos.

Es relevante como artefacto de investigación reproducible (semilla 33, revisiones de dataset fijadas, ledger de experimentos), no como modelo de producción. La licencia MIT y el formato safetensors lo hacen sencillo de cargar con `transformers`, pero no hay benchmarks comparativos con el modelo base ni con alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct como base) |
| Parametros totales | no disponible (el modelo base Llama-3.2-3B-Instruct tiene ~3.2B; no verificado en este repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B soporta 128k, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | indonesio (`id`) segun la model card; no se declaran otros |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros con atención causal estándar. Sobre él se aplica un ajuste fino con LoRA (r=16, alpha=32, dropout 0.05) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `train_on_inputs=True`. El entrenamiento usa 807 filas del dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), batch size 4, learning rate 2e-4 con scheduler coseno (0.5 ciclos, warmup 0.03), 3 épocas, weight decay 0.0 y max_grad_norm 1.0.

El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de SFT) con LoRA, dentro de un estudio de "native preference tuning". No se documenta número total de tokens de entrenamiento, composición detallada del dataset ni si hubo DPO/RLHF posterior. La evaluación usa decodificación greedy (temperatura 0.0) con 2048 tokens máximos y el scorer `numeric_match_locale`.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del base Instruct.
- Razonamiento aritmético de nivel escolar (GSM8K) en indonesio, objetivo principal del ajuste.
- Capacidad multilingüe limitada: la model card solo declara `id`; el base Llama 3.2 3B soporta varios idiomas, pero no se valida aquí.
- Soporte de tool calling / function calling: no documentado en la información disponible (el base Instruct lo soporta parcialmente, pero no se confirma tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "thinking": no disponible.
- Visión, audio: no disponibles (el base es solo texto).

## Casos de uso

- Evaluación de investigación sobre RFT-SFT en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, dataset fijado) para medir el efecto de LoRA SFT sobre un base Instruct en indonesio.
- Resolución de problemas aritméticos escolares en indonesio: el modelo puede responder preguntas de tipo GSM8K en ese idioma con una precisión reportada del 67.55% en el conjunto de evaluación, útil para prototipos educativos.
- Generación de datos sintéticos en indonesio: puede usarse para producir borradores de soluciones matemáticas que luego se filtran, aprovechando su ajuste específico en ese dominio.
- Fine-tuning posterior como punto de partida: al ser un adaptador LoRA sobre Llama 3.2 3B Instruct, se puede continuar el ajuste con datasets adicionales en indonesio o mezclar con otros idiomas.
- Experimentos de ablación de hiperparámetros: la configuración detallada (r, alpha, LR, scheduler) permite reproducir y variar el ajuste en estudios comparativos.
- Despliegue de bajo coste en entornos con GPU modesta: al ser un modelo de 3B en safetensors, cabe en GPUs de consumo para inferencia de texto en indonesio (ver sección de hardware).

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Dataset de eval |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0.6755 [0.650, 0.700] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |

Scorer: `numeric_match_locale`, temperatura 0.0, max tokens 2048. Intervalos de confianza de Wilson al 95%. No hay referencia del modelo base disponible en la matriz de evaluación ("No base reference available (dev evals outside the matrix)").

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa para un modelo de 3B en safetensors: ~6-7 GB en fp16/bf16, ~4 GB en int8 y ~2-3 GB en cuantización de 4 bits (estimación general, no verificada en este repo).
- GPU recomendadas: no especificadas por el autor. Para un 3B en fp16, una RTX 3090/4090 (24 GB) o A10G/A100 son suficientes; en cuantización 4 bits cabe en GPUs de 8 GB como RTX 3060/4060.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superior en fp16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp/Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-id-...-llama32-3b-sft-r3`) | ~3B (base) | no disponible | 0.6755 en `gsm8k-id` (n=1319) | MIT | Hugging Face, safetensors |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | ~3.2B | 128k (segun documentacion del base) | no evaluado en la matriz del estudio | Llama 3.2 Community License | Hugging Face |
| Otros modelos de 3B ajustados a indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara ("Research artifact; see the study reports for scope"); no está validado para producción.
- Sin referencia del modelo base en la evaluación: el delta frente a Llama 3.2 3B Instruct no se reporta ("?"), por lo que no se puede confirmar la mejora neta del ajuste.
- Cobertura de idioma limitada: solo se declara indonesio (`id`); el comportamiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; al ser un modelo de 3B, el riesgo es relevante en tareas abiertas.
- Sesgos: no se documentan análisis de sesgos ni de seguridad.
- Restricciones de licencia: el repo se publica con licencia MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License; el uso comercial debe cumplir ambas condiciones.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste; la evaluación usa 2048 tokens máximos.
- Dataset pequeño: 807 filas de entrenamiento y 3 épocas; riesgo de sobreajuste al dominio GSM8K en indonesio.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repo, lo que limita el despliegue en entornos sin `transformers`/TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r3
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Resultado de búsqueda web no relacionado con el modelo (descartado): https://medium.com/id-theory/pureplay-on-chain-games-74169a38484a
