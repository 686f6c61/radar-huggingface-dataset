# rickybrent/GLM-Steam-320B-A18B-v2-FP8-HYPERFLARE-TP4-gb10

## Resumen

GLM-Steam-320B-A18B-v2-FP8-HYPERFLARE-TP4-gb10 es un paquete de despliegue preparado para Hyperflare, no un modelo entrenado desde cero. Empaqueta el finetune TheDrummer/GLM-Steam-320B-A18B-v2-FP8 (derivado de la familia GLM-5.3) en un formato listo para ejecutarse sobre cuatro DGX Spark (GB10/SM121, 121 GiB de memoria unificada cada uno) mediante paralelismo tensorial TP4 sobre un anillo RoCE ConnectX-7, con paralelismo de contexto 4 y decodificación especulativa MTP-5. El autor del paquete es el usuario de Hugging Face rickybrent, que se limita a convertir, validar y empaquetar trabajo upstream.

El modelo subyacente es un Mixture-of-Experts de 320B parámetros totales con 18B activos por token (la nomenclatura A18B lo indica), orientado a contexto largo y capacidades de visión (pipeline image-text-to-text). El paquete mantiene byte-exactos los tensores densos en block-FP8, los pesos KDA, los expertos compartidos y la torre de visión, y convierte únicamente los expertos enrutados y MTP a MXFP8 para que el MoE fusionado pueda cargarlos. No hay paso a FP4.

Su relevancia es operativa: demuestra cómo servir un MoE de 320B con ventana de 1.048.576 tokens por petición y 32 peticiones concurrentes sobre hardware de consumo profesional (cuatro GB10), algo que normalmente requiere clústeres de GPUs de centro de datos. El repositorio ocupa 347,9 GB y se publica bajo licencia MIT, con solo 2 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (GLM-5.3), con torre de visión y módulos MTP para decodificación especulativa |
| Parametros totales | 320B (según nomenclatura del modelo) |
| Parametros activos | 18B (según nomenclatura A18B) |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | Block-FP8 denso (byte-exacto del origen) + MXFP8 en expertos enrutados y MTP; sin FP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (payload format v2, prepared model contract 3), layout `weights/tp4/rank-{0..3}/` y `deployments/<id>/rank-{0..3}/` |
| Tamano del paquete | 324 GiB / 347.878.233.587 bytes en 202 payloads |
| Hardware objetivo | 4 × DGX Spark (GB10 / SM121, 121 GiB unificados), un rank por host |
| Paralelismo | TP4 + context parallelism 4, anillo RoCE (ABI 14) |
| Especulación | MTP-only, 5 drafts, verificación adaptativa, capacidad de tokens 128 |
| Visión | 4 slots de features, 4 imágenes |
| KV en carga | 22,4 GiB, 13.440.000 tokens, 13.125 páginas, 509 slots de snapshot compartido |
| Carga por rank | 88,01 GiB de dispositivo (84,02 GiB de pesos), 407,7 MiB mapeados en host |
| Concurrencia | 32 peticiones, prefill en chunks de 2048 tokens |
| Kernels | 7.297 kernels en 7.255 módulos, 104 grafos, `--autotune-effort off` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia GLM-5.3 con 320B parámetros totales y 18B activos, lo que implica enrutamiento disperso por token. El paquete incluye además una torre de visión (pipeline image-text-to-text), pesos KDA y módulos MTP (multi-token prediction) usados para decodificación especulativa con 5 drafts y verificación adaptativa. El despliegue aplica TP4 combinado con paralelismo de contexto 4 sobre un anillo RoCE con dos rails directos por vecino, sin sharding por filas en prefill ni atención.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de datos ni si hubo RLHF o DPO en el modelo base. Lo que sí documenta el paquete es el proceso de conversión: parte del release FP8 de TheDrummer, conserva byte-exactos los tensores densos block-FP8, los pesos KDA, los expertos compartidos y la torre de visión, y convierte solo los expertos enrutados y MTP a MXFP8 para permitir la carga del MoE fusionado. La preparación se realizó con Hyperflare v0.5.2 (commit cc0a49d) y recetas de local-inference-lab, incluyendo parches para el `conv1d.weight` en F32 y una guarda de logprob especulativa en grafo completo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento: la plantilla de chat abre etiquetas think de forma incondicional y usa `reasoning_effort: "high"` por defecto; se puede limitar con `"reasoning_effort": "low"` o `"thinking_token_budget": 1`.
- Procesamiento de imagen y texto (image-text-to-text): soporta hasta 4 imágenes con 4 slots de features.
- Contexto largo extremo: 1.048.576 tokens por petición, adecuado para documentos completos o repositorios de código.
- Decodificación especulativa MTP con 5 drafts y verificación adaptativa, orientada a reducir latencia de decodificación.
- Servicio compatible con API OpenAI (`/v1`) a través de Hyperflare, con alias servido `GLM-Steam-320B-A18B-v2`.
- Concurrencia de 32 peticiones con prefill en chunks de 2048 tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de repositorios completos: con 1.048.576 tokens de contexto se puede ingerir un monorepo entero o una base de código extensa en una sola petición para tareas de revisión, resumen o búsqueda semántica interna, sin trocear el contenido.
- Procesamiento de documentación técnica y contractual: ingerir manuales, pliegos o expedientes de cientos de miles de tokens y hacer preguntas cruzadas sobre ellos, aprovechando la ventana completa y la concurrencia de 32 peticiones para atender a varios usuarios a la vez.
- Asistencia multimodal sobre capturas y diagramas: la torre de visión con 4 imágenes por petición permite interpretar diagramas de arquitectura, capturas de pantalla de errores o figuras de papers junto a texto de contexto largo.
- Razonamiento con modo de pensamiento controlado: para tareas de análisis que requieren cadena de razonamiento se usa `reasoning_effort: "high"`; para respuestas rápidas en producción se limita con `reasoning_effort: "low"` o `thinking_token_budget: 1`, ajustando coste y latencia.
- Despliegue on-premise en cuatro estaciones GB10: equipos con cuatro DGX Spark pueden servir el modelo sin depender de la nube, útil en entornos con requisitos de soberanía de datos o sin conectividad externa.
- Evaluación de modelos GLM en laboratorio: investigadores que quieran medir comportamiento de un MoE de 320B con contexto de 1M tokens y visión sobre hardware de sobremesa pueden reproducir el entorno con el paquete y las versiones fijadas de Hyperflare.
- Prototipado de pipelines con API OpenAI: al exponer un endpoint compatible, se puede conectar a clientes y frameworks existentes (SDKs de OpenAI, orquestadores de agentes) sin adaptadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que existen informes de validación y benchmark en la rama `main`, y describe la metodología de medida (TTFT en frío desde cliente local para prefill, celdas de decodificación de 20 segundos a 256 tokens de salida, rank 0 en spark1 y ranks 1-3 en spark2, spark3 y spark0, con `--max-concurrency 32` y `--mtp-draft-tokens 5`), pero el texto proporcionado se interrumpe antes de incluir las cifras. No se inventan valores.

## Requisitos de hardware

- Hardware mínimo: 4 × DGX Spark (GB10 / SM121) con 121 GiB de memoria unificada cada una, un rank por host, interconectadas en anillo RoCE ConnectX-7 con dos rails directos por vecino.
- Memoria por rank: 88,01 GiB de dispositivo, de los cuales 84,02 GiB son pesos; 407,7 MiB mapeados en host.
- KV cache en carga: 22,4 GiB para 13.440.000 tokens y 13.125 páginas, con 509 slots de snapshot compartido (limitado por memoria).
- No cabe en una GPU de consumo convencional (RTX 4090, etc.): el paquete está dimensionado para cuatro hosts GB10 y un total de 324 GiB de payload.
- Despliegue: exclusivamente mediante Hyperflare (`flare run`), versión stock v0.5.2 o superior que mantenga el contrato payload/core y RoCE ABI 14. No requiere Python, fork ni runner personalizado en los hosts de servicio.
- Orden de ranks crítico: en el anillo usado, el orden de cable es spark1 → spark2 → spark3 → spark0 → spark1, de modo que rank 0 es spark1 y rank 1 es spark2; un orden incorrecto falla en `Admit checkpoint range readers` con `no fabric link from rank 0 to rank 3`.
- `--roce-switch-only` solo es viable si todos los ranks comparten subred, lo que no ocurre en este anillo.
- Latencia y throughput: la model card describe la metodología de medida pero las cifras no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-Steam-320B-A18B-v2-FP8-HYPERFLARE-TP4-gb10 (este) | 320B totales / 18B activos | 1.048.576 | MIT | Hugging Face, 2 descargas | Paquete de despliegue para 4 × DGX Spark, FP8/MXFP8, visión |
| TheDrummer/GLM-Steam-320B-A18B-v2-FP8 (base) | 320B totales / 18B activos | no disponible | no disponible | Hugging Face | Release FP8 upstream del que deriva este paquete; sin empaquetado TP4 |
| Variante NVFP4 TP2 del mismo modelo | 320B totales / 18B activos | no disponible | no disponible | mencionada en la model card | Cuantización FP4 para TP2, no incluida en este repositorio |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Este repositorio es un paquete de despliegue, no un modelo original: el autor no reclama autoría sobre el modelo, el finetune, la cuantización, el runtime, las recetas ni los kernels.
- Solo funciona en el hardware objetivo (4 × DGX Spark GB10) con Hyperflare; no es portable a otros backends como vLLM, llama.cpp, Ollama o TGI según la información disponible.
- El orden de asignación de ranks debe respetar el cableado del anillo RoCE; un orden incorrecto impide la preparación del checkpoint.
- La plantilla de chat abre etiquetas think de forma incondicional e ignora `enable_thinking: false`; para limitar el razonamiento hay que usar `reasoning_effort: "low"` o `thinking_token_budget: 1`.
- El contexto máximo de 1.048.576 tokens está limitado en la práctica por la KV cache cargada (13.440.000 tokens totales compartidos entre 32 peticiones concurrentes y 509 slots de snapshot), no por petición individual ilimitada.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un finetune comunitario (TheDrummer) sobre GLM-5.3, hereda las características del modelo base, que no se detallan.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base y del finetune upstream antes de producción.
- El paquete requiere aceptar la licencia del modelo y el publisher `rickybrent` en el primer uso.
- Madurez muy baja: 2 descargas y 0 likes, creado y actualizado el mismo día (2026-12-03), sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rickybrent/GLM-Steam-320B-A18B-v2-FP8-HYPERFLARE-TP4-gb10
- Modelo base: https://huggingface.co/TheDrummer/GLM-Steam-320B-A18B-v2-FP8
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
