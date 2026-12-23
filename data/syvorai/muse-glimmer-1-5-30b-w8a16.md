# syvorai/Muse-Glimmer-1.5-30B-W8A16

## Resumen

Muse-Glimmer-1.5-30B-W8A16 es una publicacion cuantizada del modelo base `meta-models/Muse-Glimmer-1.5-30B`, distribuida por el usuario `syvorai` en Hugging Face. Se trata de una release orientada exclusivamente al servicio de texto en GPUs AMD RDNA3 (`gfx1100`), con pesos de proyeccion del modelo de lenguaje y `lm_head` cuantizados a INT8 simetrico por canal de salida (`W8A16`: pesos INT8, activaciones BF16) mediante el formato `compressed-tensors` de vLLM. El modelo base tiene 52 capas de lenguaje y un tower de vision de aproximadamente 1.800 millones de parametros que se conserva en BF16 pero no se carga en el runtime de solo texto.

La relevancia de esta ficha radica en que es una receta de despliegue reproducible y muy concreta para hardware AMD consumer de gama alta: dos Radeon RX 7900 XTX (24 GB cada una) con ROCm 10.2.0, vLLM `0.35.0rc1.dev342` y decodificacion especulativa con el drafter oficial DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`, `num_speculative_tokens=15`). El checkpoint ocupa 30,78 GiB en 12 shards de Safetensors y el perfil TP2 + DFlash consume aproximadamente 21,2 GB de VRAM por tarjeta con el asistente cuantizado, o 23,2 GB con el asistente BF16 oficial.

La licencia es Apache 2.0, lo que facilita el uso comercial, pero conviene tener presente que se trata de una cuantizacion de terceros no validada por el autor del modelo base y que el soporte multimodal no fue verificado en esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas en el modelo de lenguaje, con tower de vision y adaptador/proyeccion de vision; detalles finos de atencion no disponibles |
| Parametros totales | No disponible de forma verificada; el recuento de parametros del repo no esta verificado y no se debe inferir el tamano a partir de el. El nombre del modelo indica 30B y el tower de vision ronda los 1,8B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 9.216 tokens en el perfil TP2 + DFlash validado; existe un preset `pp2-long` para secuencias unicas de 32.768 tokens |
| Tipos de cuantizacion | W8A16: INT8 simetrico por canal de salida (`strategy: channel`, `group_size: null`) en 417 matrices (416 proyecciones de atencion y MLP + `lm_head`), con escalas BF16 por fila; embeddings, normas y tower de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato `compressed-tensors` `pack-quantized` (12 shards, 30,78 GiB / 33.051.835.056 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas de lenguaje con un tower de vision de aproximadamente 1.800 millones de parametros, adaptador y proyeccion de vision. Esta release no reentrena el modelo: parte del checkpoint BF16 fijado (`meta-models/Muse-Glimmer-1.5-30B`) y aplica una cuantizacion post-entrenamiento sobre 417 matrices: `self_attn.{q_proj,k_proj,v_proj,o_proj,gate_proj}` y `mlp.{gate_proj,up_proj,down_proj}` en las 52 capas (416 matrices) mas `lm_head`. Para cada peso `[N, K]` se calcula `scale = bf16(max(abs(row)) / 127)`, se cuantiza `q = clamp(round(w / scale), -127, 127)` y se empaquetan cuatro valores int8 por int32 con desplazamiento binario sin signo. Las escalas son por canal de salida `[N, 1]` y las activaciones permanecen en BF16.

La innovacion tecnica destacable de la release es el perfil de ejecucion para AMD RDNA3: un tile profile de Triton especifico para `gfx1100`, un lanzamiento compilado con paralelismo tensorial 2 sobre RCCL y `torch.compile`/CUDAGraph en decodificacion, y decodificacion especulativa con el drafter oficial DFlash-2 en BF16 (con script opcional de cuantizacion W8A16 que reduce su huella en unos 1,4 GB por tarjeta). Se incluye un fallback de paralelismo de pipeline con Gloo sobre CPU para una RX 7900 XTX mas una RX 7900 XT, y un perfil experimental PP3 sobre tres tarjetas RDNA3 en modo eager. La fidelidad de la conversion del `lm_head` se verifico frente a los pesos BF16 con similitud coseno de 0,999939 y error absoluto medio relativo del 1,16%. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo solo texto (`--language-model-only`), que omite la carga del tower de vision en tiempo de ejecucion.
- Razonamiento y generacion de codigo: no hay datos especificos publicados en la informacion disponible; las capacidades se heredan del modelo base sin validacion documentada en esta release.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas en la metadata del repositorio.
- Decodificacion especulativa con el asistente DFlash-2 oficial (`num_speculative_tokens=15`), que acelera la generacion en los perfiles TP2.
- Capacidad multimodal: el tower de vision, el adaptador y la proyeccion se conservan en BF16 en el checkpoint, pero la inferencia multimodal no fue validada para Muse Glimmer 1.5 en esta release.
- Servicio concurrente: validado con 4 peticiones concurrentes de 8.192 tokens con 1,00 GiB de cache KV por GPU en TP2 + DFlash.

## Casos de uso

- Servicio de chat en hardware AMD consumer: el perfil TP2 + DFlash sobre dos RX 7900 XTX permite servir un modelo de 30B con 9.216 tokens de contexto y cuatro peticiones concurrentes de 8.192 tokens, una configuracion realista para equipos de desarrollo con estaciones AMD.
- Despliegue en estaciones de trabajo con una RX 7900 XTX y una RX 7900 XT: el fallback `pp2-short` con pipeline parallel 2 (`26,26` capas) sobre Gloo permite arrancar cuando el slot XT no puede usar RCCL, con 17,05 GiB de carga de modelo por rango.
- Procesamiento de documentos largos en modo secuencia unica: el preset `pp2-long` admite hasta 32.768 tokens, adecuado para resumen o extraccion sobre contratos, informes o articulos extensos.
- Evaluacion de decodificacion especulativa en ROCm: el repositorio incluye el drafter DFlash-2 y presets comparables con y sin especulacion (`tp2-dflash` frente a `tp2-short`), util para medir ganancias de throughput en RDNA3 antes de adoptar la tecnica en produccion.
- Entorno de investigacion para cuantizacion W8A16 en vLLM: el checkpoint y los scripts de cuantizacion sirven como referencia reproducible para probar `compressed-tensors` `pack-quantized` con escalas por canal en GPUs AMD.
- Backend de texto para pipelines internos sin requisitos multimodales: al usar `--language-model-only` se evita cargar el tower de vision, reduciendo la huella y simplificando el despliegue en entornos donde solo se necesita generacion de texto.
- Pruebas de escalado en tres tarjetas RDNA3: el perfil experimental `pp3-short` (pipeline parallel 3 con reparto `18,17,17` capas, solo eager) permite estudiar el comportamiento en configuraciones de tres GPUs antes de optimizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento documentados son de fidelidad de la cuantizacion y de memoria: similitud coseno de 0,999939 y error absoluto medio relativo del 1,16% para el `lm_head` convertido; 21,2 GB de VRAM por tarjeta en TP2 + DFlash con asistente W8A16, 23,2 GB con asistente BF16; 1,00 GiB de cache KV por GPU; y un informe del motor de 37.948 tokens KV con `max_num_batched_tokens=1024` y 23.317 con `4096`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,2 GB por tarjeta en TP2 + DFlash con asistente W8A16 y `lm_head` W8A16, o 23,2 GB con el asistente BF16 oficial, incluyendo 1 GiB de pool KV. En el fallback PP2, la carga del modelo es de 17,05 GiB por rango.
- GPU recomendadas: dos AMD Radeon RX 7900 XTX (24 GB cada una, 96 CU, `gfx1100`) como configuracion primaria; una RX 7900 XTX mas una RX 7900 XT como fallback validado; tres tarjetas RDNA3 en perfil experimental PP3.
- Cabe en GPU consumer: si, en RX 7900 XTX y RX 7900 XT con ROCm; no se documenta soporte para NVIDIA ni para GPUs AMD con menos memoria.
- Software requerido: ROCm Core SDK 10.2.0, HIP 7.17.26434, PyTorch `2.14.0+rocm10.2.0`, Triton `3.9.0` y vLLM `0.35.0rc1.dev342+gc0e35334b.rocm102` (commit `c0e35334b8c4c904f45bd41eea3035a6634377d4`) con los parches W8A16 y PP Gloo incluidos.
- Opciones de despliegue: vLLM sobre ROCm con los scripts `runtime/build-rocm102.sh` y `runtime/serve-amd-rocm102.sh`; presets `tp2-dflash`, `tp2-short`, `pp2-short`, `pp2-long` y `pp3-short`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La primera ejecucion compila los grafos del backbone y del drafter y puede tardar entre 1 y 2 minutos; las siguientes reutilizan la cache en `~/.cache/vllm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W8A16 (esta ficha) | 30B (segun nombre; recuento no verificado) | 9.216 tokens en TP2 + DFlash; 32.768 en `pp2-long` | W8A16 INT8 por canal, `compressed-tensors`, Safetensors | Apache 2.0 | Hugging Face, 196 descargas, 1 like |
| Muse-Glimmer-1.5-30B (modelo base) | 30B (segun nombre; recuento no verificado) | No disponible | BF16, Safetensors | Apache 2.0 (heredada) | Hugging Face, autor `meta-models` |
| Muse-Glimmer-1.5-30B-assistant (DFlash-2) | No disponible | No aplica (drafter) | BF16, con script opcional W8A16 | No disponible | Hugging Face, autor `meta-models` |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Cuantizacion de terceros: la release la publica el usuario `syvorai`, no el autor del modelo base; no consta validacion oficial de `meta-models` sobre esta conversion.
- Recuento de parametros sin verificar: la informacion de Hugging Face advierte explicitamente de que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros del repositorio.
- Multimodalidad no validada: el tower de vision se conserva en BF16, pero la inferencia multimodal no fue verificada; el despliegue documentado usa `--language-model-only`.
- Dependencia fuerte de versiones: requiere ROCm 10.2.0, PyTorch `2.14.0+rocm10.2.0`, Triton `3.9.0` y un build concreto de vLLM con parches propios; otras combinaciones no estan validadas.
- Solo AMD RDNA3: no hay soporte documentado para NVIDIA ni para GPUs AMD fuera de `gfx1100`.
- Idiomas no declarados: la metadata no lista idiomas soportados, por lo que el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; deben asumirse los riesgos habituales de un modelo de lenguaje de 30B sin evaluacion publicada en esta release.
- El perfil PP3 es experimental y solo funciona en modo eager; el fallback PP2 sobre Gloo puede tener un rendimiento inferior al TP2 sobre RCCL.
- La decodificacion especulativa exige descargar por separado el asistente oficial y anade complejidad operativa; el script de cuantizacion del asistente es opcional y no forma parte del checkpoint publicado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del asistente por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/syvorai/Muse-Glimmer-1.5-30B-W8A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant (revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
