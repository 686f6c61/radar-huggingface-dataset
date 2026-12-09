# ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-AutoRound es una cuantizacion de 4 bits (W4A16) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una version del Qwen4-35B-A3B de Alibaba Qwen a la que se le han eliminado los mecanismos de rechazo mediante ablacion direccional. El trabajo de cuantizacion lo firma el usuario ultimaterex y utiliza AutoRound de Intel con formato compressed-tensors, pensado para servir el modelo con vLLM sobre una unica GPU de 24 GB.

El modelo es un transformer de tipo mezcla de expertos (MoE) con etiqueta `qwen4_moe`. La model card declara una arquitectura de 35B de parametros totales con 3B activos (el sufijo A3B), aunque el recuento real de tensores en safetensors arroja 6.440.814.743 parametros, un dato que no cuadra con la denominacion comercial y que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 42,9 GB.

La relevancia de esta ficha es doble: por un lado ilustra el flujo de cuantizacion AutoRound W4A16 con decodificacion especulativa mediante capas MTP (multi-token prediction) para exprimir tarjetas consumer; por otro, es un ejemplo de modelo "abliterated" sin rechazos, con las implicaciones eticas y de seguridad que ello conlleva. La licencia es Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con capas MTP para decodificacion especulativa |
| Parametros totales | 35B declarados (3B activos); 6.440.814.743 segun safetensors |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 128K tokens (hasta 172K de KV pool en 1x RTX 3090 con KV fp8) |
| Tipos de cuantizacion | W4A16 g128 simetrico (AutoRound, 200 iteraciones), expertos enrutados INT4 g32 con escalas recortadas por MSE, resto BF16; tabla n-gram FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 35B de parametros totales y 3B activos por token. Sobre ese base, OpenUncensored aplico una edicion de rango 2, `W' = W - 1.5 * B B^T W`, sobre los escritores residuales de las capas 8 a 33 (78 tensores), partiendo de la release BF16 de Qwen. Segun la model card, el resultado coincide con los pesos publicados por OpenUncensored (585 tensores identicos y los editados dentro de 1 ulp de bf16).

La cuantizacion se realizo con AutoRound W4A16 g128 simetrico, 200 iteraciones y calibracion de 128 x 2048 muestras. Los pesos MTP se re-cuantizaron por separado (expertos enrutados INT4 g32 con escalas recortadas por MSE, el resto en BF16) a partir de los pesos MTP actualizados de Qwen de diciembre de 2026. Finalmente se injerto la tabla n-gram FP8 copiada sin cambios de Qwen/Qwen4-35B-A3B-FP8. No se documentan detalles sobre el dataset de preentrenamiento ni sobre fases de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del Qwen4-35B-A3B base.
- Generacion de codigo y matematicas, con mejora medida de throughput al activar `MTP_N=3` (aproximadamente +27 % en codigo y +20 % en matematicas frente a la capa MTP antigua).
- Decodificacion especulativa mediante capas MTP integradas, con hasta 3 tokens de borrador por paso.
- Ventana de contexto larga: recuperacion tipo needle a ~97K tokens con 5/5 aciertos.
- Capacidad de seguir instrucciones sin rechazos: responde a peticiones daninas (3 rechazos de 100 prompts en el conjunto de evaluacion).
- Servido como API compatible con OpenAI a traves de vLLM (`:8017`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona evaluaciones con "thinking off", pero no detalla el modo.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion direccional comparando tasas de rechazo (97 frente a 3 sobre 100 prompts) y perplejidad (3,508 frente a 3,478) con la version censurada, en un entorno controlado.
- Despliegue en una unica RTX 3090: con KV en fp8 y `launch.sh` se obtiene una API OpenAI en el puerto 8017 con 128K de contexto, adecuada para prototipos y demos que no requieren hardware de centro de datos.
- Generacion de codigo asistida en local: el modelo rinde especialmente con `MTP_N=3` (+27 % en codigo), por lo que encaja en asistentes de programacion autoalojados donde la latencia importa.
- Procesamiento de documentos largos: la ventana de 128K y la recuperacion verificada a ~97K tokens permiten resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Evaluacion de cuantizacion AutoRound: sirve como referencia practica para medir el impacto de W4A16 g128 con calibracion de 128 x 2048 frente al modelo BF16 original.
- Investigacion sobre decodificacion especulativa: la capa MTP re-cuantizada permite medir el compromiso entre velocidad (+30 % en codigo y matematicas, -12 % en prosa con `MTP_N=3`) y tamano del pool KV (155K frente a 172K).
- Experimentacion con contenido sin filtros en entornos cerrados: util para estudiar el comportamiento del modelo ante peticiones sensibles, siempre con supervision y sin exposicion a terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor en 1x RTX 3090, comparando con la version censurada W4A16 AutoRound:

| Metrica | Censored W4A16 AutoRound | Este modelo |
|---|---|---|
| Rechazos (100 prompts daninos, thinking off) | 97 | 3 |
| Perplejidad (docs de 32K tokens + codigo, KV FP8) | 3,508 | 3,478 |
| Needle a ~97K tokens | 5/5 | 5/5 |
| Pool KV con `KV=fp8 ./launch.sh` | 172K tokens | 172K tokens |
| Decodificacion con `KV=fp8` (MTP) | ~190 tok/s | ~194 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: cabe en una unica GPU de 24 GB (RTX 3090) con KV en fp8 y contexto de 128K; el pool KV alcanza 172K tokens.
- GPU recomendadas: RTX 3090 (medido), Ampere o superior en general; se desconoce el rendimiento en A100, H100 o RTX 4090.
- Consumer GPU: si, en tarjetas de 24 GB o mas con arquitectura Ampere o posterior.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y Docker con runtime NVIDIA; el autor proporciona `launch.sh` con opciones `KV=default|bf16max|fp8`, `OFFLOAD_GIB=8` y `MTP_N=3`.
- Latencia y throughput: ~194 tok/s en decodificacion con MTP y KV fp8 en una RTX 3090; con `MTP_N=3` se observa +30 % en codigo y matematicas y -12 % en prosa respecto a `MTP_N=1`.
- RAM del sistema: la opcion `OFFLOAD_GIB=8` sugiere que parte de los pesos puede residir en RAM de host, aunque el autor no detalla el consumo total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound | 35B (3B activos) | 128K | W4A16 AutoRound | Apache 2.0 | Sin rechazos; 24 GB GPU |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35B (3B activos) | 128K | W4A16 AutoRound | Apache 2.0 | Version censurada; misma receta |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | no disponible | FP8 | Apache 2.0 | Release oficial en FP8 |

## Limitaciones y advertencias

- El modelo no rechaza peticiones: responde a solicitudes daninas (3 rechazos de 100 en la evaluacion). El autor advierte explicitamente que el filtrado corre a cargo de quien lo despliegue.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo modelo generativo, puede producir contenido falso con aparente seguridad.
- Discrepancia de parametros: la model card declara 35B totales y 3B activos, pero safetensors suma 6.440.814.743 parametros; conviene validar el recuento real antes de dimensionar el despliegue.
- Idiomas soportados no documentados: no hay garantia de calidad fuera de los idiomas del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el desplegador.
- Dependencia de vLLM y de la imagen `vllm/vllm-openai:qwen4`: no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Hardware limitado a Ampere o superior: no funciona en tarjetas mas antiguas.
- Sin datos de benchmarks estandar: no se puede comparar de forma objetiva con otros modelos en tareas como MMLU o HumanEval.
- El autor no documenta sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-Uncensored-W4A16-AutoRound
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Version censurada con la misma receta: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Release oficial FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Intel AutoRound: no disponible en la informacion proporcionada.
