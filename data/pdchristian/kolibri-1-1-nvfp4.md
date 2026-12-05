# pdchristian/Kolibri-1.1-NVFP4

## Resumen

Kolibri-1.1-NVFP4 es una cuantizacion no oficial en formato NVFP4 (coma flotante de 4 bits) del modelo Kolibri-1.1 de Aleph Alpha, un transformer de tipo mixture-of-experts (MoE) disenado para razonamiento en aleman e ingles. El modelo original cuenta con 75.000 millones de parametros totales y 3.440 millones de parametros activos por token. Esta version, creada por el usuario pdchristian mediante NVIDIA Model Optimizer 0.48.0, reduce el checkpoint de 78 GB (FP8) a unos 41 GB, lo que permite servirlo en una unica NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) dejando espacio para la cache KV.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 75B en hardware de escritorio de gama alta mediante cuantizacion agresiva W4A4, con un plugin de vLLM adaptado a GPUs SM121 (GB10). Es una cuantizacion de comunidad, sin afiliacion con Aleph Alpha, y no se han publicado evaluaciones de benchmarks sobre ella: la perdida de precision respecto al modelo original es, por tanto, desconocida.

El checkpoint conserva los nombres de tensor del release original y requiere el plugin de vLLM de Aleph Alpha junto con `aleph-alpha-inference==2.0.0`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y capas de ventana deslizante (shared-KV) |
| Parametros totales | 75.000 millones (74,3B en FP4 + 0,8B en BF16; los 4,6B de escalas FP8 no se cuentan como parametros) |
| Parametros activos | 3.440 millones |
| Longitud de contexto | 262.144 tokens (nativo); probado con `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 en pesos y activaciones, grupo de 16, escalas de bloque FP8 E4M3 + escala global FP32); `lm_head`, embeddings, gates del router, norms y `q_proj` de capas shared-KV en BF16 |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado U8 para FP4), servible con vLLM |

## Arquitectura y entrenamiento

El modelo base Kolibri-1.1 es un transformer de mezcla de expertos con 75B parametros totales y 3,44B activos. Incorpora atencion dispersa con capas de ventana deslizante y capas shared-KV (las capas 9, 14, 34, 39, 44 y 49 comparten cache KV). Esta cuantizacion concreta se genero con NVIDIA ModelOpt 0.48.0 sobre los pesos FP8 originales (expertos en bloques 128x128, atencion en BF16), usando Transformers `main` en el commit `bdc94eee`, ya que Kolibri 1.1 no esta aun en una release estable de Transformers.

El proceso de cuantizacion aplico NVFP4 a todas las capas lineales: expertos enrutados, expertos compartidos, MLPs densos (capas 0-1) y proyecciones `q/k/v/o_proj` de atencion. La calibracion uso 512 muestras de `cnn_dailymail` con longitud de secuencia 512. Los pesos FP8 se dequantizaron y recuantizaron a NVFP4, por lo que la conversion no es sin perdida. La verificacion de reconstruccion de pesos arrojo similitud coseno >= 0,99 y error relativo del 9-10 %, tipico de NVFP4. No consta informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto en aleman e ingles con modo de razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `none`).
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think).
- Tool calling / function calling: las pruebas funcionales en DGX Spark confirman llamadas a herramientas correctas.
- Recuperacion de informacion en contexto largo: se verifico la recuperacion de una frase clave oculta en un prompt de 16.000 tokens.
- Conversacion multi-turno.
- Capacidades matematicas y de codigo: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo de texto.
- Capacidades de agente: no documentadas explicitamente, aunque el soporte de tool calling y razonamiento lo habilita.

## Casos de uso

- Razonamiento en aleman para asistencia tecnica: el modelo genera respuestas coherentes en aleman con modo de razonamiento, adecuado para herramientas internas de soporte en empresas germanoparlantes.
- Despliegue en hardware de escritorio: al ocupar 41 GB, cabe en una DGX Spark (128 GB unificados) con cache KV para contextos de 32k tokens, lo que permite prototipado local de un MoE de 75B sin cluster.
- Procesamiento de documentos largos: la ventana nativa de 262.144 tokens y la recuperacion verificada en 16k tokens lo hacen util para resumen y extraccion sobre contratos o informes extensos.
- Agentes con tool calling: las pruebas confirman llamadas a herramientas correctas, lo que permite integrarlo en pipelines de agentes que consulten APIs o bases de datos.
- Generacion de codigo asistida: no hay datos de benchmarks que confirmen su calidad en codigo; se recomienda validacion previa antes de usarlo en produccion.
- Investigacion sobre cuantizacion: el repositorio incluye scripts de reproduccion (`quantize_kolibri_nvfp4.sh`), util para estudiar el impacto de NVFP4 en modelos MoE.
- Servicio compatible con OpenAI: vLLM expone una API `/v1` compatible con el cliente de OpenAI, lo que facilita la integracion en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks y que la perdida de precision frente al modelo original es desconocida. Los unicos datos de rendimiento son:

| Metrica | Valor |
|---|---|
| Similitud coseno de reconstruccion de pesos | >= 0,99 |
| Error relativo de pesos | ~9-10 % |
| Throughput de decodificacion (DGX Spark, 1 peticion) | ~60 tokens/s |
| Contexto probado | 32.768 tokens |

## Requisitos de hardware

- VRAM estimada: ~41 GB de pesos; con cache KV BF16 y contexto de 32k tokens, el autor uso `--gpu-memory-utilization 0.70` sobre 128 GB unificados.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) es el objetivo validado; en B200 (SM100) deberia funcionar sin el hook de DGX Spark segun el autor, aunque no se ha probado. El plugin oficial solo soporta SM100 y SM90 (H100).
- Consumer GPU: no cabe en GPUs de consumo con 24 GB (RTX 4090); requiere al menos ~48 GB, por lo que encaja en DGX Spark, A6000 Ada (48 GB, no probado) o GPUs de datacenter.
- Opciones de despliegue: vLLM 0.33.0 con el plugin `aleph-alpha-inference==2.0.0`; en GB10 se necesita el hook `dgx-spark/vllm_patch/sitecustomize.py` en `PYTHONPATH`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~60 tokens/s en decodificacion con una peticion en DGX Spark. El prefill de prompts largos es probablemente mas lento que en el hardware objetivo del plugin por la desactivacion de SWA bounded replay y union-tile prefill staging.
- Nota operativa: el primer arranque compila kernels FP4 de FlashInfer para SM120 durante unos 20 minutos; `MAX_JOBS=4` limita los trabajos de compilacion para no agotar la memoria unificada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-NVFP4 | 75B / 3,44B | 262.144 tokens | Apache 2.0 | Hugging Face, vLLM con plugin |
| Aleph-Alpha/Kolibri-1.1 (original FP8) | 75B / 3,44B | 262.144 tokens | Apache 2.0 | Hugging Face, vLLM con plugin |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- Cuantizacion no oficial de comunidad: no esta afiliada ni respaldada por Aleph Alpha.
- Sin evaluacion de benchmarks: la perdida de precision frente al modelo original es desconocida; la similitud coseno de pesos no garantiza calidad downstream.
- Conversion no sin perdida: los pesos FP8 se dequantizaron y recuantizaron a NVFP4, con error relativo del 9-10 %.
- Soporte de hardware limitado: el plugin oficial solo soporta SM100 y SM90; en GB10 requiere un parche no oficial y desactiva funciones que dependen de FlashAttention 4.
- Idiomas restringidos a aleman e ingles; no se documenta soporte multilingue adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a `RESPONSIBLE_USE.md` del modelo original para condiciones de uso responsable.
- La cache KV declarada en `hf_quant_config.json` es FP8 sin calibrar, mientras que los comandos de servicio usan cache KV BF16; conviene revisar la configuracion antes de desplegar.
- El conteo de "38B parametros" que muestra Hugging Face es un artefacto de visualizacion por el empaquetado U8 de los pesos FP4; el modelo real tiene 75B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Script de smoke test: `dgx-spark/smoke_test.py` (dentro del repositorio del modelo)
- Hook de vLLM para DGX Spark: `dgx-spark/vllm_patch/sitecustomize.py` (dentro del repositorio del modelo)
- Script de servicio: `dgx-spark/serve_kolibri_nvfp4.sh` (dentro del repositorio del modelo)
- Script de cuantizacion: `dgx-spark/quantize_kolibri_nvfp4.sh` (dentro del repositorio del modelo)
- Documento de uso responsable: `RESPONSIBLE_USE.md` (dentro del repositorio del modelo)
