# zouyee/gemma-4-31B-it-DSpine

## Resumen

DSpine es un modelo borrador (draft model) de decodificacion especulativa basado en bloques paralelos con causalidad adyacente, destilado a partir del modelo objetivo `google/gemma-4-31B-it`. Lo desarrolla el usuario zouyee y se distribuye en formato MLX/Safetensors, orientado a Apple Silicon y al runtime Metal nativo `dmlx` (con soporte `is_dspine=1`), siendo tambien compatible con el contrato de checkpoint de Tencent DSpine (`dspine_mlx` / `sglang_dspine`).

El problema que resuelve es acelerar la inferencia de un modelo de 31B parametros en hardware de consumo mediante decodificacion especulativa: en lugar de generar un token por paso, el borrador propone bloques de 8 tokens que el modelo objetivo verifica en paralelo. Su relevancia actual radica en que permite reducir la latencia de generacion de un modelo grande sin necesidad de GPUs de centro de datos, siempre que haya memoria suficiente para mantener el modelo objetivo y el borrador.

El repositorio ocupa 17,1 GB y los metadatos del Hub indican 2.851.080.192 parametros de pesos completos, lo que corresponde al borrador mas los tensores auxiliares del puente de codigos, no al modelo objetivo de 31B. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal GQA por bloques paralelos con causalidad adyacente (draft model de decodificacion especulativa) |
| Parametros totales | 2.851.080.192 (metadatos del Hub; incluye borrador y tensores auxiliares) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizacion MLX no documentada en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en libreria mlx; checkpoint compatible con el contrato Tencent DSpine (`dspine_mlx` / `sglang_dspine`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo del tipo "block-parallel" con causalidad adyacente. La columna vertebral del borrador consta de 5 capas causales GQA con dimension oculta H=5376, dimension intermedia I=21504, 32 cabezas de atencion, 16 cabezas de clave-valor y dimension de cabeza hd=256. El borrador toma caracteristicas intermedias del modelo objetivo en las capas con identificadores 0, 16, 28, 46 y 58, y las conecta mediante un puente de codigos con `code_size=1024`, `rank=512`, `head_topk=16` y `block_size=8` (propone bloques de 8 tokens por paso).

El entrenamiento se realizo con un objetivo 100 % on-policy sobre autogeneracion con la plantilla de chat, seguido de destilacion en dos pasadas: una pasada 1 de entropia cruzada causal paralela y una pasada 2 de refinamiento con teacher forcing y ultima escritura exacta del emisor. El pipeline de destilacion y el runtime de inferencia Metal se publican en el repositorio `zouyee/dmlx`, y la arquitectura DSpine se describe en el articulo arXiv:2609.36173.

## Capacidades

- No es un modelo de proposito general: su unica funcion es proponer tokens candidatos para acelerar la decodificacion especulativa de `google/gemma-4-31B-it`.
- Generacion de borradores por bloques de 8 tokens con verificacion paralela en el modelo objetivo.
- Compatible con `dmlx` en Metal nativo para Apple Silicon (`is_dspine=1`).
- Compatible con el contrato de checkpoint de Tencent DSpine (`dspine_mlx` / `sglang_dspine`).
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento propio del borrador; estas dependen del modelo objetivo.
- Las capacidades multilingues no estan documentadas en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia local en Mac con Apple Silicon: desplegar `google/gemma-4-31B-it` con el runtime `dmlx` y cargar este borrador para reducir la latencia por token mediante verificacion de bloques de 8 tokens.
- Servicio de chat de baja latencia sobre hardware de sobremesa: el borrador permite generar varios tokens por paso siempre que la memoria unificada sea capaz de alojar el modelo de 31B cuantizado y el borrador.
- Integracion en pipelines SGLang con `sglang_dspine`: usar el checkpoint bajo el contrato Tencent DSpine para servir el modelo objetivo con decodificacion especulativa en entornos con GPUs de menor capacidad de computo.
- Evaluacion comparativa de decodificacion especulativa: usar el borrador como referencia reproducible del metodo DSpine frente a borradores autoregresivos convencionales.
- Prototipado de asistentes de codigo en portatiles: el modelo objetivo de 31B se encarga de la generacion, mientras el borrador amortiza el coste por token en respuestas largas de codigo.
- Ajuste fino de la capa de servicio: analizar el impacto de distintos valores de bloque y top-k del puente de codigos en el throughput del runtime Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: no se dispone de cifras de cuantizacion oficiales del borrador. Se estima que el borrador en bf16 requiere aproximadamente 5,7 GB (2.851 millones de parametros), valor calculado, no publicado.
- El modelo objetivo `google/gemma-4-31B-it` es el consumo dominante: en bf16 rondaria los 62 GB, por lo que en Apple Silicon se necesita un equipo con memoria unificada alta salvo cuantizacion del objetivo (no documentada aqui).
- GPU recomendadas: no disponible para el modelo objetivo. El runtime `dmlx` esta dirigido a Apple Silicon (Metal); la compatibilidad con A100, H100 o RTX 4090 no esta documentada.
- Hardware de consumidor: en Mac con memoria unificada es donde tiene sentido el despliegue; en GPUs de consumidor no se documenta el uso de este checkpoint.
- Opciones de despliegue: `dmlx` (Metal nativo, `is_dspine=1`), `dspine_mlx` y `sglang_dspine`. No se documenta soporte de llama.cpp, Ollama, vLLM o TGI para este checkpoint.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion del borrador frente al modelo objetivo, que no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zouyee/gemma-4-31B-it-DSpine | Borrador especulativo por bloques | 2.851M (105M en metadatos; ver nota) | No disponible | Apache 2.0 | Hugging Face (mlx, 69 descargas) |
| EAGLE-3 style draft models (referencia generica) | Borrador especulativo autoregresivo/feature-based | Tipicamente 1-2% del objetivo | Heredado del objetivo | Variable | Repositorios EAGLE |
| Tencent DSpine checkpoints | Borrador DSpine original | No disponible | No disponible | No disponible | Contrato `dspine_mlx` / `sglang_dspine` |
| google/gemma-4-31B-it (modelo objetivo) | LLM de proposito general | 31B | No disponible | Gemma license | Hugging Face |

No se dispone de resultados comparativos de tasa de aceptacion ni de latencia frente a alternativas.

## Limitaciones y advertencias

- No es un modelo usable de forma autonoma: sin cargar el modelo objetivo `google/gemma-4-31B-it`, el borrador no puede generar respuestas completas.
- La etiqueta de Hugging Face incluye `qwen3`, lo que resulta incoherente con el modelo base declarado `google/gemma-4-31B-it`; conviene verificar los metadatos antes de adoptarlo.
- La longitud de contexto del borrador no esta documentada, por lo que el limite real depende del runtime y del modelo objetivo.
- La calidad de la aceleracion depende de la tasa de aceptacion; no se publican medidas de ganancia de throughput.
- La licencia Apache 2.0 corresponde al checkpoint del borrador, pero el uso del modelo objetivo `google/gemma-4-31B-it` queda sujeto a la licencia de Gemma, que implica condiciones de uso adicionales.
- El repositorio tiene 0 likes y 69 descargas, con fecha de creacion reciente; no hay validacion externa publicada.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo; no se documenta ningun analisis especifico del borrador.
- Las cuantizaciones de MLX no estan documentadas en la model card, asi que la memoria exacta para Apple Silicon debe medirse en cada caso.

## Enlaces

- [Hugging Face: zouyee/gemma-4-31B-it-DSpine](https://huggingface.co/zouyee/gemma-4-31B-it-DSpine)
- [Repositorio dmlx (pipeline de destilacion y runtime Metal)](https://github.com/zouyee/dmlx)
- [Articulo DSpine (arXiv:2609.36173)](https://arxiv.org/abs/2609.36173)
- [Modelo base: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
