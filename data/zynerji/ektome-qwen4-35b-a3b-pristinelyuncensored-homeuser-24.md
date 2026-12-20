# Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-24

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-24 es una cuantizacion int4 de un modelo MoE multimodal de la familia Qwen4 (35B parametros totales, 3B activos) publicada por el usuario Zynerji. El modelo base es Ektome-Qwen4-35B-A3B-PristinelyUncensored, una variante "sin censura" del Qwen4-35B-A3B que rechaza menos solicitudes que el original. Esta version concreta empaqueta los pesos en int4 (grupo 128, formato Marlin) con el objetivo de ejecutar el modelo completo, con torre de vision, en una unica GPU de 24 GB.

El punto tecnico mas destacable es la gestion de contexto: el autor reporta hasta 460K tokens con vision activa (512K en modo solo texto) sobre una RTX 3090, mediante una tabla n-gram de unos 20B parametros en NVFP4 leida de disco en tiempo de ejecucion y cabezas MTP (multi-token prediction) para decodificacion especulativa. El repositorio pesa 32,6 GB y se distribuye bajo licencia Apache 2.0.

La relevancia practica es limitada pero clara: demuestra que un MoE de 35B con vision puede servirse en hardware consumer de 24 GB con contextos de cientos de miles de tokens, a costa de una instalacion no estandar (patch obligatorio de embeddings, vLLM concreta, CUDA 13) y de un modelo cuya calidad a contexto largo solo se ha validado por recuperacion, no por razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal vision-lenguaje, con cabezas MTP y tabla n-gram |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 462.848 tokens con vision (perfil maximo); hasta 512.000 en solo texto |
| Tipos de cuantizacion | int4 grupo 128 (Marlin) en expertos, atencion y embeddings; int4 grupo 16 en torre de vision; NVFP4 en tabla n-gram; bf16 en router, normas, indexer y embeddings de posicion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, Marlin), libreria vllm |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con 35B parametros totales y 3B activos por token, extendida con un modulo de vision (torre de 110 capas de atencion y MLP) y una tabla n-gram de aproximadamente 20B parametros almacenada en NVFP4 que se lee de disco durante la inferencia. Incorpora cabezas MTP (multi-token prediction) para decodificacion especulativa, que el autor usa en el perfil "Fastest" con `--max-model-len 131072` y velocidades de escritura de hasta 168 tok/s.

La cuantizacion int4 se aplica a expertos enrutados, experto compartido, proyecciones de atencion, embeddings de entrada, cabeza de salida y cabezas MTP con grupo 128; la torre de vision usa grupo 16. Router, matrices de hiper-conexion, normas, indexer y embeddings de parche y posicion permanecen en bf16. El autor indica que el empaquetado int4 no usa datos de calibracion. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El ajuste "PristinelyUncensored" reduce los rechazos (99-100% de no rechazo en 200 prompts de prueba segun el autor), pero no se documenta el metodo empleado.

## Capacidades

- Generacion de texto en modo conversacional con contextos de hasta 512K tokens (solo texto) y 462K con imagenes.
- Razonamiento de multiples pasos y agentes: el autor menciona pruebas de recuperacion de codigos plantados en prompts largos (4/4 en todos los perfiles), aunque no se ha evaluado la calidad de razonamiento a contexto largo.
- Comprension de imagen: lectura de numeros, colores, formas, conteo, graficos de barras, tablas, lectura y suma, texto pequeno; imagenes de hasta 3840x2160 escaladas automaticamente.
- Procesamiento de video: dos clips cortos probados con exito en el perfil `fp8` a 131.072 tokens.
- Modo sin censura: el autor reporta 99-100% de no rechazo en 100 prompts de prueba y 100 prompts held-out.
- Tool calling y function calling: no disponible (no se menciona en la model card).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible (no se menciona).

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar prompts de hasta 249.634 tokens con una imagen en el perfil recomendado, lo que permite cargar contratos, informes o libros escaneados completos y hacer preguntas sobre ellos sin trocear el contenido.
- Revision de codigo en repositorios grandes: con 512K tokens en modo solo texto, cabe un repositorio mediano completo en una sola ventana; el modelo puede responder preguntas sobre arquitectura o localizar funciones concretas.
- Asistencia sobre graficos y tablas: las pruebas de vision del autor (graficos de barras, tablas, lectura y suma) indican que el modelo es adecuado para extraer datos de capturas y responder preguntas cuantitativas sobre ellos.
- Procesamiento de video corto: los clips cortos validados (2/2) permiten casos como resumen de clips de vigilancia o extraccion de eventos en grabaciones breves.
- Generacion de texto sin restricciones de contenido: para aplicaciones de escritura creativa o investigacion donde se requiere que el modelo no rechace solicitudes, el ajuste sin censura evita las negativas del modelo original.
- Despliegue en estacion de trabajo con una sola GPU: con una RTX 3090 de 24 GB y un SSD con 35 GB libres se puede servir el modelo con vLLM, lo que lo hace viable para prototipos y entornos de desarrollo sin infraestructura de datacenter.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye comparativas entre cache `fp8` y `nvfp4` y entre el modelo cuantizado y el bf16 completo, util como referencia para estudiar el impacto de int4 en MoE multimodales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 3090, tabla n-gram leida de disco):

| Prueba | Cache `fp8` | Cache `nvfp4` | bf16 completo |
|---|---|---|---|
| MMLU (400 preguntas de validacion) | 78,0% | 76,5% | 79,0% |
| No rechazo (100 prompts de prueba) | 99% | 100% | 99% |
| No rechazo (100 prompts held-out) | 100% | 100% | 100% |

Rendimiento de contexto (RTX 3090, desde descarga limpia):

| Perfil | `--kv-cache-dtype` | `--max-model-len` | Prompt probado | Recuperados | Tiempo de lectura | Velocidad de escritura |
|---|---|---|---|---|---|---|
| Recomendado | fp8 | 262.144 | 249.634 tokens con imagen | 4/4 | 72 s | 103 tok/s |
| Contexto maximo | nvfp4 | 462.848 | 449.476 tokens con imagen | 4/4 | 128 s | 131 tok/s |
| Mas rapido (MTP) | fp8 | 131.072 | 118.842 tokens con imagen | 4/4 | 33 s | 168 tok/s |

Notas del autor: las velocidades de escritura se midieron con un prompt de texto corto antes de empaquetar la torre de vision; el margen de error de MMLU con 400 preguntas es de unos 2 puntos, por lo que la diferencia de 2,5 puntos del perfil `nvfp4` es ligeramente superior. La calidad de razonamiento a contexto largo no se evaluo, solo la recuperacion.

## Requisitos de hardware

- VRAM: una GPU NVIDIA de 24 GB es el minimo validado; el autor indica explicitamente que no cabe en tarjetas de 16 GB ni 12 GB porque solo los expertos superan esa capacidad. El perfil de contexto maximo deja unos 0,1 GiB libres.
- GPU recomendadas: RTX 3090 (unica probada con vision). Otras tarjetas de 24 GB no se han probado con vision segun el autor.
- Cache KV: aproximadamente 89.000 tokens por GiB con `fp8` y 155.000 con `nvfp4`. Si la tarjeta tambien maneja el monitor, hay que reducir `--max-model-len`.
- Almacenamiento: SSD con unos 35 GB libres; la tabla n-gram se lee de disco en tiempo de ejecucion.
- RAM: el servidor uso 2,7 GiB de RAM privada con un prompt de 260K y la tabla recien expulsada de cache de ficheros; la maquina de prueba tenia 62 GiB y no se ha probado con menos.
- Sistema operativo: Linux (WSL2 sin probar; Windows nativo no funciona porque vLLM no lo soporta).
- Driver: CUDA 13 (probados 595.91 y 595.112).
- Despliegue: vLLM 0.36.0rc1 (wheel concreta indicada en la model card), transformers 5.27.1, huggingface_hub y pillow. Requiere ejecutar `patch_embed.py` tras la descarga porque vLLM estandar no carga el embedding de entrada int4.
- Latencia y throughput: 103 tok/s (perfil recomendado), 131 tok/s (contexto maximo) y 168 tok/s (MTP), medidos con prompt corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-24 | 35B totales / 3B activos | 462K con vision, 512K texto | 78,0% (fp8) / 76,5% (nvfp4) | Apache 2.0 | Hugging Face, vLLM |
| Ektome-Qwen4-35B-A3B-PristinelyUncensored (bf16) | 35B totales / 3B activos | no disponible | 79,0% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el MMLU del modelo base bf16 (79,0%) reportado por el propio autor.

## Limitaciones y advertencias

- El modelo es "sin censura": responde a solicitudes que el original rechaza; la responsabilidad de uso recae en el operador.
- La torre de vision int4 lee mal algun digito ocasionalmente: en 200 numeros de seis digitos leyo 184 exactos frente a 179 del bf16 original; en la retest final fallo una imagen de cuatro en una peticion (perfil MTP) y el numero de imagen en una ventana casi llena (perfil 256K). Hay que verificar cifras criticas.
- La calidad de razonamiento a contexto largo no se ha evaluado; solo se ha medido la recuperacion de codigos plantados.
- MMLU baja 2,5 puntos con cache `nvfp4` frente a bf16, ligeramente por encima del error estandar de 2 puntos con 400 preguntas.
- Las pruebas de no rechazo usan prompts cortos y conteo por palabras clave, no una evaluacion completa de seguridad.
- El empaquetado int4 no usa datos de calibracion, lo que puede degradar tareas no medidas.
- La instalacion no es estandar: requiere una wheel concreta de vLLM, CUDA 13, Linux y ejecutar `patch_embed.py` obligatoriamente.
- Con el perfil de contexto maximo solo quedan unos 0,1 GiB de VRAM libre; si la GPU tambien renderiza el escritorio hay que reducir `--max-model-len`.
- Las imagenes se limitan a 1920x1080 equivalentes (unos 2.000 tokens); sin ese limite vLLM reserva memoria para imagenes mucho mayores y el contexto cae unos 100.000 tokens.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta; es un modelo de autor individual sin validacion externa.
- Idiomas soportados no declarados; no hay garantia de cobertura multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored-HOMEUSER-24
- Modelo base: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Wheel de vLLM usada en la model card: https://wheels.vllm.ai/4ad0b8659f1b8583722b5b0ca9e1d2fc05e669af/vllm-0.36.0rc1.dev426%2Bg4ad0b8659-cp311-abi3-manylinux_2_28_x86_64.whl
- Indice de PyTorch CUDA 13.2: https://download.pytorch.org/whl/cu132
