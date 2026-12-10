# palmfuture/Qwen4-35B-A3B-GPTQ-Int4

## Resumen

Qwen4-35B-A3B-GPTQ-Int4 es una cuantizacion GPTQ de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente palmfuture. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mixture of experts): 35B parametros totales con 3B activos por token, lo que permite servir el modelo con un coste computacional por token comparable a un modelo denso de 3B. La cuantizacion solo afecta a los expertos enrutados (INT4 simetrico, grupo 32), mientras que el resto de tensores se mantienen en BF16.

El objetivo de esta build es hacer viable el despliegue del modelo en hardware de consumo: la model card documenta su servicio en 4x RTX 3060 de 12 GB con contexto de 500K tokens, 8 peticiones concurrentes, vision activada y decodificacion especulativa MTP adaptativa (k=1..3). Incorpora ademas innovaciones destacables como una tabla n-gram (PLE) de 20B parametros que no se cuantiza y se lee desde disco, kernels W8A16 para sm_86 generados al vuelo y una cabeza `lm_head` ajustada para tailandes en la rama `g32-th`.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede servirse en GPUs consumer con cuantizacion agresiva bien disenada, manteniendo una divergencia respecto al BF16 original de KL 0.084 y un top-1 del 93.2%. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo `qwen4_moe` / `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 56.823.261.843 (dato de safetensors); 35B segun la model card del modelo base |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 500K tokens (segun la model card, con la receta de servicio) |
| Tipos de cuantizacion | GPTQ INT4 simetrico, W4A16, grupo 32 (expertos enrutados y expertos de la capa MTP); resto en BF16; kernels W8A16 sm_86 al vuelo |
| Idiomas soportados | en, th, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, con remote code); rama `g128` disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 35B parametros totales y 3B activos, disenado para entrada conjunta de imagen y texto. Incluye una capa MTP (multi-token prediction) que habilita decodificacion especulativa adaptativa con k entre 1 y 3, y una tabla n-gram (PLE) de 20B parametros que actua como memoria de n-gramas y que en esta build no se cuantiza: vLLM la lee directamente desde disco mediante `--engram-config '{"disk_offload":true}'`, de modo que no consume VRAM ni RAM del host fijada. La arquitectura incorpora componentes denominados hyper-connections, GDN y QSA, para los que la receta de produccion aplica kernels INT8 g128 W8A16 generados al vuelo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; la model card de esta cuantizacion no los detalla. La innovacion tecnica principal de esta build es la estrategia de cuantizacion selectiva: solo los expertos enrutados (y los expertos de la capa MTP) pasan a INT4, manteniendo el resto en BF16 para preservar calidad. La rama `main` alcanza KL 0.084 y top-1 93.2% frente al BF16; la rama `g128` (primera release) obtiene KL 0.109 y top-1 92.0%. La receta incluye ademas un lector C++ multihilo de la tabla PLE, un argmax fusionado zero-expf para el `lm_head` de MTP (62.080x menos trafico `all_gather` en TP=4) y un planificador adaptativo sin sincronizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text).
- Procesamiento de contexto largo: hasta 500K tokens con la receta de servicio documentada.
- Capacidades de codigo y matematicas: heredadas del modelo base Qwen4-35B-A3B (no se detallan evaluaciones especificas en la informacion disponible).
- Tool calling / function calling: soportado en vLLM mediante `--tool-call-parser qwen4`.
- Razonamiento multi-paso y modo thinking: soportado mediante `--reasoning-parser qwen4`, con guarda contra bucles de razonamiento en la receta.
- Decodificacion especulativa: MTP adaptativa con k=1..3.
- Capacidades multilingues: ingles, tailandes, chino y otros idiomas; la rama `g32-th` incluye una cabeza `lm_head` ajustada para tailandes que reduce la fuga de ingles en respuestas en tailandes un 90-95% a temperatura 0.7.
- Servicio concurrente: 8 peticiones simultaneas segun la configuracion documentada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 500K tokens, manteniendo el contexto de toda la interaccion sin truncar.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text, permite procesar informes, facturas o capturas junto con texto largo en una sola pasada.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` en vLLM permiten integrarlo en pipelines de CI/CD como asistente de revision o generacion de parches.
- Agentes multi-paso: la decodificacion especulativa MTP y el razonamiento con parser dedicado lo hacen adecuado para flujos agenticos donde la latencia por token importa.
- Asistencia en tailandes: la rama `g32-th` con `ThaiGuardV2` esta pensada para productos dirigidos a usuarios que escriben en tailandes, evitando mezclas de ingles u otros alfabetos en las respuestas.
- Despliegue en laboratorio o pyme con hardware consumer: la receta documentada en 4x RTX 3060 12 GB permite montar un servicio multimodal de 35B sin GPUs de datacenter.
- Procesamiento de imagenes medicas o tecnicas con contexto largo: la combinacion de vision y 500K tokens facilita el analisis de series de imagenes acompanadas de historiales textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion frente al BF16:

| Metrica | `main` (g32) | `g128` | Receta sm_86 W8A16 |
|---|---|---|---|
| KL vs BF16 | 0.084 | 0.109 | 0.0855 |
| Top-1 agreement | 93.2% | 92.0% | 93.02% |
| Tamano de pesos | 66.9 GB | 66.2 GB | no aplica |

## Requisitos de hardware

- VRAM estimada: la receta de referencia usa 4x RTX 3060 12 GB, con 5.77 GiB de pesos por tarjeta y un pool KV de 895K tokens.
- GPU recomendadas: RTX 3060 12 GB (sm_86, configuracion documentada); GPUs de datacenter como A100 o H100 no se mencionan en la model card, aunque el modelo deberia poder servirse en ellas con mayor holgura.
- Cabe en GPU consumer: si, en 4x RTX 3060 12 GB con la receta proporcionada; la tabla PLE de 20B parametros (41 GB) se lee desde disco y requiere almacenamiento NVMe.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4-x86_64-cu132`), con `--trust-remote-code --tool-call-parser qwen4 --reasoning-parser qwen4`; transformers con remote code. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; la receta menciona 8 peticiones concurrentes y mejoras relativas (reduccion de trafico `all_gather` 62.080x en TP=4) sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-Int4 (esta build) | 35B (56.8B en safetensors) | 3B | 500K | Apache 2.0 | Cuantizacion GPTQ INT4 de comunidad, servible en 4x RTX 3060 |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B | 3B | no disponible | Apache 2.0 | Referencia de calidad; requiere mucha mas VRAM |
| Rama `g128` de esta misma build | 35B | 3B | 500K | Apache 2.0 | Primera release, KL 0.109, pool KV 888.659 tokens |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Es una build no oficial de comunidad, no afiliada a Qwen/Alibaba ni a vLLM; el soporte y las garantias dependen del autor.
- La cuantizacion introduce divergencia respecto al BF16 (KL 0.084 en `main`), con un 6.8% de desacuerdo en top-1 que puede afectar a tareas sensibles.
- La tabla PLE de 20B parametros debe residir en NVMe; un almacenamiento lento degradara el rendimiento y el arranque.
- La receta de servicio esta afinada para sm_86 (RTX 3060); otros tipos de GPU pueden requerir ajustes o no aprovechar los kernels W8A16.
- No se documentan evaluaciones de sesgo, alucinacion ni seguridad; se heredan los riesgos del modelo base.
- El soporte multilingue esta declarado para en, th, zh y multilingual; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de una cuantizacion de terceros conviene verificar la licencia y condiciones del modelo base.
- El modelo requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- La rama `g32-th` modifica la `lm_head` para tailandes; no debe usarse como sustituto general de `main` en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
- Rama `g128`: https://huggingface.co/palmfuture/Qwen4-35B-A3B-GPTQ-Int4/tree/g128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de actualizacion de pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Repositorio con receta de servicio, parches y resultados de tests: https://github.com/palmfuture/Qwen4-35B-A3B-GPTQ-Int4
