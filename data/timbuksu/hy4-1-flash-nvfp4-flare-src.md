# timbuksu/Hy4.1-flash-NVFP4-FLARE-src

## Resumen

Hy4.1-flash-NVFP4-FLARE-src es un checkpoint cuantizado del modelo multimodal tencent/Hy4.1-flash, publicado por el usuario timbuksu. Se trata de una cuantizacion calibrada con ModelOpt en precision mixta (`NVFP4` + `MXFP8` + `BF16`) disenada para servir el modelo en una unica GPU NVIDIA Blackwell de 96 GiB (`SM120` / `gb202`) con el runtime Flare. El checkpoint ocupa 122,27 GiB en disco repartidos en 30 shards de safetensors.

La relevancia del checkpoint reside en que combina cuantizacion de 4 bits en los 41 expertos enrutados de la arquitectura MoE (20.992 expertos) con la preservacion en BF16/FP32 de las proyecciones mas sensibles, y anade tablas n-gram de Engram en 4 bits residentes en RAM de host (33,19 GiB). El resultado es una formulacion de precision mixta que, segun el autor, mantiene una divergencia KL media de 0,01939 frente a la referencia BF16 exacta en cinco suites de evaluacion.

No es un modelo final listo para inferencia directa: es el checkpoint fuente ("src") que debe procesarse con `ignition export` para aplicar compresion de escalas CSF, empaquetado BF12 + CSR del `lm_head` y cuantizacion MXFP8 del cuerpo de borrador especulativo DFly2.1, generando el core desplegable timbuksu/Hy4.1-flash-NVFP4-FLARE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (LatentMoE) con capas de atencion hibridas (ventana deslizante y sparse-indexed), modulo DFly2.1 de decodificacion especulativa y tablas n-gram Engram; encoder de vision SigLIP2 |
| Parametros totales | no disponible (el autor advierte que el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible (MoE con 41 capas de expertos enrutados y 20.992 expertos en total; activos no indicados) |
| Longitud de contexto | no disponible en la model card; la politica de cuantizacion se denomina `compact-1m` y el core de destino menciona KV cache de 1M+ en VRAM, pero no se explicita el maximo oficial |
| Tipos de cuantizacion | NVFP4 (group_size=16, GPTQ por bloques con Hessiana), MXFP8 (group_size=32, W8A16), BF16/FP32 para modulos sensibles, 4-bit NVFP4_E4M3_GLOBAL para tablas Engram, BF12 + CSR bit-exacto para `lm_head` |
| Idiomas soportados | no disponible (el corpus de calibracion incluye ingles, chino y seis lenguajes de programacion) |
| Licencia | tencent-hy-license (otra licencia con enlace al repositorio base) |
| Formato de pesos | safetensors (30 shards; 26 de pesos GPU y 4 de tablas Engram en host) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 41 capas LatentMoE que contienen 20.992 expertos enrutados. Las proyecciones de atencion incluyen `q_a_proj`, `kv_a_proj_with_mqa`, `kv_b_proj` y doce capas `o_proj` con indexado disperso, ademas de 30 `o_proj` con ventana deslizante. El pipeline declarado es `image-text-to-text`, con un encoder de vision SigLIP2 que se mantiene en BF16. Se incorporan tablas n-gram de Engram (cuatro tablas de embeddings) que residen en RAM de host, y un modulo DFly2.1 de decodificacion especulativa con especulacion de 7 tokens.

La cuantizacion se calibro con 772 documentos multilongitud (528.759 tokens validos en cubetas de 1024, 2048 y 4096 tokens; 70,9% en modo thinking y 29,1% en modo `no_think`), decontaminados frente a 11.152 32-gramas de las cinco suites de evaluacion. La composicion del corpus de calibracion es: codigo en seis lenguajes (30,2%), chat y asistencia en ingles (29,9%), razonamiento STEM (15,9%), uso de herramientas (10,0%), prosa legal de contexto largo (8,1%) y texto en chino (6,0%). Los 41 capas de expertos se cuantizaron con GPTQ por bloques de tamano 16 con Cholesky, headroom Four-Over-Six (1,5x), shrinkage H1 (0,15) y H2 (0,05), con re-seleccion secuencial de escalas por bloque; todos los 20.992 expertos resultaron calibrados. No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, dataset, RLHF/DPO); solo se indica que procede de tencent/Hy4.1-flash en la revision 0db369642c550cab91645d0c4a6bc1739da2ac0c.

## Capacidades

- Generacion de texto y razonamiento, incluyendo un modo de pensamiento (etiquetas think) distinto de un modo `no_think`, segun los porcentajes del corpus de calibracion.
- Generacion de codigo en JavaScript, C++, Rust, Java, Go y Python, segun la composicion del corpus de calibracion.
- Uso de herramientas y function calling, con corpus especifico de tool use general y llamadas de estilo Hermes.
- Capacidades de vision: el pipeline es `image-text-to-text` y el encoder SigLIP2 se conserva en BF16.
- Procesamiento de contexto largo: la politica de cuantizacion `compact-1m` y la mencion del core de destino a "1M+ pure-VRAM KV at concurrency 8" apuntan a capacidad de contexto muy extensa, aunque el maximo oficial no se indica.
- Decodificacion especulativa mediante el modulo DFly2.1 con 7 tokens de especulacion, que preserva la distribucion objetivo exacta.
- Multilingue: ingles, chino y seis lenguajes de programacion aparecen en la calibracion, pero la lista oficial de idiomas no esta publicada.

## Casos de uso

- Servicio de asistente de codigo de latencia alta en una sola GPU: el modelo se sirve en una unica Blackwell de 96 GiB con los expertos en NVFP4, lo que permite mantener un modelo MoE de gran escala en un solo nodo sin paralelismo de tensor (TP=1) segun la configuracion del core de destino.
- Atencion al cliente con contexto largo: la ventana de KV en VRAM descrita para el core ("1M+ pure-VRAM KV at concurrency 8") permite conversaciones multi-turno con historial extenso y ocho peticiones concurrentes.
- Analisis de documentacion legal extensa: el corpus de calibracion incluye un 8,1% de prosa legal de contexto largo y el checkpoint mantiene en BF16 las proyecciones de atencion criticas, lo que lo hace adecuado para resumen y extraccion sobre documentos de gran longitud.
- Agentes con function calling: el soporte de herramienta se refuerza con un 10% del corpus de calibracion dedicado a tool use y llamadas Hermes, util en pipelines de agentes multi-paso que encadenan llamadas a API.
- Razonamiento STEM en modo thinking: el 15,9% del corpus de calibracion se dedica a razonamiento cientifico, y la preservacion de modulos dense sensibles en BF16 reduce la perdida de precision en tareas de matematicas.
- Inferencia multimodal en produccion: el pipeline `image-text-to-text` con encoder SigLIP2 en BF16 permite tareas de imagen y texto, como descripcion de imagenes o preguntas sobre capturas, en la misma GPU que el backbone de lenguaje.
- Despliegue con decodificacion especulativa: el modulo DFly2.1 con 7 tokens de especulacion y verificacion exacta permite acelerar la generacion sin alterar la distribucion de salida, util en entornos con requisitos de latencia estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor reporta solo divergencias KL frente a la referencia BF16 exacta en cinco suites de evaluacion:

| Suite de evaluacion | `compact-1m` + BF16 / `BF12+CSR` `lm_head` Asst KL (T=1.0 / T=0.9) | `compact-1m` + MXFP8 `lm_head` Asst KL (T=1.0) | All-dense MXFP8 (`scope=all`) Asst KL (T=1.0) |
|---|---:|---:|---:|
| `hermes_tools` (tool_call KL: 0.00706) | 0.00779 / 0.00849 | 0.00787 | 0.00987 |
| `legal_long` (>2048 KL: 0.22428) | 0.01019 / 0.01107 | 0.01046 | 0.01316 |
| `code_multi` | 0.01963 / 0.02138 | 0.02011 | 0.02277 |
| `public_mix` | 0.02847 / 0.03126 | 0.02884 | 0.03132 |
| `eng_chat` | 0.03087 / 0.03393 | 0.03111 | 0.03488 |
| Media de las 5 suites | 0.01939 / 0.02123 | 0.01968 | 0.02240 |

El autor advierte explicitamente que estas cifras miden distribuciones de siguiente token en texto dentro del simulador de forward, no tareas downstream ni benchmarks de vision.

## Requisitos de hardware

- GPU objetivo: una unica NVIDIA Blackwell de 96 GiB (`SM120` / `gb202`), en configuracion TP=1.
- RAM de host: 64 GiB o mas, necesarios para las tablas Engram residentes en host (33,19 GiB) y el checkpoint completo.
- Tamano en disco del checkpoint: 122,27 GiB (131.290.998.340 bytes) en 30 shards; de ellos 89,08 GiB son pesos GPU antes de la compresion CSF y el empaquetado BF12 + CSR, y 33,19 GiB corresponden a tablas Engram en 4 bits.
- No cabe en GPU de consumo: el requisito minimo de VRAM implicito (pesos GPU de 89,08 GiB mas KV cache de 1M en VRAM) supera la capacidad de GPUs consumer como la RTX 4090 (24 GiB) o H100 (80 GiB); no hay datos de cuantizaciones alternativas para GPUs de menor memoria.
- Despliegue: runtime Flare, mediante `ignition export --expert-scale-compression csf --lm-head-quantization bf12 --draft-body-quantization mxfp8`, que produce el core desplegable timbuksu/Hy4.1-flash-NVFP4-FLARE. No se indican opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card menciona concurrencia de 8 porciones de KV en VRAM para el core de destino, pero no cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa con modelos comparables: la informacion no incluye benchmarks de tareas ni especificaciones detalladas de alternativas del mismo tamano. El unico punto de comparacion directo es el modelo base sin cuantizar:

| Modelo | Precision | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|
| tencent/Hy4.1-flash | BF16 | no disponible | tencent-hy-license | Hugging Face |
| timbuksu/Hy4.1-flash-NVFP4-FLARE-src | NVFP4 + MXFP8 + BF16 + 4-bit Engram | 122,27 GiB | tencent-hy-license | Hugging Face |
| timbuksu/Hy4.1-flash-NVFP4-FLARE | NVFP4 con CSF, BF12 + CSR, MXFP8 draft | no disponible | tencent-hy-license | Hugging Face |

## Limitaciones y advertencias

- El checkpoint es un artefacto fuente para exportacion, no un modelo listo para inferencia: requiere ejecutar `ignition export` con Flare para aplicar la compresion CSF, el empaquetado BF12 + CSR del `lm_head` y la cuantizacion MXFP8 del cuerpo DFly2.1 antes de servir.
- La cuantizacion introduce divergencia respecto a BF16; el autor reporta una KL media de 0,01939 en texto, pero no hay validacion de tareas downstream ni de vision en esta model card.
- Dependencia de hardware muy especifica: NVIDIA Blackwell (`SM120` / `gb202`) con 96 GiB y 64 GiB+ de RAM de host. No hay soporte documentado para otra familia de GPU.
- La licencia tencent-hy-license es una licencia propia distinta de las licencias de codigo abierto habituales; las condiciones de uso comercial no se detallan en la informacion disponible y deben consultarse en el enlace de licencia.
- El recuento de parametros no esta verificado y el autor advierte explicitamente de que no debe inferirse a partir del tamano de los pesos.
- No se conoce la lista oficial de idiomas soportados ni el maximo de contexto oficial.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay datos de sesgos ni de evaluaciones de seguridad.
- Advertencia de evaluacion del propio autor: las cifras KL miden distribuciones de siguiente token en texto dentro de un simulador de forward, no rendimiento end-to-end en tareas ni capacidad multimodal.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE-src
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Core desplegable exportado: https://huggingface.co/timbuksu/Hy4.1-flash-NVFP4-FLARE
