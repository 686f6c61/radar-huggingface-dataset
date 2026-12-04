# Poindexter-Labs/Qwen4-35B-A3B-Lite

## Resumen

Qwen4-35B-A3B-Lite es una cuantizacion y reempaquetado del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicado por Poindexter Labs. Se distribuye como GGUF para inferencia local con llama.cpp y su proposito es reducir el peso en disco y en memoria respecto al GGUF de referencia (Unsloth UD-IQ2_XXS) manteniendo buena parte del rendimiento en tareas de razonamiento y function calling. La rebaja es notable: de 23,40 GB a 15,98 GB (un 31,7% menos), o 17,11 GB si se anade el fichero opcional de decodificacion especulativa MTP-2.

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con capacidad image-text-to-text segun la pipeline declarada. Lite conserva 224 de los 256 expertos enrutados por capa (de ahi el sufijo REAP224) y sigue seleccionando ocho expertos por token. Incorpora un Engram cuantizado a 2 bits (Q2_0) embebido en el GGUF principal y un adaptador AntiLoop de 6 MB que reduce la repeticion durante el razonamiento.

Es relevante para quien quiera ejecutar localmente un MoE de 35B con contexto de 32K y tool calling en hardware de gama alta de consumo, a costa de una perdida medible en AIME 2025 (73,33% frente a 80,00% del stock sin MTP) que se recupera parcialmente al activar MTP-2 (80,00%). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen4-35B-A3B; 224 de 256 expertos enrutados por capa, 8 expertos por token |
| Parametros totales | 35B (modelo base); 3.004.416 parametros reportados en safetensors del repo |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B del base) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue (contexto maximo del base no disponible) |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (modelo principal), Engram Q2_0 (2 bits), adaptador AntiLoop en GGUF |
| Idiomas soportados | Ingles (unico declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa de los que se activan ocho por token. Lite aplica una reduccion REAP a 224 expertos, lo que rebaja el coste de computo y de almacenamiento del router y de las matrices de expertos. Sobre esa base se anade un Engram (memoria asociativa) cuantizado a Q2_0 y embebido en el GGUF principal, que pasa de 11,52 GB a 5,76 GB. El adaptador AntiLoop-v2 se carga como LoRA a escala 1 y actua durante la generacion para reducir bucles repetitivos en razonamiento largo.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta release es el empaquetado: Engram a 2 bits, adaptador AntiLoop de 6 MB, fichero MTP opcional para decodificacion especulativa (hasta dos tokens draft por paso) y un runtime llama.cpp con kernel CUDA fusionado para el enrutamiento de 224 expertos, que segun el autor mejora el throughput de decodificacion mediano un 9,1% con MTP desactivado y un 7,2% con MTP-2 frente al build upstream.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento activable (`--reasoning on` en el servidor).
- Matematicas y problemas de competicion: evaluado en AIME 2025 y GPQA Diamond.
- Function calling y tool calling: evaluado en BFCL v4 single-turn.
- Capacidad image-text-to-text segun la pipeline declarada (entrada de imagen y texto).
- Decodificacion especulativa opcional mediante MTP-2 (hasta dos tokens draft por paso).
- Reduccion de repeticion en cadenas de razonamiento gracias al adaptador AntiLoop.
- Soporte multilingue limitado: solo ingles declarado.

## Casos de uso

- Razonamiento matematico local: el modelo resuelve problemas de competicion (AIME 2025) con hasta 32.768 tokens generados por intento; util para prototipos de tutoria o verificacion de soluciones sin depender de API externa.
- Function calling en asistentes: con BFCL v4 single-turn en torno al 75%, es adecuado para agentes que invocan herramientas en un solo turno, como consultas a bases de datos o APIs internas.
- Despliegue en estacion de trabajo con GPU consumer: 15,98 GB en disco permiten cargar el modelo en GPUs de 24 GB con contexto moderado, manteniendo el Engram en memoria de sistema.
- Generacion de codigo asistida en local: el modo de razonamiento y el soporte de tool calling permiten integrarlo en editores o pipelines de CI/CD para revision y autocompletado, con la salvedad de que solo se declara ingles.
- Investigacion sobre cuantizacion y MoE: el paquete incluye parches y runtime modificado, lo que facilita reproducir experimentos de reduccion de expertos (REAP) y de Engram a 2 bits.
- Procesamiento de documentos con imagen y texto: la pipeline image-text-to-text permite extraer y razonar sobre contenido visual en entornos locales con requisitos de privacidad.
- Servicio OpenAI-compatible local: el ejemplo levanta `llama-server` con endpoint `/v1/chat/completions`, util para pruebas de integracion sin coste de API.

## Benchmarks y rendimiento

| Modelo | MTP | AIME 2025 | GPQA Diamond | BFCL v4 single-turn |
|---|---|---:|---:|---:|
| Stock Unsloth | Off | 80,00% (48/60) | 79,29% (157/198) | 74,62% (2.717/3.641) |
| Stock Unsloth | MTP-2 | 80,00% (48/60) | 78,28% (155/198) | 74,54% (2.714/3.641) |
| Lite (Ours) | Off | 73,33% (44/60) | 77,78% (154/198) | 74,98% (2.730/3.641) |
| Lite (Ours) | MTP-2 | 80,00% (48/60) | 75,76% (150/198) | 75,45% (2.747/3.641) |

Efecto del adaptador AntiLoop sobre AIME 2025 (mismo GGUF REAP-224, MTP off):

| Metrica | Sin adaptador | Lite (Ours) |
|---|---:|---:|
| Intentos correctos | 43/60 | 44/60 |
| Tokens generados totales | 751.964 | 623.004 (−17,1%) |
| Intentos que alcanzaron el techo de salida | 13/60 | 8/60 |

AIME usa dos intentos por problema; AIME y GPQA permitieron hasta 32.768 tokens generados por intento. BFCL uso los mismos casos single-turn y el mismo scorer AST en las cuatro configuraciones, con razonamiento desactivado y techo de 1.536 tokens de salida. Resultados recogidos en el runtime sin parchear.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 15,98 GB en disco; hay que sumar KV cache y buffers de runtime. Con contexto de 32K y `-ngl 99` el modelo completo en GPU requiere mas de 16 GB, por lo que una GPU de 24 GB es el minimo comodo; el Engram puede mantenerse en memoria de sistema (`-ot per_layer_token_embd=CPU`).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB, H100; el autor menciona un kernel CUDA para GH200.
- Cabe en GPU consumer de 24 GB con contexto moderado; en GPUs de 16 GB requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (build con el parche `gh200-topk-224.patch` o revision upstream `72a780e6`), `llama-server` con API OpenAI-compatible, LM Studio mediante el plugin LAN Inference Endpoint.
- Latencia y throughput: el runtime parcheado mejora el throughput de decodificacion mediano un 9,1% con MTP off y un 7,2% con MTP-2 frente al build upstream; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 2025 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Lite | 35B totales / 3B activos | 32K en ejemplo | 73,33% (off) / 80,00% (MTP-2) | 77,78% (off) / 75,76% (MTP-2) | Apache 2.0 | GGUF, 15,98 GB |
| Stock Unsloth UD-IQ2_XXS | 35B totales / 3B activos | no disponible | 80,00% | 79,29% | Apache 2.0 (base) | GGUF, 23,40 GB |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento frente al stock: sin MTP, AIME 2025 cae de 80,00% a 73,33% y GPQA de 79,29% a 77,78%; con MTP-2, GPQA baja a 75,76%.
- Solo se declara soporte de ingles; el uso en castellano no esta garantizado ni evaluado.
- La reduccion a 224 de 256 expertos y la cuantizacion agresiva del Engram a 2 bits pueden degradar tareas fuera de las evaluadas.
- El adaptador AntiLoop es necesario para reproducir los resultados reportados; sin el, el modelo genera mas tokens y alcanza antes el techo de salida.
- Requiere un runtime llama.cpp parcheado para el kernel de 224 expertos; con el build upstream funciona pero con menor throughput.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con hasta 32K tokens generados incrementa el coste por consulta.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del adaptador.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; es una release muy reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Poindexter-Labs/Qwen4-35B-A3B-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Poindexter Labs: https://www.poindexterlabs.ai/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Plugin LAN Inference Endpoint para LM Studio: https://lmstudio.ai/cyberjack/lan-inference-endpoint
- Paper referenciado (arXiv 2510.13999): https://arxiv.org/abs/2510.13999
