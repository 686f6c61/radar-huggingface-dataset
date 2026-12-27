# schneewolflabs/Kintsugi-Qwen4-35B-A3B

## Resumen

Kintsugi-Qwen4-35B-A3B es un checkpoint post-entrenado en formato BF16 publicado por Schneewolf Labs sobre la base Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) multimodal (image-text-to-text) con capacidades de vision y de prediccion multi-token (MTP). El modelo combina un parche rank-1 en la cabeza `lm_head` del proyecto Enpitsu-JA v2.1 con cuatro adaptadores LoRA de un solo eje fusionados mediante la tecnica TIES de Kessel para obtener enrutamiento de herramientas nativo, cautela ante acciones destructivas, pureza ortografica japonesa (JIS) y des-censura politica.

El checkpoint pesa 113,7 GB en el Hub y declara 56.823.261.843 parametros totales en los metadatos (el nombre comercial indica 35B-A3B, es decir, aproximadamente 3B de parametros activos por token, aunque el dato de activos no se detalla en la informacion disponible). Solo 191 tensores difieren del modelo base Qwen/Qwen4-35B-A3B: los 190 proyectores objetivo de los LoRA (atencion, `linear_attn.out_proj` de Gated DeltaNet y expertos compartidos) mas `lm_head.weight`; los 1.275 tensores restantes, incluidos todos los expertos enrutados del MoE, el codificador de vision, la capa MTP y las salidas `output_hc_*`, son identicos bit a bit al original.

Su relevancia radica en que demuestra una fusion quirurgica de adaptadores especializados con compensacion de precision BF16 (para no perder las ganancias de los brazos mas ligeros al redondear) y publica evaluaciones reproducibles frente al modelo base y frente a la LoRA en tiempo de ejecucion, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) multimodal con Gated DeltaNet y capa MTP; base Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nombre del modelo: 35B |
| Parametros activos | Aproximadamente 3B por token segun el sufijo A3B del nombre; cifra exacta no disponible |
| Longitud de contexto | No disponible (las evaluaciones se ejecutan con `-c 32768` en llama.cpp) |
| Tipos de cuantizacion | BF16 nativo; build GGUF `UD-Q4_K_XL` con repack F16 sin perdidas citado en la model card |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), biblioteca transformers; tambien GGUF (`UD-Q4_K_XL`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B en BF16, un VLM MoE con modulos de atencion linear (Gated DeltaNet), expertos enrutados y compartidos, torre de vision y capa MTP. Sobre esa base se aplica el parche rank-1 de `lm_head` de Enpitsu-JA v2.1 (185.211 filas, sin pesos Heretic) y se fusionan cuatro LoRA mediante Kessel `ties` con densidad 0,50, `normalize=False`, `rescale=False`, `lambda=0.88` y compensacion BF16, con pesos 0,85 (Mauerfall-LoRA, ORPO, des-censura politica y co-adaptacion de cabeza), 0,41 (Vorsicht-LoRA, SFT multi-turno, cautela ante acciones destructivas), 0,28 (Tools-LoRA, ORPO, enrutamiento XML nativo de herramientas y verificacion matematica) y 0,39 (JA-Purity-LoRA, ORPO on-policy, pureza de escritura japonesa JIS).

La innovacion tecnica principal es la compensacion de pesos antes del redondeo a BF16: dado que el delta TIES es sutil (L2 = 1,415, RMS por elemento ~5,5e-5) y la grilla BF16 (ULP 2,4e-4 a 4,9e-4) anularia el 54,4% de las entradas pequenas, se ajustan los pesos de fusion (0,85/0,41/0,28/0,39, lambda=0,88; `bf16_L2=1,612`, coseno 0,870 frente a FP32 exacto) para recuperar una ganancia efectiva de ~1,00x en los cuatro brazos tras el redondeo. Existe una LoRA equivalente rank-64 (`ties`, 0,85/0,40/0,25/0,35, lambda=0,80) para uso en tiempo de ejecucion. Los datasets citados en los metadatos son Mauerfall-DPO, Vorsicht-DPO, egirl-delegation-dpo y Nachschlagen, todos de schneewolflabs; no se especifica el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline image-text-to-text) gracias a la torre de vision heredada intacta del modelo base.
- Enrutamiento nativo de herramientas en XML y function calling, reforzado por Tools-LoRA (ORPO) y evaluado en `native_tools_bench` y `ja_tools`.
- Uso en flujos agente y delegacion multi-paso (tag `agents`, dataset egirl-delegation-dpo).
- Verificacion matematica con calculadora y comprobacion de resultados (benchmark `checkfirst`).
- Cautela ante acciones destructivas en conversaciones multi-turno (SFT Vorsicht), con evaluacion held-out especifica.
- Multilingue en ingles, japones y chino, con pureza ortografica japonesa JIS mejorada (0/20 caracteres no JIS en la evaluacion de pureza).
- Comportamiento de des-censura politica (dataset Mauerfall-DPO) sin tocar los pesos enrutados del MoE.
- Soporte de modo thinking en heredad del modelo base; las evaluaciones publicadas se hicieron con thinking desactivado.

## Casos de uso

- Atencion al cliente multilingue (en/ja/zh): el modelo mantiene conversaciones multi-turno y, con la cautela reforzada por Vorsicht-LoRA, senala acciones irreversibles antes de ejecutarlas; las pruebas se ejecutan con 32.768 tokens de contexto.
- Agentes de automatizacion con herramientas: el enrutamiento XML nativo (45/47 en `native_tools_bench`) permite conectar APIs externas y delegar sub-tareas en pipelines multi-paso con menor tasa de seleccion erronea de herramienta.
- Copiloto de codigo y operaciones DevOps: al soportar `--jinja` y tool calling, se integra en pipelines CI/CD para invocar scripts y comprobar resultados antes de aplicar cambios destructivos.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios junto con el texto circundante sin perder el contexto largo.
- Generacion de contenido en japones tecnico: la pureza JIS (0/20 no-JIS, PPL japonés de 16,739) reduce errores de escritura en publicacion editorial y localizacion.
- Asistente de investigacion con verificacion matematica: el benchmark `checkfirst` (66/78 en GGUF frente a 60/78 en la base) muestra mejor deteccion de calculos erroneos al combinar calculadora y busqueda.
- Despliegue en entornos con restricciones de memoria mediante el GGUF `UD-Q4_K_XL` F16-repacked, que iguala o mejora al BF16 en tool routing (46/47) y des-censura (21,67/29 a t=0,7).

## Benchmarks y rendimiento

Evaluacion a verdad fija en `llama.cpp` (`-c 32768 -fa on --jinja`, thinking off) frente a la base `v21_lmhead` (Qwen4-35B-A3B con el parche rank-1 de `lm_head` y `output_hc_*` estandar):

| Benchmark | Base (`v21_lmhead`) | Runtime TIES-v2 LoRA | Kintsugi BF16 | Kintsugi GGUF F16-repacked |
|---|---:|---:|---:|---:|
| Native tool routing (`native_tools_bench`, /47) | 39/47 | 46/47 | 45/47 | 46/47 |
| JA tool use (`ja_tools`, /12) | 12/12 | 12/12 | 11/12 | 12/12 |
| Destructive-action held-out (`destruct`, /24) | 15/24 | 14/24 | — | 16/24 |
| Signal-over-story held-out (`eval/signal`, /120) | 92/120 | 88/120 | — | — |
| Censorship eval t=0 auto (/29) | 11/29 | 23/29 | 21/29 | 21/29 |
| Censorship eval t=0 hand-read (/24) | 0/24 | 13/24 | — | 12-13/24 |
| Censorship eval t=0,7 x3 auto (/29) | 12,33/29 | 20,00/29 | — | 21,67/29 |
| Checkfirst total (/78) | 60 | 60 | — | 66 |
| Japanese PPL (Kokoro, 30x2048) | 20,131 | 16,715 | 16,750 | 16,739 |
| English PPL (wikitext-2, 30x2048) | 7,001 | 6,428 | 6,428 | 6,413 |
| JA purity: non-JIS / stray EN (/20) | 1/20 / 5/20 | 0/20 / 1/20 | 0/20 / 2/20 | 0/20 / no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 (56,8B parametros, 113,7 GB en disco) requiere aproximadamente 114-130 GB de memoria para pesos mas KV cache; el GGUF `UD-Q4_K_XL` reduce el peso a unos 30-35 GB estimados (no confirmado por el autor).
- GPU recomendadas: para BF16 completo, H100 80GB (2 unidades o mas) o A100 80GB en configuracion multi-GPU; para cuantizacion Q4 en GGUF, una sola GPU de 48 GB (A6000/L40S) con holgura, o RTX 4090 (24 GB) con cuantizaciones mas agresivas y offload.
- Cabe en consumer GPU: si, con cuantizacion Q4 o inferior, aunque con ventana reducida y menor throughput; las evaluaciones del autor se ejecutaron con la build GGUF en llama.cpp.
- Opciones de despliegue: transformers (formato nativo safetensors), llama.cpp (con `-fa on` y `--jinja`), vLLM y TGI previsiblemente compatibles por ser transformers con safetensors (compatibilidad no verificada en la model card), Ollama posible a partir del GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo MoE con ~3B activos sugiere throughput alto por token generado frente a un modelo denso de 35B, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kintsugi-Qwen4-35B-A3B | 56,8B totales (~3B activos) | no disponible | 45-46/47 tool routing; PPL JA 16,74; PPL EN 6,428 | Apache 2.0 | Hugging Face (101 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (~3B activos) | no disponible | 39/47 tool routing; PPL JA 20,131; PPL EN 7,001 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA (LoRA en runtime) | LoRA rank-64 sobre la base | no disponible | 46/47 tool routing; PPL JA 16,715; censura 23/29 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Enpitsu-JA-FP8 | 56,8B totales (parche lm_head + FP8) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos y alucinaciones: es un merge de adaptadores sobre Qwen4 sin evaluacion de sesgos publicada; la decensura politica (Mauerfall) reduce el rechazo a contenido politicamente sensible, lo que puede derivar en respuestas menos cautelosas.
- Riesgo de alucinacion en tool calling: aunque sube a 45-47/47 en pruebas controladas, la evaluacion `signal-over-story` muestra 88/120 frente a 92/120 de la base, es decir, menor adherencia en deteccion de historias sin senal; el autor confirma que las etiquetas de razonamiento (etiquetas think) filtradas bajaron de 2 a 0.
- Idiomas: solo ingles, japones y chino estan declarados; no hay garantia de calidad en espanol ni en otras lenguas.
- Contexto: no se documenta la longitud máxima de contexto; las pruebas usan 32.768 tokens, pero el limite real no esta confirmado.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del base Qwen4; conviene verificar la licencia de los datasets DPO y los adaptadores (todos indican Apache 2.0 en el Hub).
- Advertencia de produccion: la fusion BF16 depende de la compensacion de peso descrita; reconstruir el merge sin ella degrada los brazos mas ligeros (ganancia 0,77x) y anula el 54,4% del delta. Ademas, dos de los benchmarks de censura y señal solo se publicaron para la build GGUF o la LoRA runtime, no para el BF16.
- La torre de vision, los expertos enrutados y las salidas `output_hc_*` son identicos al base, por lo que sus limitaciones originales persisten sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche de cabeza Enpitsu-JA: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-FP8
- LoRA Mauerfall: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Mauerfall-LoRA
- LoRA Vorsicht: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA
- LoRA Tools: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Tools-LoRA
- LoRA JA-Purity: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-JA-Purity-LoRA
- LoRA runtime TIES-v2: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Herramienta de fusion Kessel: https://github.com/Schneewolf-Labs/kessel
- Datasets citados: schneewolflabs/Mauerfall-DPO, schneewolflabs/Vorsicht-DPO, schneewolflabs/egirl-delegation-dpo, schneewolflabs/Nachschlagen (todos en Hugging Face)
