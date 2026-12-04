# palmfuture/Qwen4-35B-A3B-GPTQ-Int4

## Resumen

Qwen4-35B-A3B-GPTQ-Int4 es una compilación comunitaria cuantizada a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B de Alibaba Qwen. Se trata de una arquitectura MoE (mixture of experts) con 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token, capaz de procesar imagen y texto (pipeline image-text-to-text) y con una ventana de contexto anunciada de hasta 500.000 tokens. El autor, palmfuture, publica esta versión GPTQ INT4 con el objetivo de hacer viable el despliegue del modelo en hardware de consumo: según la model card, se ha probado en 4x RTX 3060 de 12 GB con vLLM 0.34.0.

La innovación principal de esta build es que solo cuantiza los expertos enrutados (32.200 millones de parámetros) a INT4 con GPTQ (group 128, simétrico), mientras que el resto de componentes se mantienen en BF16. Destaca especialmente el tratamiento de la tabla de embeddings n-gram (PLE), de 20.500 millones de parámetros, que no se cuantiza y se lee desde disco en tiempo de ejecución mediante offload, de modo que no consume VRAM ni RAM fijada. Esto reduce los pesos residentes en GPU a unos 6,2 GiB por tarjeta con tensor parallel 4.

El modelo es relevante porque demuestra que un MoE multimodal de ~57B con contexto de 500K puede servirse en cuatro GPUs consumer de gama media, algo impensable en BF16. La licencia Apache 2.0 facilita su uso comercial, y la build incluye scripts de despliegue, parches de all-reduce y resultados de benchmarks de calidad frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con Qwen Sparse Attention + indexer, Gated DeltaNet, shared experts, hyper-connections, MTP, vision encoder) |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B según nomenclatura del autor, con tabla n-gram PLE de 20,5B |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | Hasta 500.000 tokens (configurado en vLLM con `--max-model-len 500000`) |
| Tipos de cuantizacion | GPTQ INT4 (4 bits, group 128, simétrico, w4a16) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | en, th, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards `model-0000*-of-00008.safetensors` + 41 GB de shards `ple-*.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y 256 expertos por capa en los bloques enrutados, más expertos compartidos, routers y proyecciones PLE. Incorpora Qwen Sparse Attention con un indexer dedicado, capas Gated DeltaNet, hyper-connections y una capa MTP (multi-token prediction) que habilita decodificación especulativa. El encoder de visión (~0,4B de parámetros) procesa imágenes junto al texto. La tabla n-gram PLE (20,5B, capa 1, 128 shards) actúa como memoria de embeddings de n-gramas leída desde disco.

Esta build concreta no reentrena el modelo: parte de los pesos BF16 publicados por Qwen y aplica cuantización GPTQ sobre los tensores de los expertos enrutados (gate/up/down) con calibración, manteniendo en BF16 atención, DeltaNet, expertos compartidos, routers, hyper-connections, proyecciones PLE, embeddings, `lm_head`, capa MTP y encoder de visión. El autor reporta que GPTQ frente a round-to-nearest (RTN) reduce aproximadamente 5 veces el cambio de NLL en tailandés y mejora 2,3 puntos la concordancia top-1. No se dispone de información sobre el dataset de calibración, el número de tokens de entrenamiento del modelo base ni detalles de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 500.000 tokens.
- Procesamiento de imagen y texto (image-text-to-text): el pipeline acepta entradas multimodales con un encoder de visión de ~0,4B.
- Razonamiento y matemáticas, con modo de razonamiento configurable mediante el parser `qwen3` en vLLM.
- Generación de código y soporte de tool calling / function calling (`--enable-auto-tool-choice --tool-call-parser qwen3_coder`).
- Capacidades de agente y razonamiento multi-paso, con sesiones de agente y herramientas evaluadas por el autor.
- Decodificación especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens=1` e `index_share_for_mtp_iteration`.
- Capacidades multilingües: inglés, tailandés, chino y otros idiomas (multilingual).
- Soporte de atención dispersa (Qwen Sparse Attention) optimizada para contextos largos.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 500K tokens) gracias a su ventana extendida, lo que permite mantener historiales completos de cliente y documentación de producto en una sola sesión.
- Generación de código en producción: soporta tool calling con el parser `qwen3_coder` y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o resolución de incidencias con acceso a herramientas externas.
- Análisis de documentos extensos con imágenes: al ser image-text-to-text, puede procesar informes, contratos o manuales escaneados junto a texto largo, extrayendo información estructurada en una sola pasada.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento y contexto largo lo hace adecuado para orquestar tareas que requieren varias llamadas a herramientas y memoria de estado prolongada.
- Asistencia en investigación y análisis de repositorios: con 500K de contexto puede ingerir grandes volúmenes de código o papers y responder preguntas de razonamiento sobre ellos.
- Despliegue en laboratorios con hardware limitado: al caber en 4x RTX 3060 12 GB con ~6,2 GiB por tarjeta, permite experimentar con un MoE multimodal de ~57B sin infraestructura de centro de datos.
- Procesamiento multilingüe (especialmente inglés, chino y tailandés): útil para moderación de contenido, traducción asistida o atención al cliente en mercados asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una evaluación de calidad de la cuantización basada en log-probabilidades por token sobre texto reservado (43 muestras, 39.870 posiciones, 13.887 en tailandés), comparando con el modelo BF16 servido en vLLM 0.34.0:

| Build | NLL change (global) | Top-1 agreement (global) | NLL change (tailandés) | Mean abs. log-prob diff (tailandés) | Top-1 agreement (tailandés) |
|---|---|---|---|---|---|
| Este repo (expertos GPTQ, tabla n-gram BF16) | -0,006 | 88,7% | +0,007 | 0,312 | 87,2% |
| Expertos GPTQ, tabla n-gram FP8 | -0,001 | 88,9% | +0,011 | 0,317 | 87,4% |
| Expertos RTN (sin calibración), tabla n-gram BF16 | -0,008 | 87,3% | +0,038 | 0,371 | 84,9% |
| Expertos RTN, tabla n-gram FP8 | -0,015 | 87,3% | +0,041 | 0,372 | 84,9% |

El autor advierte que la referencia BF16 se ejecutó en una DGX Spark a TP1 y las builds cuantizadas en 4x RTX 3060 a TP4, por lo que parte de las diferencias se debe a la plataforma. Las muestras de agente/herramientas usan un formato de chat Qwen3.8 y son las más ruidosas.

## Requisitos de hardware

- VRAM estimada: ~6,2 GiB de pesos residentes en GPU por tarjeta con TP4 (4 GPUs). Los 41 GB de tabla n-gram PLE permanecen en disco (NVMe recomendado) y no consumen VRAM ni RAM fijada.
- GPU probadas: 4x RTX 3060 12 GB con vLLM 0.34.0. El autor no reporta pruebas en A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en el配置 probado de 4x RTX 3060 12 GB. No se dispone de datos para configuraciones de menos GPUs o GPUs de gama alta.
- Opciones de despliegue: vLLM 0.34.0 (probado). La model card no menciona pruebas con llama.cpp, Ollama ni TGI; el formato GPTQ w4a16 es compatible con vLLM.
- Flags relevantes de despliegue: `--tensor-parallel-size 4 --enable-expert-parallel --disable-custom-all-reduce`, `--engram-config '{"disk_offload":true}'`, `--kv-cache-dtype fp8`, `--disable-extensible-kv-cache`, `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`, `--speculative-config '{"method":"mtp","num_speculative_tokens":1,"index_share_for_mtp_iteration":true}'`.
- Rendimiento: el autor reporta que MTP=1 con `index_share_for_mtp_iteration` aporta +45 (dato truncado en la información disponible). No se proporcionan cifras completas de throughput o latencia.
- Nota crítica: con TP4 sin expert parallel, la implementación 4-bit Marlin MoE de vLLM 0.34 produce resultados incorrectos (error de log-prob de 0,099 frente a 0,014-0,021 con TP1 o expert parallel). Es obligatorio usar `--enable-expert-parallel`.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-Int4 (este) | 56,8B / ~3B | 500K | Apache 2.0 | Hugging Face (comunidad) | Cuantización GPTQ INT4 de expertos, multimodal, offload de tabla n-gram |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B / ~3B | 500K | Apache 2.0 | Hugging Face (oficial) | Referencia sin cuantizar; requiere mucha más VRAM |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B / ~3B | 500K | Apache 2.0 | Hugging Face (oficial) | Cuantización FP8 oficial de Qwen, incluida la tabla n-gram en FP8 |
| Qwen4-35B-A3B-GPTQ-Int4 con RTN (variante) | 56,8B / ~3B | 500K | Apache 2.0 | Solo como resultado de benchmark | Sin calibración; peor calidad en tailandés |

No se dispone de datos de benchmarks estándar para comparar el rendimiento bruto frente a otras familias de modelos; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Build no oficial: no está afiliada a Qwen/Alibaba ni a vLLM; el soporte y la garantía de calidad dependen del autor comunitario.
- La cuantización INT4 de los expertos introduce degradación medible: 88,7% de concordancia top-1 global y 87,2% en tailandés frente al BF16, con cambio de NLL de -0,006 global y +0,007 en tailandés.
- La tabla n-gram PLE (41 GB) debe residir en disco NVMe; el rendimiento depende de la latencia de lectura de disco en cada paso.
- Requiere flags específicos y no triviales en vLLM 0.34.0; sin `--enable-expert-parallel` a TP4 los resultados son incorrectos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: la evaluación de calidad se centra en inglés, chino y tailandés; el rendimiento en otros idiomas (incluido el español) no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una build derivada conviene verificar los términos del modelo base y de los pesos originales.
- El contexto de 500K requiere configuración de KV cache en fp8 y desactivar la KV cache extensible; con menos VRAM el contexto efectivo se reduce.
- La comparación de calidad se hizo entre plataformas distintas (DGX Spark TP1 frente a 4x RTX 3060 TP4), por lo que las diferencias no son puramente atribuibles a la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GitHub con scripts y resultados: https://github.com/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Script de arranque: https://github.com/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/blob/main/start.sh
