# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

El modelo `gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino (SFT con LoRA) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio sobre ajuste fino por preferencias en lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico (benchmark GSM8K) en javanes (`jv`), un idioma con pocos recursos, sin degradar en exceso el rendimiento en ingles.

El modelo se entrena sobre el conjunto `sanggusti/gsm8k-jv-rft` (395 filas, cobertura 0.395) mediante RFT-SFT con LoRA, con semilla 11 y configuracion `s01b_language_medium`. Los resultados publicados muestran una mejora de +6.29 puntos de precision en javanes (de 0.2350 a 0.2980) a costa de una perdida de -2.43 puntos en ingles (de 0.7908 a 0.7665), lo que lo convierte en un artefacto de investigacion util para estudiar el equilibrio entre adaptacion linguistica y olvido catastrofico.

Su relevancia radica en que documenta de forma transparente un experimento reproducible sobre modelos pequenos (2B) y lenguas de bajos recursos, con datos de evaluacion y configuracion completos, algo poco frecuente en este tipo de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el modelo base soporta multilingue, pero no se detalla la lista |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo transformer para generacion de texto. El ajuste se realiza mediante RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) con adaptadores LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `all-linear` que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones especificas de la arquitectura Qwen (`in_proj_z`, `in_proj_qkv`, `in_proj_b`, `in_proj_a`).

El entrenamiento usa el dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0.395. Hiperparametros: `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `min_lr_ratio=0.0` y `train_on_inputs=True`. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura de decodificacion 0.0 y maximo de 2048 tokens, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto y razonamiento aritmetico (GSM8K) en javanes e ingles.
- Razonamiento matematico de varios pasos orientado a problemas de tipo GSM8K.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B (no se detalla la lista completa en la model card).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- El checkpoint esta pensado como artefacto de investigacion, no como modelo de produccion.

## Casos de uso

- Investigacion sobre adaptacion linguistica en lenguas de bajos recursos: sirve como punto de partida para estudiar el trade-off entre mejora en javanes y olvido en ingles en modelos de 2B.
- Evaluacion reproducible de tecnicas RFT-SFT con LoRA: la model card incluye hiperparametros, semilla, revisiones de dataset y splits de evaluacion, lo que permite replicar el experimento.
- Generacion de problemas matematicos escolares en javanes: el modelo puede resolver problemas aritmeticos de varios pasos en ese idioma con una precision del 29.8 % en GSM8K-jv.
- Linea base para comparativas de ajuste fino: util para contrastar otros metodos (DPO, ORPO, RLHF) sobre el mismo modelo base y el mismo dataset.
- Estudio de olvido catastrofico: el checkpoint cuantifica la perdida de rendimiento en ingles (-2.43 puntos) y permite disenar estrategias de mitigacion.
- Prototipado de tutores educativos en javanes: aunque la precision es baja, puede integrarse en pipelines experimentales de generacion de explicaciones paso a paso en ese idioma.
- Analisis de sesgos y calidad en lenguas minoritarias: permite auditar el comportamiento de modelos pequenos en idiomas con pocos datos.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes (scorer `numeric_match_locale`, temperatura 0.0, max 2048 tokens, intervalos Wilson 95 %):

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0.7665 [0.743, 0.789] | 1319 | 0.7908 | -2.43 |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0.2980 [0.274, 0.323] | 1319 | 0.2350 | +6.29 |
| jv (pro1) | Nativo en la reinstanciacion pro1 | 0.2585 [0.236, 0.283] | 1319 | 0.2085 | +5.00 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y no se debe inferir del tamano de pesos (3.9 GB). Como referencia orientativa del modelo base Qwen3.5-2B, una cuantizacion en 4 bits suele requerir del orden de 2-3 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: la model card indica `transformers` como libreria; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1 | No disponible (base 2B) | No disponible | 0.2980 (jv nativo) / 0.7665 (en) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | 0.2350 (jv nativo) / 0.7908 (en) | No disponible | Hugging Face |
| Otros modelos de la serie s01b_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la referencia de la propia serie, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "research artifact" y remite a los informes del estudio para conocer su alcance.
- Precision baja en javanes: 0.2980 en GSM8K-jv, insuficiente para uso en produccion sin validacion adicional.
- Olvido en ingles: se observa una perdida de -2.43 puntos en la evaluacion de regresion en ingles respecto al modelo base.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta, pero es esperable en modelos de 2B en tareas aritmeticas.
- Restricciones de licencia: la model card declara MIT, pero la ficha de Hugging Face no muestra licencia; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta javanes como idioma de entrenamiento; el soporte multilingue heredado del base no esta detallado.
- Longitud de contexto y cuantizaciones soportadas: no disponibles.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
