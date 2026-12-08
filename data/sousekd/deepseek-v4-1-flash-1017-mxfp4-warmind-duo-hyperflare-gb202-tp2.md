# sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2

## Resumen

DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2 es un paquete de inferencia cuantizado y empaquetado por el usuario sousekd a partir del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1017 de DeepSeek-AI. No se trata de un modelo entrenado desde cero, sino de una distribucion lista para desplegar que combina la cuantizacion MXFP4 del checkpoint original (expertos enrutados en MXFP4 y tablas Engram en FP8), el runtime NVIDIA HyperFlare y el modo de steering WARMIND DUO en una imagen Docker reproducible para dos GPU RTX PRO 6000 Blackwell (GB202) en topologia tensor-parallel 2.

El paquete resuelve el problema de llevar un modelo multimodal de gran tamano a hardware profesional de gama alta pero no de centro de datos (dos GPU de 96 GB), con un peso total del repositorio de 499,3 GB y unos 11.203.856 parametros declarados en los safetensors (dato que probablemente refleja solo una parte de los tensores del snapshot, no el total efectivo del modelo). Incluye decodificacion especulativa MTP (multi-token prediction) con presupuesto adaptativo, cache de prefijo en host de 64 GB y soporte para hasta ocho peticiones concurrentes compartiendo la cache KV, con un limite de 1.048.576 tokens por peticion.

Su relevancia actual radica en que demuestra un flujo completo de empaquetado firmado, verificacion de pesos y despliegue offline para modelos frontera cuantizados en FP4 sobre arquitectura Blackwell, ademas de incorporar un modo de abliteracion opcional por peticion mediante vectores de steering orth4c (WARMIND). Es un artefacto de infraestructura tanto como un modelo: la ficha debe leerse como la de un paquete de despliegue, no como la de un checkpoint de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de DeepSeek-V4.1-Flash; sin detalle de capas en la informacion disponible |
| Parametros totales | 11.203.856 declarados en safetensors (no representa necesariamente el total efectivo del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion (limite de la cache KV compartida entre hasta 8 peticiones) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, FP8 en tablas Engram; empaquetado de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado en snapshot firmado para runtime HyperFlare (imagen Docker) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, publicado por DeepSeek-AI con expertos enrutados cuantizados en MXFP4 y tablas Engram en FP8. La informacion disponible no detalla el numero de capas, la configuracion exacta de mezcla de expertos ni el volumen de tokens de entrenamiento; estos datos deben consultarse en la model card del checkpoint original. El pipeline declarado es image-text-to-text, lo que confirma capacidad multimodal de entrada (imagen y texto) y salida de texto.

El paquete de sousekd no reentrena el modelo: reexporta el checkpoint a un formato compatible con NVIDIA HyperFlare siguiendo la receta experimental TP2 FP4 de AzallazA y el trabajo de kernels de Local Inference Lab (FlashInfer/b12x). Sobre esa base se anade WARMIND DUO, un mecanismo de steering desarrollado por jcartu que aplica vectores orth4c para habilitar un modo abliterado por peticion (steering_scale de 0.0 por defecto, 1.0 para activarlo). El runtime incorpora decodificacion especulativa MTP con 5 tokens de borrador, verificacion adaptativa con presupuesto maximo de 32 tokens y factor alpha 1.0, ademas de un planificador orientado a latencia (politica interactive, orden TTFT shortest, fusion de colas de prefill).

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Conversaciones multi-turno con contexto muy largo: hasta 1.048.576 tokens por peticion.
- Servicio concurrente: hasta 8 peticiones activas compartiendo la cache KV.
- Modo abliterado opcional por peticion mediante steering WARMIND (core_parameters.steering_scale).
- Decodificacion especulativa MTP con verificacion adaptativa para reducir latencia.
- Cache de prefijo en host (64 GB) para reutilizar contexto entre peticiones.
- Despliegue offline con verificacion de firmas y pesos (--verify-weights).
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes: el limite de 1.048.576 tokens por peticion permite procesar informes, expedientes o manuales completos con figuras intercaladas en una sola llamada, sin trocear el contexto.
- Asistencia tecnica con historial extenso: la cache de prefijo de 64 GB en host y el planificador orientado a TTFT permiten mantener conversaciones multi-turno largas con baja latencia en las primeras respuestas.
- Procesamiento por lotes en dos GPU RTX PRO 6000: el paquete TP2 esta pensado para equipos con exactamente dos GB202 de 96 GB, lo que encaja en estaciones de trabajo de investigacion con presupuesto de centro de datos reducido.
- Experimentacion con control de estilo y seguridad: el modo WARMIND DUO permite comparar respuestas con y sin steering (escala 0.0 frente a 1.0) sobre el mismo endpoint, util para evaluar tecnicas de abliteracion.
- Despliegue air-gapped y reproducible: el snapshot firmado, la verificacion de pesos y la imagen Docker con digest fijo permiten montar el servicio en entornos sin acceso a Internet y auditar la procedencia.
- Evaluacion de modelos frontera en FP4: sirve como banco de pruebas para medir el impacto de la cuantizacion MXFP4 y de la decodificacion especulativa MTP en calidad y throughput antes de invertir en infraestructura mayor.
- Prototipado de asistentes visuales internos: al exponer una API compatible con /v1/chat/completions, se integra con clientes OpenAI-like para demos de comprension de imagenes en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo BENCHMARKS.md dentro del repositorio, pero su contenido no se ha incluido en los datos proporcionados.

## Requisitos de hardware

- GPU: dos NVIDIA RTX PRO 6000 Blackwell (GB202) de 96 GB, en topologia tensor-parallel 2. Es un requisito estricto del paquete, no una recomendacion.
- VRAM: el paquete esta disenado para 2 x 96 GB; el repositorio ocupa 499,3 GB en disco y la descarga requiere unos 470 GiB libres.
- Memoria de host: se recomienda margen amplio; la configuracion de ejemplo reserva 64 GB para cache de prefijo y mantiene ambas tablas Engram en RAM (FLARE_ENGRAM_PRIVATE_TABLES=1).
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090, 5090, etc.) por el requisito de dos GB202 de 96 GB y el formato HyperFlare.
- Despliegue: exclusivamente mediante la imagen Docker ghcr.io/sousekd/hyperflare-ds41-mxfp4:20261206-68d58222 con runtime HyperFlare; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de sistema: ulimit memlock sin limite, stack de 64 MB, nofile de 1.048.576 y FLARE_CUDA_STACK_LIMIT=128.
- Latencia y throughput: no disponible; la model card no incluye cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO (este paquete) | 11.203.856 declarados en safetensors | 1.048.576 tokens por peticion | MXFP4 + FP8 Engram | MIT | 2 x RTX PRO 6000 GB202 96 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (checkpoint original) | no disponible | no disponible | MXFP4 + FP8 Engram | no disponible en la informacion | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo original: es un reempaquetado cuantizado; los resultados pueden diferir de los del checkpoint oficial DeepSeek-V4.1-Flash-1017.
- El recuento de parametros de los safetensors (11.203.856) no es coherente con un modelo de este calibre y probablemente refleja solo parte de los tensores; no debe citarse como tamano efectivo del modelo.
- Hardware muy restrictivo: solo funciona en dos RTX PRO 6000 Blackwell de 96 GB con runtime HyperFlare; no hay soporte documentado para otras plataformas.
- Dependencia de una imagen Docker concreta y de un snapshot firmado: actualizar el runtime o el snapshot puede romper la compatibilidad.
- El modo WARMIND (abliteracion por steering) altera el comportamiento del modelo de forma deliberada; no debe activarse en produccion sin evaluacion previa de calidad y seguridad.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en el paquete.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue sin evaluacion.
- Licencia MIT declarada para el paquete, pero la licencia del checkpoint base debe verificarse por separado antes de uso comercial.
- El proceso de arranque incluye un aviso de confianza con huella de clave; aceptar el publisher sin verificar la huella compromete la integridad del despliegue.
- El paquete tiene muy poca traccion (14 descargas, 0 likes) y procede de un autor individual, no de una organizacion verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Receta TP2 FP4 de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/4c728fd0a2e1704afcf950f602e35e0effa1bb7e/DeepSeek-V4.1-Flash%20Hyperflare-tp2-nvfp4-experimental-20261204
- WARMIND (jcartu): https://github.com/jcartu/WARMIND/tree/9c5c571e5f76879862e2db0e2c830564ee318c9c
- Sidecar de steering WARMIND: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar/tree/1bf69d8f31e84ac08deaa6d15eb18a22137e305f
- NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Recetas HyperFlare (Local Inference Lab): https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer/b12x: https://github.com/local-inference-lab/flashinfer
- Benchmarks del paquete: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261206/BENCHMARKS.md
- Notas de build: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261206/BUILD.md
- Licencia del paquete: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261206/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-MXFP4-WARMIND-DUO-HyperFlare-GB202-TP2/blob/20261206/NOTICE
