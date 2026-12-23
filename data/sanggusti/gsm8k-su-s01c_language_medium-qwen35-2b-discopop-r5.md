# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino por preferencias publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Pertenece a un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el razonamiento aritmetico en sundanes (`su`), un idioma de bajos recursos dentro de la familia de lenguas indonesias. El metodo empleado es DiscOpop, una variante que combina perdida DPO con perdida SFT sobre la respuesta elegida.

El modelo se distribuye como adaptador LoRA (rango 16, alpha 32) entrenado sobre el modelo base de 2B parametros, con licencia MIT y pensado explicitamente como artefacto de investigacion. Su relevancia es metodologica: documenta de forma reproducible el efecto de un ajuste por preferencias sobre un benchmark de matematicas (GSM8K) en un idioma de bajos recursos, con evaluacion tanto en el idioma objetivo como en ingles para medir regresion.

Los resultados publicados muestran un comportamiento mixto: en ingles la precision pasa de 0,7908 a 0,7953 (+0,45 puntos), mientras que en sundanes baja de 0,2441 a 0,2365 (-0,76 puntos). Es decir, el ajuste no mejora la tarea objetivo en este checkpoint concreto, un dato relevante para cualquiera que evalue replicar el metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el recuento de parametros del adaptador no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador LoRA puede combinarse con cuantizaciones del modelo base) |
| Idiomas soportados | Sundanes (`su`) como idioma objetivo de entrenamiento; el modelo base soporta multilenguaje, aunque no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). El adaptador aplica LoRA de rango 16 y alpha 32 con dropout 0,05 sobre todos los modulos lineales, incluyendo las proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere modulos de atencion o estado con proyecciones adicionales en el bloque base.

El entrenamiento usa el metodo DiscOpop, que suma una perdida DPO (beta 0,1, tau 0,05) y una perdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenaron 3 epocas con learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup del 3 %, batch efectivo de 16 (batch 4 con acumulacion de gradiente 4), `max_length` de 3072 y truncado `keep_end`. El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0`), con 345 filas y cobertura de 0,345. La semilla empleada es 55 y `train_on_inputs` esta activado.

## Capacidades

- Generacion de texto conversacional en sundanes y en los idiomas cubiertos por el modelo base.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, objetivo declarado del ajuste.
- Ajuste por preferencias orientado a alinear las respuestas con pares de preferencia en el idioma objetivo.
- Capacidades heredadas del modelo base Qwen3.5-2B (generacion de texto, conversacion multi-turno), aunque no se documentan de forma especifica en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre ajuste fino con preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 55, configuracion `s01c_language_medium`) para estudiar si DiscOpop mejora o degrada el rendimiento en sundanes frente al modelo base.
- Evaluacion de regresion multilingue: al incluir evaluacion en ingles (GSM8K-en) ademas de sundanes (GSM8K-su), permite medir el coste de especializar un modelo pequeno en un idioma de bajos recursos.
- Reproduccion de experimentos de alineacion: los hiperparametros completos (LoRA r=16, alpha=32, beta=0,1, tau=0,05, 3 epocas) permiten replicar el entrenamiento sobre el mismo dataset fijado por revision.
- Estudio de tecnicas de preferencia (DPO + SFT combinadas): util para comparar DiscOpop frente a DPO puro o SFT puro en modelos de 2B parametros.
- Prototipado de asistentes en sundanes en entornos de investigacion: el modelo puede generar respuestas conversacionales en `su`, aunque la precision aritmetica medida (0,2365) es baja para uso en produccion.
- Analisis de artefactos de investigacion: el checkpoint documenta linaje completo (config de serie, pines de dataset, exportaciones de evaluacion y ledger de experimentos), lo que facilita auditorias de reproducibilidad.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale` (metrica primaria), temperatura de decodificacion 0,0 y maximo de 2048 tokens. Intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7953 [0,773; 0,816] | 1319 | 0,7908 | +0,45 |
| su | Checkpoint DiscOpop nativo | 0,2365 [0,214; 0,260] | 1319 | 0,2441 | -0,76 |

Datos de evaluacion: `sanggusti/gsm8k-en@675872dd` y `sanggusti/gsm8k-su@f1708e79`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el repositorio ocupa 3,9 GB, por lo que en precision completa (fp16/bf16) se situaria en torno a 4-6 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 1,5-2,5 GB, siempre que el adaptador LoRA se fusione o cargue sobre el base.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, cabria en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en fp16, y en GPUs de 4 GB con cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: `transformers` (libreria declarada), con posibilidad de fusionar el adaptador LoRA y servir con vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF; no se documentan recetas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5 | Base 2B (adaptador LoRA) | No disponible (entrenamiento a 3072) | en: 0,7953; su: 0,2365 | MIT | Hugging Face (108 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | en: 0,7908; su: 0,2441 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base 2B | No disponible | No disponible | MIT (segun este checkpoint) | No disponible |

La comparativa se limita al modelo base y a la propia serie de estudio, ya que no se proporcionan datos de modelos alternativos equivalentes en sundanes.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como tal y remite a los informes del estudio para el alcance.
- El ajuste no mejora el rendimiento en el idioma objetivo: la precision en sundanes cae 0,76 puntos respecto al base (0,2365 frente a 0,2441), por lo que no debe asumirse una mejora por el hecho de estar ajustado.
- Precision absoluta baja en sundanes (0,2365), insuficiente para uso en produccion en tareas aritmeticas.
- Dataset de entrenamiento pequeno (345 filas, cobertura 0,345), lo que limita la generalizacion.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto mas alla de `max_length` de entrenamiento de 3072 tokens.
- Licencia MIT: permite uso comercial, pero al ser un adaptador LoRA las condiciones finales dependen tambien de la licencia del modelo base Qwen/Qwen3.5-2B, no detallada en esta ficha.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion (sundanes): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
