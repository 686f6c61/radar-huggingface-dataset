# ZMC2019/glm53-alloc-ckpts

## Resumen

`ZMC2019/glm53-alloc-ckpts` es un repositorio de checkpoints cuantizados de GLM-5.3-Flash (modelo base de zai-org) publicados por el usuario ZMC2019 bajo licencia MIT. No es un modelo entrenado desde cero, sino un estudio de asignacion de bits (allocation study) que aplica cuantizacion trellis-coded (TCQ) en estilo QTIP sobre los pesos FP8 oficiales, con presupuestos de bytes distintos por checkpoint. El objetivo es reducir el tamano de un modelo MoE de gran escala manteniendo la fidelidad respecto al original FP8, medida como KL generativa.

El checkpoint principal es `alloc72/`, de 72,0 GB en tensores mas 1,27 GB de embedding en bf16 exacto, con tasas por experto entre 1,0 y 4,0 bpw (media ponderada 1,758 bpw) y modulos densos entre 3 y 6 bpw. El repositorio incluye ademas `alloc63/` (control de igual presupuesto de bytes), `base/` (referencia uniforme a 1,5 bpw), `alt/` (ancla de baja tasa a 1,0 bpw) y `mix/` (material de intercambio para pruebas intra-capa). La capa MTP (capa 45) no esta incluida en ningun checkpoint.

Su relevancia es metodologica: documenta un procedimiento completo de asignacion de bits por experto y por modulo basado en barridos de sensibilidad y optimizacion convexa, con evaluacion de calidad mediante KL frente a FP8 y acuerdo top-1, y con instrucciones de despliegue sobre sglang en 4 GPU consumer de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base GLM-5.3-Flash); cuantizacion TCQ estilo QTIP con trellis bitshift de L = 12 estados y LUT gaussianas |
| Parametros totales | No disponible (el repo indica 288 expertos por capa MoE en la capa 45; el total no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens en la configuracion por defecto del stack de referencia; 65.536 tokens en la configuracion que funciona con alloc72 en 4x RTX A5000 |
| Tipos de cuantizacion | TCQ (trellis-coded quantization) con tasas por experto de 1,0 a 4,0 bpw y por modulo denso de 3 a 6 bpw; embedding y lm_head en bf16 exacto en alloc72 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, con codebooks TCQ almacenados en `config.json`; shards por (kind, part): `attn_L`, `mlp_L`, `experts_L`, `misc_*` |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, un transformer con capas MoE de 288 expertos enrutados (confirmado al menos en la capa 45, que corresponde al modulo MTP). Este repositorio no entrena el modelo: cuantiza los pesos FP8 oficiales mediante TCQ con trellis bitshift de 12 estados y LUT gaussianas aleatorias cuyos codebooks se guardan en `config.json`. La cuantizacion de expertos usa LDLQ sobre hessianas ponderadas por gate tras una rotacion de Hadamard aleatoria, con shrinkage para expertos raros y refit de escalas por fila; las estadisticas FP8 provienen de capturas fp8-v1. Los modulos densos usan hessianas de probe-fp8.

La asignacion de bits se hizo en cinco fases: barridos de sensibilidad intercambiando grupos de modulos entre `base` y `alt` (capas MoE individuales, leave-one-out en bloques de 6 capas, bloques de atencion, grupos densos y mitades de expertos intra-capa); estimacion de una constante c por capa (delta de KL por unidad de error de distorsion-tasa, como punto medio de las estimaciones single-swap y leave-one-out); asignacion mediante greedy sobre envolvente convexa de menus RD por experto y por modulo bajo el presupuesto de bytes, sin bajar de la tasa `alt` probada; cuantizacion; y ensamblado con `assemble.py --per-part`, con permutacion de expertos balanceada para EP y filas de router permutadas en consecuencia. El modelo aditivo sobreestima la ganancia: la ganancia realizada fue aproximadamente el 42 % de la prediccion para alloc63 y el 52 % para alloc72. Las medias de bpw se ponderan 2:1 sobre w13 (gate+up) y w2 (down).

## Capacidades

- Generacion de texto y razonamiento de cadena larga, segun las trayectorias de razonamiento y codigo usadas para la evaluacion de calidad.
- Generacion de codigo, implicita en el conjunto de evaluacion (trayectorias de coding).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Decodificacion especulativa: prevista mediante compresion separada de la capa MTP (capa 45), no incluida aun en estos checkpoints.

## Casos de uso

- Investigacion en cuantizacion de MoE: el repositorio sirve como referencia reproducible de asignacion de bits por experto y por modulo, con planes (`plan_<tag>.pt`, `dense_<tag>.json`) y scripts de ensamblado, para comparar metodos de asignacion frente a tasas uniformes.
- Despliegue de un MoE grande en hardware consumer: `alloc72` cabe en 4x RTX A5000 de 24 GB con TP4 en atencion y EP4 en expertos, con 20,7 GB de pesos por GPU y 1,13 GB libres por GPU usando los parametros documentados.
- Servido de alta concurrencia con contexto largo: con `--context-length 65536` y `--max-running-requests 8` en el stack sglang `glm-fp8`, se pueden atender hasta 8 peticiones concurrentes con ventanas de 64k tokens.
- Evaluacion de fidelidad frente a FP8: uso de las metricas de KL generativa y acuerdo top-1 para decidir si un checkpoint comprimido es aceptable antes de sustituir al modelo original en un pipeline existente.
- Control experimental de presupuesto de bytes: `alloc63` y `base` comparten 63,10 GB, lo que permite aislar el efecto del metodo de asignacion frente a la tasa uniforme en experimentos controlados.
- Barrido de sensibilidad por capa: `mix/` y `alt/` permiten reproducir pruebas intra-capa e intercambios de subconjuntos de expertos para estudiar que capas toleran tasas mas bajas.
- Decodificacion especulativa futura: cuando se publique la compresion de la capa MTP, estos checkpoints podrian combinarse con ella para acelerar la generacion, aunque hoy esa pieza no esta disponible.

## Benchmarks y rendimiento

Calidad medida como KL generativa (FP8 frente a estudiante) sobre tokens generados por el modelo en trayectorias largas de razonamiento y codigo.

Filas de sensibilidad (64 filas, 1,1 M de tokens; filas usadas para ajustar la asignacion):

| Checkpoint | Gen KL | vs base | IC 95 % (bootstrap por grupos) |
|---|---|---|---|
| base | 0,1439 | — | ±0,0001 (ejecuciones replicadas) |
| alloc63 | 0,1073 | −25,4 % | [−30 %, −21 %] |
| alloc72 | 0,0849 | −41,0 % | [−49 %, −34 %] |

Filas de validacion retenidas (no usadas en el ajuste; 116 filas con tokens generados, 2,14 M de tokens generados):

| Checkpoint | Gen KL | vs base | IC 95 % (bootstrap por grupos) | Acuerdo top-1 con FP8 |
|---|---|---|---|---|
| v4 (mezcla previa 4-bit/2-bit) | 0,1992 | +52,2 % | [+39 %, +67 %] | 0,882 |
| base | 0,1310 | — | — | 0,900 |
| alloc63 | 0,0998 | −23,8 % | [−27 %, −21 %] | 0,916 |
| alloc72 | 0,0784 | −40,1 % | [−45 %, −36 %] | 0,926 |

Comprobacion greedy: argmax offline en la ultima posicion coincide con el token greedy del servidor en 121/121 casos para alloc72 y 120/121 para alloc63.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `alloc72` ocupa 20,7 GB de pesos por GPU en un despliegue TP4 + EP4 sobre 4 GPU; `base` y `alloc63` (63,10 GB de tensores) caben con los ajustes por defecto del stack de referencia.
- GPU recomendadas: 4x RTX A5000 de 24 GB es la configuracion validada para `alloc72`. No hay datos de despliegue en A100, H100 u otras GPU en la informacion disponible.
- GPU consumer: si, `alloc72` cabe en 4x RTX A5000 de 24 GB con los parametros indicados; no hay datos para GPU de 16 GB o inferiores.
- Opciones de despliegue: sglang en la rama `glm-fp8` con el metodo de cuantizacion `glm_tcq` (stack de referencia; bundle y parches en el dataset `ZMC2019/glm53-compress-probe`, ruta `alloc/study/code/`). Los expertos enrutados permanecen comprimidos y se decodifican dentro del GEMM fusionado de MoE; el resto de capas lineales se decodifican a bf16 una sola vez al cargar. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servido validados para `alloc72` en 4x RTX A5000: `--mem-fraction-static 0.95`, `--max-total-tokens 131072`, `--context-length 65536`, `--max-running-requests 8`, `--cuda-graph-max-bs-decode 8`, `--max-mamba-cache-size 10`. Deja 1,13 GB libres por GPU.
- Un motor personalizado que mantenga el embedding en CPU y no descomprima los pesos densos a bf16 liberaria unos 3 GB por GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano en tensores | Contexto | Calidad (Gen KL vs FP8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alloc72` | 72,0 GB + 1,27 GB embedding bf16 | 131k por defecto; 65k en 4x A5000 | 0,0784 (val) | MIT | Publico en HF |
| `alloc63` | 63,10 GB | 131k por defecto | 0,0998 (val) | MIT | Publico en HF |
| `base` | 63,10 GB | 131k por defecto | 0,1310 (val) | MIT | Publico en HF |
| `alt` | 41,9 GB | No disponible | No disponible | MIT | Publico en HF |

No se dispone de datos de modelos externos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La capa MTP (capa 45, MoE de 288 expertos mas eh_proj, enorm y hnorm) no esta incluida en ningun checkpoint, por lo que la decodificacion especulativa no esta disponible con estos pesos.
- El modelo aditivo de asignacion sobreestima la ganancia real: la ganancia realizada fue aproximadamente el 42 % de la prediccion para alloc63 y el 52 % para alloc72, lo que indica que las predicciones de ahorro deben tomarse con cautela.
- `alloc72` no arranca con los ajustes por defecto del stack de referencia: el prefill de warmup agota la memoria en 4x RTX A5000 y requiere reducir el contexto a 65.536 tokens y limitar las peticiones concurrentes a 8.
- El despliegue depende de una rama no estandar de sglang (`glm-fp8`) con el metodo `glm_tcq`; no hay soporte documentado en otros motores de inferencia.
- El repositorio tiene 0 descargas y 0 likes, y los checkpoints se describen como privados; no hay validacion externa de la calidad mas alla de las metricas del autor.
- La evaluacion de calidad se limita a KL generativa y acuerdo top-1 frente a FP8 sobre trayectorias de razonamiento y codigo; no hay benchmarks estandar ni evaluacion multilingue.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, sin restricciones adicionales documentadas, pero el uso comercial del modelo base GLM-5.3-Flash debe verificarse en su propia licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZMC2019/glm53-alloc-ckpts
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Dataset con detalles del estudio (planes, codigo, README de asignacion): https://huggingface.co/datasets/ZMC2019/glm53-compress-probe
