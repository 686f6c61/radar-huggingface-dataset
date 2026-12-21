# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8

## Resumen

Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8 es un drafter de decodificación especulativa (speculative decoding) de tipo DFlash-2, desarrollado por nxtlvltech, que se acopla como modelo auxiliar a `meta-models/Muse-Glimmer-1.5-30B` y a su variante cuantizada `meta-models/Muse-Glimmer-1.5-30B-INT4`. No es un modelo generativo completo: su función es proponer tokens candidatos que el modelo objetivo verifica, acelerando la inferencia de forma matemáticamente sin pérdida (con `temp > 0` preserva la distribución exacta del objetivo y con `temp = 0` coincide con su argmax token a token).

La pieza diferencial es que se trata de un drafter "full-weight unfrozen": sus 2.772.159.744 parámetros son entrenables en las 5 capas DFlash-2, con solo `embed_tokens` y `lm_head` congelados, lo que supone 32,4 veces más parámetros entrenables que el drafter LoRA de la fase 7 del mismo autor. Se entrenó íntegramente en VRAM sobre 8 GPU Intel Arc Pro B70 de 32 GiB con capturas on-policy del modelo objetivo y 6.000 prompts procedentes de 11 datasets públicos, con verificación de cero coincidencias exactas y cero solapamientos de 8-gramas frente a los conjuntos de evaluación.

Su relevancia actual es doble: por un lado, ataca el cuello de botella de latencia en despliegues de un modelo de 30B en hardware Intel Arc, donde el throughput es la métrica crítica; por otro, publica tanto `safetensors` como GGUF nativo de `llama.cpp` (`arch=dflash`), lo que facilita su integración en motores de inferencia estándar. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash-2 (drafter de decodificación especulativa), 5 capas, 81 tensores |
| Parámetros totales | 2.772.159.744 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--context 131072` en el servidor, no es una spec del drafter) |
| Tipos de cuantización | safetensors (bf16), GGUF `bf16` y `q8_0`; el motor B-Line admite `--drafter-int4` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`, `config.json`) y GGUF (`arch=dflash`) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 con el mismo layout de 81 tensores y el mismo `config.json` que el drafter asistente stock de Muse-Glimmer-1.5 de Meta, lo que lo hace intercambiable en motores que ya cargan ese formato. La innovación respecto a fases anteriores del mismo autor es el entrenamiento a peso completo de las 5 capas DFlash-2 (2,77B parámetros entrenables) en lugar de un adaptador LoRA, manteniendo congelados únicamente `embed_tokens` y `lm_head`.

El entrenamiento se realizó íntegramente en VRAM sobre 8 GPU Intel Arc Pro B70 (32 GiB) con capturas on-policy del modelo objetivo y 6.000 prompts de 11 datasets públicos. El autor declara control de contaminación con 0 coincidencias exactas y 0 solapamientos de 8-gramas frente a los conjuntos de evaluación held-out. No se especifica el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO.

La decodificación especulativa que implementa es sin pérdida: cada token propuesto se verifica contra el modelo objetivo, de modo que la distribución de salida no se altera. El repo incluye `SHA256SUMS` verificados para ambos formatos y el GGUF se convirtió con `convert_hf_to_gguf.py --target-model-dir` de `llama.cpp`, requiriendo una build con soporte Muse-Glimmer DFlash.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa sobre Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-INT4.
- Verificación sin pérdida de la distribución del modelo objetivo (`temp > 0`) y coincidencia exacta con el argmax (`temp = 0`).
- Compatibilidad de formato con el drafter stock de Meta (mismo layout de 81 tensores y `config.json`).
- Soporte de vocabulario completo de 202.048 tokens (`--draft-vocab 0`).
- Funcionamiento con anchos de árbol de borrador configurables (`--drafter-wide 15`, `--drafter-tree-wide 23`).
- Integración con el servidor `xenithium-server` de B-Line para Intel Arc Pro B70 y B60, con tensor parallel (`--tp 1/2/4`) y KV cache `int8`.
- Integración con `llama.cpp` mediante `llama-server` y `--spec-type draft-dflash`.
- Modo de razonamiento ("Thinking ON") heredado del modelo objetivo en las pruebas del autor.
- Capacidades multilingües: no disponibles como spec propia del drafter.

## Casos de uso

- Aceleración de inferencia de Muse-Glimmer-1.5-30B en Intel Arc Pro B70: el drafter se carga junto al modelo objetivo en `xenithium-server` con `--drafter`, `--drafter-int4 1` y `--draft-vocab 0`, logrando hasta 302,6 tok/s de mediana en modo greedy con 2× B70 frente a 271,2 tok/s del drafter stock (+11,6%).
- Despliegue en nodos de una sola GPU Arc Pro B70: en configuración `tw23` con `temp=1.0` el modelo alcanza 165,4 tok/s pooled y 164,7 tok/s de mediana, un +4,5% sobre el drafter stock (158,5 / 157,6), lo que resulta adecuado para entornos con una única tarjeta.
- Servicio HTTP de baja latencia para cargas interactivas: en modo greedy HTTP con 2× B70 el drafter entrega 295,4 tok/s pooled y 302,6 tok/s de mediana, útil para asistentes conversacionales donde el tiempo hasta el primer token y el throughput sostenido son críticos.
- Procesamiento por lotes en CLI: en `llama-server`/CLI con `max-new 256` y 2× B70 alcanza 364,9 tok/s pooled y 8,90 tok/step de aceptación, con un pico de 524,3 tok/s, adecuado para tareas de generación masiva offline.
- Inferencia sobre GGUF con `llama.cpp`: el repo incluye `q8_0` (2,8 GiB) y `bf16` (5,2 GiB) para usar con `llama-server -md` y `--spec-type draft-dflash`, permitiendo acelerar un modelo objetivo cuantizado `Q4_K_M` en pipelines ya basados en `llama.cpp`.
- Mezcla de dominios (matemáticas, código, chat, prosa y tool use): en el mix de 5 dominios con 1× B70 `tw15` el drafter obtiene 132,7 tok/s pooled y 5,160 tok/step, con mejoras destacadas en prosa (6,08 tok/step) y chat (+10,4%), lo que lo hace apto para aplicaciones mixtas de agentes y asistentes.
- Evaluación comparativa de drafters: al publicar resultados head-to-head frente a DBlaze-P6, DBlaze-P7 y el drafter stock en el mismo servidor B-Line `v1.4.0-rc2`, sirve como referencia reproducible para seleccionar drafter según hardware y modo de muestreo.

## Benchmarks y rendimiento

Los datos provienen de pruebas del autor sobre el servidor B-Line `v1.4.0-rc2` (`xenithium-server`, repack INT4 QAT `g256` oficial de Meta, `--draft-vocab 0`, `XEN_MUSE_QAT_HEAD=1`, `XEN_MUSE_WIRE_I8=1`, `--copy-lookup 0`, `--kv int8`, `FAULT_DELTA=0`), con 20 prompts held-out de GSM8K (`max_tokens=600`) y un mix held-out de 5 dominios. Formato: `E2E pooled / E2E median tok/s (tok/step)`.

Muestreo de model card (`temp=1.0, top_p=0.95, top_k=64`, Thinking ON):

| Hardware / Config | Meta Stock | DBlaze-P6 | DBlaze-P7 | DBlaze-P8 |
|---|---:|---:|---:|---:|
| 1× B70 `tw23` (`T=1.4`) | 158,5 / 157,6 (6,29) | 163,4 / 160,1 (6,50) | 162,6 / 162,3 (6,46) | 165,4 / 164,7 (6,58, +4,5%) |
| 1× B70 `tw15` | 154,5 / 158,6 (5,81) | 158,8 / 158,8 (6,00) | 160,8 / 164,9 (6,08) | 156,5 / 165,4 (5,92) |
| 2× B70 `tw15` | 230,1 / 228,4 (5,69) | 235,9 / 229,3 (5,86) | 243,7 / 244,3 (6,06, +7,0%) | 239,2 / 241,9 (5,94, +5,9%) |
| 2× B70 `tw23` (`T=1.4`) | 226,3 / 227,0 (6,22) | 243,0 / 241,5 (6,72) | 235,4 / 234,3 (6,49) | 240,1 / 237,7 (6,64) |
| 1× B70 mix 5 dominios (`tw15`) | 129,3 (5,028) | 135,9 (5,340, +6,2%) | 132,7 (5,198, +3,4%) | 132,7 (5,160; prosa 6,08, chat +10,4%) |

Greedy (`temp=0.0`) y CLI directo:

| Hardware / Modo | Meta Stock | DBlaze-P6 | DBlaze-P7 | DBlaze-P8 |
|---|---:|---:|---:|---:|
| 2× B70 HTTP Greedy (`tw15`) | 278,0 / 271,2 (6,83) | 291,3 / 290,2 (7,19) | 292,4 / 295,7 (7,23) | 295,4 / 302,6 (7,30, +11,6% med) |
| 1× B70 HTTP Greedy (`tw23`) | 188,4 / 186,9 (7,46) | 192,8 / 193,2 (7,66) | 193,8 / 194,8 (7,69) | 196,8 / 198,8 (7,82, +6,4% med) |
| 1× B70 HTTP Greedy (`tw15`) | 182,0 / 177,4 (6,85) | 191,6 / 192,7 (7,24) | 193,3 / 194,2 (7,29) | 194,4 / 196,9 (7,34, +11,0% med) |
| 2× B70 CLI Greedy (`max-new 256`) | 352,4 / 379,5 (8,58) | 358,5 / 385,9 (8,71) | 361,3 / 400,4 (8,78) | 364,9 / 392,4 (8,90; pico 524,3) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un drafter y no un generador autónomo. Tampoco hay mediciones en vivo de throughput en `llama.cpp` ni en motores de terceros.

## Requisitos de hardware

- VRAM estimada: el GGUF `q8_0` ocupa 2,8 GiB y el `bf16` 5,2 GiB; el repo completo mide 14,1 GB. El modo `--drafter-int4 1` del motor B-Line reduce aún más el consumo del drafter.
- GPU recomendadas: Intel Arc Pro B70 (32 GiB) y B60, únicas validadas por el autor; el entrenamiento se hizo con 8× B70.
- Configuraciones soportadas: 1× B70 (`tw23` o `tw15`) y 2× B70 (`tw15` o `tw23`), con `--tp 1` o `--tp 2`; en `TP2`/`TP4` o slots host-mode del chipset se recomienda `--drafter-tree-wide 15`.
- Compatibilidad con GPU de consumo: no disponible; no se reportan pruebas en RTX 4090 ni en otras tarjetas consumer.
- Opciones de despliegue: `xenithium-server` (B-Line) con `--drafter`, y `llama-server` con `-md` y `--spec-type draft-dflash` (requiere build de `llama.cpp` con soporte Muse DFlash).
- Latencia y throughput: hasta 302,6 tok/s de mediana en HTTP greedy con 2× B70, 8,90 tok/step de aceptación en CLI y picos de 524,3 tok/s; en 1× B70 `tw23` `temp=1.0` se logran 164,7 tok/s de mediana.
- Requisito de contexto del servidor en el ejemplo: `--context 131072` con `--kv int8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (2× B70 HTTP Greedy med) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DBlaze-P8 (este) | 2,77B | no disponible | 302,6 tok/s (7,30 tok/step) | Apache 2.0 | safetensors + GGUF `bf16`/`q8_0` |
| DBlaze-P7 | no disponible | no disponible | 295,7 tok/s (7,23 tok/step) | Apache 2.0 | safetensors |
| DBlaze-P6 | no disponible | no disponible | 290,2 tok/s (7,19 tok/step) | Apache 2.0 | safetensors |
| Drafter stock de Meta | no disponible | no disponible | 271,2 tok/s (6,83 tok/step) | no disponible | safetensors |

Criterio de selección según el autor: DBlaze-P8 es la mejor opción en 1× B70 `tw23` con `temp=1.0`, en todas las suites greedy de 1× y 2× B70 y en aceptación CLI (8,90 tok/step), además de incluir GGUF listo para usar; DBlaze-P7 es ligeramente más rápido en 2× B70 `tw15` con `temp=1.0` (244,3 frente a 241,9 de mediana).

## Limitaciones y advertencias

- No es un modelo generativo independiente: requiere siempre un modelo objetivo Muse-Glimmer-1.5-30B o su variante INT4; no puede usarse solo.
- Los benchmarks publicados se limitan al servidor B-Line `v1.4.0-rc2` sobre Intel Arc Pro B70; no hay mediciones en `llama.cpp` ni en motores de terceros, y el autor lo declara explícitamente.
- El GGUF requiere una build de `llama.cpp` con soporte Muse-Glimmer DFlash; en builds sin ese soporte no cargará.
- Los resultados de rendimiento son sensibles a la configuración (`tw15` frente a `tw23`, `temp=0` frente a `temp>0`, tensor parallel), por lo que las cifras no son extrapolables sin replicar el entorno.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que carece de validación comunitaria independiente.
- Idiomas soportados no disponibles; el comportamiento multilingüe depende del modelo objetivo, no del drafter.
- Riesgo de alucinación y sesgos: no aplica de forma directa al ser un drafter verificado por el objetivo, pero cualquier sesgo del modelo objetivo se mantiene intacto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4`, cuya licencia no se detalla en la información disponible.
- El pipeline no está declarado en el Hub y no se especifica la composición del dataset de entrenamiento ni el número de tokens, lo que limita la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base (versión completa): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DBlaze-P7: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Colección B-Line para Intel Arc Pro B70: https://huggingface.co/collections/nxtlvltech/muse-glimmer-15-30b-for-intel-arc-pro-b70-b-line-6b280d38faec90e5a11d77ab
- Motor y condiciones de release (GitHub): https://github.com/nxtlvlyt/b-line
