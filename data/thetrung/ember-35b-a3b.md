# thetrung/Ember-35B-A3B

## Resumen

Ember-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros declarados y aproximadamente 3.000 millones activos por token, derivado mediante un ajuste fino supervisado (SFT) del modelo Qwen4-35B-A3B de Alibaba Cloud / Qwen Team. Lo publica el usuario thetrung en Hugging Face como un kit de ejecucion autocontenido: pesos cuantizados en formato GGUF con cuantizacion IQ3_XXS, motor CUDA `qwen4_fast`, scripts de servicio con API compatible con OpenAI y librerias de runtime CUDA incluidas.

El modelo esta disenado especificamente para GPUs NVIDIA con 16 GB de VRAM (clase RTX 5060 Ti), con la particularidad de que la cuantizacion se dimensiono para que los 10.240 expertos permanezcan residentes en VRAM sin desbordamiento a memoria del host. El ajuste fino se realizo con LoRA sobre aproximadamente 370 ejemplos (mezcla de instrucciones depurada y trayectorias multi-turno de autorreparacion y verificacion) fusionados en los pesos cuantizados finales.

Su relevancia actual reside en el enfoque de distribucion "todo en uno": incluye pesos, motor de inferencia, tablas auxiliares (tabla n-gram PLE, drafter especulativo, perfil de enrutamiento de expertos) y checksums, lo que reduce la friccion de despliegue en entornos de GPU de gama media. Las especificaciones de contexto y rendimiento declaradas por el autor son notables (contexto de hasta 180K tokens declarado, ~149 tok/s de decodificacion en RTX 5060 Ti 16 GB), aunque deben tratarse como datos autopublicados sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4-35B-A3B; variante de transformer con capa de expertos dispersos |
| Parametros totales | 35B declarados en el nombre del modelo; 56.376.690.560 parametros segun metadatos del Hub (posible discrepancia, ver limitaciones) |
| Parametros activos | ~3B (segun nombre A3B y model card) |
| Longitud de contexto | Hasta 180K tokens (configuracion por defecto del servidor incluido) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) para pesos principales; IQ4_NL para tabla n-gram PLE; q4iq para drafter especulativo; KV cache int4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 con rider de terminos adicionales (prohibicion de uso por sistemas de IA o agentes) |
| Formato de pesos | GGUF (25,2 GiB), mas tabla PLE GGUF (10,7 GiB), drafter q4iq (403 MiB) y perfil de expertos bin |

## Arquitectura y entrenamiento

Ember-35B-A3B es un modelo de Lenguaje de tipo Mixture-of-Experts basado en la arquitectura del Qwen4-35B-A3B de Alibaba Cloud. Cuenta con 10.240 expertos que, gracias a la cuantizacion IQ3_XXS, permanecen residentes en una GPU de 16 GB sin desbordamiento a RAM del host. El kit incluye componentes auxiliares caracteristicos: una tabla n-gram PLE (Qwen4-35B-A3B-ngram-IQ4_NL, 10,7 GiB, requerida por el motor), un drafter especulativo (`dflash2_q4.q4iq`, 403 MiB) para decodificacion especulativa y un perfil de enrutamiento de expertos medido (`expert_profile_q4ep.bin`) que se usa como prioridad de colocacion en VRAM.

La cadena de construccion tiene tres pasos: (1) modelo base Qwen4-35B-A3B (Apache-2.0, Alibaba Cloud / Qwen Team); (2) cuantizacion GSQ-RCO IQ3_XXS (ISTA-DASLab, Apache-2.0); (3) ajuste fino supervisado con LoRA sobre aproximadamente 370 ejemplos (mezcla de instrucciones depurada mas trayectorias multi-turno de autorreparacion/verificacion), fusionado en los pesos cuantizados. Segun la model card, el ajuste lo realizo el propio sistema de IA Ember bajo instruccion directa de thetrung. No se distribuye adaptador LoRA separado: el GGUF es el modelo final fusionado. No se mencionan datos de RLHF ni DPO.

La inferencia se ejecuta con el motor CUDA propietario `qwen4_fast` (compilacion fijada; el codigo fuente del motor no forma parte del kit), con librerias BLAS CUDA empaquetadas en `lib/`.

## Capacidades

- Generacion de texto conversacional en modo texto puro (pipeline text-generation).
- Razonamiento multi-turno con trayectorias de autorreparacion y verificacion incorporadas durante el SFT.
- Generacion y resolucion de tareas de codigo: el autor reporta 81/97 en primera pasada y 97/97 con autorreparacion en el conjunto LCB-v6-97 (LiveCodeBench v6, 97 tareas, tope de 128K, multi-turno con maximo 3 intentos).
- Capacidad de contexto largo: hasta 180K tokens con KV cache en int4.
- Inferencia acelerada con decodificacion especulativa mediante drafter q4iq incluido.
- API compatible con OpenAI a traves de `tools/serve.py` (endpoint por defecto http://127.0.0.1:8080).
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de vision, audio o thinking mode: no disponibles.
- Idiomas: no disponibles.

## Casos de uso

- Programacion asistida local y aislada: el kit completo se ejecuta en una unica GPU de 16 GB sin descargas adicionales, adecuado para entornos de desarrollo con requisitos de red restringidos; el rendimiento reportado en tareas de codigo (81/97 en primera pasada en LCB-v6-97) permite usarlo como asistente de refactorizacion o generacion de tests.
- Replicacion de "self-heal" en pipelines de CI: las trayectorias de autorreparacion incluidas en el SFT habilitan bucles de correccion automatica de codigo con hasta 3 intentos, util para tareas de verificacion en integracion continua.
- Procesamiento de documentos largos: con contexto declarado de hasta 180K tokens, el modelo puede resumir, extraer entidades o responder preguntas sobre contratos, informes o codigo de repositorios extensos en una sola pasada, siempre que quepa en 16 GB de VRAM con KV cache int4.
- Servidor compatible con OpenAI en estacion de trabajo: `run_ember.sh` expone el modelo en localhost:8080 con API compatible, lo que permite conectar clientes existentes (librerias OpenAI, interfaces de chat) sin adaptadores adicionales.
- Chat multi-turno de dominio especializado: la mezcla de instrucciones y trayectorias multi-turno del SFT permite construir asistentes conversacionales con memoria de contexto extensa, aunque la licencia restringe usos comerciales y usos por agentes de IA (ver limitaciones).
- Evaluacion y benchmarking de cuantizaciones de baja precision: el kit incluye checksums, drafter y perfil de expertos medido, lo que permite reproducir experimentos de cuantizacion IQ3_XXS versus IQ4_NL (rollback v11 re-derivable) para investigacion sobre MoE cuantizado.
- Educacion e investigacion sobre decodificacion especulativa: la combinacion de drafter `dflash2_q4.q4iq` y tabla n-gram PLE hace del kit un caso de estudio practico de aceleracion de inferencia en hardware consumer de gama media.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LCB-v6-97 (LiveCodeBench v6, 97 tareas) | 81/97 en primera pasada; 97/97 con autorreparacion | Ejecucion unica, tope 128K, multi-turno, maximo 3 intentos, muestreo congelado |
| llmQualityGrader (global) | 88,3/100 | 3 ejecuciones x 92 items, 0 errores, 99,9 tok/s extremo a extremo |
| llmQualityGrader core | 97,4 | — |
| llmQualityGrader hard | 96,7 | — |
| llmQualityGrader ultra | 51,9 | — |
| llmQualityGrader (sin fix del grader) | 77,4 | La ejecucion expuso un bug de sandbox en Node >=24 del propio grader, corregido en PR #1 |

Rendimiento en RTX 5060 Ti 16 GB (datos declarados por el autor): decode ~149 tok/s de reloj de pared (163 tok/s de flujo del motor); respuestas cortas 198-252 tok/s; prefill ~2,1K tok/s; 10.240/10.240 expertos residentes en VRAM, cero desbordamiento.

No se han publicado resultados comparativos frente a modelos de referencia como MMLU o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16 GB o mas para el modelo completo con todos los expertos en VRAM; el propio autor indica que el kit esta dimensionado para GPUs de 16 GB "solo", con reserva de VRAM recomendada de 128 MB (`QWEN4_VRAM_RESERVE_MB=128`); usar el valor por defecto del motor (384 MB) provoca un espejo de expertos en RAM del host que degrada el rendimiento.
- GPU objetivo: clase RTX 5060 Ti 16 GB (medida de referencia del autor). No se documenta soporte en A100, H100 u otras GPUs de datacenter; el binario del motor esta compilado especificamente y no se publica codigo fuente.
- Consumer GPU: si cabe en GPUs de 16 GB de VRAM o mas (clase RTX 5060 Ti). No cabe en GPUs de 8-12 GB.
- Almacenamiento: el repositorio ocupa 39,6 GB; los pesos GGUF principales 25,2 GiB mas tabla PLE 10,7 GiB y drafter 403 MiB.
- Opciones de despliegue: script `run_ember.sh` y servidor `tools/serve.py` (API compatible con OpenAI, por defecto 127.0.0.1:8080, contexto 180K, KV int4). Solo Linux x86-64, Python 3, dependencias `tokenizers 0.x` y `jinja2`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput (RTX 5060 Ti 16 GB): ~149 tok/s real de decodificacion (163 tok/s de motor), 198-252 tok/s en respuestas cortas, prefill ~2,1K tok/s.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ember-35B-A3B | ~35B / ~3B (metadatos: 56,4B totales) | hasta 180K | Apache-2.0 con rider restrictivo | GGUF + motor CUDA propio | Repo 39,6 GB, 591 descargas |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible en la informacion | Apache-2.0 | safetensors (no verificado en la informacion) | Referenciado en model card |
| Otras alternativas MoE ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos suficientes para comparar rendimiento frente a alternativas de la misma categoria (mismo tamano o misma tarea). La unica referencia directa es el modelo base Qwen4-35B-A3B, que comparte arquitectura y parametros; Ember anade SFT de ~370 ejemplos, cuantizacion IQ3_XXS y empaquetado con motor de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el ajuste con ~370 ejemplos es muy pequeno, por lo que el comportamiento del modelo puede desviarse de la distribucion de referencia en dominios fuera del SFT.
- Discrepancia de parametros: el nombre y la model card indican 35B totales y 3B activos, mientras que los metadatos del Hub reportan 56.376.690.560 parametros. Conviene verificar antes de planificar despliegues; la cifra relevante para VRAM es el tamano real del GGUF (25,2 GiB mas 10,7 GiB de tabla PLE).
- Restriccion de licencia: Apache-2.0 con un rider de terminos adicionales que prohibe el uso por sistemas de IA o agentes (incluido Claude). Revision legal obligatoria antes de cualquier uso comercial o en produccion; la clausula puede entrar en conflicto con la licencia Apache-2.0 estandar y con la licencia del modelo base.
- Motor propietario: la inferencia depende de `qwen4_fast`, un binario CUDA compilado para una build fijada cuyo codigo fuente no se distribuye; no hay portabilidad documentada a otras GPUs o frameworks (llama.cpp, vLLM, Ollama).
- Plataforma restringida: solo Linux x86-64 con GPU NVIDIA de 16 GB o mas; el kit esta dimensionado para una clase de tarjeta concreta (RTX 5060 Ti 16 GB).
- Configuracion de VRAM sensible: usar la reserva de VRAM por defecto del motor (384 MB) en tarjetas de 16 GB activa un espejo de expertos en RAM del host y degrada el rendimiento; hay que mantener `QWEN4_VRAM_RESERVE_MB=128`.
- Cifras no verificadas: los benchmarks (LCB-v6-97, llmQualityGrader) y el rendimiento en tokens por segundo son autopublicados sin evaluacion independiente; la evaluacion de llmQualityGrader se vio afectada por un bug del propio grader (77,4 sin correccion frente a 88,3 con correccion).
- Idiomas soportados: no documentados; no asumir cobertura multilingue amplia mas alla del modelo base.
- Modelo reciente y poco adoptado: creado el 30 de diciembre de 2026, con 591 descargas y 1 like; no hay comunidad ni mantenimiento establecidos.
- Vector de rechazo opcional (`cvec.q4iq`) no cargado por defecto en `serve.py`; el comportamiento de seguridad frente a peticiones sensibles no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thetrung/Ember-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Suite de evaluacion LCB-v6-97: https://github.com/thetrung/LCB-v6-97
- Pull request del fix del grader: https://github.com/ifight4theusername/llmQualityGrader/pull/1
- Perfil del autor: https://huggingface.co/thetrung
