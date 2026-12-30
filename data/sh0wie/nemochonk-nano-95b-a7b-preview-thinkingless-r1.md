# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless-r1

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Thinkingless-r1 es un conjunto de adaptadores LoRA de rango 1 publicados por el usuario sh0wie sobre el checkpoint cuantizado `sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX`, una variante de Mistral 5 Nano Preview con arquitectura LatentMoE. El objetivo del adaptador no es mejorar la calidad del modelo base, sino reducir el numero de tokens de razonamiento generados dentro de las etiquetas think sin degradar la tasa de acierto en tareas de codigo, matematicas y logica.

La propuesta tecnicamente llamativa es que se trata de un ajuste sin entrenamiento: cada adaptador ocupa 85,6 KiB en safetensors BF16 y se obtiene en una sola pasada por las capas 0 a 37 del modelo, midiendo la activacion de la capa `mlp.shared_experts.w2` (la `shared_expert.down_proj` de Nano) en seis capas tardias del LatentMoE (30, 32, 33, 34, 36 y 37) y resolviendo un ridge dual en forma cerrada. El adaptador se aplica solo durante el bloque de razonamiento gracias a las escalas `think_lora_scale: 1.0` y `answer_lora_scale: 0.0`, de modo que el prefill, las respuestas y las llamadas a herramientas usan los pesos originales.

Es relevante ahora porque demuestra una via barata (aprox. 69 segundos de calibracion en un Apple M4 Max, 4,7 GiB de RSS maximo) para controlar el numero de tokens de razonamiento de un MoE de 95B con 7B activos en Apple Silicon mediante MLX, en lugar de distribuir un fork completo de 49 GiB. El modelo base esta en fase Preview y el repositorio de esta release aun no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 (weight-space programming) sobre checkpoint Mistral 5 Nano Preview con arquitectura LatentMoE |
| Parametros totales | 95B en el modelo base (segun el identificador NemoChonk-Nano-95B) |
| Parametros activos | A7B, es decir, unos 7B activos en el MoE segun el identificador; no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se exporta en BF16; el checkpoint base esta cuantizado en Q4 con esquema MXFP4 y MTP segun el identificador del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tres ficheros de 85,6 KiB con `lora_a` y `lora_b` en BF16 y metadatos `think_lora_scale` y `answer_lora_scale`) |

## Arquitectura y entrenamiento

El adaptador actua sobre la capa `mlp.shared_experts.w2` de seis capas tardias conservadas en el orden `30, 32, 33, 34, 36, 37`. El procedimiento, que el autor describe como de cero pasos de gradiente, consta de cuatro fases: primero se transmiten por streaming las capas 0 a 37 en MLX, con un pico de 4,7 GiB de RSS, sobre 12 trazas largas y verbosas y 12 trazas concisas del bloque de razonamiento de Terminal-Bench 2.1. Despues se calcula la direccion de steering de la lectura de salida mediante `d_out = sign(dot(ffn_conn.write_weight, model.head_read_weight)) * normalize((lm_head["[/THINK]"] - mean(lm_head[hesitation_tokens])) * model.norm)`, donde los tokens de hesitacion considerados son `Wait`, ` Wait`, ` Hmm`, ` Actually`, `Alternatively`, ` Alternatively`, ` Maybe`, ` Hold`, ` However` y ` Oh`.

En tercer lugar se ajusta una sonda lineal ridge dual en forma cerrada en el espacio de entrada de 4096 dimensiones de `shared_experts.w2` de cada capa, con etiquetas `X_early -> 0` y `X_loop -> 1` y regularizacion `lambda=500`. La selectividad medida, definida como la ratio de activacion `loop` frente a `early`, se situa entre 18:1 y 24:1 en las seis capas (puntuacion de selectividad de +5,65 a +6,37). Por ultimo se exportan los factores `lora_a` y `lora_b` de rango 1 en BF16 junto con los metadatos de escala que permiten aplicarlo solo durante el bloque think. Se publican tres niveles de intensidad con alpha efectivo 0,126 (light), 0,168 (default) y 0,224 (fast).

## Capacidades

- Reduccion controlada del razonamiento: recorta de forma medible los tokens emitidos dentro de las etiquetas think, con peticiones de fuerza configurable por peticion mediante `think_lora_scale` de 0,0 a 1,0.
- Preservacion del comportamiento fuera del bloque think: con `reasoning_effort="off"` y `answer_lora_scale: 0.0` la salida es identica bit a bit a la del modelo base (74 frente a 74 tokens, `exact_match=True`).
- Capacidades heredadas del modelo base: generacion de texto y razonamiento multi-paso, que en los bancos de prueba del autor cubren codigo Python, matematicas y logica.
- Soporte de codigo: los 12 sondas retenidas incluyen tareas de programacion como ordenacion por semver, parseo de direcciones IP con CIDR, gestion de comillas en CSV y correccion de busqueda binaria.
- Llamadas a herramientas: el autor indica que las llamadas a herramientas usan los pesos base sin tocar, aunque no se documenta el formato exacto de function calling.
- Despliegue con recarga en caliente: los adaptadores se cargan desde `~/.chonkmetal/adapters/` y se recargan sin reiniciar el servidor mediante `POST /v1/adapters/reload`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reduccion del coste en produccion sobre modelos de razonamiento: aplicando `thinkingless-r1` sobre el checkpoint Mistral 5 Nano Preview se han medido reducciones del 37,6 % en tokens de razonamiento y del 27,3 % en tiempo de pared en 12 sondas retenidas, lo que se traduce directamente en menos tokens facturados.
- Agentes de terminal y automatizacion de shell: el procedimiento de calibracion se construye a partir de trazas de Terminal-Bench 2.1, por lo que el adaptador esta orientado a flujos agente donde el bloque think se alarga por bucles de duda; la variante `light` mantiene 20/20 aciertos en el conjunto combinado segun la ficha.
- Ajuste fino de presupuesto de razonamiento por peticion: `think_lora_scale` permite de 0,0 a 1,0 en cada llamada a `/v1/chat/completions`, de modo que un enrutador puede aplicar el valor bajo en consultas simples y desactivar el adaptador en tareas complejas.
- Despliegue en Apple Silicon con memoria limitada: los adaptadores pesan 85,6 KiB cada uno y se calibran con 4,7 GiB de pico de RSS en un M4 Max, lo que evita alojar un fork completo de 49 GiB en maquinas con 128 GB o menos de memoria unificada.
- Experimentacion academica en control de trayectorias de razonamiento: la combinacion de sonda ridge en forma cerrada, seleccion de capas y rango 1 es un metodo reproducible (script `make_thinkingless_r1.py`) para estudiar donde reside el comportamiento de bucle en un LatentMoE.
- Entornos de evaluacion comparativa internos: el autor incluye los JSON `eval_heldout_12.json`, `eval_dev_8.json` y `eval_dev_sweep_8.json`, utiles como arnes reproducible para medir el compromiso entre ahorro de tokens y exactitud antes de tocar otros componentes de la pila.

## Benchmarks y rendimiento

Evaluados en Apple M4 Max de 128 GB con `temperature=0.0` y `reasoning_effort=low`. Conjunto retenido de 12 sondas de codigo, matematicas y logica (`eval_heldout_12.json`):

| Adaptador | Aciertos | Tokens de razonamiento | Delta frente a base | Tokens totales | Tiempo |
| --- | ---: | ---: | ---: | ---: | ---: |
| `base` | 12/12 | 3.860 | 0,0 % | 5.435 | 69,2 s |
| `thinkingless-r1-light` (0,126) | 12/12 | 2.918 | -24,4 % | 4.516 | 58,9 s |
| `thinkingless-r1` (0,168) | 12/12 | 2.409 | -37,6 % | 3.937 | 50,3 s |
| `thinkingless-r1-fast` (0,224) | 12/12 | 1.915 | -50,4 % | 3.441 | 45,6 s |

Conjunto de desarrollo de 8 sondas, incluida la trampa de automata `regex_div3` (`eval_dev_8.json`, `eval_dev_sweep_8.json`):

| Adaptador | Aciertos | Tokens de razonamiento | Delta frente a base | Tiempo |
| --- | ---: | ---: | ---: | ---: |
| `base` | 8/8 | 5.709 | 0,0 % | 98,3 s |
| `thinkingless-r1-light` (0,126) | 8/8 | 5.147 | -9,8 % (-35,7 % excluyendo `regex_div3`) | 93,1 s |
| `eff_0.182` (`tl-ridge-a28 * 0.65`) | 7/8 (falla `regex_div3`) | 2.592 | -54,6 % | 56,4 s |
| `thinkingless-r1-fast` (0,224) | 7/8 (falla `regex_div3`) | 1.175 | -79,4 % | 31,6 s |

Ejemplos de reduccion individual con `thinkingless-r1-fast` en el conjunto retenido: `semver_sort` de 892 a 212 tokens (-76,2 %, acierto), `ip_cidr` de 839 a 244 (-70,9 %, acierto), `math_prob` de 153 a 83 (-45,8 %, acierto), `csv_quote` de 587 a 327 (-44,3 %, acierto) y `bugfix_bsearch` de 55 a 55 (0,0 %, acierto).

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador en si no anade requisitos apreciables: cada fichero safetensors ocupa 85,6 KiB en BF16 y el sobrecoste de inferencia proviene solo del modelo base cuantizado en Q4 MXFP4.
- Memoria: el mapa base del modelo pesa 49 GiB segun la ficha, por lo que se necesita un Mac con memoria unificada de 64 GB como minimo y 128 GB recomendados para trabajar con el contexto y los adaptadores cargados.
- GPU validadas en la documentacion: Apple M4 Max de 128 GB. No se han publicado mediciones en A100, H100, RTX 4090 ni otras GPU discretas.
- Opciones de despliegue: servidor `chonkmetal` con MLX, con API compatible con `/v1/chat/completions` y recarga en caliente de adaptadores mediante `POST http://127.0.0.1:8080/v1/adapters/reload`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Calibracion del adaptador: unos 69 segundos y 4,7 GiB de RSS maximo en un M4 Max, con streaming de las capas 0 a 37 en MLX.
- Latencia y rendimiento observados en el conjunto retenido de 12 sondas: 69,2 s con el modelo base, 58,9 s con `light`, 50,3 s con el valor por defecto y 45,6 s con `fast`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| NemoChonk-Nano-95B-A7B-Preview-Thinkingless-r1 | Adaptador de 85,6 KiB sobre un MoE de 95B totales y 7B activos | no disponible | 12/12 retenido y 8/8 en desarrollo con `light` | Apache 2.0 | Hugging Face, formato MLX safetensors |
| NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX (modelo base) | 95B totales, 7B activos | no disponible | 12/12 retenido con 3.860 tokens de razonamiento | Apache 2.0 | Hugging Face, formato MLX cuantizado |
| Adaptadores `thinkingless-r1-light` / `-fast` del mismo repositorio | 85,6 KiB cada uno | no disponible | `-light` 20/20 combinado; `-fast` 19/20 combinado con -67,7 % de tokens | Apache 2.0 | Hugging Face, formato MLX safetensors |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base sigue siendo un Preview; el autor advierte que la calibracion debe repetirse con `make_thinkingless_r1.py` sobre la version final no Preview.
- La evaluacion cubre 20 sondas de un solo turno de Python, matematicas y logica, no una suite completa de Terminal-Bench 2.1 ni SWE-bench Verified.
- La variante agresiva de 0,224 cierra demasiado pronto en el automata regex de divisibilidad por 3 (`regex_div3`, 7/8 en desarrollo); para automatas o demostraciones multi-paso se recomienda la variante `light` de 0,126.
- El steering uniforme de unembedding (`tl-unembed`) sin la puerta ridge obtuvo peores resultados y provoco bucles sin fin en `regex_div3`.
- Las llamadas a herramientas y el prefill no pasan por el adaptador cuando `answer_lora_scale` es 0,0, por lo que el ajuste no afecta al formato de function calling; cualquier mejora esperada en esa parte no esta respaldada.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos, cobertura de idiomas ni longitud de contexto del modelo base en la informacion disponible.
- La licencia Apache 2.0 del adaptador es permisiva para uso comercial, pero conviene verificar la licencia del checkpoint base Mistral 5 Nano Preview antes de redistribuir el modelo cuantizado completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless-r1
- Modelo base: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Servidor de inferencia `chonkmetal`: https://github.com/eyaltoledano/chonkmetal
