# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti. Forma parte de un estudio de ajuste por preferencias nativas (denominado `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el javanés (`jv`). El modelo se entrena con el método RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`, derivado de GSM8K traducido al javanés.

El interés del checkpoint es metodológico y de investigación: evalúa si técnicas de ajuste fino con LoRA y datos de preferencia/rechazo permiten mejorar el razonamiento aritmético en una lengua de bajos recursos con un modelo de 3.000 millones de parámetros. La evaluación publicada reporta una precisión de 0,3404 (intervalo de Wilson al 95 %: [0,315, 0,366]) sobre 1.319 ejemplos del conjunto `sanggusti/gsm8k-jv`, con decodificación determinista (temperatura 0,0) y un máximo de 2.048 tokens. No se proporcionan métricas del modelo base en la misma partición, por lo que no es posible calcular la mejora (delta) respecto al punto de partida.

Se trata de un artefacto de investigación con 116 descargas y sin likes en el momento de la consulta, empaquetado en formato `safetensors` y compatible con la librería `transformers`. El tamaño del repositorio es de 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) con adaptadores LoRA fusionados o entrenados sobre todas las capas lineales |
| Parametros totales | 3B (modelo base Llama-3.2-3B-Instruct); el recuento exacto del checkpoint no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta hasta 128K tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible (formato safetensors en precisión original; no se mencionan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe pero no se detalla en la ficha |
| Licencia | MIT (según la model card); el modelo base Llama-3.2 tiene su propia licencia de uso |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 6,5 GB |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (revisión `a3b0e16186670095c6ac4dccea555bd194ee2491`), 395 filas, cobertura 0,395 |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Semilla | 66 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros con atención por ventanas deslizantes y RoPE, preentrenado y ajustado con instrucciones por Meta. Sobre esta base se aplica un ajuste fino supervisado con LoRA (RFT-SFT) entrenando todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango 16, alpha 32 y dropout 0,05. El entrenamiento usa 3 épocas, tasa de aprendizaje 2e-4 con scheduler coseno, warmup del 3 %, `max_grad_norm` de 1,0, `weight_decay` de 0,0, batch size 4 y `train_on_inputs=True`.

El conjunto de datos `sanggusti/gsm8k-jv-rft` contiene 395 filas con cobertura 0,395, lo que sugiere un subconjunto parcial del corpus GSM8K en javanés. El método RFT (Rejection Fine-Tuning) implica generar múltiples respuestas candidatas, filtrar las correctas según una señal de recompensa y entrenar sobre ellas, lo que combina generación de datos sintéticos con supervisión. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en javanés, orientada a la resolución de problemas matemáticos de tipo GSM8K (razonamiento aritmético paso a paso).
- Razonamiento matemático de varios pasos, heredado del ajuste sobre GSM8K traducido.
- Capacidad multilingüe residual del modelo base Llama-3.2-3B-Instruct (no evaluada específicamente en la ficha).
- Instrucciones en formato chat, ya que el modelo base es una variante `-Instruct`.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de pensamiento (thinking) en la información proporcionada.
- No se documenta soporte de multi-step reasoning fuera del propio razonamiento matemático de GSM8K.

## Casos de uso

- Investigación en procesamiento de lenguas de bajos recursos: el checkpoint sirve como punto de comparación para estudiar el efecto de RFT-SFT con LoRA sobre el razonamiento aritmético en javanés, dado que el estudio documenta configuraciones (`s01c_language_medium`) y semillas reproducibles.
- Evaluación de técnicas de ajuste por preferencias: permite replicar experimentos de RFT con un modelo de 3B y un dataset pequeño (395 filas), útil para validar metodologías antes de escalar a modelos mayores.
- Generación de respuestas matemáticas en javanés: puede emplearse para producir soluciones paso a paso a problemas de aritmética elemental en contextos educativos locales, aunque con la precisión limitada reportada (0,3404).
- Base para ajuste adicional: al ser un checkpoint LoRA sobre Llama-3.2-3B-Instruct, puede continuarse el ajuste con datos adicionales de javanés o de otras tareas sin partir del modelo base.
- Benchmarking comparativo de modelos pequeños multilingües: útil como referencia en tablas comparativas de modelos de 3B en lenguas indonesias, junto con otros checkpoints de la misma serie.
- Prototipado de asistentes educativos en javanés: para experimentar con tutores de matemáticas de bajo coste computacional, siempre que se valide la tasa de acierto en el dominio objetivo.
- Estudio de transferencia lingüística: analizar cómo un modelo preentrenado mayoritariamente en inglés transfiere capacidades aritméticas al javanés tras un ajuste fino con pocos datos.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3404 [0,315, 0,366] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer utilizado es `numeric_match_locale` (métrica primaria), con temperatura de decodificación 0,0 y máximo de 2.048 tokens. Los intervalos son de Wilson al 95 %. No se publican los valores del modelo base en la misma partición, por lo que el delta no está disponible. No hay resultados de MMLU, HumanEval, GSM8K en inglés ni otros benchmarks en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la ficha. Como referencia orientativa para un modelo de 3B en `safetensors` (no confirmado por el autor): aproximadamente 6-7 GB en fp16 y 3-4 GB en cuantización de 4 bits. Estas cifras son estimaciones generales y no proceden de la información proporcionada.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base (3B), cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 en fp16, y en GPUs de datacenter como A100 o H100 con holgura, pero no se confirma en la ficha.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más en cuantización de 4 bits, aunque no está verificado por el autor.
- Opciones de despliegue: la ficha indica `transformers` como librería. No se documentan vLLM, llama.cpp, Ollama ni TGI, aunque al ser un checkpoint compatible con transformers y safetensors, sería convertible a GGUF mediante herramientas estándar (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6 | 3B (base) | No disponible | 0,3404 en gsm8k-jv (n=1319) | MIT (modelo base con su propia licencia) | Hugging Face, 116 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (según Meta) | No disponible en la ficha | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

No se dispone de datos comparativos de otros modelos ajustados al javanés en la información proporcionada. La comparación con el modelo base no puede cuantificarse porque el delta figura como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Precisión limitada: 0,3404 en el conjunto de evaluación de GSM8K en javanés, lo que implica que aproximadamente dos de cada tres problemas no se resuelven correctamente.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Llama-3.2-3B-Instruct, hereda los sesgos del modelo base, no evaluados en la ficha.
- Riesgo de alucinación: no cuantificado; en tareas matemáticas el modo de fallo principal es el error de cálculo o de razonamiento, no necesariamente la invención de hechos.
- Limitaciones de contexto e idioma: el entrenamiento se limita al javanés y a un dataset de 395 filas con cobertura 0,395, lo que restringe la generalización a otros dominios o variantes dialectales.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama-3.2-3B-Instruct está sujeto a la Llama 3.2 Community License, cuyos términos pueden prevalecer para uso comercial; conviene revisar ambas licencias antes de desplegar.
- Caveat para producción: no se documentan pruebas de robustez, seguridad, ni evaluación en dominios distintos de GSM8K; el checkpoint no incluye información sobre cuantizaciones ni despliegue optimizado.
- El recuento de parámetros no está verificado y el tamaño del repositorio (6,5 GB) no debe interpretarse como tamaño de pesos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r6
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
