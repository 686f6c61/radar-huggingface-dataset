# sdivyanshu90/alias-prism-model

## Resumen

AliasPrism (`sdivyanshu90/alias-prism-model`) es un adaptador LoRA sobre el modelo base `google/gemma-4-E4B-it` que resuelve un problema muy concreto de observabilidad: dado un flujo de telemetria agregado (`agg_series`, `window_sec`, `micro_step_sec`, `agg_mode`, `bounds`), clasifica la ambiguedad exacta de esa agregacion (`unambiguous`, `timing_aliased`, `amplitude_aliased`, `nyquist_aliased`) y genera testigos `micro_trace[]` distintos y consistentes con la conservacion de la serie. El objetivo es impedir narrativas de "causa raiz unica" cuando la agregacion temporal ha destruido informacion.

El modelo combina tres piezas: un LoRA de planificacion epistemica (`r=16`, `alpha=32`, `lr=2e-4`, 4 epocas, 258 modulos lineales dentro de `language_model`, 34.881.536 parametros entrenables de 7.975.982.368 totales, con torres de vision y audio congeladas), una cabecera de comprobacion algebraica que el propio LoRA emite de forma autorregresiva antes de predecir la clase, y un proyector de testigos ciego (`src/witness_projector.py`) sin ninguna llamada a `classify_ambiguity()`.

Es relevante porque demuestra un patron poco comun: separar la decision simbolica (el plan del LoRA) de la realizacion (el proyector ciego), de modo que una clase erronea o un patron infactible falla la verificacion directamente. El repo ocupa 0,2 GB, esta bajo licencia Apache 2.0 y solo declara ingles como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (`google/gemma-4-E4B-it`), con cabecera de comprobacion algebraica y proyector de testigos externo |
| Parametros totales | 7.975.982.368 (modelo base); adaptador LoRA de 34.881.536 parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el snippet de ejemplo usa `dtype=torch.bfloat16`) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el modelo base se carga por separado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, entrenado durante 4 epocas con tasa de aprendizaje 2e-4 sobre 258 modulos lineales del `language_model`, dejando congeladas las torres de vision y audio del modelo base. El checkpoint base fijado es `google/gemma-4-E4B-it` en la revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. El dataset de entrenamiento es `sdivyanshu90/alias-prism-data`.

La innovacion tecnica principal es la "Zero Oracle Classification": antes de predecir `ambiguity_class` y `patterns[]`, el LoRA emite de forma autorregresiva una comprobacion de conservacion compacta. Para `mean_minmax` usa la identidad reducida `span = max - min`, `d = min(mean - min, max - mean)` y `d * k == span`, que se cumple si y solo si el multiconjunto es unico (`timing_aliased`). Para `sum`/`mean` emite `s` junto a `lo*k..hi*k` y `s % k`. Para `last_sample` emite `hi`, `mx = max(agg_series)` y `sp = (hi - mx >= 2)`.

El proyector de testigos (`src/witness_projector.py`) no contiene ninguna llamada a `classify_ambiguity()`: solo materializa los nombres de patron exactos que emite el LoRA, o devuelve un centinela vacio invalido `[]` si el patron es infactible. Esta separacion es lo que hace que las clases erroneas, las salidas de historia unica en flujos con aliasing, el exceso de cobertura en flujos no ambiguos o los patrones infactibles fallen la verificacion.

## Capacidades

- Clasificacion exacta de ambiguedad en telemetria agregada en cuatro clases: `unambiguous`, `timing_aliased`, `amplitude_aliased`, `nyquist_aliased`.
- Generacion de testigos `micro_trace[]` distintos y consistentes con la conservacion de la serie agregada.
- Razonamiento aritmetico guiado mediante una cabecera de comprobacion explicita emitida antes de la respuesta (`d * k == span`, `s % k`, `sp = (hi - mx >= 2)`).
- Cumplimiento estricto de esquema JSON: tasa de JSON valido de 1.0000 en las tres particiones evaluadas.
- Robustez a cambios de modo de agregacion (`agg_mode_swap`) y de holgura (`slack_shift`), con 1.00 en los 100 pares contrafactuales.
- Capacidad multilingue: no disponible; solo se declara ingles.
- Tool calling, function calling y modo agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Monitorizacion de infraestructura con agregacion de metricas: dado un flujo de `agg_series` con `window_sec` y `micro_step_sec` conocidos, el modelo distingue si un pico es real (`unambiguous`) o un artefacto de aliasing temporal (`timing_aliased`), evitando alertas basadas en causas raiz falsas.
- Auditoria de pipelines de telemetria: el modelo emite la comprobacion algebraica `d * k == span` o `s % k` como rastro verificable, de modo que un revisor puede reproducir la clasificacion sin confiar en el modelo.
- Analisis forense de incidentes: ante una serie agregada de la que solo se conserva el resumen, el modelo genera varios `micro_trace[]` compatibles con la conservacion, lo que permite descartar hipotesis de causa unica.
- Validacion de sistemas de alertado: los patrones `agg_mode_swap` y `slack_shift` con resultado 1.00 permiten usar el modelo como oraculo de regresion cuando cambia la configuracion de agregacion del sistema de metricas.
- Deteccion de aliasing de Nyquist en sensores: la clase `nyquist_aliased` cubre casos en los que la frecuencia de muestreo efectiva es insuficiente respecto a la senal, util en monitorizacion industrial y de fabricacion (el conjunto independiente incluye series de tipo `fab_etch_mtorr`).
- Generacion de datos sinteticos con garantias de conservacion: el proyector ciego solo materializa patrones factibles, por lo que las trazas generadas son validas por construccion y sirven para entrenar o evaluar otros clasificadores.
- Integracion en pipelines de observabilidad como paso de preprocesado: el modelo actua como planificador que produce un plan JSON estructurado, y el proyector lo convierte en trazas, lo que facilita insertarlo entre la ingesta de metricas y el sistema de analisis.

## Benchmarks y rendimiento

Resultados ejecutados con intervalos de confianza bootstrap al 95% sobre 2.000 remuestreos y replay de recarga exacta `240/240 = 1.0000`:

| Split | Joint pass | Macro-F1 | Exact proj | Pattern fid. | Diversidad (`aliased`) | Overhedge (`unambig`) | JSON valido | Esquema realizado | Joint / F1 sin ajuste (lift, IC 95%) | `agg_mode_swap` | `slack_shift` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Validacion (`n=240`) | 0.9833 | 0.9895 | 0.9875 | 0.9875 | 0.9833 | 0.0000 | 1.0000 | 0.9875 | 0.4417 / 0.4383 (+0.5417, +0.479..+0.604) | 1.00 (20/20) | 1.00 (20/20) |
| Test congelado (`n=240`) | 0.9875 | 0.9936 | 0.9875 | 0.9875 | 0.9833 | 0.0000 | 1.0000 | 0.9875 | 0.3875 / 0.3812 (+0.6000, +0.538..+0.663) | 1.00 (20/20) | 1.00 (20/20) |
| Independiente (`n=120`) | 0.9917 | 0.9958 | 0.9917 | 0.9917 | 1.0000 | 0.0000 | 1.0000 | 0.9917 | 0.4417 / 0.4459 (+0.5500, +0.458..+0.633) | 1.00 (10/10) | 1.00 (10/10) |

Baselines deterministas en test congelado:

| Baseline | Joint | Macro-F1 | Lift de AliasPrism |
|---|---|---|---|
| `naive_single_story` | 0.2500 | 0.1000 | +0.7375 |
| `naive_const_rule` | 0.0792 | 0.1660 | +0.9083 |
| `naive_mode_only` | 0.3500 | no disponible | +0.6375 |

Ablaciones controladas:

| Variante | Val joint / F1 | Test joint / F1 | Ind joint / F1 | `slack_shift` (val/test/ind) |
|---|---|---|---|---|
| LoRA JSON directo (`ep4`, sin proyector) | 0.3750 / 0.7588 | no disponible | no disponible | no disponible |
| Planner v1 (sin cabecera de comprobacion) | 0.8375 / 0.8978 | 0.8417 / 0.9047 | 0.8917 / 0.9333 | 0.00 / 0.00 / 0.00 |
| Planner v2 (comprobacion `s_min..s_max` de 3 digitos) | 0.9542 / 0.9741 | 0.9542 / 0.9718 | 0.9417 / 0.9680 | 0.70 / 0.70 / 0.50 |
| Planner v3 (`d*k == span`, version publicada) | 0.9833 / 0.9895 | 0.9875 / 0.9936 | 0.9917 / 0.9958 | 1.00 / 1.00 / 1.00 |
| Planner v3 + parche de 1 epoca (rechazado) | 0.9792 / 0.9893 | 0.9750 / 0.9870 | 0.9750 / 0.9871 | 1.00 / 0.90 / 1.00 |

## Requisitos de hardware

- El adaptador pesa 0,2 GB y se aplica sobre `google/gemma-4-E4B-it`, de 7.975.982.368 parametros totales. La VRAM necesaria viene determinada casi por completo por el modelo base, no por el LoRA.
- El snippet oficial carga el base en `torch.bfloat16` con `device_map="auto"` y `attn_implementation="eager"`. Con pesos en bf16, el modelo base ronda los 16 GB de VRAM, por lo que no cabe en GPUs de consumo de 8-12 GB sin cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo base en bf16 requiere GPUs de 24 GB o superiores (clase RTX 4090, A100 40/80 GB, H100).
- Opciones de despliegue: el flujo documentado usa `transformers` (`AutoModelForMultimodalLM`), `peft` (`PeftModel`) y `huggingface_hub`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el adaptador se distribuye como pesos PEFT, no como GGUF.
- Latencia y throughput: no disponibles. El unico dato de reproducibilidad es el replay de recarga exacta `240/240`.
- Nota practica: la ruta de inferencia incluye codigo Python propio (`src/alias_plan_v3_prompt.py`, `src/witness_projector.py`), por lo que el despliegue requiere empaquetar esos modulos junto al adaptador.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de la misma categoria en la informacion disponible. Los unicos puntos de referencia son los baselines deterministas del propio autor, que no son modelos de lenguaje sino heuristicas:

| Referencia | Joint (test congelado) | Macro-F1 | Naturaleza |
|---|---|---|---|
| AliasPrism | 0.9875 | 0.9936 | LoRA sobre Gemma 4 E4B + proyector ciego |
| `naive_single_story` | 0.2500 | 0.1000 | Heuristica determinista |
| `naive_const_rule` | 0.0792 | 0.1660 | Heuristica determinista |
| `naive_mode_only` | 0.3500 | no disponible | Heuristica determinista + proyector ciego |

No hay datos disponibles sobre alternativas comparables en clasificacion de ambiguedad de telemetria agregada.

## Limitaciones y advertencias

- Tasa de fallo total de 8 sobre 600 casos en las tres particiones. Ejemplos documentados: en test congelado, `d05-edge_tx_mbps-g17-timing_aliased` emitio la etiqueta fuera de vocabulario `"mixed"` sobre ventanas mixtas `t+u`, pese a que la comprobacion aritmetica era correcta; en el conjunto independiente, `ind-fab_etch_mtorr-c08-unambiguous` etiqueto mal los limites exactos `15` y `285` como `:t` en lugar de `:u`.
- El modelo solo declara soporte de ingles (`en`), lo que limita su uso en entornos con telemetria o anotaciones en otros idiomas.
- El dominio es estrecho: clasificacion de ambiguedad de series agregadas y generacion de testigos. No es un modelo de proposito general y no hay informacion sobre tool calling, agentes o capacidades multimodales efectivas, pese a que el base sea multimodal.
- La evaluacion se realizo sobre conjuntos pequenos (240, 240 y 120 ejemplos), por lo que los intervalos de confianza son amplios y la generalizacion a otras distribuciones de telemetria no esta demostrada.
- La licencia Apache 2.0 del adaptador no exime de revisar los terminos del modelo base `google/gemma-4-E4B-it`, que se distribuye por separado y puede tener condiciones propias.
- El LoRA emite etiquetas de razonamiento y una cabecera de comprobacion en texto; un fallo de formato o una etiqueta fuera de vocabulario invalida la salida completa, como muestra el caso `"mixed"`.
- El proyector de testigos debe ejecutarse junto al modelo: sin el, el LoRA JSON directo cae a un joint de 0.3750 en validacion.
- Riesgo de alucinacion en el sentido habitual: no aplica igual que en generacion libre, pero el modelo puede producir clases o patrones plausibles que no se corresponden con la serie; la verificacion la aporta el proyector ciego, no el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/alias-prism-model
- Dataset: https://huggingface.co/datasets/sdivyanshu90/alias-prism-data
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it (revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
