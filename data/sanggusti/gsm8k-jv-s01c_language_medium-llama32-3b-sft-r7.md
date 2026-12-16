# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7

## Resumen

Checkpoint de ajuste fino (SFT con LoRA) publicado por el usuario sanggusti sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio de "native preference tuning" identificado como `s01c_language_medium`, con semilla 77 y entrenado sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas), orientado a razonamiento aritmetico en javanes (`jv`), una lengua de bajos recursos.

El modelo hereda la arquitectura y el tamano de Llama 3.2 3B Instruct (transformer decoder-only de ~3.2 mil millones de parametros, contexto de 128 000 tokens segun la documentacion oficial del base), pero el autor no publica especificaciones propias en la model card. Su relevancia es acotada: se trata de un artefacto de investigacion para evaluar tecnicas de preferencia/SFT en idiomas de bajos recursos, no de un modelo listo para produccion.

La evaluacion reportada por el autor en el split `sanggusti/gsm8k-jv@2b92d78b` (n=1319) es de 0,3374 de exactitud con intervalo de Wilson al 95 % [0,312; 0,363] usando el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos. La columna de referencia base aparece sin valor ("?"), por lo que no se puede calcular la mejora frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, segun el campo `base_model` de la model card) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el base Llama 3.2 3B Instruct soporta 128 000 tokens segun documentacion oficial |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Javanes (`jv`) segun el campo `language`; el base soporta varios idiomas, pero el autor no detalla cobertura |
| Licencia | MIT (segun el frontmatter de la model card); el base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de comunidad Llama 3.2 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar, RoPE y capas de MLP con activacion SwiGLU. El ajuste se realiza mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `gate_proj`, `o_proj`, `down_proj`, `v_proj`, `k_proj`, `up_proj` y `q_proj` (todos los lineales). El entrenamiento usa `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `n_epochs=3`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft` en la revision `a3b0e16186670095c6ac4dccea555bd194ee2491`, con 395 filas y cobertura 0,395. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) dentro del estudio de preferencia nativa `s01c_language_medium`. No se documenta el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas adicionales de RLHF/DPO. Tampoco se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla del propio esquema LoRA + SFT.

## Capacidades

- Generacion de texto en javanes (`jv`) orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos sobre problemas de primaria (el objetivo del dataset `gsm8k-jv-rft`).
- Hereda del base Llama 3.2 3B Instruct capacidades generales de generacion, resumen y respuesta a instrucciones, aunque el autor no las evalua ni las garantiza tras el ajuste.
- Soporte de tool calling / function calling: no documentado en la model card; el base Llama 3.2 3B Instruct lo soporta oficialmente, pero no hay confirmacion de que se preserve tras el SFT.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: solo se declara javanes; no se detalla el resto de idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles. El base Llama 3.2 3B Instruct es solo texto.

## Casos de uso

- Evaluacion de tecnicas de preferencia y SFT en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion en estudios academicos sobre RFT-SFT aplicado a javanes, con metricas reproducibles sobre el split `gsm8k-jv`.
- Investigacion sobre razonamiento aritmetico multilingue: permite medir cuanto de la capacidad matematica del base Llama 3.2 3B Instruct se transfiere a javanes tras 395 ejemplos de ajuste.
- Reproducibilidad de experimentos: la model card incluye hiperparametros completos (LoRA, scheduler, semilla 77) y la revision exacta del dataset, lo que facilita replicar el entrenamiento.
- Prototipado de tutoria matematica en javanes: para demos internas de resolucion de problemas de primaria en ese idioma, siempre que se acepte el riesgo de exactitud limitada (~33,7 %).
- Generacion de datos sinteticos en javanes para aumentar corpus de entrenamiento: el modelo puede producir soluciones paso a paso que luego se filtran con un scorer numerico.
- Base para experimentos de destilacion o ajuste adicional: al ser un LoRA sobre Llama 3.2 3B Instruct, es facil continuar el ajuste con nuevos datos o fusionar adaptadores en pipelines de investigacion.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3374 [0,312; 0,363] | 1319 | no disponible ("?") | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

Scorer: `numeric_match_locale` (principal), temperatura 0,0, max tokens 2048. Intervalos de confianza de Wilson al 95 %. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al no haberse verificado el recuento de parametros ni el tamano de los pesos, no se puede estimar con fiabilidad. El repo ocupa 6,5 GB, dato que no debe usarse para inferir VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint es compatible con `transformers` (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7`) | No verificado (base ~3B) | No disponible en la card (base 128k) | 0,3374 en GSM8K-jv | MIT | Hugging Face (149 descargas) |
| `meta-llama/Llama-3.2-3B-Instruct` | ~3.2B | 128 000 tokens | No evaluado en GSM8K-jv en la info disponible | Licencia de comunidad Llama 3.2 | Hugging Face (oficial) |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible en la info proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (otros modelos de 3B ajustados a javanes o a GSM8K multilingue).

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo etiqueta como "Research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Exactitud baja: 0,3374 sobre GSM8K-jv indica que dos de cada tres problemas evaluados no se resuelven correctamente.
- Referencia base no reportada: la columna Base aparece como "?" en la tabla de evaluacion, por lo que no se puede verificar si el ajuste mejora o empeora respecto al modelo original.
- Sesgos: no documentados, pero al entrenarse sobre 395 filas de un dominio muy concreto (matematicas de primaria en javanes), el modelo puede degradar capacidades generales del base fuera de ese dominio.
- Riesgo de alucinacion: no evaluado; el ajuste SFT sobre un dataset pequeno puede incrementar la generacion de soluciones plausibles pero incorrectas.
- Idiomas: solo se declara javanes; el rendimiento en castellano u otros idiomas no esta verificado.
- Licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la Licencia de comunidad Llama 3.2, cuyos terminos se aplican al uso derivado. Verificar compatibilidad antes de uso comercial.
- Datos incompletos: no se publican parametros verificados, contexto, cuantizaciones ni instrucciones de despliegue; el repo de 6,5 GB no debe interpretarse como tamano de pesos.
- Etiquetas think: no se mencionan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
