# omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF

## Resumen

Qwen4-35B-A3B-llama_cpp-GGUF es un conjunto de builds cuantizados en formato GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. Lo publica el usuario omko-ai bajo el recetario Omko Fit v1, con el objetivo de ofrecer versiones ejecutables en llama.cpp (build b12969 o superior) que conserven la mayor fidelidad posible respecto al modelo original en BF16.

El paquete incluye cuatro cuantizaciones (IQ2_XS, IQ2_S, IQ4_XS y Q4_K_M) mas un codificador de vision en F16 de 0,9 GB, y permite, segun el autor, ejecutar el modelo con contexto de 131.072 tokens, cabecera de decodificacion especulativa MTP y soporte de imagen dentro de una GPU de 16 GB (en Linux con CUDA). Su relevancia actual radica en que acerca un MoE de 35B con entrada de texto e imagen a hardware de consumo, un escenario que hasta hace poco requeria entre 40 y 70 GB de VRAM.

El repositorio acumula 32.582 descargas y 11 likes, con un tamano total de 118,1 GB repartidos entre los distintos archivos GGUF. La licencia declarada es OOML, una licencia propia distinta de las habituales del ecosistema open source, lo que exige revisarla antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer; el modelo base Qwen4-35B-A3B, cuantizado a GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35B segun la nomenclatura y la model card |
| Parametros activos | 3B por token |
| Longitud de contexto | 131.072 tokens (segun la model card) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ4_XS y Q4_K_M (Omko Fit v1); codificador de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | OOML (license_name: ooml, license_link: LICENSE); el Hub la etiqueta como "other" |
| Formato de pesos | GGUF |

Archivos publicados:

| Archivo | Tamano | Descripcion |
|---|---|---|
| Qwen4-35B-A3B-llama_cpp-IQ2_XS-24.5GB.gguf | 24,5 GB | Omko IQ2_XS (build por defecto) |
| Qwen4-35B-A3B-llama_cpp-IQ2_S-25.5GB.gguf | 25,5 GB | Omko IQ2_S |
| Qwen4-35B-A3B-llama_cpp-IQ4_XS-32.0GB.gguf | 32,0 GB | Omko IQ4_XS |
| Qwen4-35B-A3B-llama_cpp-Q4_K_M-35.2GB.gguf | 35,2 GB | Omko Q4_K_M |
| mmproj-Qwen4-35B-A3B-llama_cpp-F16-0.9GB.gguf | 0,9 GB | Codificador de vision para entrada de imagen (todas las builds) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que se traduce en un coste de inferencia por token comparable al de un modelo denso de 3B a efectos de computo, aunque con la huella de memoria de un modelo de 35B. La model card del cuantizador indica soporte de decodificacion especulativa mediante cabecera MTP (multi-token prediction) y de entrada multimodal (texto e imagen) a traves del codificador de vision en F16.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens procesados, la composicion de los datos ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el numero de expertos ni la estrategia de enrutamiento. Sobre la cuantizacion, el autor indica que aplica su recetario Omko Fit v1 y que evalua cada build frente al modelo original en BF16 sobre 854.335 tokens generados por el propio modelo a partir de 600 prompts de chat publico, codigo, uso de herramientas, matematicas y multilingues, sin que esos prompts se emplearan en la construccion de las cuantizaciones.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline image-text-to-text, tag "conversational").
- Comprension de imagenes: la build incluye un codificador de vision F16 de 0,9 GB que se carga con el modelo para aceptar entrada de imagen junto al texto.
- Razonamiento y matematicas: el conjunto de evaluacion del autor incluye prompts de matematicas y razonamiento, lo que sugiere capacidad en esas areas, aunque no se publican resultados de benchmarks.
- Generacion de codigo: evaluada implicitamente por el autor en su protocolo de medicion (prompts de coding).
- Uso de herramientas (tool calling): los prompts de evaluacion incluyen tool-use, lo que indica soporte para llamadas a funciones, aunque no se detalla el formato exacto.
- Capacidad multilingue: el protocolo de medicion incluye prompts multilingues, pero no se publica la lista de idiomas soportados por el modelo base.
- Contexto largo: hasta 131.072 tokens segun la model card.
- Decodificacion especulativa: soporte de cabecera MTP en las builds de llama.cpp.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el repositorio se puede servir mediante los endpoints de Hugging Face.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con historiales de hasta 131.072 tokens, lo que permite arrastrar el contexto completo de una incidencia sin resumir ni truncar, usando la build IQ2_XS en un servidor con GPU de 16 GB.
- Asistente multimodal de soporte tecnico: con el codificador de vision F16 cargado, el modelo puede recibir capturas de pantalla o fotos de errores y responder en texto, un flujo util para mesas de ayuda que reciben evidencia visual.
- Generacion de codigo en pipelines de CI/CD: el modelo puede integrarse como paso de revision de codigo o generacion de parches, aprovechando su capacidad de tool calling para consultar el estado de un repositorio o ejecutar comandos mediante un agente externo.
- Agente de automatizacion con varios pasos: la combinacion de contexto de 131.072 tokens y soporte de tool calling permite mantener el estado de tareas largas (busqueda en base documental, consultas a APIs, escritura de resultados) sin perder el hilo entre iteraciones.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o tablas escaneadas combinando la entrada de imagen con la salida de texto estructurado, en despliegues de un solo nodo con GPU de 24 GB para la build Q4_K_M.
- Despliegue en portatil o estacion de trabajo con 16 GB de VRAM: la build IQ2_S (25,5 GB en disco) mas el codificador de vision cabe, segun el autor, en una GPU de 16 GB con contexto completo y cabecera MTP, lo que permite prototipar un asistente local sin infraestructura de servidor.
- Analisis de codigo con contexto de repositorio extenso: el contexto de 131.072 tokens permite cargar varios ficheros de un proyecto y responder preguntas o proponer refactorizaciones sobre ellos sin trocear el codigo.
- Evaluacion comparativa de cuantizaciones: los datos de la model card (same top token y KLD) permiten elegir entre irrelevancia y fidelidad segun el presupuesto de memoria, y sirven de referencia para laboratorios que quieran validar sus propias cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo original en BF16, medidas sobre 854.335 tokens: "same top token" (frecuencia con la que la build elige el mismo siguiente token que el original) y KLD medio (divergencia de las probabilidades del siguiente token respecto al original, considerando sus 1.024 tokens mas probables; menor es mejor).

| Build | Tamano (GB) | Same top token | Mean KLD |
|---|---|---|---|
| bartowski IQ2_XS | 12,05 | 80,3 % | 0,421 |
| Omko IQ2_XS | 12,95 | 86,2 % | 0,211 |
| Unsloth UD-IQ2_XS | 12,95 | 85,5 % | 0,223 |
| bartowski IQ2_S | 13,02 | 81,6 % | 0,381 |
| ISTA IQ2_S | 13,38 | 84,8 % | 0,274 |
| bartowski IQ2_M | 14,00 | 83,6 % | 0,310 |
| Omko IQ2_S | 14,02 | 87,8 % | 0,171 |
| Unsloth UD-IQ2_S | 14,02 | 86,8 % | 0,185 |
| ISTA Q2_K_XL | 14,45 | 86,8 % | 0,212 |
| ISTA IQ3_XXS | 15,53 | 88,5 % | 0,164 |
| ISTA IQ3_S | 16,60 | 89,8 % | 0,132 |
| Omko IQ4_XS | 20,52 | 92,6 % | 0,065 |
| Unsloth UD-IQ4_XS | 20,52 | 92,1 % | 0,077 |
| bartowski IQ4_XS | 20,70 | 92,1 % | 0,079 |
| bartowski Q4_K_M | 23,23 | 92,6 % | 0,069 |
| Omko Q4_K_M | 23,66 | 93,5 % | 0,052 |
| Unsloth UD-Q4_K_M | 23,66 | 93,3 % | 0,057 |

Notas sobre la tabla: los tamanos excluyen la tabla de embeddings n-gram de 11,5 GB que llevan todas las builds; los tamanos de la tabla no coinciden exactamente con los de los archivos publicados (por ejemplo, Omko IQ2_XS figura con 12,95 GB en la tabla y el archivo se llama 24.5GB).gguf), diferencia que el autor no explica. Las cifras de KLD solo son comparables dentro de la misma columna, ya que dependen del texto de evaluacion.

## Requisitos de hardware

- VRAM estimada: el autor afirma que las builds Omko IQ2_XS e IQ2_S caben en una GPU de 16 GB junto con el contexto de 131.072 tokens y la cabecera MTP, en Linux con CUDA; Conviene anadir margen para la cache KV, cuya tamano exacto no se detalla.
- GPU recomendadas: el fabricante de llama.cpp soporta cualquier GPU o CPU compatible con llama.cpp; para las builds de 2 bits se asume una GPU de 16 GB (RTX 4080, RTX 4090 con margen amplio, A10, L4). Para Q4_K_M (35,2 GB en disco) haria falta una GPU de 48 GB (A6000, L40S, A100 80 GB) o descargar parte de las capas a CPU.
- Cabe en GPU de consumo: si, segun el autor, las builds IQ2 en una GPU de 16 GB; las IQ4_XS y Q4_K_M en GPU de 24 GB (RTX 3090, RTX 4090) con margen limitado para el contexto.
- Opciones de despliegue: llama.cpp (build b12969 o superior, con binarios Vulkan para Linux y Windows), y por extension Ollama o cualquier servidor que consuma GGUF; tambien se puede servir mediante los endpoints de Hugging Face segun los tags del repositorio.
- Latencia y throughput estimados: no disponible.
- Requisito de plataforma para el modo de 16 GB: Linux con CUDA segun el autor.

## Comparativa con modelos similares

No hay datos publicados de modelos comparables en cuanto a benchmarks de tareas. La comparativa disponible es entre cuantizaciones del mismo modelo base, facilitada por el autor:

| Build | Tamano (GB) | Same top token | Mean KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omko IQ2_XS | 12,95 | 86,2 % | 0,211 | OOML | Hugging Face (omko-ai) |
| bartowski IQ2_XS | 12,05 | 80,3 % | 0,421 | No disponible | Hugging Face |
| Unsloth UD-IQ2_XS | 12,95 | 85,5 % | 0,223 | No disponible | Hugging Face |
| Omko Q4_K_M | 23,66 | 93,5 % | 0,052 | OOML | Hugging Face (omko-ai) |
| Unsloth UD-Q4_K_M | 23,66 | 93,3 % | 0,057 | No disponible | Hugging Face |
| bartowski Q4_K_M | 23,23 | 92,6 % | 0,069 | No disponible | Hugging Face |

En terminos de fidelidad por tamano, las builds Omko superan a las de bartowski en IQ2_XS y Q4_K_M, y empatan o mejoran ligeramente a las de Unsloth en IQ2_XS, IQ2_S, IQ4_XS y Q4_K_M. No se dispone de comparaciones con modelos alternativos de la misma categoria (MoE de ~30B a 40B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia OOML: es una licencia propia del autor y no una licencia open source estandar (Apache 2.0, MIT, Llama, Gemma); hay que leer el archivo LICENSE antes de usarla comercialmente, ya que el Hub la etiqueta como "other".
- No se documenta el modelo base mas alla de su identificador (Qwen/Qwen4-35B-A3B), por lo que las obligaciones de la licencia del modelo base podrian heredarse.
- Riesgo de cuantizacion: incluso la build de mayor fidelidad (Omko Q4_K_M) tiene un 93,5 % de same top token, lo que implica que aproximadamente 1 de cada 15 tokens predichos puede diferir del modelo original; en las builds de 2 bits la divergencia es mayor (86,2 % a 87,8 %).
- Riesgo de alucinacion: no consta evaluacion especifica de alucinacion en la informacion disponible; el modelo base es un MoE de 3B activos y su comportamiento en tareas factograficas no esta documentado aqui.
- Idiomas: no se publica la lista de idiomas soportados; la evaluacion del autor usa prompts multilingues pero no detalla cobertura.
- Contexto largo real: aunque el autor afirma soporte de 131.072 tokens, no se publican mediciones de degradacion de calidad en ventanas cercanas a ese limite.
- Dependencia de version: se requiere llama.cpp build b12969 o superior; versiones anteriores no estan soportadas.
- Tamano de disco: el repo ocupa 118,1 GB; el archivo por defecto (IQ2_XS) pesa 24,5 GB, mas que las cifras de la tabla comparativa, lo que puede llevar a confusion al planificar almacenamiento.
- Soporte de plataforma para el modo de 16 GB: limitado a Linux con CUDA segun el autor; en Windows o sin CUDA no esta garantizado.
- Cifras no reproducibles fuera del contexto del autor: las metricas KLD se midieron con un texto y un binario concretos y solo son comparables dentro de su propia tabla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia (archivo LICENSE del repo): https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF/blob/main/LICENSE
- Recetario Omko Fit v1: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
