# palmfuture/Qwen4-35B-A3B-GPTQ-Int4

## Resumen

Qwen4-35B-A3B-GPTQ-Int4 es una cuantizacion comunitaria de tipo GPTQ INT4 del modelo multimodal Qwen4-35B-A3B de Alibaba (familia Qwen), publicada por el usuario palmfuture. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y aproximadamente 3B parametros activos por token, que procesa tanto imagen como texto (pipeline image-text-to-text) y esta pensado para despliegues de contexto muy largo. La cuantizacion reduce los pesos de los expertos enrutados a 4 bits (W4A16, simetrica) manteniendo en BF16 el resto de componentes, lo que permite servirlo en hardware de consumo.

El atractivo principal de esta build es su receta de despliegue: segun la model card, el modelo se sirve en 4x RTX 3060 de 12 GB con 500K tokens de contexto, 8 peticiones concurrentes, vision activada y decodificacion especulativa MTP, usando unos 6,5 GiB de pesos por tarjeta. La tabla de embeddings n-gram (PLE) de 20B parametros no se cuantiza y se lee desde disco en tiempo de ejecucion, por lo que no consume VRAM ni RAM fijada. Es una build no oficial, no afiliada a Qwen/Alibaba ni a vLLM.

La relevancia actual reside en que demuestra que un MoE multimodal de esta escala puede ejecutarse en GPUs consumer con contexto de 500K, a costa de una perdida de calidad medible (KL 0,084 frente a BF16 y 93,18% de acuerdo en top-1). Existe una variante `g32-th` con `lm_head` ajustado para tailandes y una rama `g128` previa con mayor grupo de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con Qwen Sparse Attention + indexer, Gated DeltaNet, shared experts, hyper-connections y capa MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card describe 35B en el nombre y ~32,2B en expertos enrutados + 20,5B en tabla n-gram (PLE) |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | 500K tokens (segun la receta de despliegue de la model card) |
| Tipos de cuantizacion | GPTQ INT4 simetrica, W4A16, solo expertos enrutados; grupo 32 (`main`, `g32-th`) o grupo 128 (`g128`); resto en BF16 |
| Idiomas soportados | en, th, zh, multilingual (segun tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), con shards `model-0000*-of-00009.safetensors`, `model-mtpq.safetensors` y `ple-*.safetensors` (128 shards de la tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos enrutados por capa (gate/up/down), ademas de expertos compartidos, routers, hyper-connections y proyecciones PLE. Incorpora Qwen Sparse Attention con un indexer, una capa Gated DeltaNet y una capa MTP (Multi-Token Prediction) que actua como borrador para decodificacion especulativa. Dispone de un encoder de vision de aproximadamente 0,4B parametros y de una tabla de embeddings n-gram (PLE) de 20,5B parametros en la capa 1, distribuida en 128 shards.

Esta build concreta no reentrena el modelo: cuantiza a INT4 GPTQ (simetrica, W4A16) unicamente los expertos enrutados de las 40 capas y los expertos de la capa MTP. El resto de tensores (atencion, Gated DeltaNet, expertos compartidos, routers, hyper-connections, proyecciones PLE, embeddings, `lm_head` y encoder de vision) permanece en BF16. La tabla n-gram no se cuantiza y vLLM la lee desde disco mediante `--engram-config '{"disk_offload":true}'`, de modo que no ocupa VRAM ni RAM fijada. La rama `g32-th` modifica solo el `lm_head` para ajuste en tailandes; la rama `g128` usa grupo 128 y mantiene la capa MTP en BF16. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): procesa imagenes junto con texto de entrada.
- Generacion de codigo, matematicas y llamadas a herramientas (tool calls), evaluados en el conjunto de calidad de la model card.
- Modo thinking activable y desactivable (la evaluacion KL se hizo con thinking on y off).
- Decodificacion especulativa mediante capa MTP, con borradores verificados por el modelo principal.
- Contexto largo de hasta 500K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: ingles, tailandes, chino y otros idiomas; la rama `g32-th` reduce la contaminacion de escrituras no tailandesas en respuestas en tailandes.
- Compatibilidad con vLLM y con `endpoints_compatible` (segun tags), ademas de transformers.
- Soporte de agentes y razonamiento multi-paso a traves de tool calling.

## Casos de uso

- Atencion al cliente automatizada: con 500K tokens de contexto y 8 peticiones concurrentes en 4x RTX 3060, el modelo puede mantener historiales largos y multiples conversaciones simultaneas sin recortar contexto.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre informes, facturas o capturas combinando vision y contexto largo.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines que requieran llamadas a funciones y verificacion de resultados, con la capa MTP acelerando la generacion.
- Asistentes en tailandes: la rama `g32-th` esta disenada para usuarios que escriben en tailandes, evitando que aparezcan palabras en chino, vietnamita u otras escrituras en las respuestas.
- Razonamiento matematico y tareas de thinking: el modo thinking permite cadenas de razonamiento para problemas de matematicas y logica, con KL bajo medido en el conjunto de math (0,015 en `main`).
- Despliegue en laboratorios con hardware limitado: la receta de 4x RTX 3060 12 GB con offload de la tabla n-gram a disco hace viable servir un MoE de 35B en equipos de consumo.
- Procesamiento multilingue: cubre ingles, chino y otros idiomas para tareas de traduccion o generacion, con la salvedad de que el ajuste tailandes es especifico de `g32-th`.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de fidelidad frente al modelo BF16, medidas sobre 80.189 tokens de respuesta con KV cache NVFP4 en 4x RTX 3060:

| Metrica | g128 | main |
|---|---|---|
| KL media (BF16 ‖ build) | 0,1086 | 0,0843 |
| Acuerdo top-1 | 92,04% | 93,18% |
| KL ingles / tailandes tecnico / otros idiomas | 0,162 / 0,084 / 0,145 | 0,131 / 0,062 / 0,103 |
| KL codigo / matematicas / tool calls | 0,032 / 0,020 / 0,025 | 0,024 / 0,015 / 0,018 |

En tokens donde BF16 asigna al menos 95% de probabilidad a su primera opcion (68% de los tokens), `main` elige un token distinto solo el 0,3% de las veces. Para `g32-th` no se midio KL porque el `lm_head` cambia la salida en tailandes de forma deliberada. En la prueba de 768 historias en tailandes, `g32-th` reduce la aparicion de caracteres chinos/japoneses/coreanos/cirilicos a 5/3 (frente a 30/6 en `g128`), letras vietnamitas a 2/0 (frente a 95/54) y otras escrituras a 0/0 (frente a 29/13).

## Requisitos de hardware

- VRAM estimada: unos 6,5 GiB de pesos por tarjeta en el despliegue de referencia con 4x RTX 3060 12 GB; los tensores del modelo en `main`/`g32-th` suman 25,9 GB, mas 41 GB de tabla n-gram leida desde disco.
- GPUs recomendadas: RTX 3060 12 GB (4 unidades, configuracion validada por el autor); no se detallan otras configuraciones en la informacion disponible.
- Cabe en GPU consumer: si, segun la receta del autor, en 4x RTX 3060 12 GB.
- Opciones de despliegue: vLLM (con `--engram-config '{"disk_offload":true}'` y KV cache NVFP4) y transformers; la rama `g128` esta pensada para vLLM 0.34.0 con su configuracion por defecto.
- Almacenamiento: los ficheros de la tabla n-gram (41 GB) deben residir en un NVMe para el offload a disco.
- Latencia y throughput: no disponible; la model card menciona 8 peticiones concurrentes y decodificacion especulativa MTP, pero no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-Int4 (`main`) | ~56,8B totales, ~3B activos | 500K | apache-2.0 | Hugging Face (palmfuture) | Cuantizacion INT4 de expertos; KL 0,0843 |
| Qwen4-35B-A3B-GPTQ-Int4 (`g128`) | ~56,8B totales, ~3B activos | 500K | apache-2.0 | Hugging Face (palmfuture) | Grupo 128, MTP en BF16; KL 0,1086; 888.659 tokens de KV pool |
| Qwen4-35B-A3B-GPTQ-Int4 (`g32-th`) | ~56,8B totales, ~3B activos | 500K | apache-2.0 | Hugging Face (palmfuture) | `lm_head` ajustado para tailandes |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (nombre), ~56,8B segun safetensors | no disponible | apache-2.0 (segun modelo base) | Hugging Face (Qwen) | Modelo de referencia sin cuantizar |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es una build no oficial de la comunidad, no afiliada a Qwen/Alibaba ni a vLLM; no hay garantia de soporte.
- La cuantizacion introduce perdida de calidad: KL 0,0843 y 93,18% de acuerdo top-1 frente a BF16 en `main`; la rama `g128` es peor (KL 0,1086).
- La tabla n-gram (41 GB) debe estar en disco NVMe y se lee en tiempo de ejecucion; sin ese almacenamiento el despliegue no funciona como se describe.
- No existe el shard `model-00002-of-0000N.safetensors` en ninguna rama; hay que usar `model.safetensors.index.json` como referencia y no asumir una numeracion completa.
- Las tres ramas comparten los ficheros `ple-*.safetensors`; al descargar varias ramas conviene enlazar o copiar los ficheros compartidos para no duplicar 41 GB.
- `g32-th` cambia deliberadamente la salida en tailandes; su KL no se ha medido y no es adecuada si se busca maxima fidelidad al BF16.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma mas alla de los idiomas listados.
- Licencia apache-2.0 permite uso comercial, pero al ser una cuantizacion conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No se han publicado cifras de latencia ni throughput, lo que dificulta estimar costes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Rama g128: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/g128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio con scripts de serving, parches y resultados: https://github.com/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Resultados de la prueba en tailandes: https://github.com/palmfut (enlace truncado en la informacion disponible)
