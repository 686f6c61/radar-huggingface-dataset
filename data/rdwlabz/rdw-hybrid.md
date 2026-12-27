# RDWLabz/RDW-Hybrid

## Resumen

RDW-Hybrid (RDWQwen4) es el repositorio de runtime publicado por RDWLabz para el motor nativo en Rust denominado RDW Strata, que sirve el modelo RDW-Nitro-35B-A3B R11 (una arquitectura MoE de 35.000 millones de parametros totales y unos 3.000 millones activos, segun los sufijos del nombre del modelo). No contiene pesos: aloja los binarios CUDA del motor bajo `bin/`, el servidor HTTP compatible con OpenAI y el router publico bajo `server/`, y scripts de puesta en marcha (`setup_stack.py`, `run_stack.py`, `smoke_test.py`) para el stack de tres repositorios (modelo, bancos de especialistas y motor).

La propuesta tecnica apuesta por decodificacion especulativa (DFlash2 y MTP), tabla PLE en RAM del host, cache KV en INT8, codificador de vision con actualizaciones de proyeccion Lens y bancos de especialistas LoRA cargados como carriles seleccionables por peticion. El autor reporta 420,9 tok/s de decodificacion y una ventana de contexto de 262.144 tokens en RTX 5090 (sm_120) y RTX 4090 (sm_89), con requisitos de Linux x86_64, al menos 48 GB de RAM del sistema y CUDA 13.

Su relevancia radica en que propone una via de inferencia nativa, fuera de los servidores habituales (vLLM, llama.cpp, TGI), con enrutado automatico de especialistas desplegado como servidor compatible con OpenAI. A fecha de la consulta el repositorio tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor nativo en Rust con binarios CUDA (RDW Strata / `rdwqwen4`); sirve un modelo MoE con codificador de vision |
| Parametros totales | 35B (segun el nombre `RDW-Nitro-35B-A3B-R11` del modelo servido) |
| Parametros activos | 3B (A3B, segun el nombre del modelo servido) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF cuantizado (`native5/all.gguf`), paquete IQ `.q4iq` upstream, builds NVFP4, checkpoint BF16; cache KV en INT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `rdw-commercial-1.0` (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Los pesos residen en `RDWLabz/Nitro-35B-A3B-R11` (BF16 safetensors, GGUF, NVFP4, adaptador LoRA R11, cabeza DFlash2); este repositorio solo distribuye binarios y scripts |
| Motor | RDW Strata rev 9b16cd6, prefix-cache-v2 |
| Binarios incluidos | `rdw-cuda-sm120` (RTX 5090), `rdw-cuda-sm89` (RTX 4090), `rdw-sampled`, con `bin/SHA256SUMS` |
| Plataformas soportadas | Linux x86_64 |
| Dependencias del sistema | CUDA 13 (`libcublas.so.13`, `libcublasLt.so.13`), ≥ 48 GB de RAM del sistema |
| Tamano del repo | 0,0 GB |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo mas alla de las referencias al stack RDW Hybrid y al nombre `RDWQwen4`, que sugiere una base de la familia Qwen4 con modificaciones propias (no detalladas). La informacion disponible documenta la capa de inferencia: decodificacion especulativa DFlash2 con cabeza dedicada, alternativa de borrador MTP (la medicion de 420,9 tok/s se realizo con MTP sobre `native5/all.gguf`, no con DFlash2), cache KV en INT8, cache de prefijos v2, tabla PLE en RAM del host mediante n-gramas, codificador de vision con actualizaciones de proyeccion Lens y carga de bancos de especialistas (adaptadores PEFT LoRA y bancos nativos precompilados) como carriles conmutables por peticion.

El router publico asigna carriles por dominio: `python09` para codigo y SWE (fijado por trayectoria para mantener caliente la cache de prefijos), `cuwarm1` para contratos, `all` para GPQA, matematicas de alto esfuerzo y herramientas, y el base `r11` para AIME y chat general. Los adaptadores privados de organizacion no estan incluidos en el router publico ni en el paquete `native_banks/`. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y chat multi-turno servido mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y matematicas de alta exigencia: el router dirigido a `all` cubre GPQA y matematicas de alto esfuerzo; `r11` cubre AIME.
- Codigo y tareas de ingenieria de software: carril `python09` dedicado, con ruteo automatico y fijado por trayectoria.
- Generacion y analisis de contratos: carril `cuwarm1` promocionado en `Nitro-Specialists-R11`.
- Capacidades de vision mediante codificador de vision con actualizaciones de proyeccion Lens.
- Enrutado de especialistas explicito por cuerpo de peticion (`"specialist": "cuwarm1"`) o cabecera `X-RDW-Specialist`, con trazabilidad en la cabecera `X-Nitro-Adapter` y el campo `nitro_specialist`.
- Streaming SSE y aciertos de cache de prefijos (comprobados por `smoke_test.py`).
- Modo de razonamiento controlable: la plantilla de chat acepta `chat_template_kwargs` con `enable_thinking` (etiquetas think).
- Lista de permitidos publica aplicada por el router para restringir especialistas expuestos.
- Multilingue: solo ingles declarado.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el servidor puede mantener hilos largos con historial completo y cache de prefijos caliente, reduciendo el coste de reprocesar el prompt en cada turno.
- Asistente de programacion en IDE o CLI: el enrutado automatico a `python09` dirige peticiones de codigo al adaptador especializado y lo fija por trayectoria para mantener la cache de prefijos, lo que favorece sesiones interactivas de edicion multi-turno.
- Revision de contratos y extraccion de clausulas: el carril `cuwarm1` atiende peticiones de contratos mediante la seleccion explicita de especialista, sin que el peticionario tenga que gestionar pesos ni adaptadores.
- Inferencia de vision en documentos: el codificador de vision con proyeccion Lens permite procesar imagenes (capturas, escaneos) dentro del mismo endpoint OpenAI, simplificando la integracion en pipelines de extraccion documental.
- Evaluacion de razonamiento cientifico y matematico: el carril `all` recibe GPQA y matematicas de alto esfuerzo, y `r11` atiende AIME, lo que permite montar bancos de pruebas por dominio sobre un mismo servidor.
- Despliegue de bajo coste por rendimiento: con 420,9 tok/s declarados y 3B activos, un unico servidor en RTX 5090 o RTX 4090 puede sustituir a varios procesos de inferencia para cargas de chat y generacion de codigo.
- Sustitucion directa de backends OpenAI: al exponer `/v1` compatible, el router permite migrar aplicaciones existentes que usan SDK de OpenAI con `base_url` local, incluyendo streaming SSE.
- Servicio multiespecialista en produccion: la carga de bancos como carriles seleccionables evita levantar un proceso distinto por adaptador y concentra memoria en un solo motor.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Velocidad de decodificacion | 420,9 tok/s | RDW-Nitro-35B-A3B R11 con borrador MTP sobre `native5/all.gguf` cuantizado, en RTX 5090 / RTX 4090 |
| Longitud de contexto | 262.144 tokens | Segun la model card del stack |
| Verificacion binaria | SHA-256 `b2b0245d…` | `rdw-cuda-sm120` byte-identico al binario prefix-cache-v2 en vivo (26 dic 2026) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU: RTX 5090 (sm_120) o RTX 4090 (sm_89). No se declaran soporte para A100, H100 ni otras GPUs; los binarios incluidos son solo para sm_120 y sm_89.
- RAM del sistema: al menos 48 GB, porque la tabla PLE (n-gramas) vive en la RAM del host.
- Software: Linux x86_64 y CUDA 13 con `libcublas.so.13` y `libcublasLt.so.13`.
- Almacenamiento: alrededor de 27,4 GB para el paquete IQ upstream (`chenwainuo/Qwen4-35B-A3B-qwen4_fast`, `q4iq` + tabla PLE + paquete DFlash2), unos 3,7 GB para el banco nativo de especialistas y el tokenizador; la descarga completa del checkpoint BF16 de `Nitro-35B-A3B-R11` son 105 GB (evitable con patrones `--include`).
- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion (GGUF cuantizado, NVFP4, BF16) y de la cache KV INT8 con 262.144 tokens de contexto.
- Despliegue: motor propio RDW Strata mediante `run_stack.py` (servidor OpenAI en `http://127.0.0.1:8000/v1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible; solo se publica el throughput de decodificacion (420,9 tok/s con MTP).
- Verificacion: `smoke_test.py` comprueba `/health`, ruteo automatico, seleccion explicita de `cuwarm1`, aplicacion de la lista de permitidos, aciertos de cache de prefijos y streaming SSE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RDW-Hybrid / RDW-Nitro-35B-A3B R11 (este) | 35B totales, 3B activos | 262.144 tokens | `rdw-commercial-1.0` | Binarios y scripts en `RDWLabz/RDW-Hybrid`; pesos en `RDWLabz/Nitro-35B-A3B-R11` |
| Qwen4-35B-A3B (base upstream referenciada) | 35B totales, 3B activos | no disponible en la informacion | no disponible en la informacion | Paquete IQ en `chenwainuo/Qwen4-35B-A3B-qwen4_fast` |
| Otros MoE de ~30-35B (p. ej. familia Qwen3-30B-A3B) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | No comparado de forma verificable en la informacion |

Solo se dispone de comparacion directa con la base upstream citada en los scripts de instalacion. Para el resto de alternativas de la misma categoria no hay datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `rdw-commercial-1.0`: no es una licencia abierta estandar; hay que revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial o redistribucion.
- Soporte de idiomas: solo ingles declarado; el castellano no figura como idioma soportado.
- Dependencia de hardware muy concreta: unicamente RTX 5090 y RTX 4090 con CUDA 13; no hay binarios para GPUs de centro de datos ni para CPU.
- Este repositorio no contiene los pesos: sin los otros dos repositorios del stack (`Nitro-35B-A3B-R11` y `Nitro-Specialists-R11`) y el paquete IQ upstream no es funcional.
- El rendimiento de 420,9 tok/s se midio con borrador MTP sobre GGUF cuantizado y no con DFlash2; extrapolar esa cifra a otras configuraciones (NVFP4, BF16, contexto maximo) no esta respaldado.
- No se publican evaluaciones de calidad (benchmarks academicos), de sesgos ni de tasas de alucinacion.
- Verificacion parcial del stack: la model card solo certifica la identidad binaria de `rdw-cuda-sm120`; el resto de binarios y scripts no cuenta con la misma declaracion en la informacion disponible.
- Los adaptadores privados de organizacion no se distribuyen ni se enrutan, por lo que los dominios no cubiertos por `python09`, `cuwarm1`, `all` y `r11` caen en los carriles publicos.
- Con 0 descargas y 0 likes, el proyecto carece de validacion externa; conviene tratarlo como experimental en produccion.

## Enlaces

- Hugging Face del runtime: https://huggingface.co/RDWLabz/RDW-Hybrid
- Licencia: https://huggingface.co/RDWLabz/RDW-Hybrid/blob/main/LICENSE
- Pesos del modelo: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Bancos de especialistas: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
- Paquete IQ upstream referenciado: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
- Banner del proyecto: https://huggingface.co/RDWLabz/RDW-Hybrid/resolve/main/assets/banner.gif
