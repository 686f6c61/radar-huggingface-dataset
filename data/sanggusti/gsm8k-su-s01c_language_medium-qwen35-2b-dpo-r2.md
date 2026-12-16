# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como parte de un estudio de ajuste de preferencias nativo sobre lenguas de bajos recursos, en concreto el sundanés (`su`), con el objetivo de mejorar el razonamiento aritmetico en ese idioma sin degradar el rendimiento en ingles.

El ajuste se realiza mediante LoRA sobre todas las capas lineales (`all-linear`), con `r=16`, `alpha=32` y `dropout=0.05`, sobre el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas). El autor reporta una mejora de +4,17 puntos de exactitud en sundanés (de 0,2441 a 0,2858) y de +2,12 puntos en ingles (de 0,7908 a 0,8120) frente al modelo base evaluado en el mismo split.

Es relevante como artefacto de investigacion reproducible: documenta hiperparametros, revisiones exactas de datasets y evaluaciones con intervalos de confianza de Wilson al 95 %, lo que permite auditar el efecto del ajuste por preferencias en un idioma de bajos recursos. No obstante, la exactitud absoluta en sundanés (28,58 %) sigue siendo baja para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado; no se debe inferir del nombre del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como contexto nativo del modelo; durante el entrenamiento se uso `max_length=3072` |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | `su` (sundanés) declarado en la model card; evaluacion adicional en ingles (`en`) |
| Licencia | MIT (segun frontmatter de la model card; el campo de licencia de la API de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. Sobre ese base se aplica un ajuste DPO con perdida sigmoide (`loss_types: ['sigmoid']`, `beta=0.1`) mediante LoRA en todos los modulos lineales, incluyendo las proyecciones especificas de atencion lineal del base (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), lo que confirma que el modelo base incorpora mecanismos de atencion lineal o hibrida junto a proyecciones estandar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`).

El entrenamiento usa 3 epocas, `learning_rate=5e-06`, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4` con `gradient_accumulation_steps=4` (`per_device_batch_size=1`), `truncation_mode=keep_end` y `train_on_inputs=True`. Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas y cobertura 0,345. No se documenta el volumen total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto en sundanés (`su`) e ingles (`en`), orientada a tareas de razonamiento aritmetico de tipo GSM8K.
- Resolucion de problemas matematicos de varios pasos, evaluada con el scorer `numeric_match_locale` (comparacion numerica sensible a la configuracion regional).
- Ajuste por preferencias (DPO) que incrementa la probabilidad de respuestas correctas frente al base, segun las metricas del autor.
- Capacidad de razonamiento general heredada de `Qwen/Qwen3.5-2B`; no se documentan capacidades especificas adicionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el tag `qwen3_5_text` sugiere modelo solo texto.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible frente al base `Qwen/Qwen3.5-2B` y a otras variantes de la serie `s01c_language_medium`, con hiperparametros y revisiones de datos fijados.
- Evaluacion de regresion multilingue: permite medir si el ajuste en sundanés degrada o mejora el rendimiento en ingles; el autor reporta +2,12 puntos en `gsm8k-en`, lo que lo hace util para estudiar transferencia cruzada de idioma.
- Educacion matematica en sundanés: puede emplearse en prototipos de tutoria para problemas aritmeticos escolares, siempre que se acepte una tasa de acierto en torno al 28,6 % y se supervise la salida.
- Generacion de pares de preferencia sinteticos: al ser un modelo DPO, puede usarse como generador candidato en pipelines de anotacion de respuestas para construir nuevos datasets de preferencias en `su`.
- Banco de pruebas de tecnicas de DPO: con `beta=0.1`, perdida sigmoide y LoRA `all-linear`, es un caso de estudio concreto para replicar experimentos de ajuste de preferencias en modelos de ~2B.
- Analisis de truncado y formato de entrenamiento: el uso de `truncation_mode=keep_end` y `max_length=3072` lo hace adecuado para estudiar el impacto del truncado en problemas de cadena de razonamiento largos.
- Prototipos de bajo coste: al derivar de un modelo de 2B, puede desplegarse en hardware modesto para experimentos de investigacion, aunque no se recomienda para produccion por su baja exactitud en `su`.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; el delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0,2858 [0,262; 0,311] | 1319 | 0,2441 | +4,17 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente de que el recuento de parametros no esta verificado y de que no debe inferirse el tamano de pesos ni la VRAM a partir del nombre del repositorio. El tamano del repo es de 3,9 GB, dato que incluye pesos y artefactos y no equivale al peso en inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano real de pesos del base `Qwen/Qwen3.5-2B`, no verificado en esta ficha.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2` | No disponible (base Qwen3.5-2B) | No disponible | `su`: 0,2858; `en`: 0,8120 | MIT (segun model card) | Hugging Face, 50 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible | `su`: 0,2441; `en`: 0,7908 | No disponible en esta ficha | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor lo declara explicitamente como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion.
- Exactitud baja en sundanés: 0,2858 (IC 95 %: 0,262-0,311) sobre 1319 ejemplos, insuficiente para aplicaciones donde un error aritmetico tenga consecuencias.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o de tasa de alucinacion; el ajuste DPO puede incrementar la confianza en respuestas incorrectas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: el contexto nativo del base no esta documentado; el entrenamiento se trunco a 3072 tokens con `truncation_mode=keep_end`, lo que puede afectar a problemas largos. El modelo esta especializado en `su` y evaluado en `en`.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la API de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Recuento de parametros sin verificar: el autor advierte de que no se infiera el tamano de pesos ni la VRAM a partir del recuento de parametros del repositorio.
- Datos de entrenamiento reducidos: 345 filas con cobertura 0,345; el riesgo de sobreajuste a ese subconjunto no esta evaluado.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs (revision `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Dataset de evaluacion en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su (revision `f1708e79`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Repositorio del estudio y ledger de experimentos (`docs/experiments.md`, seccion 3): no disponible como URL en la informacion proporcionada.
