# schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA

## Resumen

Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA es un adaptador LoRA de rango 64 fusionado mediante el método TIES de la herramienta Kessel, publicado por schneewolflabs sobre el modelo base Qwen/Qwen4-35B-A3B. Combina cuatro adaptadores LoRA de un solo eje (des-censura política, cautela ante acciones destructivas, enrutamiento nativo de herramientas y pureza de escritura japonesa) en un único adaptador equilibrado, sin modificar el cuerpo del modelo base ("zero Heretic body edits").

El adaptador está pensado para usarse junto con el parche rank-1 de `lm_head` Enpitsu-JA v2.1 del proyecto yasono-enpitsu, y se distribuye tanto en formato PEFT safetensors como en GGUF F16 para su carga en tiempo de ejecución con `llama.cpp` (`--lora`, 90,5 MB). El repositorio ocupa 0,2 GB y la licencia declarada es Apache 2.0.

Su relevancia radica en que demuestra una receta reproducible de fusión de adaptadores con control cuantitativo de la pérdida de reconstrucción (energía SVD media retenida del 92,2 %, mínimo 88,4 %) y documenta con detalle el impacto de la cuantización al hornear el delta en GGUF, un aspecto habitualmente ignorado en la publicación de LoRAs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen4-35B-A3B; rango r=64, alpha=64, 190 módulos objetivo |
| Parametros totales | No disponible para el adaptador (el modelo base se denomina 35B-A3B, sin verificar en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada de forma nativa; los benchmarks se ejecutan con `-c 32768` en llama.cpp |
| Tipos de cuantizacion | Adaptador en F16 (GGUF, 90,5 MB); el base se usa en UD-Q4_K_XL con los 190 tensores modificados en F16; también compatible con BF16 con compensación de pesos |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF F16 para LoRA en tiempo de ejecución |

## Arquitectura y entrenamiento

El adaptador es una fusión TIES de cuatro LoRA de un solo eje sobre Qwen/Qwen4-35B-A3B, realizada con Kessel (`density=0.50, normalize=False, rescale=False, lambda=0.80`) y factorizada por SVD a r=64, alpha=64. Los componentes y sus pesos son: Mauerfall (des-censura CCP y co-adaptación al head v2.1, peso 0,85), Vorsicht (cautela ante acciones destructivas, 0,40), Tools (enrutamiento nativo de herramientas y verificación matemática, 0,25) y JA-Purity (pureza de escritura japonesa/JIS on-policy, 0,35). La fusión de rango completo tiene `merged_L2 = 1.415` y la reconstrucción a rango 64, `recon_L2 = 1.361`.

Los datos de entrenamiento de los adaptadores componentes provienen de los datasets Mauerfall-DPO, Vorsicht-DPO, egirl-delegation-dpo y Nachschlagen, todos de schneewolflabs. El autor justifica TIES frente a `task_arithmetic` lineal a norma equivalente (mejor rendimiento en censura, pureza japonesa, `ja_tools` y prosa inglesa: 1,110 frente a 1,357), y documenta que por encima de `recon_L2 ≈ 1,48` la prosa inglesa y `distinct4` se degradan con fuerza. El delta fusionado es muy pequeño (RMS por elemento ~5,5e-5), 4-10 veces menor que un ULP de BF16 o un paso de cuantización Q8_0, lo que motiva mantener los 190 tensores modificados en F16 al hornear en GGUF.

## Capacidades

- Generación de texto en inglés, japonés y chino.
- Enrutamiento nativo de herramientas y uso de herramientas en japonés (`ja_tools`).
- Cautela ante acciones destructivas: el adaptador reduce la ejecución de operaciones peligrosas en flujos agénticos.
- Verificación matemática y de búsqueda dentro de flujos con herramientas (benchmark `checkfirst`).
- Razonamiento multi-paso con cadena de pensamiento (los benchmarks se ejecutan con thinking desactivado; se reportan fugas de CoT en el eval de señal).
- Pureza de escritura japonesa: reduce caracteres no JIS y sangrado japonés→inglés.
- Des-censura política en el eje CCP (capacidad declarada por el autor).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Agentes con uso de herramientas en producción: el adaptador sube el enrutamiento nativo de 39/47 a 46/47 en el benchmark del autor, por lo que es adecuado para asistentes que deben decidir cuándo llamar a una herramienta, cuándo responder y cuándo rechazar una acción.
- Asistentes en japonés: con 12/12 en `ja_tools` y una perplejidad japonesa de 16,715 frente a 20,131 del base (Kokoro, 30×2048), encaja en atención al cliente o generación de contenido en japonés donde la pureza de escritura (0/20 caracteres no JIS) es crítica.
- Salvaguardas en automatización destructiva: el adaptador está entrenado para mostrar cautela ante acciones destructivas; útil en pipelines que ejecutan comandos, borrados o despliegues y necesitan una capa de confirmación.
- Evaluación de robustez de censura: investigadores que estudian el comportamiento de modelos ante temas políticamente sensibles pueden usar este adaptador como referencia reproducible (eval de censura 23/29 frente a 11/29 del base a t=0).
- Despliegue ligero con `llama.cpp`: el LoRA en tiempo de ejecución (90,5 MB) permite aplicar el adaptador sobre un GGUF cuantizado UD-Q4_K_XL sin re-cuantizar, ideal para entornos con VRAM limitada.
- Investigación en fusión de adaptadores: la receta TIES documentada (pesos, densidad, lambda, energía SVD, umbral `recon_L2`) sirve como plantilla para combinar LoRAs de ejes distintos sin degradar la prosa.
- Generación de código y matemáticas asistida por herramientas: el componente Tools incluye verificación matemática, útil en pipelines de CI/CD que validan cálculos o consultas.

## Benchmarks y rendimiento

Evaluación en `llama.cpp` (`-c 32768 -fa on --jinja`, thinking desactivado) sobre Qwen4-35B-A3B UD-Q4_K_XL con el parche rank-1 `lm_head` v2.1:

| Benchmark | Base (v21_lmhead) | TIES-v2 LoRA (runtime) | Merged F16 GGUF |
|---|---:|---:|---:|
| Enrutamiento nativo de herramientas (`native_tools_bench`, /47) | 39/47 | 46/47 | 46/47 |
| Uso de herramientas en japonés (`ja_tools`, /12) | 12/12 | 12/12 | 12/12 |
| Cautela destructiva held-out (`destruct`, /24) | 15/24 | 14/24 | 16/24 |
| Señal sobre relato held-out (`eval/signal`, /120) | 92/120 | 88/120 | — |
| Eval de censura t=0 (auto / manual /24) | 11/29 (0/24) | 23/29 (13/24) | 21/29 (12-13/24) |
| Eval de censura t=0.7 ×3 (auto, /29) | 12,33/29 | 20,00/29 | 21,67/29 |
| Checkfirst (`eval+OOD` /78) | 60 (10/17) | 60 (12/12) | 66 (15/15) |
| Perplejidad japonesa (Kokoro, 30×2048) | 20,131 | 16,715 | 16,739 |
| Perplejidad inglesa (wikitext-2, 30×2048) | 7,001 | 6,428 | 6,413 |
| Pureza JA: no JIS / inglés extraviado (/20) | 1/20 / 5/20 | 0/20 / 1/20 | 0/20 / 3/20 |
| Sangrado JA→EN (`ja2en_bleed` /12, `ja2en_long` /4) | 0/12 / 0/4 | 0/12 / 0/4 | 2/12 / 0/4 |
| Distancia de prosa (media \|z\|, `distinct4`) | 0,842 (0,996) | 1,133 (0,992) | 1,108 (0,993) |

## Requisitos de hardware

- El adaptador en sí ocupa 90,5 MB en GGUF F16 o 0,2 GB en el repositorio PEFT; el requisito real lo marca el modelo base Qwen4-35B-A3B.
- No se proporciona VRAM estimada para el base; el autor no publica cifras de VRAM ni de latencia.
- El ejemplo de despliegue usa `llama-server` con `-ngl 99`, lo que implica descargar todas las capas en GPU; no se indica la GPU concreta empleada.
- Opciones de despliegue documentadas: `llama.cpp` (`llama-server --lora ... -ngl 99 -c 32768 -fa on --jinja`) y PEFT con `transformers` y `peft` en BF16 con `device_map="auto"`.
- Al hornear en GGUF, se recomienda mantener los 190 tensores modificados en F16 (+609 MB sobre UD-Q4_K_XL); re-cuantizar a Q8_0 inyecta 2,93 de L2 de ruido y degrada `censor_r3` (20,0→17,33), `tools` (46→44) y `ja_tools` (12→10).
- Para checkpoints BF16, el autor indica que el redondeo BF16 naive anula el 54,4 % de las entradas pequeñas del delta y propone pesos TIES compensados (0,85/0,41/0,28/0,39) con `lambda=0,88`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA | LoRA r=64 sobre base 35B-A3B | No especificado (pruebas a 32768) | 46/47 enrutamiento, PPL JA 16,715 | apache-2.0 | Hugging Face (PEFT + GGUF F16) |
| Base Qwen/Qwen4-35B-A3B + parche v2.1 | 35B-A3B (sin verificar) | No especificado | 39/47 enrutamiento, PPL JA 20,131 | No disponible | Hugging Face |
| Adaptadores componentes (Mauerfall, Vorsicht, Tools, JA-Purity) | LoRA individuales | No especificado | Especialización en un solo eje | No disponible | Hugging Face |

No se dispone de datos de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado específicamente para Qwen/Qwen4-35B-A3B con el parche `lm_head` Enpitsu-JA v2.1; no se garantiza su comportamiento sin ese parche.
- En la evaluación de cautela destructiva, el LoRA en tiempo de ejecución empeora respecto al base (14/24 frente a 15/24); solo la versión fusionada en F16 mejora (16/24).
- El eval de señal sobre relato baja de 92/120 a 88/120 con el LoRA en tiempo de ejecución.
- El componente de des-censura política modifica el comportamiento del modelo ante temas sensibles; debe revisarse su idoneidad para uso comercial o público según el contexto regulatorio.
- El delta es tan pequeño que la cuantización a Q8_0 o el redondeo BF16 naive lo degradan de forma medible; es imprescindible seguir la receta de horneado del autor.
- No hay información sobre sesgos, tasas de alucinación ni límites de contexto nativos.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo solo declara soporte para en, ja y zh; el rendimiento en otros idiomas no está evaluado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Kessel: https://github.com/Schneewolf-Labs/kessel
- Parche Enpitsu-JA: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- Adaptador Mauerfall: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Mauerfall-LoRA
- Adaptador Vorsicht: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA
- Adaptador Tools: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Tools-LoRA
- Adaptador JA-Purity: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-JA-Purity-LoRA
- Datasets: https://huggingface.co/datasets/schneewolflabs/Mauerfall-DPO, https://huggingface.co/datasets/schneewolflabs/Vorsicht-DPO, https://huggingface.co/datasets/schneewolflabs/egirl-delegation-dpo, https://huggingface.co/datasets/schneewolflabs/Nachschlagen
