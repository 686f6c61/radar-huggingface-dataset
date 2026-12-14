# Pegainfer/kern-qwen38-sm103

## Resumen

`Pegainfer/kern-qwen38-sm103` no es un modelo de lenguaje en sentido estricto, sino un repositorio de artefactos de compilación (kernels CUDA en formato `.cubin` y manifiestos JSON) para ejecutar el modelo **Qwen3.8-27B** y su borrador especulativo **DFlash2** sobre una única GPU **GB300 (arquitectura sm_103a)** mediante [kern](https://github.com/pegainfer-project/kern), un runtime de GPU agnóstico al modelo. El runtime no contiene el modelo: toda la información necesaria para ejecutarlo (programas de prefill, decode, decode_batch, mapeo de tensores, layouts de memoria) reside en los manifiestos.

El repositorio resuelve el problema de desplegar Qwen3.8-27B con kernels optimizados y verificados para sm_103a sin redistribuir pesos: los pesos y el tokenizador se descargan sin modificar desde los checkpoints oficiales de Qwen y del borrador DFlash2. Incluye manifiestos para ejecución nativa con `kern`/`kern-serve`, integración con vLLM (plugin `kern_vllm`) y con SGLang (plugin `kern_sglang`), además de variantes optimizadas mediante un bucle de optimización de vLLM del propio repositorio kern (mejora del 5,3 % en tiempo de GPU en una traza de una hora de AgentX).

Es relevante ahora porque permite ejecutar un modelo de 27B con decodificación especulativa y kernels fusionados de GDN (Gated DeltaNet) en hardware Blackwell de nueva generación, con manifiestos versionados (schema 7, requiere kern v0.3.0 o superior) y una ruta de integración directa en los dos servidores de inferencia open source más usados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (artefactos de kernels y manifiestos para Qwen3.8-27B; el modelo objetivo usa atención completa en TRTLLM-GEN y capas GDN con kernels Triton de vLLM más kernels fusionados de decode de kern) |
| Parametros totales | No disponible en este repositorio (el modelo objetivo se denomina Qwen3.8-27B; el conteo exacto no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el prefill procesa hasta 8192 tokens por chunk según el manifiesto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | per-artifact (`license: other`, `license_name: per-artifact`, enlace en el README del repositorio) |
| Formato de pesos | No aplica: el repositorio contiene `.cubin` (módulos de dispositivo CUDA) y manifiestos JSON; los pesos se cargan desde safetensors de los checkpoints oficiales |
| Tamano del repo | 0.0 GB (según la API de Hugging Face) |
| Hardware objetivo | GPU GB300, arquitectura sm_103a |
| Version de kern requerida | v0.3.0 o superior (manifiestos schema 7) |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-09-08 / 2026-11-30 |

## Arquitectura y entrenamiento

Este repositorio no entrena ni define un modelo: empaqueta kernels CUDA compilados (`.cubin`) direccionados por contenido (nombre más prefijo sha256 de 12 caracteres) y manifiestos que describen los programas de ejecución. El manifiesto principal (`qwen3.8-27b.json`) declara programas `prefill`, `decode` y `decode_batch`; `decode` y `decode_batch` se ejecutan mediante CUDA graph capturado, mientras que `prefill` se lanza kernel a kernel en chunks de hasta 8192 tokens. La atención completa usa TRTLLM-GEN y las capas GDN usan kernels Triton de vLLM más kernels fusionados de decode propios de kern.

El repositorio incluye además: un manifiesto especulativo con el borrador DFlash2 (programas draft, verify y round, con ronda de 8 filas como paso por defecto); manifiestos reescritos para vLLM (MRv2) y SGLang con layouts de KV cache y estados GDN adaptados a cómo cada servidor asigna memoria (en SGLang, estado de convolución con dimensión mayor `[slot][10240][3]`); y variantes optimizadas (`rsi-vllm`, `rsi-sglang`) generadas tras una noche del bucle de optimización del repositorio kern, con kernels chunk de prefill GDN escritos a mano, convolución plegada en el paso de decode y gemms de decode con split-K por clúster y normalización residual en el epílogo, enrutados por número de filas. Las fuentes de los kernels escritos a mano están en `sources/*.cu`, con la macro `CONV_AT` y la opción `-DCONV_DIM_MAJOR` para el layout de SGLang. No se proporcionan datos de entrenamiento del modelo objetivo.

## Capacidades

- Ejecución de inferencia de Qwen3.8-27B en una sola GB300 (sm_103a) mediante el runtime `kern`, con soporte de decodificación especulativa usando el borrador DFlash2.
- Programas separados de prefill, decode y decode_batch; decode y decode_batch acelerados con CUDA graph capturado.
- Prefill en chunks de hasta 8192 tokens; en la variante vLLM, prefill ragged con múltiples secuencias de longitudes arbitrarias separadas por `cu_seqlens_q`.
- Integración con vLLM mediante el plugin `kern_vllm` (`pip install kern-llm`), con muestreo delegado a vLLM y programa `head` para logits.
- Integración con SGLang mediante el plugin `kern_sglang`, con arrays K/V por capa y estados conv/ssm con el layout de SGLang.
- Servidor compatible con la API de OpenAI mediante `kern-serve`.
- Carga directa de pesos desde shards safetensors, ensamblando qkv/gate_up y buffers fusionados del borrador, con programa `load` para tablas rope y offsets de normalización Gemma.
- No se documentan en este repositorio capacidades de tool calling, agentes, visión, audio ni multilingüismo del modelo objetivo.

## Casos de uso

- Despliegue de Qwen3.8-27B en una GB300: usar `kern run` o `kern-serve` con `manifests/qwen3.8-27b.json` y los cubins del repositorio para servir el modelo con un endpoint compatible con OpenAI, sin recompilar kernels.
- Inferencia de baja latencia con decodificación especulativa: emplear `manifests/qwen3.8-27b-dflash2.json` junto con el borrador `incoai/Qwen3.8-27B-DFlash2` como segundo `--weights` para acelerar el decode con rondas draft/verify de 8 filas.
- Integración en un servidor vLLM existente: instalar `kern-llm`, fijar `KERN_MANIFEST` y `KERN_KERNELS`, y lanzar `vllm serve` con `--hf-overrides '{"architectures": ["KernForCausalLM"]}'` para aprovechar los kernels optimizados dentro del stack vLLM.
- Integración en SGLang: usar `manifests/qwen3.8-27b-sglang.json` con el plugin `kern_sglang` para ejecutar el modelo sobre los pools de memoria de SGLang, útil si la infraestructura ya está estandarizada en SGLang.
- Servicio de chat multi-turno con prefills largos: el prefill ragged de la variante vLLM procesa en una sola llamada todas las filas de prefill de un paso (hasta 8192 tokens por chunk), adecuado para cargas con muchas secuencias concurrentes (el ejemplo usa `--max-num-seqs 128`).
- Evaluación y reproducción de rendimiento: las variantes `rsi-vllm` y `rsi-sglang` permiten reproducir la comparativa del bucle de optimización (mejora del 5,3 % en tiempo de GPU en la traza de una hora de AgentX) y verificar equivalencia bit a bit con `kern test`.
- Desarrollo de kernels personalizados: las fuentes `sources/*.cu` sirven de base para compilar variantes propias de los kernels GDN y de decode para sm_103a.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la mejora del 5,3 % en tiempo de GPU de las variantes `rsi-vllm`/`rsi-sglang` frente a `qwen3.8-27b-vllm.json` en una traza de una hora de AgentX.

## Requisitos de hardware

- GPU: una GB300 (arquitectura sm_103a). Los cubins están compilados específicamente para sm103; no son portables a otras arquitecturas.
- VRAM estimada: no disponible en la información proporcionada (depende del checkpoint Qwen3.8-27B y de la precisión de los pesos, no especificada aquí).
- No cabe en GPU de consumo: el hardware objetivo es un acelerador de centro de datos GB300.
- Opciones de despliegue: `kern` y `kern-serve` (instalación con `curl -fsSL https://kern-baa.pages.dev/install.sh | sh`), plugin vLLM (`pip install kern-llm`), plugin SGLang (`pip install kern-llm`).
- Versión mínima del runtime: kern v0.3.0 (manifiestos schema 7); versiones anteriores rechazan los ficheros. Las versiones schema 5 para kern v0.2.x están en el historial del repositorio antes de la subida v0.3.0.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa del 5,3 % en tiempo de GPU de las variantes RSI.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un conjunto de kernels y manifiestos para un modelo concreto (Qwen3.8-27B) y un hardware concreto (GB300), por lo que no hay alternativas directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Los cubins están compilados para sm_103a (GB300) y no funcionan en otras arquitecturas de GPU.
- Requiere kern v0.3.0 o superior; versiones anteriores rechazan los manifiestos schema 7.
- El repositorio no incluye pesos ni tokenizador: hay que descargar por separado `Qwen/Qwen3.8-27B` y, para el modo especulativo, `incoai/Qwen3.8-27B-DFlash2`.
- La licencia es `per-artifact` (`license: other`); las condiciones concretas están en el README del repositorio y deben revisarse antes de cualquier uso comercial.
- En la integración con vLLM el ejemplo desactiva el prefix caching (`--no-enable-prefix-caching`) y fija `cudagraph_mode` a `FULL_DECODE_ONLY`; otras configuraciones no están documentadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y poco validado por la comunidad.
- No se proporcionan datos sobre sesgos, alucinación, idiomas ni calidad del modelo objetivo en este repositorio; deben consultarse en la model card de Qwen/Qwen3.8-27B.
- Los manifiestos RSI se generaron con una única secuencia por llamada; el manifiesto vLLM regenerado con prefill ragged mantiene equivalencia bit a bit solo para una secuencia por llamada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pegainfer/kern-qwen38-sm103
- Licencia (README del repositorio): https://huggingface.co/Pegainfer/kern-qwen38-sm103/blob/main/README.md
- Runtime kern: https://github.com/pegainfer-project/kern
- Instalador de kern: https://kern-baa.pages.dev/install.sh
- Checkpoint de pesos: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Documentación de integración vLLM: `docs/vllm.md` y `docs/qwen38-vllm.md` en el repositorio kern
- Documentación de integración SGLang: `docs/sglang.md` en el repositorio kern
- Ejemplo del bucle de optimización: `docs/vllm-rsi-example.md` en el repositorio kern
