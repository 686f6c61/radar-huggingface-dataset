# RDWLabz/Nitro-Specialists-R11

## Resumen

Nitro Specialists R11 es un repositorio de adaptadores LoRA especialistas para el modelo RDW-Nitro-35B-A3B (R11), un fine-tune de `Egzakta/Kvark-Sparkle-2.0-35B-A3B` publicado por RDW Labz. No es un modelo autocontenido: contiene 19 adaptadores LoRA PEFT publicos (12 finales y 7 variantes tempranas, incluido el adaptador promovido `cuwarm1`) bajo `adapters/`, mas un pack de bancos nativos preconstruido para el motor RDW-Hybrid bajo `native_banks/` (16 ficheros de banco y manifiestos).

El modelo base es un MoE de 35B parametros totales con 3B activos (a juzgar por su denominacion), orientado a generacion de texto y con soporte de vision segun las etiquetas del repo. La relevancia de este repositorio reside en su enfoque de enrutamiento de especialistas: distintos adaptadores (codigo, contratos, matematicas de alta exigencia, GPQA) se seleccionan por peticion mediante parametros (`specialist`, cabecera `X-RDW-Specialist`) o reglas de auto-enrutamiento, manteniendo caliente la cache de prefijo.

El repositorio ocupa 5.0 GB, esta licenciado bajo RDW Commercial 1.0 (licencia personalizada "other" con nombre `rdw-commercial-1.0`) y solo declara ingles como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer; capa de adaptadores LoRA PEFT especialistas |
| Parametros totales | 35B (modelo base); adaptadores LoRA de tamano no disponible |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo (el modelo base ofrece GGUF y NVFP4; el stack recomienda un trunk `.q4iq`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | RDW Commercial 1.0 (`license: other`, `license_name: rdw-commercial-1.0`); upstream Apache-2.0 |
| Formato de pesos | PEFT LoRA (safetensors) y bancos nativos binarios para RDW-Hybrid |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B parametros totales y 3B activos. Sobre el se ha aplicado una capa de especializacion mediante 19 adaptadores LoRA PEFT publicos que actuan como "especialistas" conmutables por peticion. El repositorio tambien incluye un pack de bancos nativos preconstruido (proyecciones base R11 y 15 ficheros de banco de carriles publicos, con `SHA256SUMS`, `MANIFEST.json` y `layout.json`) para el motor RDW-Hybrid.

El modelo base deriva de `Egzakta/Kvark-Sparkle-2.0-35B-A3B` (Apache-2.0). En el stack se mencionan componentes adicionales: una cabeza DFlash2, una tabla PLE (n-gram) que reside en RAM del host y el motor RDW-Hybrid con cache de prefijo v2. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto en ingles.
- Especializacion conmutable via LoRA: codigo y SWE (`python09`), contratos (`cuwarm1`), razonamiento de alta exigencia y herramientas (`all`), matematicas tipo AIME y chat general (`r11`).
- Capacidad de vision indicada en las etiquetas del repositorio (`vision`).
- Enrutamiento automatico de especialistas (codigo/SWE a `python09`, contratos a `cuwarm1`, GPQA/matematicas de alto esfuerzo/herramientas a `all`, AIME/chat general a `r11`).
- Seleccion explicita de especialista mediante campo `specialist` o cabecera `X-RDW-Specialist`.
- Opcion de plantilla de chat `enable_thinking` (etiquetas think) configurable.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`).

## Casos de uso

- Asistencia a la programacion y resolucion de problemas SWE: enrutando a `python09` y fijandolo por trayectoria se mantiene caliente la cache de prefijo, lo que reduce latencia en sesiones iterativas de generacion y reparacion de codigo.
- Tramitacion y revision de contratos: el adaptador `cuwarm1` esta orientado a "contracts"; se usaria para extraer o validar clausulas sobre el texto legal, seleccionandolo explicitamente en la peticion.
- Razonamiento matematico y cientifico de alta exigencia: el router envia consultas de GPQA, matematicas de alto esfuerzo y uso de herramientas al banco `all`, aprovechando 3B parametros activos para reducir coste de inferencia.
- Chat general y AIME: el banco base `r11` atiende conversacion general y tareas aritmeticas de competicion sin sobrecarga de especializacion.
- Despliegue de servidor de inferencia OpenAI-compatible: el stack RDW-Hybrid (binarios `rdw-cuda-sm120` para RTX 5090 y `rdw-cuda-sm89` para RTX 4090) expone un endpoint `/v1` con router publico y streaming SSE, util para integrar en backend propio.
- Analisis de imagenes: dado el tag `vision`, el modelo puede procesar entradas visuales junto con texto, aunque no se detallan tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La unica metrica reportada es la del adaptador promovido `cuwarm1`: 67.73 F1 (+4.08) segun la insignia del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El ecosistema se ejecuta con el trunk `.q4iq` (cuantizado) del upstream y un pack nativo de ~3.7 GB; el checkpoint BF16 completo del modelo base ocupa ~105 GB.
- GPU soportadas explicitamente por los binarios del stack: RTX 5090 (sm_120) y RTX 4090 (sm_89).
- RAM de sistema: >= 48 GB (la tabla PLE n-gram vive en RAM del host).
- Software: CUDA 13 (`libcublas.so.13`, `libcublasLt.so.13`) y Linux x86_64.
- Opciones de despliegue: motor RDW-Hybrid con servidor OpenAI-compatible; el modelo base dispone de builds GGUF y NVFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nitro Specialists R11 (sobre Nitro-35B-A3B) | 35B totales / 3B activos | No disponible | cuwarm1: 67.73 F1 (+4.08) | RDW Commercial 1.0 | Hugging Face (este repo) |
| Egzakta/Kvark-Sparkle-2.0-35B-A3B (base) | 35B (A3B) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| RDWLabz/Nitro-35B-A3B-R11 (modelo y tokenizer) | 35B (A3B) | No disponible | No disponible | No disponible | Hugging Face |

Otros modelos comparables de la misma categoria: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se declaran otros idiomas.
- Es una capa de adaptadores, no un modelo autonomo: requiere el modelo base `Egzakta/Kvark-Sparkle-2.0-35B-A3B` y, para el stack completo, los repos `RDWLabz/Nitro-35B-A3B-R11` y `RDWLabz/RDW-Hybrid`.
- Licencia RDW Commercial 1.0 personalizada: revisar el archivo LICENSE antes de uso comercial; la licencia upstream es Apache-2.0.
- Los adaptadores especificos de organizaciones privadas no estan en el router publico ni en `native_banks/`.
- Dependencia estricta de hardware concreto (RTX 5090/4090) y CUDA 13 para los binarios precompilados.
- El setup descarga un pack upstream externo (`chenwainuo/Qwen4-35B-A3B-qwen4_fast`, ~27.4 GB) verificado por SHA-256; conviene comprobar la integridad.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones al respecto; comportamiento estandar de un LLM sin salvaguardas documentadas.
- Estado de verificacion del stack indicado a fecha 26 de diciembre de 2026; puede estar sujeto a cambios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
- Licencia: https://huggingface.co/RDWLabz/Nitro-Specialists-R11/blob/main/LICENSE
- Licencia Apache-2.0 upstream: https://huggingface.co/RDWLabz/Nitro-Specialists-R11/blob/main/LICENSE-APACHE-2.0
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Repo de modelo y tokenizer: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Motor y servidor RDW-Hybrid: https://huggingface.co/RDWLabz/RDW-Hybrid
- Pack upstream referenciado: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
