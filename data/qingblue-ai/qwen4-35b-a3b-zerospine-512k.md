# qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K

## Resumen

Qwen4-35B-A3B-ZeroSpine-512K es una distribucion GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, publicada por el usuario qingblue-ai. El modelo base es de la familia Qwen4 y esta orientado a generacion de codigo, tareas de agente y razonamiento de contexto largo, con soporte declarado de 256K y 512K tokens de contexto.

La publicacion no se limita a los pesos: el autor empaqueta un "exoesqueleto" neuro-simbolico denominado Cortex-Lite (`qb_cortex_lite.py`), un preload en C para la tabla `--ple` y una coleccion de monografias tecnicas. La propuesta de ingenieria clave es ejecutar 512K de contexto en una unica GPU de 24 GB manteniendo solo los pesos activos (17,10 GB) en VRAM y paginando bajo demanda una tabla de lookup de 21,76 GB en RAM del host mediante `mmap`.

Es relevante para desarrolladores que quieran probar agentes de codigo con ventanas de contexto muy largas en hardware de consumo, aunque conviene tratar con cautela las cifras de rendimiento del autor: no hay evaluacion independiente publicada y el repositorio no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35B (20.480.458.752 parametros en los metadatos del Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 512K tokens (256K y 512K declarados) |
| Tipos de cuantizacion | GGUF IQ3_S (expertos), Q8_0 y BF16 (tensores Spine); tabla `--ple` aparte |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en shards, repo de 38,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts sobre transformer: 256 expertos en cuantizacion IQ3_S y 250 tensores denominados "Spine" en Q8_0/BF16. El autor indica que el 100 % de los expertos y de los tensores Spine residen en GPU, sin offload de expertos a CPU. Adicionalmente existe una tabla de lookup de n-gramas de 21,76 GB (`--ple`) que se pagina desde RAM del host mediante `mmap` y que, segun la model card, reduce las lecturas de NVMe un 95 % (de 24.678,72 MiB a 1.234,30 MiB) gracias a `gguf_ple_thp_preload.c`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. El autor menciona una verificacion de decontaminacion con 371.529 n-gramas de 13 tokens con sal, y afirma que el "exoesqueleto" Cortex-Lite aporta empalme de KV sin recomputo y reparacion de un salto, pero no se detallan los hiperparametros de entrenamiento ni el procedimiento de destilacion o ajuste.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Generacion de codigo, con resultados declarados en HumanEval+ y LiveCodeBench v6.
- Razonamiento matematico (el autor reporta un 96,88 % en su suite de matematicas).
- Soporte de contexto largo: 256K y 512K tokens, con una prueba RULER 512K declarada al 100 %.
- Uso como agente y razonamiento multi-paso, con etiquetas de razonamiento tipo "think" segun la model card.
- Integracion con llama.cpp y Ollama mediante el script `qb_zerospine.py`.
- Modo de cuantizacion especifico para VRAM limitada (`--ple` con paginacion en RAM).
- No se declara soporte de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE local: con 3B parametros activos y una cuantizacion IQ3_S que cabe en una GPU de 24 GB, el modelo puede autocompletar y revisar codigo sin depender de una API en la nube; el contexto de 512K permite incluir repositorios completos en el prompt.
- Analisis de repositorios grandes: la ventana de 512K tokens permite cargar varios ficheros y el historial de cambios en una sola pasada, util para auditorias de seguridad o revisiones de pull requests extensas.
- Agentes autonomos de varios pasos: el soporte de razonamiento multi-paso y las etiquetas "think" lo hacen adecuado para bucles de planificacion-ejecucion en tareas de refactorizacion o migracion de codigo.
- Atencion al cliente bilingue (ingles/chino): la ventana larga permite mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta.
- Generacion aumentada por recuperacion (RAG) con corpus extensos: los 512K tokens de contexto reducen la necesidad de trocear documentos, y la paginacion de la tabla `--ple` mantiene el consumo de VRAM acotado.
- Despliegue en entornos aislados (air-gapped): el paquete incluye pesos, script de arranque y preload en C, lo que facilita instalaciones sin acceso a Internet en entornos con requisitos de confidencialidad.
- Evaluacion de tecnicas de cuantizacion y offload: el repositorio sirve como banco de pruebas para estudiar el compromiso entre VRAM, latencia y calidad en modelos MoE cuantizados.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | ZeroSpine-512K (autor) | Claude Sonnet 5.5 / Gemini 4 Neon | Qwen4-35B-A3B IQ3_S (vainilla) |
|---|---|---|---|
| Matematicas (suite del autor) | 96,88 % | 87,50 % (Gemini 4 Neon) | 78,13 % |
| HumanEval+ | 93,29 % | 96,34 % (Qwen4-Max) | no disponible |
| LiveCodeBench v6 | 61,22 % (30/49) | 89,80 % (Qwen4-Max) | no disponible |
| RULER 512K | 100,0 % (509,60x) | 100,0 % (Qwen4-Max) | 0,0 % estricto |
| Suite ciega offline 256K (Tier-0, N=24) | 82,65 OEC | 78,84 (Claude Sonnet 5.5) | 52,64 |
| Ingenieria de software 8 dominios (Tier-1, N=120) | 84,78 OEC (90,00 % Pass@1) | 80,12 (Claude Sonnet 5.5) | 55,20 |
| Velocidad de decodificacion Tier-1 | 100,28 tok/s | no disponible | 96,40 tok/s |
| Fuga CJK en 18 idiomas | 0,0000 % | 0,00 % | 28,43 % |

## Requisitos de hardware

- VRAM para 512K de contexto: 20,08 GiB en una GPU de 24 GB, con los 17,10 GB de pesos activos en GPU y la tabla `--ple` de 21,76 GB en RAM del host.
- VRAM para 256K de contexto: 18,92 GiB segun el autor.
- GPU recomendadas: el autor cita una GPU de 24 GB (por ejemplo, RTX 3090/4090) para el modo 512K; tambien menciona un pico de 142,63 tok/s con 2x V100 en modo multi-slot.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB, siempre que se disponga de suficiente RAM del sistema para la tabla `--ple` (21,76 GB).
- Opciones de despliegue: llama.cpp, Ollama (mediante `qb_zerospine.py ollama`), servidor compatible con OpenAI lanzado por `qb_zerospine.py up`, y preload en C para la tabla `--ple`.
- Latencia y throughput declarados: 100,28 tok/s en Tier-1, entre 74,8 y 88,5 tok/s a 512K, y 142,63 tok/s en rafaga multi-slot con 2x V100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroSpine-512K | 35B totales / 3B activos | 512K | 84,78 OEC Tier-1; 100,28 tok/s | Apache-2.0 | Hugging Face y ModelScope |
| Qwen4-35B-A3B IQ3_S (vainilla) | 35B / 3B | 256K | 55,20 OEC Tier-1; 96,40 tok/s | Apache-2.0 | GGUF estandar |
| Claude Sonnet 5.5 | no disponible | no disponible | 80,12 OEC Tier-1 (referencia del autor) | Propietaria | API en la nube |
| Qwen4-Max | no disponible | no disponible | 96,34 % HumanEval+, 89,80 % LCBv6 | Propietaria | API en la nube |

La comparativa se basa en las cifras publicadas por el autor; los modelos propietarios de referencia no tienen especificaciones publicas de parametros ni de contexto en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de benchmarks y de rendimiento provienen unicamente de la model card del autor, sin evaluacion independiente ni replicacion publica.
- El repositorio no registra descargas ni valoraciones en Hugging Face, lo que dificulta validar su adopcion real.
- El "exoesqueleto" Cortex-Lite es codigo adicional del autor; su comportamiento y su correccion no estan auditados de forma externa y anaden dependencias al despliegue.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano, no cuantificado en la informacion disponible.
- El modo 512K requiere una GPU de 24 GB y aproximadamente 22 GB de RAM del host para la tabla `--ple`; sin esa RAM el rendimiento puede degradarse por paginacion en disco.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen4 del que deriva esta distribucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- ModelScope: https://modelscope.cn/models/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- GitHub: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K
- Perfil del autor: https://github.com/qingblue-ai
- Web del autor: https://qing.blue
- Monografias: https://qing.blue/blog/monographs/
- Monografia Cortex-Lite (M09): https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/en/M09-cortex-lite-kv-splice-exoskeleton.md
- Indice de monografias (EN): https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/en/INDEX.md
- Indice de monografias (ZH): https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-512K/blob/main/docs/zh/INDEX.md
- Video de presentacion (YouTube): https://youtu.be/HKHZ6yNiJ9I
- Demo (Douyin): https://www.douyin.com/video/7718471746860485929
- Script de instalacion: https://qing.blue/assets/install.sh
