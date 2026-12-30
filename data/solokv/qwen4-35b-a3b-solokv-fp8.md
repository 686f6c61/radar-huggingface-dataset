# solokv/Qwen4-35B-A3B-SoloKV-FP8

## Resumen

Qwen4-35B-A3B-SoloKV-FP8 es una variante optimizada del modelo Qwen4-35B-A3B-FP8 de Qwen, publicada por el desarrollador solokv. Se trata de un modelo de mezcla de expertos (MoE) con 56.823.261.843 parámetros totales en el checkpoint y 35B de parámetros activos según su denominación, orientado a generación de texto con contexto largo de hasta 256K tokens. La innovación principal es la integración nativa de SoloKV, un mecanismo de caché KV compartida entre capas que colapsa las 10 cachés de atención del modelo en una única caché global compartida desde el primer token, preservando el 100 % de los tokens históricos sin entrenamiento posterior ni evicción de tokens.

El modelo está pensado para despliegue en GPUs de estación de trabajo de 36-48 GB o superiores (con PLE en RAM del host) y en GPUs de servidor de 80 GB o más, donde puede mantener hasta 18,4 millones de tokens KV residentes en 96 GB. Incluye cuatro niveles co-calibrados de caché compartida (5×, 10×, 20× y 40×), con un nivel por defecto de 10× en FP8. La integración con vLLM 0.36 o superior es automática mediante el plugin `vllm.general_plugins`, y el modelo soporta MTP nativo (multi-token prediction) para decodificación especulativa.

Su relevancia actual radica en que resuelve el cuello de botella de memoria de la caché KV en contextos largos: reduce la huella de 1M tokens de 20 GB (o ~8 GB en NVFP4) a 1,15 GB en el nivel 20× y 0,56 GB en el nivel 40×, lo que permite ejecutar ventanas de 166K-256K en una única GPU de 24 GB y múltiples sesiones concurrentes de 256K en una GPU de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención híbrida: 10 capas de atención completa/dispersa, 30 búferes de estado recurrente GatedDeltaNet y QSAIndexer |
| Parametros totales | 56.823.261.843 (según metadatos del Hub; denominación comercial 35B-A3B) |
| Parametros activos | 3B (según la denominación A3B del modelo) |
| Longitud de contexto | 256K tokens (ventana nominal); hasta 18,4M tokens KV residentes en 96 GB con SoloKV |
| Tipos de cuantizacion | FP8 (checkpoint publicado); variantes de la familia en INT4 y BF16; caché KV compartida en cuatro niveles: 5× (16 bits), 10× (8 bits), 20× (4 bits) y 40× (4 bits de medio ancho) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida: combina 10 capas de atención completa o dispersa con 30 búferes de estado recurrente GatedDeltaNet, además de un componente QSAIndexer para las claves. Sobre esta base, SoloKV introduce una modificación de la gestión de la caché KV: en lugar de mantener una caché independiente por cada una de las 10 capas de atención, colapsa todas ellas en una única caché global compartida desde el primer token. Los cuatro niveles de compresión (5×, 10×, 20× y 40×) corresponden a representaciones de 16 bits, 8 bits, 4 bits y 4 bits de medio ancho por token, con escalas de grupo de 64 y canales rotatorios de mayor precisión; la huella por token pasa de 20.480 B a 1.180 B o 576 B. Las claves del QSAIndexer y los 30 búferes de estado recurrente de GatedDeltaNet permanecen sin modificar.

Según la documentación del autor, la técnica no requiere entrenamiento posterior ni evicción de tokens, y se publica como release nativo oficial de DELOS (DOI: 10.5281/zenodo.25782297). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovación destacable, el modelo soporta MTP (multi-token prediction) nativo para decodificación especulativa y caché de prefijos automática, con una tasa de acierto de revisita del 99,3 % en 8 sesiones concurrentes de 48K en una GPU de 32 GB.

## Capacidades

- Generación de texto en inglés y chino con ventanas de contexto de hasta 256K tokens.
- Razonamiento de contexto largo: la prueba NIAH multi-distractor de 8K a 256K (25 celdas) obtiene un 100 % (25/25) tanto con la caché KV estándar de 10 capas como con SoloKV-FP8 (10×) y SoloKV-INT4 (20×).
- Procesamiento de imagen y texto: la etiqueta de pipeline del Hub incluye `image-text-to-text`, aunque la model card se centra en generación de texto.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible, pero la exposición de una API compatible con OpenAI en `http://127.0.0.1:8000/v1` permite integrarse con clientes de agentes de código como Cursor, OpenCode, Cline, Roo Code, Cherry Studio y Open WebUI.
- Soporte de agentes y razonamiento multi-paso: la caché de prefijos automática y la gestión de sesiones concurrentes (8 sesiones de 48K en 32 GB) están orientadas a flujos de agentes.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de audio o visión dedicadas: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, y con SoloKV el coste de memoria de la caché KV se reduce entre 7× y 14× frente a NVFP4, lo que permite mantener historiales largos de clientes en una única GPU de 24 GB.
- Generación de código en producción: la API compatible con OpenAI y la integración con Cursor, OpenCode, Cline y Roo Code permiten usar el modelo como backend local para agentes de programación; con MTP nativo alcanza 213-224 tok/s en flujo único y 1.475 tok/s con lote B=32.
- Análisis de documentos extensos: la ventana de 256K tokens y el 100 % de acierto en NIAH multi-distractor permiten resumir, extraer y responder preguntas sobre contratos, informes o expedientes de cientos de miles de tokens sin evicción de información histórica.
- Sesiones concurrentes de agentes en una sola GPU: en una GPU de 32 GB (RTX 5090) el pool de tokens híbrido de vLLM pasa de 0,42M a 3,81M-5,71M tokens, lo que permite 14-16 flujos concurrentes de 256K o 8 sesiones de agente de 48K con una tasa de acierto de caché de prefijos del 99,3 %.
- Servidor de inferencia de alto rendimiento: con vLLM 0.36 o superior y el plugin `solokv`, el prefill de contexto largo a 64K alcanza 27,8K-28,2K tok/s y el decode por lotes a B=32 llega a 1.475 tok/s, adecuado para servicios con muchos usuarios.
- Despliegue en estaciones de trabajo con RAM del host: el modelo FP8 está pensado para GPUs de 36-48 GB con PLE en RAM del host, lo que permite ejecutarlo en equipos de desarrollo sin GPU de servidor.
- Sustitución drop-in sobre pesos locales: si ya se dispone de los pesos FP8 de 56,3 GiB, el paquete de cachés de ~65 MB por nivel permite activar SoloKV sin volver a descargar el modelo completo.

## Benchmarks y rendimiento

| Metrica | KV estandar de 10 capas | SoloKV-FP8 (10×) | SoloKV-INT4 (20×) |
|---|---|---|---|
| NIAH multi-distractor 8K-256K (25 celdas) | 100 % (25/25) | 100 % (25/25) | 100 % (25/25) |
| Perplejidad autorregresiva | 3,08 | 3,02 | 3,05 |
| Solapamiento top-5 de tokens / deriva KL por paso | no disponible | 99,2 % / 0,027 | 99,5 % / 0,029 |
| Prefill de contexto largo (64K) | 27,4K tok/s | 27,8K tok/s | 28,2K tok/s |
| Decode por lotes paginado (B=32) | 1.427 tok/s | 1.475 tok/s | 1.474 tok/s |

| Hardware / escala | KV estandar de 10 capas | SoloKV compartida | Impacto practico |
|---|---|---|---|
| Huella KV de 1M tokens | 20,00 GB (~8,0 GB en NVFP4) | 1,15 GB (20×) · 0,56 GB (40×) | 7×-14× menor que NVFP4 en RTX 30/40/50+ |
| GPU de 24 GiB (RTX 3090 / 4090) | 40K max (OOM a 64K+) | Pool de 167K-398K tokens | Habilita contexto de 166K-256K+ en una sola GPU de 24 GB |
| GPU de 32 GiB (RTX 5090) | 0,42M (1 flujo de 256K) | Pool de 3,81M-5,71M tokens | 14-16 flujos concurrentes de 256K; 8 sesiones de agente de 48K en caché |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son mediciones de fidelidad, capacidad de caché y rendimiento de servicio publicadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 56,3 GiB; el autor lo recomienda para GPUs de estación de trabajo de 36-48 GB o superiores con PLE en RAM del host, o para GPUs de servidor de 80 GB o más con todos los pesos en VRAM. La variante INT4 de la familia (35,3 GiB) está pensada para GPUs de consumo de 24-32 GB o de 12-16 GB con al menos 48 GB de RAM para offload.
- GPUs recomendadas: estaciones de trabajo con 36-48 GB o más; GPUs de servidor de 80 GB o más (hasta 18,4M tokens KV residentes en 96 GB); en consumo, RTX 3090 y RTX 4090 (24 GB) con el nivel de caché adecuado, y RTX 5090 (32 GB) para pools de 3,81M-5,71M tokens.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con SoloKV se habilita contexto de 166K-256K+ tokens; la variante INT4 de la familia está orientada específicamente a 24-32 GB.
- Opciones de despliegue: vLLM 0.36 o superior (activación automática de SoloKV vía `vllm.general_plugins`), comando `solokv serve` con MTP, y despliegue estándar con `vllm serve solokv/Qwen4-35B-A3B-SoloKV-FP8 --language-model-only`. El paquete se instala con `pip install "solokv[vllm]"` en Linux/WSL2, o mediante el instalador de PowerShell para Windows con WSL2. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: prefill de 64K a 27,8K-28,2K tok/s; generación interactiva en flujo único con MTP nativo a 213-224 tok/s; decode por lotes a B=32 de 1.475 tok/s; tasa de acierto de caché de prefijos del 99,3 % en 8 sesiones concurrentes de 48K en 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SoloKV-FP8 | 56,8B totales / 3B activos (MoE) | 256K (hasta 18,4M tokens KV en 96 GB) | NIAH 100 % (25/25); 1.475 tok/s a B=32; 224 tok/s flujo único | Apache 2.0 | Hugging Face, ModelScope, GitHub SoloKV |
| Qwen4-35B-A3B-FP8 (base oficial) | 56,8B totales / 3B activos (MoE) | 256K | NIAH 100 % (25/25); 1.427 tok/s a B=32; prefill 64K a 27,4K tok/s; huella KV de 1M tokens de 20 GB | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-SoloKV-INT4 (misma familia) | 56,8B totales / 3B activos (MoE) | 256K; pool de 3,81M-5,71M tokens en 32 GB | NIAH 100 % (25/25); perplejidad 3,05; 1.474 tok/s a B=32; 35,3 GiB de pesos | Apache 2.0 | Hugging Face (solokv) |
| Qwen4-35B-A3B-SoloKV-BF16 (misma familia) | 56,8B totales / 3B activos (MoE) | 256K | Nivel por defecto 10× FP8; 106,1 GiB de pesos para GPUs de 80 GB+ | Apache 2.0 | Hugging Face (solokv) |

La comparativa se limita a las variantes de la misma familia publicadas por el autor; no se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo declara soporte únicamente para inglés y chino; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- Sesgos conocidos: no se han publicado análisis de sesgos en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o alucinación; la perplejidad autorregresiva de 3,02-3,08 es el único indicador de fidelidad disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones de campo de uso, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 del que deriva.
- Dependencia de vLLM: la activación automática de SoloKV requiere vLLM 0.36 o superior y el plugin `vllm.general_plugins`; otros motores de inferencia no están soportados según la documentación.
- Naturaleza de la cuantización: el checkpoint está en FP8 y la caché KV compartida introduce compresión con pérdida leve (deriva KL de 0,027-0,029 por paso y solapamiento top-5 de 99,2-99,5 %); en aplicaciones sensibles a la fidelidad exacta de tokens conviene validar el nivel de caché elegido.
- Madurez del proyecto: el repositorio tiene 2 descargas y 0 likes en el momento de la consulta, y la documentación proviene del propio autor; se recomienda validación independiente antes de uso en producción.
- Requisitos de memoria: el despliegue en GPUs de 36-48 GB depende de PLE en RAM del host, lo que introduce latencia adicional y requisitos de RAM del sistema no cuantificados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio GitHub SoloKV: https://github.com/Alexios-M/SoloKV
- Documentación en chino: https://github.com/Alexios-M/SoloKV/blob/main/README_ZH.md
- Paper DELOS: https://doi.org/10.5281/zenodo.25782297
- ModelScope: https://modelscope.cn/models/MyagentGPT/Qwen4-35B-A3B-SoloKV-FP8
- Paquete de cachés drop-in: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-Caches
- Variante INT4: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-INT4
- Variante BF16: https://huggingface.co/solokv/Qwen4-35B-A3B-SoloKV-BF16
