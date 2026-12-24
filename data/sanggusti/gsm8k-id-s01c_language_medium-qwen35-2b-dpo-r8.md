# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` es un checkpoint afinado mediante DPO (variante sigmoid) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario de Hugging Face `sanggusti` como parte de un estudio de "preference tuning nativo" (configuracion de serie `s01c_language_medium`, semilla 88) orientado a idiomas de bajos recursos, en concreto indonesio (`id`).

El problema que aborda es la mejora del razonamiento aritmetico en indonesio sobre un modelo pequeno de 2B de parametros, usando pares de preferencia derivados de `sanggusti/gsm8k-id-rft-pairs` (388 filas). El ajuste se realiza con LoRA (r=16, alpha=32, `all-linear`) y el objetivo declarado es medir si el DPO mejora la precision en indonesio sin degradar el rendimiento en ingles.

Es relevante para desarrolladores e investigadores que trabajen en ajuste de preferencias con recursos limitados: el checkpoint reporta una mejora de +2,05 puntos en `gsm8k-id` (0,6619 a 0,6823) y de +1,59 puntos en `gsm8k-en` (0,7908 a 0,8067) frente al base, con una licencia MIT permisiva. El modelo es un artefacto de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`), ajuste LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano del repo 3,9 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | Indonesio (`id`); el estudio evalua tambien ingles (`en`) como control de regresion |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura transformer de tipo texto (`qwen3_5_text`). Sobre el se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`. El metodo es DPO con funcion de perdida sigmoid (`dpo_sigmoid`).

Los datos de entrenamiento son 388 filas de `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`). Hiperparametros: 3 epocas, learning rate 5e-6, cosine scheduler con 0,5 ciclos y warmup del 3 %, batch efectivo 4 (`batch_size` 4 con `per_device_batch_size` 1 y acumulacion 4), `beta` 0,1, `max_length` 3072 con truncado `keep_end`, `train_on_inputs` True, `weight_decay` 0,0 y `max_grad_norm` 1,0. No se documenta el numero total de tokens procesados ni el preentrenamiento del modelo base.

La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y hasta 2048 tokens, con intervalos de confianza Wilson al 95 %.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`), con ajuste de preferencias para producir respuestas mas alineadas en indonesio.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K en indonesio, con evaluacion especifica sobre `sanggusti/gsm8k-id@4123fdb5`.
- Mantenimiento de la precision aritmetica en ingles tras el ajuste (condicion de regresion `sanggusti/gsm8k-en@675872dd`).
- Salida numerica evaluable mediante coincidencia numerica con formato local (`numeric_match_locale`).
- Capacidades heredadas del base Qwen3.5-2B no documentadas en la informacion disponible: codigo, tool calling, agentes, multimodalidad o modo de razonamiento con etiquetas think no se confirman en esta ficha.
- Idiomas: indonesio como idioma objetivo del ajuste; el resto de idiomas del base no estan documentados.

## Casos de uso

- Evaluacion comparativa de tecnicas de DPO: el checkpoint sirve como punto de referencia reproducible (semilla 88, hiperparametros fijados) para contrastar sigmoid DPO frente a otras variantes en el mismo estudio.
- Investigacion en modelos de bajos recursos para indonesio: permite reproducir la ganancia de +2,05 puntos en `gsm8k-id` sobre el base con un adaptador de bajo rango y 388 pares de preferencia.
- Experimentos de regresion multilingue: la evaluacion control en ingles (`gsm8k-en`) lo hace util para medir transferencia positiva/negativa al ajustar solo en indonesio.
- Base para ajuste adicional con LoRA: al estar adaptado y con licencia MIT, puede ser punto de partida para RLHF, SFT o DPO adicional en dominios escolares en indonesio.
- Prototipado de tutores aritmeticos: estimidad de precision 0,6823 (IC 95 % [0,657, 0,707]) en problemas GSM8K en indonesio; adecuado para pruebas internas, no para despliegue sin validacion.
- Benchmark de pipelines de preferencia: comparacion de configuraciones `s01`-like (`s01c_language_medium`) con `numeric_match_locale` como metrica primaria.
- Pruebas de inferencia en `transformers` con `Qwen3.5-2B` como base y carga del adaptador para validar integraciones de training infra.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8067 [0,784; 0,827] | 1319 | 0,7908 | +1,59 |
| id | Checkpoint DPO-sigmoid nativo | 0,6823 [0,657; 0,707] | 1319 | 0,6619 | +2,05 |

Decodificacion con temperatura 0,0, max tokens 2048, scorer `numeric_match_locale`, intervalos Wilson al 95 %. Base de referencia: `Qwen/Qwen3.5-2B` fijado, evaluado sobre el mismo split. No se publican otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El tamano del repo es 3,9 GB; el recuento de parametros del repo aparece sin verificar, por lo que no se infiere tamano de pesos ni VRAM a partir de el. Tampoco se dispone de datos verificados de VRAM para inferencia en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion. Por el base de 2B de parametros, la inferencia en precision completa (fp16/bf16) suele ser viable en GPUs consumer de gama alta tipo RTX 4090 o RTX 3090 (24 GB), pero esta cifra es una orientacion general, no un dato verificado del repo.
- Opciones de despliegue: `transformers` (libreria declarada). vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible; los pesos son safetensors, no GGUF.
- Latencia y throughput: no disponibles.
- `max_length` de entrenamiento 3072 y decodificacion de evaluacion hasta 2048 tokens; el contexto maximo real del modelo base no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8` | No disponible (base 2B) | No disponible (entreno 3072) | id 0,6823; en 0,8067 | MIT | Hugging Face, 93 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun identificador del base) | No disponible | id 0,6619; en 0,7908 | No especificada en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos mas alla del base, por lo que la comparacion conterceros (p. ej. Llama o Gemma de 2B) queda como "no disponible".

## Limitaciones y advertencias

- Es un artefacto de investigacion ("Research artifact; see the study reports for scope"); no validado para produccion.
- Entrenado con 388 pares de preferencia: tamano muy reducido, con sobreajuste y varianza alta posibles; las ganancias (+1,59 / +2,05 puntos) tienen intervalos de confianza superpuestos con el base en ambos casos.
- La evaluacion solo cubre GSM8K en `id` y `en`; no hay validacion de seguridad, verdacidad ni sesgos.
- Riesgo de alucinacion heredado del modelo base; no se documentan pruebas de facto-checking.
- Ambito idiomatico limitado: el ajuste se realiza en indonesio, y no se documentan otros idiomas del base.
- No se documentan tipos de cuantizacion soportados ni formato GGUF; el despliegue en `llama.cpp`/Ollama no esta garantizado sin conversion previa.
- Licencia MIT: permisiva para uso comercial, pero sin garantia; el modelo base `Qwen/Qwen3.5-2B` puede tener su propia licencia que prevalece y no se detalla aqui.
- Colisiones de nombres de modulos (`in_proj_qkv`, `in_proj_a/b/z`) apuntan a una arquitectura base con componentes adicionales; no hay documentacion de esos modulos en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencia: `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`)
- Evaluacion inglesa: `sanggusti/gsm8k-en@675872dd`
- Evaluacion indonesia: `sanggusti/gsm8k-id@4123fdb5`
- Informe del estudio y ledger: `docs/experiments.md` seccion 3 (referenciado en la model card; no se proporciona URL)
- Configuracion de serie: `configs/series/s01c_language_medium.yaml` (referenciado en la model card; no se proporciona URL)
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
