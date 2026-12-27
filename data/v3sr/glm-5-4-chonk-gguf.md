# V3sr/GLM-5.4-chonk-GGUF

## Resumen

GLM-5.4-chonk-GGUF es una coleccion de cuantizaciones GGUF del modelo GLM-5.4 de zai-org, un modelo de 754B (753.329.952.770 parametros segun metadatos del Hub) con arquitectura `glm-loop` y estructura MoE. La publica el usuario V3sr mediante su herramienta chonk.cpp, derivada de llama.cpp, orientada a cargar modelos MoE de gran tamano en una sola GPU combinando cuantizacion agresiva de los expertos enrutados con una cola (trunk) en BF16/F32.

La propuesta es relevante porque demuestra un patron de despliegue poco habitual: mantener todos los 256 expertos enrutados por capa MoE, pero cuantizados a IQ1_S, IQ2_XS o IQ3, mientras las normas, routers y puertas de bucle se mantienen en F32 y el trunk en BF16/F32. El resultado son paquetes de 169 GiB (IQ1_S) a 307,96 GiB (IQ3_XS) que pueden ejecutarse con GPU de 24 GB y RAM/NVMe abundantes via `chonk.cpp` (IOCP/io_uring), o con multiplics GPU + alta RAM.

El repo, con 762,5 GB, suma 8317 descargas y contiene cinco archivos para IQ1_S, siete para IQ2_XS y diez para IQ3_XS, con checksums SHA-256 publicados por split. Una cuantizacion Q4_K_M esta en cola (0/14 splits).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `glm-loop` (MoE con 256 expertos enrutados por capa y capa NextN MTP) |
| Parametros totales | 753.329.952.770 (modelo base: 754B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XS, IQ3_XS (IQ3_XXS gate/up + IQ3_S down); Q4_K_M en cola (Q4_K gate/up + Q5_K down) |
| Idiomas soportados | no disponible |
| Licencia | `other` (se aplica la licencia upstream de zai-org/GLM-5.4) |
| Formato de pesos | GGUF en splits (5, 7 o 10 archivos segun cuantizacion) |

## Arquitectura y entrenamiento

GLM-5.4 emplea la arquitectura `glm-loop`, con 78 capas (la capa 78 es NextN MTP), 256 expertos enrutados por capa MoE y pesos fuente en MXFP8 convertidos desde `zai-org/GLM-5.4`. En esta conversion se preservan todos los expertos, el trunk BF16/F32 y la capa MTP; cada conjunto completo consta de 1.528 tensores sin tensores `.bias` perdidos. Las normas, routers y puertas de bucle se almacenan en F32.

No se dispone de informacion sobre el dataset de entrenamiento, volumen de tokens, composicion o si el modelo base uso RLHF, DPO o RL con verificacion. Tampoco se publica la divergencia KL (KLD) frente a BF16, que el autor indica que todavia no ha medido. La verificaion publicada se limita a la estructura de splits, 58 campos de metadatos y alineacion de 32 bytes mediante `gguf.GGUFReader`. El autor sugiere decodificacion especulativa con drafters de `V3sr/GLM-5.4-DFlash2-chonk-GGUF`.

## Capacidades

- Generacion de texto conversacional en formato instruct (etiqueta `conversational` en el Hub).
- Ejemplo del autor orientado a generacion de codigo C++ (`ring buffer` lock-free C++20), que sugiere capacidad de sintesis de codigo.
- Soporte compatible con endpoints (`endpoints_compatible` en tags).
- Ejecucion mediante llama.cpp y `chonk.cpp`, con particionado de splits y carga por IOCP o `io_uring`.
- Razonamiento multi-paso no confirmado en la informacion disponible.
- Tool calling, function calling y modo agente: no disponibles en la documentacion publicada.
- Vision, audio y otras modalidades: no disponibles.
- Capacidades multilingues: el listado de idiomas del Hub esta vacio.

## Casos de uso

- Evaluacion local de un modelo de 754B en una estacion con GPU de 24 GB y 64 GB de RAM: cargando IQ1_S (169 GiB) con `chonk.cpp` y NVMe como almacenamiento, es viable ejecutar inferencia aunque sea lenta, para validar comportamiento del modelo antes de comprometer infraestructura mayor.
- Despliegue en hardware con 1-2 GPU de 24 GB y 128-256 GB de RAM: las variantes IQ2_XS permiten cargar todos los expertos preservando el trunk BF16/F32, lo que reduce el riesgo de degradacion por cuantizar routers y normas.
- Codificacion asistida en C++20 y sistemas: el ejemplo de prompt del autor muestra un flujo directo con `llama-cli -c 16384`, util para tareas de generacion de codigo de sistemas donde se necesita un modelo muy grande sin infraestructura dedicada.
- Investigacion en cuantizacion Mixta de MoE: la coleccion sirve de base experimental para medir el impacto de IQ1/IQ2/IQ3 sobre los expertos mientras se mantiene BF16/F32 en trunk y F32 en routers/gates, comparando contra MXFP8 o BF16 de referencia.
- Decodificacion especulativa: combinando un paquete de este repo con los drafters de `GLM-5.4-DFlash2-chonk-GGUF` se puede reducir la latencia en un escenario donde la carga de pesos es el cuello de botella.
- Integracion en pipelines conversacionales compatibles con OpenAI endpoints: la etiqueta `endpoints_compatible` sugiere su uso tras una capa servidor compatible (servidor local llama.cpp o wrapper) como backend de chat en entornos internos.
- Experimentacion con modelos MTP: al conservar la capa 78 NextN MTP, es posible explorar variantes de decodificacion predictiva en llama.cpp con ventanas de contexto habituales (el ejemplo usa `-c 16384`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha medido KLD frente a BF16. Tampoco hay cifras de throughput, latencia, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- IQ1_S-BF16p: 169,022 GiB en disco; sugerido 1x GPU de 24 GB + 64 GB RAM + NVMe con `chonk.cpp` (IOCP o `io_uring`).
- IQ2_XS-BF16p: 233,147 GiB en disco; sugerido 1x a 2x GPU de 24 GB + 128 a 256 GB RAM/NVMe.
- IQ3_XS-BF16p: 307,960 GiB en disco; sugerido estacion de trabajo de alta RAM o multi-GPU.
- Q4_K_M-BF16p (en cola): 448,67 GiB en disco; sugerido estacion de trabajo o servidor.
- Cabe en tarjetas consumer con estrategia de offload por capas/expertos y memoria del sistema amplia; no es un modelo ejecutable solo en una RTX 4090 sin RAM/NVMe de apoyo.
- Opciones de despliegue: `llama.cpp` (via `llama-cli`, `-ngl 99`), `chonk.cpp` (IOCP, `io_uring`). vLLM, TGI y Ollama no estan mencionados en la documentacion publicada.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-chonk-GGUF (este repo) | 753.329.952.770 | no disponible | sin benchmarks | `other` (upstream zai-org) | Hub, 8317 descargas |
| zai-org/GLM-5.4 (base) | 754B | no disponible | no disponible | licencia upstream | Hub |
| V3sr/GLM-5.4-DFlash2-chonk-GGUF | no disponible | no disponible | no disponible (drafters) | no disponible | Hub |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables suficientes en la informacion proporcionada (mismo tamano o misma tarea con benchmarks publicados).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el repo no incluye evaluacion de sesgos ni de comportamiento instruct en castellano.
- Alucinacion: no hay metricas publicadas; para un 754B en cuantizaciones IQ1/IQ2 debe esperarse degradacion respecto a BF16/MXFP8, aunque el autor no ha publicado KLD.
- El autor recomienda elegir IQ1_S, IQ2_XS o IQ3_XS y no mezclar splits de distintas cuantizaciones; cargar `00001` y dejar el resto en el mismo directorio.
- Restriccion de licencia: el campo `license: other` con remision a la licencia upstream de `zai-org/GLM-5.4`; no se describe el uso comercial en la documentacion disponible. Debe consultarse la licencia de zai-org antes de produccion.
- La cuantizacion Q4_K_M esta en cola y no es utilizable (0/14 splits).
- No se documentan idiomas soportados; no es seguro asumir castellano como idioma fuerte.
- Los tamaños de paquete (169-308 GiB) complican el almacenamiento y la transferencia; el despliegue monogpu requiere NVMe rapido y politicas de paginacion bien afinadas.
- Verificacion limitada: comprobacion estructural con `gguf.GGUFReader` y checksums, pero sin evaluacion de calidad.
- El repo pertenece a la organizacion `V3sr`, no a `zai-org`; conviene distinguir el modelo upstream (base) de esta cuantizacion comunitaria.

## Enlaces

- Repo Hugging Face: https://huggingface.co/V3sr/GLM-5.4-chonk-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Drafters para decodificacion especulativa: https://huggingface.co/V3sr/GLM-5.4-DFlash2-chonk-GGUF
- chonk.cpp (repositorio): https://github.com/V3sr/chonk.cpp
- Discusion sobre esta conversion: https://github.com/V3sr/chonk.cpp/discussions/18
- Coleccion de paquetes MoE verificados: https://huggingface.co/collections/V3sr/chonkcpp-verified-single-gpu-moe-packs-6b2c3c4862fe30a887bae8be
- Contacto del autor: andy@v3sr.ca
