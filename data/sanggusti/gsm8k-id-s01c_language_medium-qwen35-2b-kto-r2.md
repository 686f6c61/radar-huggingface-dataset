# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo orientado a idiomas de bajos recursos, en concreto indonesio (`id`). El ajuste se realiza con LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de 388 pares de preferencia derivados de GSM8K en indonesio (`sanggusti/gsm8k-id-rft-pairs`), con el objetivo de mejorar el razonamiento aritmético en ese idioma sin degradar el rendimiento en inglés.

El modelo resuelve un problema concreto: la brecha de rendimiento entre inglés e indonesio en tareas de razonamiento matemático de primaria (GSM8K). Según la evaluación del autor, el checkpoint mejora la precisión en indonesio de 0,6619 a 0,6816 (+1,97 puntos) y en inglés de 0,7908 a 0,8044 (+1,36 puntos) respecto al modelo base, medido con `numeric_match_locale` a temperatura 0. Se trata de un artefacto de investigación con 76 descargas y licencia MIT, no de un modelo listo para producción.

La relevancia actual radica en que documenta una receta reproducible de alineamiento por preferencias para un idioma de bajos recursos sobre un modelo de 2B parámetros, con hiperparámetros, revisiones de dataset y métricas públicas, lo que permite replicar o auditar el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); el checkpoint es un adaptador LoRA fusionado o aplicable sobre el base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es `Qwen/Qwen3.5-2B`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con arquitectura transformer y modulo de texto (`qwen3_5_text`). Sobre el se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones del bloque de atención lineal (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que indica que el base incorpora componentes de atención lineal o híbrida junto con atención estándar.

El entrenamiento usa KTO (`loss_type: kto`) con beta 0,1, learning rate 5e-6, scheduler coseno con `scheduler_num_cycles` 0,5, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0, batch efectivo de 8 (batch 4 con acumulación 2, `per_device_batch_size` 2), 3 épocas, semilla 22 y `max_length` 3072. El dataset es `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953...`), con 388 filas y cobertura 0,388. Se entrena sobre las entradas (`train_on_inputs: True`), lo que implica que la pérdida considera también el prompt y no solo la respuesta.

La innovación destacable no es arquitectónica sino metodológica: un protocolo de preference tuning nativo con evaluación dual (indonesio e inglés) y referencia al base fijado por revisión, con intervalos de confianza de Wilson al 95 % para controlar la incertidumbre de una muestra de 1319 ejemplos.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con foco en razonamiento aritmetico de tipo GSM8K.
- Resolucion de problemas matematicos de primaria con respuesta numerica verificable (scorer `numeric_match_locale`).
- Capacidad multilingue limitada: el estudio evalua `id` y `en`; no se documentan otros idiomas.
- Ajuste por preferencias (KTO) que modula el estilo y la correccion de las respuestas respecto al base.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion en alineamiento multilingue: el checkpoint sirve como punto de partida reproducible para estudiar como KTO afecta a un modelo de 2B en un idioma de bajos recursos, comparando contra el base fijado por revision.
- Evaluacion comparativa de metodos de preference tuning: al publicarse hiperparametros y revisiones de dataset, permite reproducir la curva de mejora (+1,97 puntos en `id`, +1,36 en `en`) y contrastarla con DPO, ORPO u otros metodos.
- Tutoria matematica en indonesio: el modelo puede resolver problemas de aritmetica escolar en `id` con una precision del 68,16 % en GSM8K-id, adecuada para entornos de practica con verificacion humana.
- Generacion de datos sinteticos de razonamiento: las respuestas del checkpoint pueden usarse para ampliar pares de preferencia en indonesio, dado que el propio autor genero el dataset con RFT.
- Baseline para modelos de 2B en produccion ligera: con licencia MIT y pesos safetensors, puede desplegarse en entornos con restricciones de memoria como referencia de calidad en tareas matematicas bilingues.
- Auditoria de regresion linguistica: el checkpoint incluye evaluacion en ingles para detectar olvido catastrofico al ajustar en un idioma de bajos recursos, util en pipelines de control de calidad de modelos multilingues.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, n=1319, intervalos de Wilson al 95 %. Delta en puntos de precision respecto al base fijado.

| Eval | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,8044 [0,782; 0,825] | 1319 | 0,7908 | +1,36 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Checkpoint KTO nativo | 0,6816 [0,656; 0,706] | 1319 | 0,6619 | +1,97 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repositorio ocupa 3,9 GB en safetensors y el modelo base es de 2B parametros, pero el recuento de parametros del checkpoint no esta verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan estimarlo.
- Opciones de despliegue: `transformers` (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2` | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0,6816 | MIT | Hugging Face, 76 descargas |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | 0,6619 | No disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion documentada es contra el propio modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo declara como `Research artifact` y remite a los informes del estudio para el alcance; no esta validado para produccion.
- Sesgos conocidos: no disponibles; el ajuste sobre un dataset de 388 filas puede introducir sesgos de estilo o de distribucion de problemas de GSM8K.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la precision del 68,16 % en `id` implica que aproximadamente un tercio de las respuestas son incorrectas.
- Limitaciones de contexto e idioma: solo se evalua `id` y `en`; no hay evidencia de generalizacion a otros idiomas. La ventana de contexto efectiva no se documenta, solo `max_length` de entrenamiento de 3072.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar la licencia del modelo base antes de explotarlo comercialmente.
- Caveat de evaluacion: el scorer `numeric_match_locale` mide coincidencia numerica, no correccion del razonamiento; las cifras no equivalen a exactitud de la cadena de razonamiento.
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir de el.
- `train_on_inputs: True` puede favorecer respuestas que repiten el formato del prompt, con riesgo de sobreajuste al estilo del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
