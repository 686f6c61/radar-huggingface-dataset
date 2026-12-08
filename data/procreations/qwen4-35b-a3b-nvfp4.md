# ProCreations/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion NVFP4 (W4A4, block_size=16) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Se trata de un checkpoint de precision mixta generado con NVIDIA ModelOpt 0.48.0 y orientado a su despliegue en SGLang (rama `qwen4`) y vLLM sobre hardware Blackwell. El objetivo es reducir la huella de pesos en VRAM de 72,7 GB (BF16) a 26,4 GB manteniendo una fidelidad muy alta frente al modelo original, medida en divergencia KL sobre dominios reservados.

El modelo base es un transformer MoE de tipo `qwen4_moe` con 39.858.509.680 parametros totales (segun safetensors) y aproximadamente 3B parametros activos por token. Incorpora una arquitectura hibrida con 30 capas Gated DeltaNet, 10 capas de Qwen Sparse Attention (QSA) con indexadores, hyper-conexiones de 4 flujos, expertos compartidos, torre de vision y pesos de decodificacion especulativa MTP (NextN). Ademas, incluye una tabla de embeddings n-gram PLE de 20,5B de parametros almacenada en FP8-E4M3.

La relevancia de esta publicacion radica en que demuestra una cuantizacion FP4 con perdida casi nula: 0,997x de paridad en longitud de tokens frente a BF16 (sin inflacion de tokens en modo thinking) y mejor KLD que el checkpoint NVFP4 de referencia RadixArk en todos los dominios evaluados. El repositorio ocupa 46,9 GB, de los cuales 26,4 GB son pesos en VRAM y 20,5 GB son la tabla PLE en disco o RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (`qwen4_moe`): 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention (QSA), hyper-conexiones de 4 flujos, torre de vision, MTP NextN |
| Parametros totales | 39.858.509.680 (segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 con block_size=16; espina dorsal en BF16; tabla PLE en FP8-E4M3 (128 shards) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint MIXED_PRECISION de ModelOpt) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, no un modelo entrenado desde cero. La receta aplicada por ProCreations usa el framework NVIDIA ModelOpt 0.48.0 en modo `MIXED_PRECISION`, con optimizacion de escalas por bloque ponderada por Hessiano (`local_hessian` con `fp8_scale_sweep=True`) sobre las 40 capas MoE enrutadas, lo que cubre 30.720 proyecciones de expertos. La calibracion se realizo con 192 secuencias de 2048 tokens (aproximadamente 393K tokens) de dominios multiples mas datos auto-destilados del propio Qwen4 en BF16, cubriendo codificacion agentica, ingenieria de software, razonamiento matematico y seguimiento de instrucciones.

Una innovacion destacable es el calibrador `NVFP4ActHeadroomCalibrator` (anchor_percentile=1.0, upper_percentile=99.99, rho=16384.0), disenado para evitar el recorte de valores atipicos en activaciones no vistas y eliminar la inflacion de tokens en bucles de razonamiento. El resultado es una paridad de 0,997x en longitud de tokens frente a BF16, frente a 1,042x del checkpoint RadixArk y 1,048x del FP8 oficial. Se preservan en BF16 sin perdida las 30 capas Gated DeltaNet, las 10 capas QSA con sus indexadores, las hyper-conexiones, expertos compartidos, routers, embeddings, `lm_head`, la torre de vision y los 31 pesos MTP de decodificacion especulativa. La tabla PLE se cuantiza en CPU con su `amax` global real (`amax / 448.0`) para evitar un bug conocido de ModelOpt con `nn.Embedding` en FP8.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Codificacion agentica y generacion de codigo en dominios de ingenieria de software (evaluados en la calibracion y en los KLD reportados).
- Razonamiento matematico.
- Seguimiento de instrucciones generales (general_if).
- Procesamiento de contexto largo: se evalua el dominio `8K long_context` en los benchmarks del autor.
- Vision: la torre de vision se preserva en BF16, por lo que el modelo conserva capacidades multimodales del base.
- Decodificacion especulativa MTP: los 31 pesos NextN se mantienen en BF16, habilitando aceleracion por speculative decoding.
- Modo thinking: el autor menciona explicitamente la ausencia de inflacion de tokens en bucles de razonamiento (etiquetas think del modelo base).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 probablemente lo soporta.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia a gran escala en Blackwell: el checkpoint esta optimizado para SGLang (rama `qwen4`) y vLLM sobre GPUs B200, con un perfil de velocidad MoE NVFP4 de 40/40 capas. Permite servir el modelo base con 26,4 GB de pesos en VRAM en lugar de 72,7 GB, multiplicando la densidad de instancias por GPU.
- Razonamiento agentico en produccion: el modelo conserva la paridad de longitud de tokens (0,997x) sin inflacion en modo thinking, lo que evita costes descontrolados en pipelines de agentes multi-paso con muchas llamadas encadenadas.
- Generacion de codigo en pipelines CI/CD: los KLD bajos en `agentic_coding` (0,02797) y `coding` (0,02855) indican que la cuantizacion preserva la calidad en tareas de programacion, adecuado para asistentes de codigo integrados en herramientas de desarrollo.
- Razonamiento matematico asistido: el KLD de 0,02324 en `math_reasoning` sugiere que el modelo mantiene el rendimiento del base en problemas matematicos, util para tutoria o verificacion formal asistida.
- Procesamiento de documentos largos: el dominio `8K long_context` evaluado (KLD 0,01948) respalda su uso en resumen y extraccion sobre documentos extensos, aunque la longitud maxima de contexto no se especifica.
- Servicio multimodal con vision: al preservarse la torre de vision en BF16, puede emplearse en tareas de comprension de imagenes y documentos escaneados dentro de un stack SGLang.
- Experimentacion e investigacion: al ser Apache 2.0 y con receta de cuantizacion documentada, sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos MoE hibridos con atencion lineal y esparsa.

## Benchmarks y rendimiento

Resultados reportados por el autor en B200 con SGLang `qwen4`, `--kv-cache-dtype bfloat16`, sobre dominios reservados (Forward KL frente a BF16) y una suite de 48 prompts verificables:

| Checkpoint | Formato | Pesos VRAM | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | BF16 | 72,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 39,7 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk/Qwen4-35B-A3B-NVFP4 | NVFP4 W4A4 | 26,4 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| **ProCreations NVFP4** | NVFP4 W4A4 | 26,4 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 31,0 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 | W4A8 NVFP4/FP8 | 26,4 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | 52,08% (25/48) | 0,782x |
| ProCreations EXL3-3.05bpw | EXL3 | 17,3 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3-4.5bpw | EXL3 | 23,3 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3-5.05bpw | EXL3 | 25,4 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3-6.05bpw | EXL3 | 29,4 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de fidelidad de cuantizacion, no de capacidad absoluta.

## Requisitos de hardware

- VRAM para pesos: 26,4 GB (24,6 GiB) en NVFP4. Adicionalmente se requieren 20,5 GB (19,1 GiB) para la tabla PLE n-gram, que puede residir en disco o RAM de host.
- VRAM total recomendada: 32 GB o superior para pesos mas cache KV; con contexto largo y KV en BF16 se necesitan margenes mayores (la longitud de contexto no esta especificada).
- GPU recomendadas: NVIDIA B200 (Blackwell) es el objetivo declarado y el hardware de los benchmarks. El formato NVFP4 W4A4 con block_size=16 requiere soporte de FP4 nativo, disponible en Blackwell (B100/B200/RTX 50xx). En arquitecturas anteriores el soporte es limitado o inexistente.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 (Ada Lovelace), que no tiene soporte nativo de NVFP4. En RTX 50xx (Blackwell) la viabilidad depende del soporte del runtime.
- Opciones de despliegue: SGLang rama `qwen4` (comando de ejemplo en la model card con `--qsa-indexer-dtype fp8_e4m3`, `--kv-cache-dtype fp8_e4m3`, backends FlashInfer para prefill y decode de atencion lineal, `--mamba-ssm-dtype bfloat16`) y vLLM.
- Latencia y throughput: no disponibles numericamente. El autor menciona un perfil de velocidad MoE NVFP4 de 40/40 capas identico al checkpoint RadixArk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Pesos VRAM | KLD medio 4 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| ProCreations/Qwen4-35B-A3B-NVFP4 | 39,86B totales, ~3B activos | no disponible | NVFP4 W4A4 | 26,4 GB | 0,03935 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 39,86B totales, ~3B activos | no disponible | NVFP4 W4A4 | 26,4 GB | 0,04120 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 39,86B totales, ~3B activos | no disponible | FP8 | 39,7 GB | 0,02188 | Apache 2.0 (presumible) | Hugging Face |
| ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw | 39,86B totales, ~3B activos | no disponible | EXL3 4,5 bpw | 23,3 GB | 0,02174 | Apache 2.0 | Hugging Face |

Frente al NVFP4 de RadixArk, este checkpoint mejora el KLD en todos los dominios y corrige la inflacion de tokens (0,997x frente a 1,042x). Frente al FP8 oficial, ocupa un 33% menos de VRAM pero con mayor KLD. Frente a EXL3-4.5bpw, ocupa mas VRAM (26,4 GB frente a 23,3 GB) y tiene peor KLD, aunque EXL3 no aprovecha kernels FP4 nativos en Blackwell. La eleccion depende del backend y del hardware objetivo.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; la cuantizacion FP4 puede amplificar errores en dominios no cubiertos por la calibracion.
- Requiere hardware Blackwell para aprovechar NVFP4 W4A4; en GPUs sin soporte FP4 nativo el rendimiento o la compatibilidad pueden degradarse.
- Dependencia de la rama `qwen4` de SGLang y de `--trust-remote-code`; el ecosistema de herramientas es mas restringido que para checkpoints estandar.
- La tabla PLE de 20,5 GB debe residir en disco o RAM de host; esto anade requisitos de almacenamiento y latencia de acceso que no se cuantifican.
- La longitud de contexto y los idiomas soportados no se especifican; no debe asumirse un contexto mayor que el del modelo base sin verificacion.
- El checkpoint W4A8 del mismo autor muestra una precision en la suite de 48 prompts notablemente inferior (52,08% frente a 58,33%), lo que sugiere sensibilidad al esquema de cuantizacion de activaciones; conviene validar en el dominio propio antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- Solo 155 descargas y 2 likes en el momento de la consulta: ecosistema de validacion externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-BF16Top4: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante NVFP4-W4A8: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Variante EXL3-3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3-4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3-5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3-6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
