# peenerbox/Gemma-4-Dark-Orthia-Untied-31B-exl3

## Resumen

Gemma-4-Dark-Orthia-Untied-31B-exl3 es una cuantización EXL3 (formato propietario de ExLlamaV3) del modelo Nimbz/Gemma-4-Dark-Orthia-Untied-31B, publicada por el usuario peenerbox. Se trata de un modelo derivado de la familia Gemma 4 con la cabeza de salida (`lm_head`) desacoplada y sustituida por la de Gryphe/Pantheon-Reasoning-31B-1.1, orientado a generación de texto y roleplay de contexto largo, sin censura y con capacidades de visión (pipeline image-text-to-text).

La receta de cuantización está optimizada para un único Intel Arc Pro B70 de 32 GB con `xe-serve v0.19.0+`: atención a 6,0 bpw, MLP de borde a 6,0 bpw, MLP intermedios a 5,0 bpw, `lm_head` a 8,0 bpw y torre de visión y embeddings en BF16. El resultado es una tasa efectiva de 6,15 bpw que permite mantener cachés KV de hasta 128K tokens en VRAM con decodificación de en torno a 20-21 tok/s.

Su relevancia radica en que demuestra una cuantización selectiva por capas para preservar la calidad de prosa y el seguimiento de trama en contexto largo en hardware consumer de gama alta (Arc Pro B70), un caso poco cubierto por las cuantizaciones genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (60 capas: 50 con SWA-1024 y 10 globales con `attention_k_eq_v=true`), cabeza de salida desacoplada (untied `lm_head`) |
| Parametros totales | 12.554.292.844 (metadatos del Hub); el nombre del modelo indica 31B, discrepancia no aclarada en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K tokens con KV `int8-shared`; 32K con KV BF16 sin pérdida (según benchmarks del autor) |
| Tipos de cuantizacion | EXL3 con codebook `mul1` (5,38 bpw excl. cabeza; 6,15 bpw efectivos incl. embed y visión BF16); `lm_head` a 8,0 bpw; embeddings y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3), librería `exllamav3` |

## Arquitectura y entrenamiento

El modelo base es una variante de Gemma 4 de 60 capas con atención híbrida: 50 capas emplean ventana deslizante fija de 1024 tokens (SWA-1024) con buffers en anillo, y 10 capas globales usan `attention_k_eq_v=true`. La cabeza de salida (`lm_head`) está desacoplada y procede de Gryphe/Pantheon-Reasoning-31B-1.1, lo que define la voz de prosa del modelo. Incluye torre de visión (pipeline image-text-to-text).

La cuantización se realizó con ExLlamaV3 v1.7.4 mediante una receta por capas: atención a 6,0 bpw, MLP de las capas 0-3 y 56-59 a 6,0 bpw, MLP de las capas 4-55 a 5,0 bpw, `lm_head` a 8,0 bpw (SQNR 53,31), y embeddings y torre de visión en BF16 (los embeddings se mantienen en RAM del host bajo `xe-serve`). La calibración usó 125 secuencias de 4096 tokens (512.000 tokens). No se dispone de información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional y de roleplay de contexto largo (hasta 128K tokens).
- Capacidades de visión (image-text-to-text) mediante torre de visión en BF16, aunque los benchmarks del autor se midieron con `--no-vision`.
- Seguimiento de trama multi-turno y adherencia de personaje, según la receta de cuantización orientada a preservar subtexto y coherencia narrativa.
- Prosa creativa sin censura (etiquetas `uncensored`, `nsfw`, `roleplay`).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Roleplay de contexto largo: el modelo mantiene hasta 128K tokens de historial con KV `int8-shared` en una sola Arc Pro B70 (24,84 GiB de VRAM, ~20,5 tok/s), lo que permite conversaciones multi-turno extensas sin truncar la trama.
- Escritura creativa y narrativa interactiva: la receta preserva la prosa del `lm_head` de Pantheon (8,0 bpw, SQNR 53,31), adecuada para ficción y diálogo con voz de personaje consistente.
- Despliegue en hardware consumer de gama alta: encaja en una única GPU de 32 GB con 6,47 GiB libres a 32K BF16, lo que deja margen para otras cargas en el mismo equipo.
- Servicio local con `xe-serve`: el quickstart del autor levanta un servidor HTTP en el puerto 8000 con parámetros de muestreo recomendados (`temp=1.0`, `top_p=0.95`, `top_k=64`), apto para integrarse en frontends de chat.
- Evaluación de cuantizaciones selectivas: sirve como referencia para estudiar el impacto de bitrates diferenciados por capa (atención 6,0 bpw frente a MLP 5,0 bpw) en calidad de prosa.
- Experimentación con modelos sin censura en entornos controlados: las etiquetas `uncensored` y `nsfw` lo orientan a investigación sobre alineación y filtrado, no a producción orientada al público general.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en `xe-serve v0.19.0` con una Intel Arc Pro B70 (31,25 GiB), sin visión y con embeddings en RAM del host (pesos en VRAM: 19,69 GiB):

| Contexto (`--max-seq`) | KV Cache (`--kv-dtype`) | VRAM asignada | VRAM libre | Decode medido |
|---:|---|---:|---:|---:|
| 32K | `bf16` (sin pérdida) | 24,78 GiB / 31,25 GiB | 6,47 GiB | 21,46 tok/s |
| 64K | `int8-shared` | 23,55 GiB / 31,25 GiB | 7,70 GiB | 20,52 tok/s |
| 64K | `bf16` (sin pérdida) | 27,29 GiB / 31,25 GiB | 3,96 GiB | ~20-21 tok/s |
| 128K | `int8-shared` | 24,84 GiB / 31,25 GiB | 6,41 GiB | ~20,5 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,69 GiB para pesos en VRAM (con embeddings en RAM del host) más la caché KV; 24,78 GiB totales a 32K BF16 y 24,84 GiB a 128K `int8-shared`.
- GPU recomendada: 1× Intel Arc Pro B70 de 32 GB (configuración validada por el autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de 32 GB (Arc Pro B70); no se indica compatibilidad con GPUs de 24 GB o menos.
- Opciones de despliegue: `xe-serve v0.19.0+` (servidor HTTP con flags `--kv-dtype`, `--max-seq`, `--no-vision`, `--temp`, `--top-p`, `--min-p`, `--top-k`, `--port`) y ExLlamaV3. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,5-21,46 tok/s de decodificación según contexto y tipo de KV, medidos sin contención.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-Dark-Orthia-Untied-31B-exl3 (este) | 12.554.292.844 según metadatos Hub (nombre indica 31B) | Hasta 128K | EXL3 `mul1`, 5,38 bpw excl. cabeza | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Nimbz/Gemma-4-Dark-Orthia-Untied-31B (base) | no disponible | no disponible | Pesos sin cuantizar (presumiblemente safetensors) | no disponible | Hugging Face |
| Gryphe/Pantheon-Reasoning-31B-1.1 | 31B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (origen del `lm_head`) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Contenido no apto para todo público: etiquetas `not-for-all-audiences`, `nsfw` y `uncensored`; no es adecuado para productos orientados al público general.
- Riesgo de alucinación y de suplantación del usuario: el autor advierte que la cabeza `lm_head` proactiva de Pantheon puede escribir diálogo o acciones por el usuario, y recomienda una regla de sistema explícita para evitarlo.
- La cuantización EXL3 es específica de ExLlamaV3 y `xe-serve`; no es portable a otros motores de inferencia sin reconversión.
- Los benchmarks de rendimiento se midieron con `--no-vision`; el rendimiento con visión activada no está documentado.
- Discrepancia entre el nombre del modelo (31B) y los parámetros reportados por el Hub (12.554.292.844); conviene verificar antes de planificar recursos.
- No se documentan idiomas soportados ni evaluación de sesgos; el modelo base es un derivado de roleplay sin información de alineación.
- Licencia Apache 2.0 declarada, pero el modelo base y la cabeza de salida tienen procedencias distintas cuyas licencias no se detallan en la información disponible; verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Gemma-4-Dark-Orthia-Untied-31B-exl3
- Modelo base: https://huggingface.co/Nimbz/Gemma-4-Dark-Orthia-Untied-31B
- Cabeza de salida (referenciada en la model card): https://huggingface.co/Gryphe/Pantheon-Reasoning-31B-1.1
