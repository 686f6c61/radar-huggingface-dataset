# SergiioB/biascorr-sidecars-v1

## Resumen
`biascorr-sidecars-v1` es un repositorio de artefactos de corrección de sesgo (*bias correction*) en formato *sidecar* para checkpoints de 4 bits ya cuantizados del modelo Qwen3.8-27B. Lo publica el usuario SergiioB y contiene dos ficheros `safetensors` en FP32 de 14,95 MiB cada uno con 496 tensores de sesgo por canal, pensados para aplicarse sobre checkpoints concretos (`TensorFold/Qwen3.8-27B-MLX-4bit` y `SergiioB/Qwen3.8-27B-HF-INT4-G16-BC`) sin recuantizar ni volver a descargar los pesos base de ~15 GB.

El problema que aborda es la deriva de la distribución de probabilidad del siguiente token (KL respecto a BF16) que introduce la cuantización a 4 bits. Los sidecars se aplican como parche opcional en el *loader* y, según las mediciones del autor, reducen la KL entre un 13,5 % y un 23,9 % en dos dominios de evaluación. Es relevante porque demuestra una vía de mejora de calidad de bajo coste en memoria (15 MiB frente a ~1,2 GB equivalentes en bits por peso) para despliegues de 4 bits en Intel XPU y Apple Silicon.

El repositorio no es un modelo en sí, sino un conjunto de pesos auxiliares asociados a Qwen3.8-27B; no incluye pesos del modelo base ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (sidecars de sesgo por canal para checkpoints Qwen3.8-27B; el modelo base es un transformer de 64 capas según la documentación del autor) |
| Parametros totales | No disponible (los sidecars contienen 496 tensores F32; el modelo base asociado es Qwen3.8-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sidecars en FP32 para checkpoints de 4 bits (MLX-4bit y HF-INT4-G16, ~4,25 bpw en el segundo) |
| Idiomas soportados | No disponibles (evaluación limitada a inglés y Python) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (F32), con ficheros `.meta.json` de recibo por sidecar |

## Arquitectura y entrenamiento
Los sidecars son vectores de sesgo por canal en FP32 (496 tensores, 14,95 MiB por fichero) que se suman a las salidas de las capas cuantizadas de un checkpoint de 4 bits. Se generan *post-hoc* sobre checkpoints ya publicados y se aplican mediante un parche en el *loader*: en Intel Arc (XPU) con una versión parcheada de TensorFold (PR #5028 abierto en el repositorio upstream), y en Apple Silicon mediante un *loader* de referencia de ~60 líneas (`apply_mlx_lm.py`) que aprovecha que `mlx.nn.QuantizedLinear` ya añade `self["bias"]` de forma nativa, sin kernels Metal personalizados.

La validación se realiza con una puerta causal de KL de tres comprobaciones sobre posiciones retenidas de `WikiText-2` test y del fichero `difflib.py` de CPython (2.044 posiciones puntuadas por dominio, ventanas de 4 x 512, sin solapamiento de 6-gramas con la calibración). Las tres condiciones son: caída de KL en prosa con intervalo de confianza bootstrap por bloques (`blk32`) al 95 % estrictamente por debajo de cero, caída equivalente en código, y empeoramiento con el control de signo invertido (`-b`). La evaluación se hace contra BF16 en un flujo causal PyTorch de 64 capas, sin ejecutar los kernels de TensorFold ni de vLLM, y sin medir precisión de tareas ni velocidad.

## Capacidades
- Corrección de sesgo por canal para checkpoints de 4 bits de Qwen3.8-27B, sin recuantizar los pesos base.
- Reducción de la KL de siguiente token frente a BF16: en `MLX-4bit`, de 0,05060 a 0,03850 en prosa (-23,9 %) y de 0,18407 a 0,15787 en código (-14,2 %); en `HF-INT4-G16`, de 0,03196 a 0,02708 en prosa (-15,3 %) y de 0,14905 a 0,12897 en código (-13,5 %).
- Compatibilidad declarada con TensorFold parcheado en Intel Arc (XPU) y con `mlx-lm` en Apple Silicon mediante *loader* de referencia (no probado en hardware Apple).
- Integración documentada con `llama.cpp` (GGUF) mediante el plano de integración incluido en el repositorio.
- No incluye capacidades de generación propias: hereda las del modelo base Qwen3.8-27B sobre el que se aplica.

## Casos de uso
- Despliegue de Qwen3.8-27B en 4 bits en Intel Arc Pro B70: aplicar el sidecar `qwen38_27b_hfg16_biascorr_v1.safetensors` sobre el checkpoint `Qwen3.8-27B-HF-INT4-G16-BC` mediante el plugin vLLM-XPU, con el objetivo de reducir la deriva de distribución sin aumentar el peso en memoria.
- Evaluación A/B de calidad de cuantización: usar los sidecars como referencia para comparar un checkpoint de 4 bits con y sin corrección de sesgo en un mismo entorno de inferencia.
- Integración en Apple Silicon con MLX: cargar `qwen38_27b_mlx4_biascorr_v1.safetensors` con `apply_mlx_lm.py` sobre `TensorFold/Qwen3.8-27B-MLX-4bit` para reducir la KL en tareas de generación de texto en inglés.
- Servicio de generación de código en 4 bits: el sidecar reduce la KL en código un 14,2 % (MLX) y un 13,5 % (HF-INT4-G16) en la evaluación del autor, lo que lo hace adecuado para pipelines donde el checkpoint de 4 bits ya está desplegado y no se quiere recuantizar.
- Investigación en cuantización: el repositorio incluye recibos `.meta.json` con hashes de calibración y resultados de la puerta KL, útiles como material reproducible para estudiar técnicas de corrección post-hoc.
- Comparación frente a GPTQ calibrado: el autor documenta que el sidecar de 15 MiB sobre HF-INT4-G16 obtiene una KL un 45 % menor en prosa y un 57,3 % menor en código que GPTQ-Int4-sym-G128 en el mismo oráculo causal, lo que sirve para decidir entre ambas alternativas en un despliegue concreto.

## Benchmarks y rendimiento

| Checkpoint + sidecar | Dominio | KL sin corrección | KL con +b | Cambio | IC 95 % blk32 | KL con -b |
|---|---|---:|---:|---:|---:|---:|
| MLX-4bit v1 | WikiText-2 | 0,05060 | 0,03850 | -23,9 % | [-0,01667, -0,00806] | 0,08791 |
| MLX-4bit v1 | Código (difflib.py) | 0,18407 | 0,15787 | -14,2 % | [-0,03717, -0,01556] | 0,29898 |
| HF-INT4-G16 v1 | WikiText-2 | 0,03196 | 0,02708 | -15,3 % | [-0,00741, -0,00280] | 0,05727 |
| HF-INT4-G16 v1 | Código (difflib.py) | 0,14905 | 0,12897 | -13,5 % | [-0,02962, -0,01151] | 0,25463 |

Comparación con GPTQ calibrado en el mismo oráculo causal (2.044 tokens por dominio): GPTQ-Int4-sym-G128 obtiene KL 0,04942 en WikiText-2 y 0,30198 en código; MLX-4bit + BiasCorr v1 obtiene 0,03850 y 0,15787; HF-INT4-G16 + BiasCorr v1 obtiene 0,02708 y 0,12897. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- Los sidecars ocupan 14,95 MiB en FP32 por fichero, además de los ~15 GB del checkpoint de 4 bits sobre el que se aplican.
- GPU probadas por el autor: Intel Arc Pro B70 (XPU), con 496/496 tensores cargados y 3/3 comprobaciones `drafted == serial` en la versión v1.
- Apple Silicon: el *loader* `apply_mlx_lm.py` está verificado a nivel de código fuente contra `mlx`/`mlx-lm`, pero no se ha evaluado en hardware Apple.
- No se dispone de datos de VRAM, latencia ni throughput para GPU NVIDIA ni para configuraciones consumer distintas de las indicadas.
- Opciones de despliegue documentadas: TensorFold parcheado (Intel XPU), `mlx-lm` con *loader* de referencia (Apple Silicon), plugin vLLM-XPU `SergiioB/vllm-hf-int4-g16-xpu` v0.2.0 y plano de integración para `llama.cpp` (GGUF).

## Comparativa con modelos similares

| Alternativa | Tipo | Peso extra | KL WikiText-2 | KL Código | Licencia |
|---|---|---:|---:|---:|---|
| GPTQ-Int4-sym-G128 | Checkpoint calibrado 4 bits | Checkpoint completo | 0,04942 | 0,30198 | No disponible en la información |
| MLX-4bit + BiasCorr v1 | Checkpoint 4 bits + sidecar 15 MiB | 14,95 MiB | 0,03850 | 0,15787 | Apache-2.0 (sidecar) |
| HF-INT4-G16 + BiasCorr v1 | Checkpoint 4 bits + sidecar 15 MiB | 14,95 MiB | 0,02708 | 0,12897 | Apache-2.0 (sidecar) |

No se dispone de comparación con otros modelos de la misma categoría (sidecars de corrección de sesgo) en la información proporcionada.

## Limitaciones y advertencias
- La puerta KL se evalúa en un flujo causal PyTorch de 64 capas en BF16; no ejecuta los kernels de TensorFold ni de vLLM y no mide precisión de tareas ni velocidad.
- La evaluación cubre 2.044 tokens por dominio (4 x 512 ventanas) de `WikiText-2` test y `difflib.py` de CPython, con el modo *thinking* desactivado y solo en inglés y Python. Aunque no hay solapamiento de 6-gramas con la calibración, ambos dominios son cercanos en distribución; el autor recomienda reverificar en el dominio propio (chat, *tool calling*, razonamiento, textos no ingleses) antes de desplegar en producción.
- El fichero `qwen38_27b_hfg16_biascorr_v1.safetensors` ya está embebido en el checkpoint `SergiioB/Qwen3.8-27B-HF-INT4-G16-BC`; aplicarlo dos veces duplica el sesgo y degrada las salidas. El fichero independiente se incluye solo para inspección y pruebas A/B.
- El *loader* de Apple Silicon no se ha probado en hardware Apple; solo está verificado contra el código fuente de `mlx`/`mlx-lm`.
- El parche de TensorFold para Intel XPU está en un PR abierto (#5028) y no forma parte del comportamiento por defecto upstream, que preserva estrictamente los checkpoints objetivo sin corregir.
- Licencia Apache-2.0 para los sidecars; no se especifican restricciones adicionales para uso comercial en la información disponible.
- No hay datos publicados de sesgos, tasas de alucinación ni comportamiento multilingüe para estos sidecars.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/SergiioB/biascorr-sidecars-v1
- Checkpoint HF-INT4-G16-BC: https://huggingface.co/SergiioB/Qwen3.8-27B-HF-INT4-G16-BC
- Informe técnico V11 y recibos: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook/blob/master/docs/qwen38-27b/quantization-study-v11-202611/README.md
- Plugin vLLM-XPU v0.2.0: https://github.com/SergiioB/vllm-hf-int4-g16-xpu/releases/tag/v0.2.0
- PR upstream de TensorFold: https://github.com/ashhart/TensorFold/pull/5028
