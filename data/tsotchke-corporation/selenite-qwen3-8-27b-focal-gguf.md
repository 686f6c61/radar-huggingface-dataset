# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal-GGUF

## Resumen
Selenite-Qwen3.8-27B-Focal es un preview de investigacion publicado por Tsotchke Corporation que consiste en una exportacion a GGUF nativo del checkpoint multimodal Selenite-Qwen3.8-27B-Focal, derivado a su vez de Qwen/Qwen3.8-27B (27,36 B parametros de backbone, 27,78 B totales incluyendo vision y MTP). La arquitectura es hibrida, combinando Gated DeltaNet con atencion GQA, con torretas de cuantizacion propietarias denominadas GeoRefine Focal-E8 en lugar de los tipos GGML estandar, lo que reduce el peso del backbone a 7,634 GiB (8,20 GB) manteniendo el foco en el razonamiento multimodal imagen-texto.

El motivo de su relevancia es doble: por un lado, demuestra una senda de cuantizacion por debajo de los 8 GiB para un modelo multimodal de 27 B, algo inusual en la categoria; por otro, es un ejemplo de exportacion incapaz de cargarse en llama.cpp stock. El propio autor advierte que es necesario un fork especifico (georefine-llamacpp) porque los tipos de tensor GGML personalizados (identificadores 144, 145 y 146) no existen todavia aguas arriba. El paquete VLM completo ocupa 8,677 GiB (9,32 GB) con el adaptador estandar y 8,728 GiB con el ablacionado.

Se trata, por tanto, de una pieza experimental orientada a investigadores que quieran evaluar cuantizacion agresiva por rotaciones de Hadamard/Kronecker en un VLM de la familia Qwen3.8, no de un checkin listo para despliegue productivo sin credenciales especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + GQA (transformer lineal/atencion hibrida), multimodal con encoder de vision y projector, ficheros GGUF |
| Parametros totales | 27,36 B (backbone) / 27,78 B totales incluyendo vision y MTP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GeoRefine Focal-E8 (GGML personalizados: `GEOREFINE_E8_13B = 144`, `GEOREFINE_E8_14B = 145`, `GEOREFINE_E8_12B_2S = 146`); cabecera declarada como `Q4_K_M` por compatibilidad con el loader hibrido de llama.cpp; projector en BF16/F32 mixto; adaptadores LoRA en F16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backbone 7,634 GiB, 866 tensores; mmproj 882,95 MiB, 334 tensores) + LoRA F16; exportacion safetensors separada de 2 shards |

## Arquitectura y entrenamiento
El backbone sobre el que se construye es Qwen/Qwen3.8-27B, un modelo hibrido Gated DeltaNet + GQA con 27,36 B de parametros y 27,78 B contando encoder de vision y cabezas MTP (multi-token prediction). Sobre esos pesos, Tsotchke aplica lo que denomina GeoRefine Focal-E8: rotaciones de Kronecker-Hadamard combinadas con cuantizacion de bloques con tres variantes de tensor (13B, 14B y 12B_2S) mas un adapter residual de baja ranquedad de 185,02 MiB. El export incluye tensores MTP, lo que abre la puerta a decodificacion especulativa mediante MTP-1 en la ruta safetensors + vLLM.

El checkpoint Focal corresponde a una fase de destilacion (round-2 OPD) exportada antes de la fase GRPO; por tanto, no ha recibido optimizacion por refuerzo tras la exportacion. El paquete incluye dos adaptadores incompatibles entre si: uno estandar (172 pares rank-32, `alpha = 32.0`, 344 tensores F16, con las 72/72 proyecciones Gated DeltaNet permutadas al esquema 3:1 de cabezas V de llama.cpp) y uno ablacionado en cinco etapas MPOA (219 pares en rangos 16/32/48, 438 tensores F16, 93/93 proyecciones GDN permutadas). Solo se carga uno a la vez, porque el LoRA ablacionado ya incorpora los residuos estandar. El orden de los tensores y los SHA-256 estan documentados en `receipts/gguf_inventory_receipt.json` y `SHA256SUMS`.

## Capacidades
- Generacion de texto y razonamiento multi-turno.
- Razonamiento con cadena de pensamiento (etiquetas think propias del modelo base Qwen3.8).
- Comprension de imagenes (pipeline `image-text-to-text`), mediante encoder de vision y projector separados.
- Generacion de codigo y matematicas: no disponible como evaluacion especifica en la informacion recibida; las capacidades heredan del modelo base Qwen/Qwen3.8-27B.
- Multilingue (ingles, chino y otros).
- Soporte de decodificacion especulativa MTP-1 en la ruta safetensors + vLLM.
- Adaptador LoRA ablacionado en cinco etapas MPOA, orientado a reducir rechazos/moralizacion en las respuestas.
- No consta soporte explicito de tool calling, function calling ni modo agente en la informacion proporcionada.

## Casos de uso
- Investigacion en cuantizacion extrema para VLMs: comparar Focal-E8 frente a Q4_K_M estandar en un modelo de 27 B multimodal y medir la perdida de fidelidad (KL top-64, acuerdo Top-1 con el padre). Adecuado por el bajo peso de 7,634 GiB y por el conjunto de recibos de fidelidad que el autor publica.
- Despliegue en equipos Apple Silicon: el fork georefine-llamacpp trae soporte Metal; el paquete VLM de 8,677 GiB entra en MacBook/Studio con 16-24 GB unificados al cargar backbone, projector y LoRA en una sola instancia.
- Evaluacion de decodificacion especulativa: comparar throughput con MTP-1 (ruta safetensors + vllm 0.35.0 + georefine-runtime 3.9.1) frente a la ruta GGUF sin MTP-1.
- Pruebas de alineacion y abrasion (abliteration): validar el efecto del LoRA ablacionado MPOA en respuestas sensibles respecto del adaptador estandar, midiendo deriva con los conjuntos SAE mencionados (gate de rasgos raros a 0,975, 130.560 tokens).
- Analisis de vision en entornos academicos sin acceso a cluster: carga en CUDA/CPU del fork con el projector BF16/F32 de 883 MiB para tareas de captioning y VQA de dominio pequeno.
- Integracion en pipelines de auditoria de modelos: el inventario de tensores con SHA-256 y conteo de tensores permite verificar reproducibilidad y trazar el origen de los pesos en entornos regulados.

## Benchmarks y rendimiento
Los numeros de fidelidad que publica el autor provienen del checkpoint safetensors empaquetado (32.704 tokens), no se midieron de nuevo sobre esta exportacion GGUF.

| Metrica | Focal base | Ternary-Bonsai-2.5-27B |
|---|---|---|
| KL top-64 renormalizada en cache | 0,22919 | 0,52967 (KL forward completo con vocabulario, estimador distinto) |
| Log-prob top-64 bruta | 0,19914 | no disponible |
| Acuerdo Top-1 con el modelo padre | 84,92 % | 75,95 % |
| Diferencia de acuerdo Top-1 | +8,97 pp sobre Bonsai | — |
| Capas decisivas que pasan gate SAE 0,975 (sobre 63) | 0/63 | 0/63 |

En las metricas SAE de rasgos raros (130.560 tokens), Focal registra minimo 0,60717, mediana 0,78686 y media 0,78134, frente a valores de Bonsai-2.5 que igualan la mediana pero superan a Focal en media, minimo y capa L64 (0,44424, solo telemetria). Nota del autor: los estimadores no son directamente comparables y no se publica ratio.

Resto de benchmarks (MMLU, HumanEval, GSM8K, etc.): no se han publicado resultados en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: ~8,7 GiB para el VLM completo con el adaptador estandar, y ~8,73 GiB con el ablacionado (backbone 7,634 GiB + projector 0,86 GiB + LoRA 0,18-0,23 GiB) mas KV cache y overhead del runtime.
- GPU recomendadas: cualquier GPU con 12-16 GB o mas; NVIDIA con CUDA (via fork georefine-llamacpp) o equivalentes Apple con Metal. En la ruta safetensors + vLLM el modelo pesa 7,8548 GiB en disco, menor que el GGUF para VLM.
- Cabe en GPU de consumo: si, en RTX 4080/4090 (16-24 GB) y en equipos Apple Silicon de 16 GB unificados o mas, siempre usando el fork.
- Despliegue: `georefine-llamacpp` (CUDA, Metal, CPU) obligatorio para GGUF; `vllm serve` con `vllm==0.35.0` y `georefine-runtime==3.9.1` para la ruta safetensors con MTP-1; llama.cpp stock no carga los tipos de tensor personalizados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Focal (este GGUF) | 27,36 B backbone / 27,78 B totales | no disponible | KL top-64 0,22919; acuerdo Top-1 84,92 %; gate SAE 0/63 capas | Apache 2.0 | HF (GGUF, 16 descargas, 0 likes) |
| Selenite-Qwen3.8-27B-Focal (safetensors) | 27,36 B / 27,78 B | no disponible | mismos datos que el GGUF, medidos sobre este checkin | Apache 2.0 | HF, 2 shards, 7,8548 GiB |
| Ternary-Bonsai-2.5-27B | 27 B | no disponible | KL forward 0,52967 (estimador distinto); acuerdo Top-1 75,95 %; mediana SAE 0,78686 | no disponible | no disponible |
| Qwen/Qwen3.8-27B (modelo base) | 27,36 B | no disponible | referencia padre de los dos anteriores | no disponible | HF |

La comparativa con otros VLM de 27 B cuantizados a <9 GiB (Gemma, Llama Vision, Pixtral, etc.) no esta en la informacion proporcionada y no se puede elaborar.

## Limitaciones y advertencias
- Requiere un fork no oficial (`georefine-llamacpp`); llama.cpp upstream fallara al leer los tensores 144/145/146 aunque la cabecera declare `Q4_K_M`.
- Estado de "research preview": sin garantia de estabilidad, sin versionado del fork ni plan de upstream confirmado (el autor indica "planned").
- Equivalencia numerica entre la ruta GGUF y la safetensors no establecida.
- Este GGUF no ha sido certificado por SAE de forma independiente; los numeros de fidelidad son del checkpoint safetensors, no de esta exportacion.
- Los dos LoRA son mutuamente excluyentes: cargar ambos duplica la aplicacion del adapter residual.
- La ruta sin `--lora` elimina los residuos destilados, con degradacion potencial no cuantificada.
- Sin datos publicados de contexto maximo, benchmarks de codigo/matematicas ni evaluacion multilingue especifica.
- Riesgo de alucinacion inherente al checkpoint destilado; no se han publicado evaluaciones de seguridad ni de sesgo.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el termino "abliterated" puede afectar a politicas de uso interno en algunos entornos.
- Con 16 descargas y 0 likes, no hay evidencia de uso en produccion ni soporte comunitario.

## Enlaces
- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal-GGUF
- Version safetensors: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal
- Coleccion: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-focal-6b3813e4127ebc96c61b6a05
- Fork de llama.cpp: https://github.com/Tsotchke-Corporation/georefine-llamacpp
- Sitio del autor: https://tsotchke.org
- Modelo base: Qwen/Qwen3.8-27B (referencia declarada en metadatos; sin URL directa en la informacion proporcionada)
