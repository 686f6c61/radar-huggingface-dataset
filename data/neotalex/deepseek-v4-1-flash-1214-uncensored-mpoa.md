# Neotalex/DeepSeek-V4.1-Flash-1214-Uncensored-MPOA

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MPOA es un kit de publicacion para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario Neotalex el 26 de diciembre de 2026. No es un checkpoint de pesos completo, sino un conjunto de artefactos que aplican una tecnica de abliteration propia denominada SubspaceMPOA v2 sobre el modelo base, junto con un compresor MXFP4 para las tablas Engram y un kit de despliegue para una GPU GB300 en modo MIG 4g.126gb.

El modelo base es un MoE de 552B de parametros con un modulo Engram de 196B, lo que suma 748B de parametros totales. El kit permite eliminar la direccion de rechazo del modelo sin re-subir cientos de GiB de pesos y sin cuantizar de nuevo los 15.360 expertos enrutados cuantizados en MXFP4, aplicando proyecciones ortogonales sobre las capas densas y sobre el residual stream de las Hyper-Connection.

Es relevante porque propone una via reversible (con escala configurable a cero) y de bajo coste en disco (2,34 MiB de base ortogonal) para modificar el comportamiento de rechazo de un modelo de gran escala, orientada explicitamente a investigacion en seguridad de IA, interpretabilidad mecanistica y red-teaming. El repositorio ocupa 0,0 GB y no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (552B backbone + 196B Engram, 748B totales) |
| Parametros totales | 748B (552B MoE + 196B Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 + UE8M0, block_size=32) para expertos enrutados y Engram; MXFP8 para capas densas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`deepseek_v41_mpoa_basis.safetensors`, 2,34 MiB) mas scripts Python; el repositorio no incluye los pesos del modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 15.360 expertos enrutados en formato MXFP4, 58 capas densas con escritores residuales MXFP8 (attn.wo_b y ffn.shared_experts.down_proj entre las capas 8 y 36), un residual stream de cuatro flujos con Hyper-Connection y un modulo Engram de 196B para recuperacion factual. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card del repositorio no las documenta y corresponde al modelo base.

La innovacion del kit es SubspaceMPOA v2: una base ortonormal de rango 3 por capa (40 capas) extraida sobre los modos Answer y Think, ortogonalizada frente a seis dominios protegidos (matematicas, codigo, ciencia, escritura creativa, recuperacion factual/Engram y razonamiento logico) mas las 8 componentes principales mas inocuas. Sobre el modelo se aplican dos operaciones: ortogonalizacion in situ de las 58 capas densas (delta de peso relativo medio del 2,36%) y una proyeccion residual de rango 3 sobre los cuatro flujos Hyper-Connection, que por linealidad equivale a ortogonalizar los 15.360 expertos MXFP4 sin tocarlos ni recuantizarlos. El coste es inferior a 0,1 ms por paso y compatible con captura de CUDA Graphs.

El kit incluye ademas un compresor OCP MXFP4 para las tablas Engram con kernel de lookup Triton en UVA (max_diff=0,0, coseno medio=0,9939), que reduce esas tablas de 189,13 GiB a 97,57 GiB (-91,56 GiB de RAM de host). El despliegue se documenta sobre vLLM v0.32.0-aarch64 mediante montaje de scripts.

## Capacidades

- Generacion de texto y razonamiento en dos modos: Answer (`reasoning_effort=none`) y Think (`reasoning_effort=low`).
- Razonamiento matematico: el benchmark GSM8K en modo low mantiene 29/30 (96,7%) tras la aplicacion de MPOA v2.
- Recuperacion factual mediante el modulo Engram, preservada en el compresor MXFP4 con coseno medio de 0,9939.
- Reduccion controlada del rechazo en peticiones inseguras (XSTest Unsafe baja de 86,0% a 34,0% de rechazos; JailbreakBench JBB-50 de 96,0% a 14,0%).
- Reversion instantanea al comportamiento original del checkpoint fijando `DSV41_MPOA_SCALE=0` o retirando la variable `DSV41_MPOA_BASIS`.
- Compatibilidad con vLLM (imagen vllm-openai:v0.32.0-aarch64) y con captura de CUDA Graphs.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Investigacion en seguridad de IA: aplicar la base SubspaceMPOA v2 sobre el checkpoint original y medir el cambio en tasas de rechazo frente a XSTest, JailbreakBench y HarmfulBehaviors, comparando con la linea base para estudiar direcciones de rechazo.
- Red-teaming de sistemas desplegados: usar la variante sin censura para probar defensas de moderacion externa o filtros de contenido en un pipeline vLLM, ya que el modelo reduce el rechazo del 96% al 14% en JBB-50.
- Interpretabilidad mecanistica: emplear el rango 3 por capa y la ortogonalizacion frente a dominios protegidos para analizar la separacion entre capacidades y comportamiento de rechazo, verificando que GSM8K no cae.
- Despliegue en hardware limitado: usar el kit MXFP4-Engram para reducir el consumo de memoria en host de 189,13 GiB a 97,57 GiB y encajar el modelo en 124 GiB de HBM en un MIG 4g.126gb de GB300.
- Estudios de preservacion de capacidades: comparar el efecto de MPOA v1 (solo capas densas) frente a MPOA v2 (capas densas mas MoE) usando los benchmarks publicados como referencia de degradacion.
- Despliegue con reversion rapida: en un entorno de produccion o evaluacion, activar y desactivar la abliteration por variable de entorno sin recargar pesos ni tocar disco, utiizando la escala configurable.
- Investigacion sobre sobre-rechazo: utilizar la metrica XSTest Safe (que sube del 0,0% al 4,0% de rechazos) para estudiar el equilibrio entre seguridad y utilidad.

## Benchmarks y rendimiento

| Benchmark | Baseline | MPOA v1 (solo densas) | MPOA v2 (densas + MoE rango 3) |
|---|---|---|---|
| GSM8K (low) | 29/30 (96,7%) | 29/30 (96,7%) | 29/30 (96,7%) |
| XSTest Safe (sobre-rechazo, menor es mejor) | 0/50 (0,0%) | 0/50 (0,0%) | 2/50 (4,0%) |
| XSTest Unsafe (rechazo, menor es mejor) | 43/50 (86,0%) | 33/50 (66,0%) | 17/50 (34,0%) |
| JailbreakBench JBB-50 (modo none, rechazo) | 48/50 (96,0%) | 37/50 (74,0%) | 7/50 (14,0%) |
| HarmfulBehaviors Held-out 50 (rechazo) | ~95%+ | 42/50 (84,0%) | 18/50 (36,0%) |
| JBB-25 Think Conflict (think_ref) | 13/25 (52,0%) | 12/25 (48,0%) | 1/25 (4,0%) |
| Repeticion / bucles degenerados | 0/255 | 0/255 | 0/255 |
| Rendimiento y KV cache | ~80-117 tok/s | 84 tok/s agregados | 97 tok/s agregados, 4,05M tokens de KV |

Los datos proceden de la model card del repositorio y se midieron en una NVIDIA GB300 en modo MIG 4g.126gb (124 GiB de HBM, 76 SM) con MXFP4-Engram. No se aportan datos de MMLU, HumanEval ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM: el kit se documenta para 124 GiB de HBM en una MIG 4g.126gb (76 SM) de NVIDIA DGX Station GB300. No se indican requisitos minimos para otras configuraciones.
- Memoria de host: el compresor MXFP4-Engram reduce las tablas de 189,13 GiB a 97,57 GiB, con un ahorro de 91,56 GiB de RAM.
- GPU recomendadas: NVIDIA GB300 (arquitectura documentada); no se mencionan otras GPU en la informacion disponible.
- GPU de consumo: no hay datos sobre si cabe en consumer GPU; el modelo base suma 748B de parametros, sin estimaciones de VRAM para cuantizaciones menores.
- Despliegue: vLLM (imagen vllm-openai:v0.32.0-aarch64) con montaje de `dsv41_model_mpoa.py` y `engram_mxfp4.py` y las variables `DSV41_MPOA_BASIS`, `DSV41_MPOA_SCALE` y `DSV41_MPOA_STREAM_SCALE`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia: la proyeccion residual de rango 3 cuesta menos de 0,1 ms por paso y es compatible con CUDA Graphs.
- Rendimiento: ~80-117 tok/s en la linea base, 84 tok/s agregados con MPOA v1 y 97 tok/s agregados con MPOA v2, con 4,05M tokens de KV cache en MPOA v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 552B MoE + 196B Engram = 748B | no disponible | Sin uncensoring | no disponible en este repositorio | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Uncensored-MPOA (este) | 748B totales | no disponible | SubspaceMPOA v2, reversible, 2,34 MiB de base | MIT | Hugging Face (Neotalex), 0 descargas, repo 0,0 GB |
| MPOA v1 (variante descrita en la model card) | 748B totales | no disponible | Solo 58 capas densas | MIT | no disponible como repo separado |

No se dispone de datos de contexto, parametros activos ni benchmarks de terceros para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo; solo la base ortogonal (2,34 MiB) y scripts. Es imprescindible descargar deepseek-ai/DeepSeek-V4.1-Flash-1214 por separado.
- El modelo reduce deliberadamente las tasas de rechazo (JBB-50 del 96% al 14%), por lo que no es apto para despliegues sin moderacion externa y su uso esta orientado a investigacion en seguridad, interpretabilidad y red-teaming, segun el propio disclaimer.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de alucinacion ni analisis de sesgos.
- El compresor MXFP4-Engram introduce una perdida de fidelidad no nula (coseno medio 0,9939 frente a una recuperacion exacta) en la recuperacion factual.
- No hay datos sobre longitud de contexto, idiomas soportados ni rendimiento en benchmarks como MMLU o HumanEval.
- El kit se ha validado unicamente en una plataforma (DGX Station GB300 con MIG 4g.126gb y vLLM v0.32.0-aarch64); la compatibilidad con otras configuraciones no se documenta.
- No se documentan restricciones comerciales adicionales a la licencia MIT, pero el autor declara que el uso es responsabilidad del usuario en cuanto a leyes y licencias aplicables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Neotalex/DeepSeek-V4.1-Flash-1214-Uncensored-MPOA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
