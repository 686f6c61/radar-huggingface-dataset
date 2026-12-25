# OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G

## Resumen

OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G es una cuantizacion nativa de `sergiogmn/Qwen4-35B-A3B-Cyber` realizada con el formato Eureka Quant (`EUQ v2.1`, contenedor `.eukc v1` con `EUQ-12G` y tabla PLE en `ple_q4`). El modelo subyacente es un Mixture-of-Experts de Qwen4 con 35B parametros totales y 3B activos, orientado a ciberseguridad, red-teaming y tareas de imagen-texto, con capacidad multilingue en ingles, espanol y chino.

El principal valor de esta variante es el empaquetado: reduce el checkpoint original a 24,78 GiB de descarga solo-texto, con `14,65 GiB` de VRAM en GPU para el nucleo de texto y una tabla PLE de 10,13 GiB en CPU/mmap, lo que permite ejecutar el modelo en GPUs de 24 GiB (RTX 3090/4090) con 30-32 GiB de RAM de sistema y unos 9,4 GiB de VRAM libres.

Esto lo convierte en una opcion practica hoy para desplegar un MoE de 35B en hardware de consumo, sacrificando precision (SQNR ponderado de 16,988 dB) a cambio de factor 3 de reduccion de huella frente al checkpoint BF16. Requiere, no obstante, el runtime nativo de Eureka Quant (`libeuq_cuda_rt.so` / `tools/euq_runtime.py`), no siendo un drop-in de vLLM estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) con capas de atencion y linear-attention, conexiones hiper y MTP opcional |
| Parametros totales | 35B (34,13B en matrices cuantizadas) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `.eukc v1` EUQ-12G: `EUQ-4` a 4,25 bpw (250 matrices attn/linear-attn/shared) + `EUQ-3` a 3,25 bpw (20.480 expertos MoE) + `EUQ-Q8-SPLIT` (lm_head); `ple_q4` INT4-G64 (68 B/fila); `embed_q8`; exentos en BF16 (gates/norms/routers/hyper_connection); opcionales `vision_q8` y `mtp_q8` |
| Idiomas soportados | Ingles, espanol, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.eukc v1` + `.safetensors` (companions) + json de mapeo; no GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de Qwen4 con 35B parametros totales y 3B activos, incorporando capas de atencion estandar y linear-attention, conexiones hiper (hyper_connections) y un modulo MTP (multi-token prediction) opcional. El checkpoint cuantizado declara 20.731 matrices cuantizadas (34,13B parametros) con un promedio ponderado de 3,366 bpw.

La cuantizacion es de tipo post-entrenamiento nativa: EUQ v2.1 con `EUQ-12G` en la que las capas de atencion, linear-attention y matrices compartidas usan `EUQ-4` (4,25 bpw) y los expertos MoE usan `EUQ-3` (3,25 bpw), con el lm_head en `EUQ-Q8-SPLIT`. La calibracion se realizo con estadisticas RMS por canal en BF16 completo sobre `Qwen4-35B-A3B-Cyber-imatrix.gguf` (66.048 tokens, 20.634 vectores RMS). Las compuertas, normalizaciones, routers e hiper-conexiones se mantienen en BF16 (0,75 GiB). El checkpoint pasa verificacion con CRC32C Castagnoli sobre 20.731 matrices y SHA-256 sobre 1.365 tensores companion. No se especifican datos de entrenamiento adicionales al modelo base (dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en tres idiomas (en, es, zh).
- Capacidad multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con adaptador de vision opcional en `vision_q8`.
- Modelo ajustado a ciberseguridad y red-teaming (tag `cybersecurity`, `red-teaming`) por el autor del base `sergiogmn`.
- Variante `abliterated` en el modelo base, lo que elimina parcialmente los rechazos del modelo.
- Multi-token prediction (MTP) opcional via `mtp_q8`, pensado para decodificacion especulativa y mayor throughput.
- Uso como pilar de agentes: base MoE con 3B activos y capacidades de razonamiento, aunque no se documenta tool calling en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE 35B en una unica RTX 3090/4090 de 24 GiB: el checkpoint cabe con `14,16-14,65 GiB` de VRAM para el texto mas 10,13 GiB de tabla PLE en RAM de sistema, habilitando inferencia local con 32 GiB de host RAM.
- Laboratorios de seguridad ofensiva y red-teaming: el modelo esta afinado en ciberseguridad y parcialmente abliterado, adecuado para generacion de informes de vulnerabilidades y pruebas controladas en entornos aislados.
- Evaluacion de robustez de sistemas de IA: la combinacion cybersecurity+abliterated permite probar filtros de seguridad, jailbreaks y politicas de moderacion.
- Analisis de imagenes en flujos de trabajo tecnicos: con `vision_q8` (0,55 GiB) puede describir capturas, diagramas o capturas de terminal, util en triaje de incidentes.
- Generacion en idioma espanol y chino para documentacion bilingue de herramientas de seguridad o comunicacion de vulnerabilidades.
- Inferencia de produccion con decodificacion especulativa: activando `mtp_q8` se puede acelerar la generacion en cargas de texto largo, reduciendo coste por token.
- Investigacion academica sobre cuantizacion MoE: el checkpoint publicado con metricas SQNR (16,988 dB ponderado / 15,453 dB sin ponderar, cosine medio 0,98827) sirve como referencia reproducible de EUQ-12G.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos metricos publicados son los de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR ponderado / sin ponderar | 16,988 dB / 15,453 dB |
| SQNR minimo | 15,277 dB |
| Cosine medio | 0,98827 |
| `ple_q4` mean SQNR | 19,37 dB |
| `embed_q8` SQNR | 43,89 dB |
| `vision_q8` SQNR | 44,08 dB |
| `mtp_q8` SQNR | 40,52 dB |
| Payload promedio | 3,366 bpw sobre 34,13B parametros |

## Requisitos de hardware

- VRAM para inferencia de texto: `14,65 GiB` con todo en GPU, o `14,16 GiB` si `embed_q8` queda en CPU.
- RAM de host recomendada: 30-32 GiB para cargar la tabla PLE `ple_q4` (10,13 GiB en mmap) y drivers/runtime.
- GPUs objetivo: RTX 3090 y RTX 4090 (24 GiB); cabe con ~9,4 GiB de VRAM libre.
- GPUs mayores (A100 80 GiB, H100, RTX 6000 Ada) pueden cargar todo en GPU y, opcionalmente, usar el build Stock NVFP4 (`OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock`) compatible con vLLM `compressed-tensors`.
- Runtime obligatorio: `eureka-quant` con `libeuq_cuda_rt.so` y `tools/euq_runtime.py`; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.eukc v1`.
- Latencia y throughput: no disponibles en la informacion; la arquitectura MoE con 3B activos y MTP permitiria en teoria throughput alto, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Disponibilidad |
|---|---|---|---|---|---|
| OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G | 35B totales, 3B activos | No disponible | Apache 2.0 | `.eukc v1` + safetensors, runtime EUQ nativo | HF (0 descargas, 0 likes al publicar) |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales, 3B activos | No disponible | No disponible | BF16 | HF |
| OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock | 35B totales, 3B activos | No disponible | Apache 2.0 | NVFP4, drop-in vLLM `compressed-tensors` | HF |

La variante EUQ-12G compite con el checkpoint BF16 usando 24,78 GiB en disco frente a la huella BF16 completa, pero depende de un runtime propietario de EUQ. La variante NVFP4 Stock sacrifica tamano de descarga a cambio de compatibilidad estandar con vLLM, pensada para GPUs de 48-80 GiB.

## Limitaciones y advertencias

- Cuantizacion agresiva: SQNR ponderado de 16,988 dB implica degradacion notable frente a BF16; los expertos MoE a 3,25 bpw pueden sufrir especialmente en tareas de razonamiento prolongado.
- Licencia Apache 2.0 heredada del base, pero el modelo esta etiquetado como `abliterated` y afinado para red-teaming: el uso comercial en productos orientados al usuario final exige evaluacion legal y filtros adicionales.
- Riesgo de alucinacion incrementado por la cuantizacion, especialmente en contextos multi-turno y llamadas a herramientas no verificadas.
- No es un drop-in de vLLM, llama.cpp u Ollama: requiere el runtime Eureka Quant. El mantenimiento de un formato de runtime propietario es un riesgo de cadena de suministro para produccion.
- Contexto maximo no documentado; no se debe asumir la ventana del modelo base sin verificacion.
- Idiomas soportados limitados a en, es y zh; no hay cobertura declarada para catalan, gallego, euskera ni otros idiomas peninsulares.
- El modelo base es un Qwen4 modificado y afinado para ciberseguridad; su uso en redes o sistemas ajenos puede violar legislacion aplicable (LOPDGDD, NIS2, Directiva 2013/40/UE).
- Descargas y likes nulos al momento de la ficha: sin validacion comunitaria, la calidad del refinamiento EUQ-12G es responsabilidad del autor.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-12G
- Modelo base (`sergiogmn/Qwen4-35B-A3B-Cyber`): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Variante NVFP4 Stock compatible con vLLM: https://huggingface.co/OmenWorks/Qwen4-35B-A3B-Cyber-EUQ-NVFP4-Stock
- Imatrix de calibracion citado: `Qwen4-35B-A3B-Cyber-imatrix.gguf` (referenciado en la model card, no enlazado).
