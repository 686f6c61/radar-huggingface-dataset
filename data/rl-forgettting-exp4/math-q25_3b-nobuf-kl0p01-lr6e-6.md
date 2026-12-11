# RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr6e-6

## Resumen

El modelo `math-q25_3b-nobuf-kl0p01-lr6e-6` es un ajuste por aprendizaje por refuerzo del modelo base Qwen2.5-3B, desarrollado por el colectivo de investigacion RL-Forgettting-Exp4. Se trata de un experimento controlado de GRPO (Group Relative Policy Optimization) sobre el dataset de matematicas Polaris-Dataset-53K, cuyo objetivo declarado no es producir un modelo de matematicas de proposito general, sino estudiar el fenomeno del olvido durante el entrenamiento con RL: la evolucion de las capacidades del modelo a lo largo de 4000 pasos de optimizacion.

El repositorio contiene 20 checkpoints independientes (pasos 200 a 4000, cada 200 pasos), cada uno como modelo Hugging Face completo en safetensors bf16. La receta es deliberadamente simple: sin normalizacion de la desviacion estandar de ventajas, sin replay buffer, con un termino KL de coeficiente 0.01 y una tasa de aprendizaje constante de 6e-6. El interes reside en la traza de evaluacion publicada, que muestra como el pass@1 sobre el conjunto de validacion cae desde 0.1551 en el paso 0 hasta 0.0788 en el paso 600, para recuperarse parcialmente despues.

El modelo hereda la arquitectura y el tokenizador de Qwen2.5-3B y no incorpora modificaciones estructurales. Es, por tanto, un artefacto de investigacion mas que un modelo listo para produccion, y su valor esta en los datos de entrenamiento y evaluacion asociados, no en el checkpoint final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B, sin modificaciones estructurales) |
| Parametros totales | 3.090 millones (heredados de Qwen2.5-3B; no confirmado en la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el entrenamiento limita prompt a 1024 tokens y respuesta a 3072 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 safetensors) |
| Idiomas soportados | no disponible (heredados de Qwen2.5-3B, no declarados) |
| Licencia | qwen-research (license: other, license_name: qwen-research) |
| Formato de pesos | safetensors (bf16), con config y tokenizer por checkpoint |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B en la revision `3aab1f1954e9cc14eb9509a215f9e5ca08227a9b`, un transformer decoder-only denso de 3.090 millones de parametros con atencion causal estandar. No se introduce ningun cambio arquitectonico: el ajuste es puramente de pesos mediante RL.

El entrenamiento usa GRPO implementado con verl, sobre el split completo de entrenamiento de Polaris-Dataset-53K (52.309 prompts, revision `296f8e34132e63f4a1d70e0dcc8bddebb43f03e4`), reservando 800 prompts para validacion nativa. La configuracion concreta: sin normalizacion de la desviacion estandar de ventajas, sin replay buffer, termino KL con coeficiente 0.01 usando `low_var_kl` (y sin KL en la recompensa), tasa de aprendizaje del actor constante de 6e-6 sin warmup ni decaimiento, weight decay 0.01, batch de 64 prompts con 8 rollouts por paso, minibatch PPO de 64, temperatura de rollout 1.0 y semilla 1. El entrenamiento se ejecuto en 4 GPU H100 de 80 GB. La ejecucion original cubrio los pasos 200-2000; una extension reanudada desde una copia verificada del estado completo del paso 2000 (modelo, optimizador, RNG y dataloader) prolongo el entrenamiento hasta los 4000 pasos manteniendo la misma receta y tasa de aprendizaje. Los checkpoints con solo shards FSDP se fusionaron con el merger de verl.

## Capacidades

- Generacion de texto y razonamiento matematico: el modelo ha sido ajustado especificamente sobre problemas de matematicas del dataset Polaris, con respuestas que terminan en una respuesta en caja (boxed answer) evaluada por el scorer nativo.
- Razonamiento de multiples pasos: el formato de respuesta permite hasta 3072 tokens nuevos, suficiente para cadenas de razonamiento extendidas.
- Generacion de codigo y matematicas: hereda las capacidades de Qwen2.5-3B, aunque el ajuste RL puede haberlas alterado; no se han publicado evaluaciones de codigo.
- Tool calling y function calling: no disponible en la informacion proporcionada; no se documenta soporte explicito.
- Capacidades de agente y multi-step reasoning: no documentadas; el ajuste se limita a resolucion de problemas matematicos.
- Capacidades multilingues: no declaradas; dependen del modelo base y no se han evaluado.
- Capacidad especial: no hay modo thinking explicito ni vision ni audio; el modelo es texto unicamente.

## Casos de uso

- Estudio del olvido catastrofico en RL: el checkpoint y su traza de evaluacion permiten reproducir y analizar la caida de pass@1 entre los pasos 0 y 600 y la recuperacion posterior, un caso de uso central para investigadores que estudian estabilidad del entrenamiento con GRPO.
- Comparacion de recetas de RL: al ser un punto de una barrido de tasas de aprendizaje (LR sweep) con la misma receta, sirve para contrastar el efecto de LR 6e-6 frente a otros valores sobre el mismo dataset y modelo base.
- Analisis de checkpoints intermedios: los 20 checkpoints permiten estudiar la evolucion de las representaciones y de la distribucion de respuestas paso a paso, sin necesidad de reentrenar.
- Validacion de pipelines de evaluacion: el conjunto de 600 preguntas con 160 muestras y el estimador insesgado de pass@k pueden reutilizarse para validar herramientas de evaluacion de modelos matematicos.
- Reproduccion de experimentos de GRPO con verl: la configuracion completa (batch, KL, longitudes, temperatura) documentada en la model card permite replicar el experimento en 4 H100.
- Fine-tuning posterior sobre matematicas: como punto de partida para experimentos que quieran partir de un modelo ya expuesto a RL sobre Polaris, aunque con la advertencia de que el checkpoint final no supera al base en pass@1.
- Investigacion sobre reanudacion de entrenamiento: la extension reanudada desde el paso 2000 con estado completo (incluido RNG y dataloader) es un caso documentado de continuacion fiable de un run de RL.

## Benchmarks y rendimiento

Evaluacion sobre 600 preguntas retenidas de Polaris, 160 muestras por pregunta, temperatura 0.6, top-p 0.95, hasta 3072 tokens nuevos, scorer nativo de respuesta en caja y estimador insesgado de pass@k. El paso 0 corresponde al modelo base.

| Paso | Origen | pass@1 | pass@8 | pass@64 | pass@128 |
|---:|---|---:|---:|---:|---:|
| 0 | base | 0.1551 | 0.3940 | 0.6434 | 0.7070 |
| 200 | original | 0.1841 | 0.4047 | 0.6266 | 0.6899 |
| 400 | original | 0.1209 | 0.3268 | 0.5223 | 0.5790 |
| 600 | original | 0.0788 | 0.2094 | 0.3667 | 0.4169 |
| 800 | original | 0.1429 | 0.3139 | 0.5159 | 0.5778 |
| 1000 | original | 0.1511 | 0.3187 | 0.5247 | 0.5884 |
| 1200 | original | 0.1304 | 0.2846 | 0.4565 | 0.5139 |
| 1400 | original | 0.1398 | 0.2650 | 0.4094 | 0.4679 |
| 1600 | original | 0.1472 | 0.2901 | 0.4623 | 0.5242 |
| 1800 | original | 0.1262 | 0.2607 | 0.4174 | 0.4684 |
| 2000 | original | 0.1234 | 0.2645 | 0.4194 | 0.4724 |
| 2200 | reanudado | 0.1270 | 0.2683 | 0.4169 | 0.4674 |
| 2400 | reanudado | 0.0993 | 0.2503 | 0.4313 | 0.4944 |
| 2600 | reanudado | 0.1335 | 0.2827 | 0.4449 | 0.4998 |
| 2800 | reanudado | 0.0992 | 0.2483 | 0.3981 | 0.4485 |
| 3000 | reanudado | 0.1157 | 0.2465 | 0.3789 | 0.4202 |
| 3200 | reanudado | 0.1424 | 0.2684 | 0.4129 | 0.4663 |
| 3400 | reanudado | 0.1437 | 0.2825 | 0.4441 | 0.5049 |
| 3600 | reanudado | 0.1472 | 0.2518 | 0.3464 | 0.3772 |
| 3800 | reanudado | 0.1518 | 0.2800 | 0.4293 | 0.4883 |
| 4000 | reanudado | 0.1636 | 0.2906 | 0.4121 | 0.4641 |

Observacion: solo el paso 200 supera al base en pass@1 (0.1841 frente a 0.1551); el resto de checkpoints queda por debajo en pass@1, pass@8, pass@64 y pass@128, salvo el paso 4000, que recupera parcialmente pass@1 (0.1636) pero sigue por debajo del base en pass@8 (0.2906 frente a 0.3940). No hay benchmarks estandar (MMLU, GSM8K, HumanEval) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.090 millones de parametros, en bf16 se requieren aproximadamente 6,2 GB de pesos; en fp16 similar; en cuantizacion de 8 bits unos 3,1 GB y en 4 bits unos 1,6 GB, mas overhead de activaciones y cache KV (no publicado).
- GPU recomendadas: el entrenamiento se realizo en 4 x H100 80 GB. Para inferencia, una RTX 4090 (24 GB) o una A100 (40/80 GB) son suficientes en bf16; una RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en 4-6 GB con cuantizacion, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (ejemplo incluido en la model card con `subfolder="global_step_4000"`), y por compatibilidad con Qwen2.5-3B deberia funcionar en vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF, aunque no se ha verificado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (Polaris) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-q25_3b-nobuf-kl0p01-lr6e-6 (paso 4000) | 3.090 M | no disponible | 0.1636 | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-3B (base, paso 0) | 3.090 M | 32.768 tokens (segun Qwen) | 0.1551 | Apache 2.0 (Qwen2.5) | Hugging Face |
| Qwen2.5-Math-1.5B | 1.500 M | 4.096 tokens (segun Qwen) | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-7B | 7.000 M | 4.096 tokens (segun Qwen) | no disponible | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y licencia de los modelos Qwen de la comparativa provienen del conocimiento general de la familia Qwen2.5 y no de la informacion proporcionada en esta busqueda; los pass@1 de los modelos Math no se han publicado en la informacion disponible. La comparativa con el base es directa porque el paso 0 de la tabla de evaluacion es exactamente Qwen2.5-3B.

## Limitaciones y advertencias

- El checkpoint final (paso 4000) no supera al modelo base en pass@1, pass@8, pass@64 ni pass@128 sobre el conjunto de validacion de Polaris; el mejor checkpoint en pass@1 es el paso 200 (0.1841), y el resto muestra degradacion respecto al base.
- El modelo presenta un patron claro de olvido: caida pronunciada de pass@1 entre los pasos 200 y 600 (de 0.1841 a 0.0788) y recuperacion parcial posterior, sin alcanzar de forma consistente el nivel del base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste sobre un unico dataset de matematicas puede degradar el comportamiento fuera de dominio.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-3B, no evaluados en esta ficha.
- Limitaciones de contexto e idioma: el entrenamiento limita prompt a 1024 tokens y respuesta a 3072; no se declaran idiomas soportados ni evaluaciones multilingues.
- Restricciones de licencia: licencia qwen-research (license: other), no Apache 2.0 como el Qwen2.5-3B original; el uso comercial puede estar restringido y debe consultarse el enlace de licencia de Qwen.
- Caveat de produccion: es un artefacto de investigacion con 0 descargas y 0 likes; no hay garantia de calidad, soporte ni mantenimiento, y el repositorio ocupa 135,9 GB por acumular 20 checkpoints completos.
- No se publican pesos cuantizados ni evaluaciones en benchmarks estandar (MMLU, GSM8K, HumanEval), lo que limita la comparacion con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RL-Forgettting-Exp4/math-q25_3b-nobuf-kl0p01-lr6e-6
- Dataset de resultados y evaluaciones: https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109
- Evaluaciones (snapshot mas reciente): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/evaluations
- Rollouts de entrenamiento (run original 0-2000): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/math-noreplay-lr6e6
- Rollouts de entrenamiento (extension 2000-4000): https://huggingface.co/datasets/RL-Forgettting-Exp4/rebuttal-results-20261109/tree/main/math-noreplay-lr6e6-ext4k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/POLARIS-Project/Polaris-Dataset-53K
