# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti como artefacto de investigacion dentro de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`. El modelo esta especializado en el idioma min (minangkabau), una lengua regional de Indonesia, y se entrena sobre una version traducida del conjunto de datos GSM8K de problemas matematicos escolares (`sanggusti/gsm8k-min-rft`, 427 filas).

El problema que aborda es el razonamiento aritmetico en una lengua de bajos recursos: parte de un modelo base multilingue de 3.000 millones de parametros y aplica un ajuste LoRA (r=16, alpha=32, todos los modulos lineales) durante 3 epocas con una tasa de aprendizaje de 2e-4. El resultado es un checkpoint de investigacion con una precision de 0,3897 en la evaluacion `numeric_match_locale` sobre 1.319 ejemplos del split `gsm8k-min`.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un pipeline de SFT sobre Llama 3.2 3B Instruct para una lengua minoritaria, con hiperparametros y semilla documentados (seed 22). No es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct como base) |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el repo ocupa 6,5 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama 3.2 3B Instruct: 128.000 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | `min` (minangkabau) segun la model card; el base soporta multilingue |
| Licencia | MIT segun la model card (la metadata de Hugging Face indica "no disponible") |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atencion agrupada por consultas (GQA) y tokenizador multilingue. Sobre esa base se aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), es decir, atencion y MLP completos.

El entrenamiento usa el conjunto `sanggusti/gsm8k-min-rft` en la revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`, con 427 filas y una cobertura de 0,427. Los hiperparametros documentados son: batch size 4, learning rate 2e-4, 3 epocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, max grad norm 1,0, weight decay 0,0 y `train_on_inputs=True`. La semilla es 22. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla del recuento de filas.

La evaluacion se realiza con el scorer `numeric_match_locale` a temperatura 0,0 y maximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. El resultado reportado es 0,3897 [0,364; 0,416] sobre n=1319 en condicion nativa, con la referencia del base marcada como "?" (no reportada).

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos escolares en min (minangkabau), heredadas del ajuste sobre GSM8K traducido.
- Razonamiento de cadena de pensamiento (heredado de Llama 3.2 3B Instruct), con evaluacion a temperatura 0 y hasta 2048 tokens de salida.
- Capacidad multilingue residual del base Llama 3.2 3B Instruct, aunque el ajuste se centra en `min`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de codigo especializadas.

## Casos de uso

- Investigacion academica sobre ajuste de lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla, hiperparametros y revision de datos fijados) para estudiar como el SFT con LoRA afecta al razonamiento aritmetico en minangkabau.
- Evaluacion de pipelines de preferencia/RFT: al proceder de un estudio de "native-preference-tuning", permite reproducir y auditar la metodologia `s01c_language_medium` frente a otras configuraciones de la misma serie.
- Generacion de problemas matematicos escolares en min: el modelo puede producir soluciones paso a paso para ejercicios de aritmetica de nivel GSM8K, util en materiales educativos locales si se revisa manualmente.
- Baseline para modelos especializados en min: sirve como referencia cuantitativa (0,3897 de precision) frente a la que medir futuros ajustes o modelos mayores en la misma lengua.
- Experimentos de destilacion o adaptacion: al ser un checkpoint LoRA sobre Llama 3.2 3B Instruct, puede reutilizarse como punto de partida para nuevos ajustes con menos coste computacional.
- Analisis de sesgos y comportamiento multilingue: permite estudiar como un ajuste pequeno en una lengua minoritaria afecta el rendimiento en otras lenguas del base.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | nativa, contraste base | 0,3897 [0,364; 0,416] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |

El scorer empleado es `numeric_match_locale` con temperatura 0,0 y maximo 2048 tokens; los intervalos son Wilson al 95 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en ingles, etc.) en la informacion disponible. La referencia del modelo base aparece como "?" en la model card, por lo que no es posible calcular la mejora frente al base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 6,5 GB en safetensors, lo que sugiere pesos en precision alta; como orientacion general para un modelo de 3B, la inferencia en fp16 requiere del orden de 6-8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB, pero estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano de base (3B), cabria en GPUs consumer como RTX 3090, RTX 4090 o RTX 4060 Ti de 16 GB en fp16, y en GPUs de 8 GB con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: el modelo se publica en formato transformers/safetensors; no se ofrecen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI son compatibles con arquitectura Llama, pero no se documenta su uso.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2` | No disponible (base 3B) | No disponible | 0,3897 en `numeric_match_locale` (n=1319) | MIT (model card) | Hugging Face, safetensors |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | 128.000 tokens | No reportado ("?") | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas especializadas en minangkabau; la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "Research artifact; see the study reports for scope", por lo que no esta pensado para uso en produccion.
- Precision moderada: 0,3897 en la tarea objetivo implica que mas del 60 % de las respuestas evaluadas no coinciden numericamente con la referencia.
- Referencia del base no reportada ("?"): no es posible verificar si el ajuste mejora o degrada el rendimiento respecto al modelo original.
- Sesgos conocidos: no documentados; al entrenarse sobre un dataset traducido de GSM8K (427 filas), puede heredar sesgos del proceso de traduccion y del base multilingue.
- Riesgo de alucinacion: no cuantificado; en tareas aritmeticas con contexto limitado, el modelo puede generar razonamientos plausibles pero incorrectos.
- Restricciones de licencia: la model card declara MIT, pero el modelo base Llama 3.2 3B Instruct tiene su propia licencia comunitaria; el uso comercial debe verificar el cumplimiento de ambas.
- Cobertura de datos baja (0,427): el conjunto de entrenamiento es pequeno y puede limitar la generalizacion.
- Idiomas: el ajuste se centra en `min`; el rendimiento en otras lenguas no esta documentado.
- No se publican pesos cuantizados ni guias de despliegue, lo que anade friccion para su uso en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r2
- Dataset de entrenamiento: `sanggusti/gsm8k-min-rft` (revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`)
- Dataset de evaluacion: `sanggusti/gsm8k-min@d468efb6`
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
