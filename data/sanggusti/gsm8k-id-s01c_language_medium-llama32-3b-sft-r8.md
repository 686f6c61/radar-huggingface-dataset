# sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino (SFT con LoRA) derivado del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo denominado `s01c_language_medium`. El modelo está especializado en razonamiento aritmético en indonesio (`id`) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, una adaptación al indonesio del benchmark GSM8K de problemas matemáticos de primaria.

El entrenamiento se realizó con LoRA (r=16, alpha=32, todos los módulos lineales) sobre 807 filas del dataset, durante 3 épocas, con un learning rate de 2e-4 y scheduler coseno. Se trata de un artefacto de investigación orientado a lenguas de bajos recursos, no de un modelo de propósito general: su utilidad está acotada al dominio matemático en indonesio y a la reproducibilidad del estudio.

Su relevancia radica en que documenta de forma transparente hiperparámetros, revisión exacta del dataset y métricas de evaluación con intervalos de confianza de Wilson, lo que facilita la comparación con otras configuraciones de la misma serie. El checkpoint alcanza una precisión de 0,6550 (IC 95%: 0,629–0,680, n=1319) con el scorer `numeric_match_locale` a temperatura 0,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste LoRA sobre el modelo base |
| Parametros totales | No disponible de forma verificable (el recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; capacidades multilingües heredadas del modelo base no documentadas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplicó un ajuste fino supervisado (SFT) mediante LoRA con rango 16, alpha 32 y dropout 0,05, dirigido a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usó `train_on_inputs=True`, batch size 4, 3 épocas, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, weight decay 0,0 y max_grad_norm 1,0, con semilla 88.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y una cobertura de 0,807. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT) dentro de un estudio de ajuste de preferencias nativo. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del RFT implícito en el nombre del método.

## Capacidades

- Generación de texto conversacional en indonesio, heredada del ajuste sobre `Llama-3.2-3B-Instruct`.
- Razonamiento aritmético y resolución de problemas matemáticos de primaria (estilo GSM8K) en indonesio.
- Modo conversacional (etiqueta `conversational` en los tags del repo).
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Capacidades de tool calling, function calling, agentes, visión, audio o modo de razonamiento explícito: no documentadas en la información proporcionada.
- Capacidades multilingües más allá del indonesio: no documentadas; dependen del modelo base y no se han evaluado en esta ficha.

## Casos de uso

- Evaluación reproducible de métodos de ajuste de preferencias: el checkpoint sirve como punto de comparación dentro de la serie `s01c_language_medium`, con hiperparámetros y revisión de dataset fijados, para medir el efecto de distintas configuraciones de RFT-SFT sobre el mismo benchmark.
- Investigación en lenguas de bajos recursos: permite estudiar cómo se transfiere el razonamiento matemático de un modelo base entrenado principalmente en inglés a un dominio en indonesio con solo 807 ejemplos de ajuste.
- Tutoría matemática en indonesio para problemas de primaria: el modelo puede resolver problemas aritméticos paso a paso en ese idioma, aunque con una precisión del 65,5% que exige supervisión humana.
- Generación de datos sintéticos de razonamiento matemático en indonesio: útil para ampliar datasets de entrenamiento en ese idioma, filtrando las salidas por verificación numérica.
- Prototipado de pipelines de evaluación con `numeric_match_locale`: el checkpoint y su scorer asociado permiten montar pruebas automatizadas de exactitud numérica en contexto localizado.
- Base para experimentos de destilación o ajuste adicional: al ser un adaptador LoRA sobre un modelo de 3B, es ligero de reentrenar y sirve como punto de partida para otros dominios o idiomas de la misma familia.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| id | native, contrast base | 0,6550 [0,629, 0,680] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-id@4123fdb5` |

Scorer `numeric_match_locale` (primario), temperatura de decodificación 0,0, máximo 2048 tokens. Los intervalos son de Wilson al 95%. No hay referencia del modelo base disponible en la matriz de evaluación (las evaluaciones de desarrollo quedaron fuera de la matriz). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K en inglés, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificable. El recuento de parámetros del repo no está verificado y la ficha no infiere tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no determinada; depende del tamaño real de los pesos y de la cuantización elegida, datos no documentados.
- Opciones de despliegue: `transformers`, `text-generation-inference` y endpoints compatibles (según los tags del repo). No se documentan soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8` | no verificado (base 3B) | no disponible | 0,6550 en `gsm8k-id` (n=1319) | MIT | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (modelo base) | 3B (según nomenclatura del base) | no disponible en esta ficha | no disponible | licencia de Llama 3.2 (no MIT) | Hugging Face |
| Otras configuraciones de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada; la comparativa se limita al modelo base y a la propia serie del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que es un "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precisión limitada: 0,6550 en `gsm8k-id` implica que aproximadamente un tercio de los problemas evaluados no se resuelven correctamente; no es apto para uso sin verificación en contextos educativos o de producción.
- Dominio acotado: el ajuste se realizó sobre 807 filas de problemas matemáticos en indonesio; el rendimiento fuera de ese dominio o idioma no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; en tareas matemáticas el scorer numérico mitiga parcialmente el problema, pero no lo elimina.
- Sesgos: no documentados en la información proporcionada.
- Licencia MIT en el checkpoint, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama 3.2; el uso comercial debe verificar el cumplimiento de ambas.
- Compatibilidad de formatos: solo se documenta `safetensors` con `transformers`; no hay pesos GGUF ni cuantizaciones publicadas.
- Idiomas: aunque el tag de idioma es `id`, no se documenta el comportamiento en otros idiomas ni la retención de capacidades del modelo base tras el ajuste LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Repositorio del estudio, informes y ledger de experimentos: no disponibles como enlaces en la información proporcionada (la model card menciona `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` sección 3, sin URL).
