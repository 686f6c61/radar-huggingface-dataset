# yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2

## Resumen

Muse-Glimmer-1.5-30B-Uncensored (qb2) es un paquete de despliegue en formato contenedor `tt-model` (esquema 5.1, `kind: vllm-plugin`) publicado por el usuario yunsooJ para servir el modelo de texto OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored sobre hardware Tenstorrent QuietBox 2, con cuatro chips Blackhole P300x2 en paralelo de tensor (TP=4). No es un modelo nuevo: es una receta de inferencia empaquetada que fija las revisiones del modelo principal y del drafter auxiliar DFlash-2, y que aplica optimizaciones propias de decodificacion especulativa, cache KV hibrida y vision multimodal.

La relevancia practica esta en que permite ejecutar un modelo de 30.000 millones de parametros con ventana de contexto de hasta 1.048.576 tokens sobre aceleradores Tenstorrent, sin GPU convencional, exponiendo un servidor compatible con la API de OpenAI en el puerto 20000. El paquete incluye perfiles de servicio (`multi-agent-256k` por defecto y `long-context-1m`) con hasta 32 secuencias concurrentes y cache KV de 2.361.344 tokens en el perfil de 256K.

El repositorio pesa 1,9 GB porque no contiene los pesos: un contenedor OCI y una capa de configuracion que descarga las checkpoints fijadas al directorio de cache de Hugging Face del host. Las descargas y los "likes" registrados en Hugging Face son cero en la fecha de consulta (28 de diciembre de 2026), lo que indica un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida: 39 capas de atencion de ventana deslizante SWA-2048 y 13 capas Global NoPE (52 capas en total); decodificacion especulativa con drafter DFlash-2 |
| Parametros totales | 30.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (perfil `long-context-1m`); 262.144 tokens en el perfil por defecto `multi-agent-256k` |
| Tipos de cuantizacion | Pesos/cache en formatos Tenstorrent: `BFP4_B` (MLP del drafter y capas SWA) y `BFP8_B` (capas Global NoPE, sin perdida); cuantizacion de peso completa no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el paquete de despliegue; la licencia del modelo base no se detalla en la informacion disponible) |
| Formato de pesos | Contenedor `tt-model` (OCI, esquema 5.1, `kind: vllm-plugin`) con pesos descargados por separado desde Hugging Face; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30.000 millones de parametros con una atencion hibrida poco habitual: 39 capas con atencion de ventana deslizante de 2048 tokens (SWA-2048) y 13 capas de atencion global sin codificacion posicional rotativa (Global NoPE). Esta combinacion reduce el coste de la cache KV: el paquete asigna `BFP4_B` en las capas SWA y `BFP8_B` sin perdida en las Global NoPE, con 585.728 bytes por bloque y dispositivo (-35,3 % de DRAM por bloque) manteniendo la especificacion uniforme `FullAttentionSpec` de vLLM y la cache de prefijos automatica (APC) intactas. El resultado es un pool KV de 2.361.344 tokens (256K x 9,01) en 21,61 GB por dispositivo.

Sobre ese modelo, el paquete anade un drafter especulativo DFlash-2 (meta-models/Muse-Glimmer-1.5-30B-assistant, revision f8417c12) con un selector de candidatos por pares y una implementacion "turbo" fusionada de 32 filas que empaqueta N agentes activos x K tokens especulativos en el tile de decodificacion completo de Blackhole. Incluye ocho bancos de anillo aislados para el drafter, conv causal aislada por grupo, eliminacion de tensores `S_hi`/`scratch_hi` (-50 % de operaciones KV del drafter) y rechazo por muestreo exacto que garantiza una salida identica a la del modelo objetivo. Tambien incorpora un calentamiento de arranque con prefijos reanudados que precompila 14 formas `(start_pos, delta)` y reduce el TTFT de un primer turno de 13K tokens de unos 2.198 ms a 163,7 ms. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del corpus) ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto autoregresiva con contexto largo (hasta 1.048.576 tokens en el perfil `long-context-1m`).
- Decodificacion especulativa nativa con drafter DFlash-2 y selector de candidatos por pares, con salida exacta respecto al modelo objetivo.
- Servicio multi-agente: hasta 32 secuencias concurrentes con planificacion por lotes agrupada (`MUSE_DFLASH2_MAX_BATCH=8`).
- Cache de prefijos automatica (APC) compatible con vLLM y reutilizacion de prefijos entre peticiones.
- Vision multimodal mediante un ViT-G/14 ejecutado en CPU en BF16; clasificacion de imagenes en el perfil por defecto y vision de video en el perfil `long-context-1m`.
- Modo de pensamiento con la opcion `skip_thinking` que preserva la APC.
- Recuperacion de informacion en contexto largo: se reporta 100 % de recall en la prueba de aguja en 64K (`ALPHA-7391-ZETA`, 2.605 tok/s).
- Compatibilidad con la API de OpenAI a traves del plugin de vLLM (servidor en el puerto 20000).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio, codigo o matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 30B sobre aceleradores Tenstorrent sin GPU: `tt serve yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2` descarga imagen y checkpoints y levanta un servidor compatible con OpenAI; util en entornos con QuietBox 2 donde no hay CUDA disponible.
- Atencion al cliente o asistentes multi-turno: el perfil `multi-agent-256k` admite 32 secuencias concurrentes con 262.144 tokens de contexto y APC, de modo que los prefijos de sistema y de historial se reutilizan entre peticiones y se reduce el coste de prefill.
- Analisis de documentos extensos: el perfil `long-context-1m` permite 1.048.576 tokens, adecuado para contratos, expedientes o bases de codigo completas; el recall del 100 % a 64K respalda tareas de recuperacion dentro del contexto.
- Enjambre de agentes: con 32 secuencias y el empaquetado turbo de 32 filas, cada agente ocupa una ranura del tile de decodificacion; el paquete reporta 337,6 tok/s a B=8, 613,5 tok/s a B=16 y 1.115,8 tok/s a B=32, con 227,5 tok/s a B=3 (1,90x) y 266,0 tok/s a B=4 (1,70x) frente a la decodificacion plana.
- Generacion de codigo asistida en un contexto de repositorio largo: al no requerir tool calling para la generacion de texto, el bloque de codigo y los documentos de contexto pueden cargarse en la ventana de 256K o 1M; la salida del drafter con rechazo exacto garantiza que la generacion coincide con la del modelo objetivo.
- Moderacion y clasificacion de imagenes: el ViT-G/14 en CPU en BF16 permite procesar imagenes dentro del flujo de texto; en el perfil `long-context-1m` se extiende a video.
- Experimentacion con modelos sin censura: el modelo base es la variante Uncensored de OpenUncensored, orientada a investigacion sobre comportamiento de modelos sin filtros de rechazo; el paquete reproduce el entorno de servicio de manera reproducible con revisiones fijadas.
- Evaluacion de infraestructura Tenstorrent: los interruptores de entorno (`MUSE_DFLASH2_FUSED`, `MUSE_SWA_KV_BFP4`, `MUSE_WARMUP_RESUMED_PREFILL`) permiten activar y desactivar cada optimizacion para medir su impacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son mediciones internas de rendimiento del autor:

| Metrica | Valor reportado |
|---|---|
| Throughput B=2 (perfil turbo) | 167,0 tok/s (83,5 tok/s por agente, +94 % frente a decodificacion plana ~86 tok/s) |
| Throughput B=3 | 227,5 tok/s (1,90x) |
| Throughput B=4 | 266,0 tok/s (1,70x) |
| Throughput B=8 | 337,6 tok/s (+7,4 %) |
| Throughput B=16 | 613,5 tok/s |
| Throughput B=32 | 1.115,8 tok/s (733,1 tok/s de reloj de pared) |
| TTFT primer turno 13K (con calentamiento) | 163,7 ms frente a ~2.198 ms |
| Recall prueba de aguja 64K | 100 % (`ALPHA-7391-ZETA`, 2.605 tok/s) |
| Pool KV por dispositivo | 2.361.344 tokens en 21,61 GB (-0,67 GB de DRAM) |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent QuietBox 2 con 4x Blackhole P300x2 en TP=4 (el paquete se etiqueta como `p300x2`). No esta soportado en GPU NVIDIA ni AMD segun la informacion disponible.
- Memoria: el pool KV ocupa 21,61 GB por dispositivo en el perfil de 256K; no se detalla la huella total de los pesos del modelo de 30B en DRAM de Blackhole.
- Cabe en GPU de consumo: no aplica; el paquete depende del plugin de vLLM para Tenstorrent (tt-metal).
- Opciones de despliegue: `tt serve` (Tenstorrent CLI), `tt-model pull`/`tt-model serve`/`tt-model check` con `tt-model-manager` 0.1.0, o Docker directamente sobre el contenedor OCI. La primera arrancada compila kernels y tarda varios minutos; con cache de tt-metal el calentamiento de prefijos reanudados tarda unos 3 segundos.
- Latencia y throughput: ver la tabla de benchmarks; el throughput escala de 167 tok/s a B=2 hasta 1.115,8 tok/s a B=32.
- Perfiles de servicio: `multi-agent-256k` (por defecto, 32 secuencias, 262.144 tokens) y `long-context-1m` (1M de contexto, vision de video).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (pesos base) | 30.000 millones | no disponible en la ficha | no disponible | no disponible | Hugging Face (OpenUncensored) |
| yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2 | 30.000 millones | 1.048.576 tokens | 1.115,8 tok/s a B=32 en QB2 | Apache-2.0 | Hugging Face, contenedor `tt-model` |
| Muse-Glimmer-30B de Tenstorrent (tt-hous/muse-glimmer-30b) | 30.000 millones | no disponible | base del plugin extendido | Apache-2.0 segun la model card | imagen vLLM de Tenstorrent |
| Modelos de ~30B en GPU (p. ej. familia Llama o Qwen de 32B) | ~30.000 millones | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de GPU no puede cerrarse con datos de la informacion proporcionada: no hay benchmarks ni fichas de los modelos estudiados que permitan comparar cifras homogeneas. La diferencia principal frente al paquete de Tenstorrent de referencia (tt-hous/muse-glimmer-30b) es la capa de optimizaciones anadida por yunsooJ: DFlash-2 turbo fusionado, cache KV hibrida BFP4/BFP8, calentamiento con prefijos reanudados y `skip_thinking` que preserva la APC.

## Limitaciones y advertencias

- El paquete no contiene los pesos: requiere acceso a OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored en la revision c3dfca9f y a meta-models/Muse-Glimmer-1.5-30B-assistant en la revision f8417c12; si alguna de las dos desaparece o cambia de acceso, el despliegue falla.
- El modelo base es una variante "uncensored": puede producir contenido sensible o inapropiado sin el rechazo habitual de los modelos alineados, lo que exige filtros y moderacion en produccion.
- La licencia Apache-2.0 declarada corresponde al paquete de despliegue; no se especifica la licencia del modelo base ni del drafter auxiliar, lo que supone un riesgo juridico para uso comercial y debe verificarse antes de distribuirlo.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgo; la unica medicion de recuperacion es la prueba de aguja en 64K.
- Idiomas soportados: no disponibles; no se puede garantizar rendimiento fuera del idioma de entrenamiento.
- Plataforma unica: requiere Tenstorrent QuietBox 2 con 4x Blackhole P300x2; no hay soporte documentado para ejecucion en GPU ni version GGUF lista para llama.cpp.
- Los datos de rendimiento son mediciones del autor, no reproducidas de forma independiente; el repositorio tiene cero descargas y cero "likes" en la fecha de consulta.
- La primera compilacion de kernels tarda varios minutos y el perfil `long-context-1m` reduce las secuencias concurrentes y el pool KV frente al perfil de 256K.
- Las etiquetas think del modelo pueden omitirse con `skip_thinking`, pero esto cambia el comportamiento de razonamiento del modelo.
- DRAM del dispositivo: el perfil de 256K consume 21,61 GB por dispositivo solo en KV; el margen real despues de cargar los pesos no se detalla.

## Enlaces

- Repositorio del paquete: https://huggingface.co/yunsooJ/muse-glimmer-1.5-30b-tenstorrent-uncensored-qb2
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Drafter auxiliar DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Plugin vLLM de referencia: tt-hous/muse-glimmer-30b (sin URL directa en la informacion disponible)
