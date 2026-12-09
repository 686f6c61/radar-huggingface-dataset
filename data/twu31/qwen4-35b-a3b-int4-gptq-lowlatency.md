# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantizacion INT4 de tipo GPTQ del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Twu31. El objetivo declarado es servir texto con baja latencia en vLLM y SGLang sobre una unica GPU RTX 6000 Ada de 48 GB, manteniendo el checkpoint en unos 44,66 GB. El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura Qwen4, que combina atencion dispersa Qwen Sparse Attention con capas Gated DeltaNet y una tabla n-gram en FP8.

La relevancia de esta ficha radica en que no es una cuantizacion generica: el autor aplica esquemas distintos por tipo de tensor (GPTQ group-128 para expertos compartidos y proyecciones de atencion, RTN group-32 para expertos enrutados, INT8 group-128 para la cabeza de salida, BF16 para las 30 proyecciones de salida de Gated DeltaNet y FP8 para la tabla n-gram). Ademas, publica mediciones de latencia por token y comparativas frente a otra build INT4 de la comunidad (Tech2wild), lo que permite evaluar el compromiso entre velocidad y fidelidad respecto a los pesos oficiales en FP8.

El checkpoint se distribuye bajo licencia Apache 2.0, soporta ingles y chino, y esta pensado para generacion de texto con decodificacion especulativa opcional (MTP-3) para turnos largos. Los parametros totales reportados en safetensors son 57.331.821.203, superiores a los 35B que sugiere el nombre, lo que refleja la contabilidad de pesos del modelo MoE completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen4 con Qwen Sparse Attention, Gated DeltaNet y tabla n-gram (engram) |
| Parametros totales | 57.331.821.203 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 4.608 tokens en el perfil de servidor documentado (max-model-len) |
| Tipos de cuantizacion | GPTQ INT4 group-128 (expertos compartidos, Q/K/V/O de atencion dispersa, QKV/Z de Gated DeltaNet); RTN INT4 group-32 (expertos enrutados); INT8 group-128 (lm_head); BF16 (30 proyecciones de salida de Gated DeltaNet); FP8 (tabla n-gram) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con Marlin, vLLM y SGLang) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE que integra atencion dispersa propietaria de Qwen (Qwen Sparse Attention) en las proyecciones Q/K/V/O, capas Gated DeltaNet con proyecciones QKV/Z y una tabla n-gram (engram) en FP8 que actua como mecanismo auxiliar de prediccion. Esta combinacion hibrida de atencion y componentes recurrentes/lineales busca reducir el coste computacional en contextos largos manteniendo capacidad de modelado. El checkpoint cuantizado conserva las 30 proyecciones de salida de Gated DeltaNet en BF16 para preservar estabilidad numerica, mientras que el resto de componentes se comprime a INT4 o INT8.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card del checkpoint cuantizado no documenta el proceso de entrenamiento original, solo el esquema de cuantizacion. Como innovacion tecnica destacable, el autor publica una revision opcional `g32-l38-qad` con cuantizacion consciente de cuantizacion (QAD) validada en Marlin, que mejora la NLL objetivo de 2,3061 a 2,2879 nats/token en una evaluacion emparejada de 8.315 posiciones, con un cambio de Top-1 de +0,23 puntos porcentuales (intervalo del 95%: -0,28 a +0,75). Tambien se ofrece decodificacion especulativa MTP-3 con un drafter de Qwen del 7 de diciembre.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones en ingles y chino.
- Razonamiento de un solo turno y multi-turno con contexto de hasta 4.608 tokens en el perfil documentado.
- Modo thinking opcional controlable mediante `chat_template_kwargs` (`enable_thinking`), con etiquetas think en la plantilla de chat.
- Generacion con decodificacion especulativa MTP-3 opcional en vLLM para acelerar turnos largos.
- Servicio compatible con la API OpenAI de chat completions a traves de vLLM y SGLang.
- Soporte de cuantizacion mixta por tipo de tensor, lo que permite mantener precision en componentes sensibles (salida de Gated DeltaNet en BF16).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Servicio de chat interactivo de baja latencia: con 5,92-6,09 ms por token de salida en vLLM sobre una RTX 6000 Ada, el checkpoint es adecuado para asistentes conversacionales donde el tiempo hasta el primer token y el ritmo de generacion son criticos, usando `max-num-seqs 1` y contexto de 4.608 tokens.
- Despliegue en una unica GPU de 48 GB: al ocupar 44,66 GB, permite servir el modelo en una RTX 6000 Ada sin necesidad de tensor parallelism, lo que simplifica la infraestructura y reduce costes frente a configuraciones multi-GPU.
- Generacion de respuestas largas con MTP-3: para turnos de hasta 256 tokens, la decodificacion especulativa reduce la mediana de tiempo por turno entre un 33,6% y un 35,7% en vLLM, adecuado para resumenes, redaccion asistida o generacion de informes.
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las mediciones de acuerdo Top-1 frente a Qwen FP8 (86,86% en el conjunto de desarrollo de dialogo corto) y comparar variantes `g128-original`, `g32-l38-qad` y `main` para estudiar el impacto de la cuantizacion en fidelidad.
- Backend de texto para aplicaciones en chino e ingles: al soportar ambos idiomas y exponer una API compatible con OpenAI, se integra en pipelines existentes de atencion al cliente o procesamiento documental bilingue.
- Prototipado en SGLang: con la build fijada del Qwen4 Cookbook (`b69214f35e86050e9e7663fefb0836c2b630b323`), el checkpoint sirve como banco de pruebas para medir latencia de turno completa (19,2-26,1% menos tiempo que la build de Tech2wild) antes de pasar a produccion.
- Investigacion sobre decodificacion especulativa: la publicacion de pesos MTP-3 y configuracion permite estudiar el equilibrio entre latencia P95 de primer token (que sube de 59,8 a 65,2 ms) y latencia de turno completo (que baja de 610,1 a 494,3 ms en chats de hasta 96 tokens).

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia y fidelidad del autor, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible para esas tareas.

| Metrica | Resultado | Entorno |
|---|---|---|
| Latencia por token de salida (vLLM, MTP desactivado) | 5,92-6,09 ms/token | RTX 6000 Ada 48 GB, batch 1, replay calentado |
| Tiempo de turno completo vs. build INT4 de Tech2wild (vLLM) | 21,4-28,0% menos | Tests emparejados |
| Tiempo de turno completo vs. build INT4 de Tech2wild (SGLang) | 19,2-26,1% menos | Tests emparejados |
| Reduccion de mediana en turnos de 256 tokens (MTP-3, vLLM) | 33,6-35,7% | Dos ejecuciones HTTP en vLLM |
| P95 de turno completo, chat corto de 96 tokens (MTP-3) | 610,1 ms -> 494,3 ms | vLLM |
| P95 de primer token, chat corto de 96 tokens (MTP-3) | 59,8 ms -> 65,2 ms | vLLM |
| Acuerdo Top-1 con Qwen FP8 oficial (desarrollo de dialogo corto, 624 posiciones) | 86,86% (default G32/W8Head) | Replay offline PyTorch eager |
| NLL objetivo, revision g32-l38-qad vs. default | 2,2879 vs. 2,3061 nats/token | Evaluacion emparejada de 8.315 posiciones en vLLM |
| Cambio Top-1, revision g32-l38-qad | +0,23 pp (IC 95%: -0,28 a +0,75) | Misma evaluacion |

## Requisitos de hardware

- VRAM estimada: 44,66 GB de pesos en INT4/INT8/BF16/FP8 mixtos; el perfil documentado usa `--gpu-memory-utilization 0.95` sobre 48 GB, por lo que no cabe en GPUs de 24 GB ni de 40 GB.
- GPU recomendada: NVIDIA RTX 6000 Ada 48 GB (unica GPU validada en la model card). No se documentan pruebas en A100 80 GB, H100 ni RTX 4090.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni RTX 3090 (24 GB) segun el tamano del checkpoint.
- Opciones de despliegue: vLLM (version fijada `0.35.0rc1.dev354+g8a2b2f0de`, torch 2.14.0+cu132, transformers 5.25.1, compressed-tensors 0.20.1) y SGLang (build del Qwen4 Cookbook `b69214f35e86050e9e7663fefb0836c2b630b323`); la rueda SGLang 1.0.0 de PyPI rechazo `qwen4_moe` en las pruebas del autor.
- Backend Intel XPU: el cargador WNA16 actual no soporta el `lm_head` INT8 group-128 de `main` y `g32-l38-qad`.
- Latencia y throughput: 5,92-6,09 ms por token de salida con batch 1 en vLLM; el perfil limita `max-num-seqs 1` y `max-num-batched-tokens 4096`, por lo que no esta orientado a alto throughput concurrente.
- Requisitos de software: Linux x86-64, Python 3.12, `uv`, driver NVIDIA compatible con CUDA 13.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency | 57,33B totales | 4.608 tokens (perfil documentado) | GPTQ INT4 + RTN INT4 + INT8 + BF16 + FP8 mixtos | Apache 2.0 | Hugging Face, 675 descargas |
| Tech2wild (build INT4 solo expertos, citada en la model card) | no disponible | no disponible | INT4 solo en expertos | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (modelo base oficial, FP8) | 35B-A3B segun nombre | no disponible | FP8 oficial | Apache 2.0 | Hugging Face (referencia de fidelidad) |

La comparativa se limita a las variantes citadas en la informacion proporcionada. No se dispone de datos de benchmarks academicos ni de otros modelos de la misma categoria para una comparacion mas amplia.

## Limitaciones y advertencias

- El acuerdo Top-1 con los pesos oficiales en FP8 es del 86,86% en el conjunto de desarrollo de dialogo corto, y el autor indica que es 3,30 puntos porcentuales inferior al de la build de Tech2wild en el fixture de fidelidad separado; esto implica degradacion medible frente al modelo sin cuantizar.
- El contexto documentado es de solo 4.608 tokens en el perfil de servidor; no se confirma soporte de ventanas mayores en esta configuracion.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano ni de otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio; asumir su ausencia en produccion.
- El perfil esta optimizado para batch 1 (`max-num-seqs 1`), por lo que el throughput concurrente es bajo y no es adecuado para servir a muchos usuarios simultaneos sin reconfiguracion.
- La revision `g32-l38-qad` mejora la NLL pero el cambio de Top-1 no es estadisticamente concluyente (IC 95% cruza cero).
- El backend Intel XPU no es compatible con el `lm_head` INT8 de las revisiones `main` y `g32-l38-qad`.
- La rueda SGLang 1.0.0 de PyPI fallo con `qwen4_moe`; es necesario usar la build fijada del cookbook.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible; la cuantizacion INT4 puede incrementarlo en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse contra la licencia del repositorio oficial de Qwen.
- El checkpoint depende de versiones muy concretas de vLLM, torch, transformers y compressed-tensors; actualizar estas dependencias puede romper la compatibilidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Revision `g128-original` (GPTQ G128 con cabeza BF16): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g128-original
- Revision `g32-l38-qad` (variante QAD validada en Marlin): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/g32-l38-qad
- Pesos y configuracion MTP-3: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/fb4ebc73fb4572d1a1791405dd50d29c43596c05
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Documentacion de instalacion de vLLM para revisiones especificas: https://docs.vllm.ai/en/latest/getting_started/installation/gpu/#install-specific-revisions
- Informe de compatibilidad Intel XPU en vLLM: https://github.com/vllm-project/vllm/pull/71939#issuecomment-7480856126
