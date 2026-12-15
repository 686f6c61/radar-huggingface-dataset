# unigilby/GLM-5.3-Flash-SiOQ-4.4bpw-nax

## Resumen

GLM-5.3-Flash-SiOQ-4.4bpw-nax es una cuantizacion de precision mixta del modelo multimodal zai-org/GLM-5.3-Flash, publicada por el usuario unigilby bajo el formato propietario SiOQ (Silicon-Optimized Quantization) v0.9.0. El modelo base es una arquitectura MoE (Mixture of Experts) con capacidades de vision e image-text-to-text, desarrollada por Z.ai (zai-org), y esta cuantizacion la empaqueta especificamente para Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX.

La ficha tecnica del autor indica 321.323B parametros totales con una precision efectiva de 4.386 bits por peso (bpw), distribuidos en 12 shards SIOQ de 16 KiB alineados, con un peso total en disco de 164,07 GiB. No se incluyen archivos `.safetensors`: todo el checkpoint usa el contenedor `SIOQ0001`, servido por el runtime TensorFold (rama `sioq`) con cache de prefijo asincrono en NVMe (`.sioq-kv`) y decodificacion especulativa mediante el drafter upstream `incoai/GLM-5.3-Flash-DFlash2`.

Es relevante ahora porque demuestra una via practica de ejecutar un modelo MoE de mas de 300.000 millones de parametros en hardware de consumo profesional Apple Silicon, con metricas verificadas de decodificacion (hasta 101,8 tok/s en modo greedy con especulacion activa) y prefill en frio de 2.298 tok/s, algo que en GPUs convencionales requeriria multiples aceleradores de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer multimodal; el modelo base incluye atencion KDA y MLA segun la receta de cuantizacion |
| Parametros totales | 321.323B (segun la model card; no se detalla el reparto entre parametros activos y enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurado en el comando de servicio verificado) |
| Tipos de cuantizacion | Precision mixta SiOQ v0.9: HI4_ROW_U4 en 288 tensores MoE enrutados, HI8_ROW+ROT_HWIDE en 529 tensores densos/KDA/shared-expert/lm_head, INT8 sin rotar en embed_tokens y kv_proj MLA, BF16 sin perdida en pesos de vision. Precision efectiva: 4,386 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT (la cuantizacion); el modelo base se distribuye bajo la licencia de zai-org/GLM-5.3-Flash, no especificada en la informacion proporcionada |
| Formato de pesos | SIOQ0001 v0.9.0 (12 shards `.sioq` de 16 KiB alineados, 1.747 tensores, sin archivos `.safetensors`) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3-Flash es un transformer MoE multimodal con capacidad de vision, segun los tags y el pipeline `image-text-to-text`. La model card de la cuantizacion menciona explicitamente componentes KDA (atención lineal por kernel) y MLA (Multi-head Latent Attention) entre los tensores densos cuantizados a HI8, lo que indica una arquitectura hibrida con mecanismos de atencion eficiente para contexto largo. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta publicacion es el stack SiOQ v0.9: un formato de pesos zero-copy con mmap, cuantizacion con transformada de Hadamard (rotacion `rot_seed_right=0x510c000800000001`) y kernels especificos para la ISA Metal 4.1 NAX de Apple M5 Ultra. La cuantizacion se realizo por streaming directamente desde BF16 sin cuantizar, evitando el "drain" intermedio. El runtime TensorFold añade decodificacion especulativa con un drafter DFlash2 cuantizado a 4 bits en runtime, muestreo especulativo Gumbel correlacionado (`TF_GLM_DRAFT_NOISE=1.0`, `TF_GLM_DRAFT_BETA=1.0`), vocabulario de borrador por rango de script y cache de prefijo KV asincrono sobre NVMe (`.sioq-kv`, 8 stripes con `pread` GCD).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Razonamiento con modo thinking configurable (la model card menciona `thinking=off` como parametro de evaluacion).
- Generacion de codigo, con rendimiento medido en decodificacion greedy de codigo (101,8 tok/s).
- Matematicas: el quality suite reporta 96/100 en `gsm8k`.
- Conocimiento general: 81/100 en `mmlu`.
- Seguimiento de instrucciones: 19/20 en `instructions`.
- Contexto largo: 8/8 en `long_context` con ventana configurada de 1.048.576 tokens.
- Decodificacion especulativa mediante drafter externo DFlash2 (Apache-2.0) cuantizado a 4 bits en runtime.
- Cache de prefijo KV persistente en disco (`.sioq-kv`) para reutilizacion entre peticiones.
- Soporte de inferencia concurrente: 3 streams en paralelo medidos a 103,60 tok/s agregados.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo puede servir peticiones de generacion de codigo con 101,8 tok/s en greedy y 88,23 tok/s a temperatura 1,0 en un M5 Ultra de 256 GB, lo que permite integrarlo en editores o CLIs locales sin depender de la nube.
- Analisis de documentos largos: con 1.048.576 tokens de contexto y 8/8 en la prueba de long_context, es adecuado para resumir o consultar repositorios completos, contratos extensos o bases de conocimiento sin troceado agresivo.
- Procesamiento multimodal imagen-texto: el pipeline `image-text-to-text` y los pesos de vision en BF16 sin perdida permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Atencion al cliente automatizada multi-turno: la ventana de contexto de un millon de tokens y la cache de prefijo KV en NVMe permiten mantener conversaciones largas con historial persistente entre sesiones sin recalcular el prefill.
- Servicio concurrente de bajo coste energetico: con 3 streams concurrentes a 103,60 tok/s agregados en un unico equipo Apple, es viable montar un endpoint interno para equipos pequenos con coste marginal cero de GPU dedicada.
- Razonamiento matematico asistido: el 96/100 en gsm8k lo hace util para tutoria o resolucion de problemas aritmeticos paso a paso en entornos educativos o de validacion.
- Evaluacion y benchmarking de cuantizaciones: el repo incluye `quality_suite.py` con digest verificable y SHA256SUMS, lo que permite reproducir la evaluacion de calidad de la cuantizacion en otros entornos.

## Benchmarks y rendimiento

Metricas verificadas por el autor en Apple M5 Ultra (256 GB, Metal 4.1 NAX), con `--parallel 3 --context 1048576` y drafter DFlash2 a 4 bits:

| Metrica | Resultado | Notas |
|---|---:|---|
| Decodificacion T=1.0, c=1 (codigo / chat) | 88,23 / 78,30 tok/s | top_p=0,95, Gumbel correlacionado beta=1,0 (pico 91,57 / 83,14) |
| Decodificacion greedy T=0, c=1 (codigo / chat) | 101,80 / 78,27 tok/s | DFlash2 activado; ARITH: 124,16 tok/s |
| Decodificacion greedy T=0, c=3 concurrente | 103,60 tok/s | 3 streams, 7,41 s wall |
| Prefill en frio (pp4.5K) | 2.298,0 tok/s | +5,4% sobre v0.8 |
| Huella en disco | 164,07 GiB | -4,45 GiB respecto a v0.8 4.5bpw |
| Suite de calidad (228 items, digest cb6d38c977a7) | 204/228 (89,5%) | T=0, thinking=off, 168,5 s wall |
| gsm8k | 96/100 | — |
| mmlu | 81/100 | — |
| instructions | 19/20 | — |
| long_context | 8/8 | 100% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el checkpoint ocupa 164,07 GiB en disco; el comando verificado usa `GLM_LOAD_LIMIT_GB=240`, lo que implica al menos 240 GB de memoria unificada disponible para cargar pesos, cache KV y drafter.
- Hardware objetivo declarado: Apple M5 Ultra con 256 GB de memoria unificada y Metal 4.1 NAX.
- No cabe en GPUs de consumo convencionales (RTX 4090 24 GB, etc.): el tamano de 164 GiB descarta cualquier acelerador con menos de ~200 GB de VRAM o memoria unificada.
- Opciones de despliegue: exclusivamente el runtime TensorFold (rama `sioq`, compilado con Zig 0.17.0 y Metal), con el drafter `incoai/GLM-5.3-Flash-DFlash2` descargado por separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (101,8 tok/s greedy en codigo, 2.298 tok/s de prefill en frio, 103,60 tok/s con 3 streams concurrentes).
- Almacenamiento: 164,07 GiB para el checkpoint mas 2,182 GiB del drafter BF16, mas hasta 8 GiB de cache KV en disco (`TF_SIOQ_KV_MAX_GIB=8`).

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. La unica comparacion interna es con la version anterior del mismo autor, `unigilby/GLM-5.3-Flash-SiOQ-4.5bpw-nax`, que redirige a esta release:

| Version | Tamano en disco | Decode greedy codigo | Prefill en frio |
|---|---:|---:|---:|
| SiOQ 4.5bpw (v0.8) | 168,52 GiB | 97,65 tok/s | 2.180,0 tok/s |
| SiOQ 4.4bpw (v0.9, esta) | 164,07 GiB | 101,80 tok/s (+4,2%) | 2.298,0 tok/s (+5,4%) |

## Limitaciones y advertencias

- La cuantizacion a 4,386 bpw introduce perdida de calidad respecto al BF16 original: la suite de calidad reporta 89,5% (204/228), con 81/100 en mmlu y 19/20 en instrucciones, lo que puede ser insuficiente para tareas que exijan maxima fidelidad.
- El formato SIOQ0001 y el runtime TensorFold son propietarios y especificos de Apple Silicon Metal 4.1 NAX; no hay interoperabilidad declarada con ecosistemas estandar (safetensors, GGUF, vLLM).
- El repositorio tiene 26 descargas y 0 likes, y la documentacion de integridad (SHA256SUMS) aparece truncada en la informacion disponible; conviene verificar los hashes antes de usar en produccion.
- La licencia MIT cubre la cuantizacion, pero la licencia del modelo base zai-org/GLM-5.3-Flash no se detalla en la informacion proporcionada; es necesario consultarla antes de uso comercial.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El modelo base y la cuantizacion son recientes (diciembre de 2026) y no hay evidencia independiente de terceros sobre sesgos, alucinacion o robustez en produccion.
- El despliegue requiere compilar TensorFold desde codigo fuente con Zig 0.17.0 y un toolchain de Metal, lo que anade complejidad operativa.
- La decodificacion especulativa depende de un drafter externo (DFlash2) con su propia licencia Apache-2.0 y revision fijada; cambios en el drafter pueden afectar al rendimiento y a la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/GLM-5.3-Flash-SiOQ-4.4bpw-nax
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
