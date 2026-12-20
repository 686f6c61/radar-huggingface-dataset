# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativas (`s01b_language_medium`). El objetivo declarado es mejorar el rendimiento aritmetico en `su`, una lengua de bajos recursos dentro del conjunto de idiomas indonesios, usando el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas).

El modelo se distribuye como artefacto de investigacion en formato `safetensors` para `transformers`, con licencia MIT y 113 descargas en el momento de la consulta. Su relevancia practica es acotada: sirve como punto de comparacion reproducible en estudios de adaptacion linguistica de bajos recursos, no como modelo de proposito general.

La ficha se limita a los datos publicados en la model card y en los metadatos del repositorio; cualquier parametro no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; no se documentan variantes GGUF) |
| Idiomas soportados | `su` (idioma de entrenamiento); evaluacion de regresion en `en` |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todas las capas lineales) |
| Semilla | 11 |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta con LoRA sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `in_proj_q`). La presencia de proyecciones `in_proj_*` sugiere componentes de estado o atencion lineal en el modelo base, pero la model card no detalla la arquitectura interna.

El entrenamiento usa el conjunto `sanggusti/gsm8k-su-rft` en la revision `aea949aa550a4a515552406caf98c40807848b02`, con 390 filas y cobertura 0,390. Hiperparametros: `batch_size` 4, `learning_rate` 2e-4, `n_epochs` 3, scheduler coseno con `scheduler_num_cycles` 0,5, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs` activado. No se documenta el numero de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO; el metodo se etiqueta como RFT-SFT.

## Capacidades

- Generacion de texto conversacional en el idioma `su`, orientada a problemas aritmeticos de tipo GSM8K.
- Razonamiento numerico de varios pasos evaluado con el scorer `numeric_match_locale` (temperatura 0,0, maximo 2048 tokens).
- Capacidad residual en ingles, medida como control de olvido (regresion).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documentan capacidades multilingues mas alla de `su` y la evaluacion en `en`.

## Casos de uso

- Investigacion en adaptacion linguistica de bajos recursos: el checkpoint permite reproducir el efecto de un SFT con LoRA sobre un modelo de 2B en un idioma con pocos datos, comparando la exactitud en `su` frente al modelo base (0,2532 frente a 0,2441).
- Evaluacion de olvido catastrofico: su evaluacion de regresion en ingles (-3,41 puntos respecto al base) lo convierte en un caso de estudio util para medir cuanto se degrada el rendimiento fuera del idioma de ajuste.
- Linea base en estudios de preferencias nativas: forma parte de la serie `s01b_language_medium`, por lo que sirve como referencia para comparar variantes de metodo (RFT frente a otras tecnicas) y de semilla.
- Pruebas de pipelines de evaluacion con `numeric_match_locale`: util para validar harness de evaluacion aritmetica con intervalos de Wilson al 95 %.
- Experimentos de destilacion o ajuste posterior: al ser un adaptador LoRA pequeno sobre un base abierto, se puede usar como punto de partida para iterar en el mismo dominio.
- Analisis de brecha de rendimiento entre idiomas: con exactitud de 0,2532 en `su` frente a 0,7566 en `en`, sirve para cuantificar la brecha de recursos en tareas de matematicas.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los casos.

| Eval | Condicion | Exactitud | Base | Delta (pp) |
|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7566 [0,733; 0,779] | 0,7908 | -3,41 |
| su | Nativo (idioma de entrenamiento y evaluacion) | 0,2532 [0,230; 0,277] | 0,2441 | +0,91 |
| su (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2343 [0,212; 0,258] | 0,2100 | +2,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en `safetensors`; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real de pesos del base `Qwen/Qwen3.5-2B`, no documentado en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `su` (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1`) | No disponible (base 2B) | No disponible | 0,2532 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | 0,2441 | No disponible en la informacion | Hugging Face |
| Reinstanciacion `pro1` del mismo estudio | No disponible | No disponible | 0,2343 (base 0,2100) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para delimitar su alcance.
- Rendimiento absoluto bajo en `su`: exactitud de 0,2532, lejos del 0,7566 en ingles.
- Olvido en ingles: perdida de 3,41 puntos porcentuales respecto al modelo base en la evaluacion de regresion.
- Entrenamiento con solo 390 filas (cobertura 0,390), lo que limita la generalizacion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; deben asumirse los del modelo base `Qwen/Qwen3.5-2B`, no detallados aqui.
- Licencia MIT: permite uso comercial, pero el checkpoint no esta validado para produccion.
- No se documentan cuantizaciones ni formatos alternativos de despliegue, lo que dificulta su uso fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft (revision `aea949aa550a4a515552406caf98c40807848b02`)
- Dataset de evaluacion en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
- Dataset de evaluacion `su-pro1`: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1 (revision `3dfc5940`)
- Dataset de evaluacion en `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
