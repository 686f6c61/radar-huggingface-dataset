# Xylolabs/kanana-2-3b-instruct-DEEPX

## Resumen

Kanana-2-3B-Instruct-DEEPX es una compilación en grafos DXNN de 8 bits (W8) del modelo kakaocorp/kanana-2-3b-instruct, preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 a través del runtime dx-open-runtime. No se trata de un modelo entrenado desde cero, sino de una cuantización y empaquetado específico para hardware de borde: los 49 grafos ocupan 2,98 GiB de DRAM de la NPU y se cargan en aproximadamente 1,95-2,01 s.

El modelo base, Kanana-2-3B-Instruct, es un SLM de 3B parámetros desarrollado por Kakao Corp., preentrenado desde cero en clústeres TPU y ajustado con SFT y aprendizaje por refuerzo para seguir instrucciones y razonar. Esta variante DEEPX resuelve el problema de desplegar un LLM instructivo en aceleradores de borde con memoria limitada, ofreciendo una decodificación de 11,23 tok/s en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con un host Ryzen 5 9600X.

Su relevancia radica en que demuestra la viabilidad de inferencia LLM local en NPUs dedicadas de bajo consumo, con métricas de fidelidad frente a FP32 (KL 0,00139, cosine 0,99958, top-1 7/8 en 8 prompts) y licencia Kanana Open License que permite desarrollo y servicios propios, aunque restringe el resellado vía API o la integración en dispositivos de terceros sin licencia comercial adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Kanana-2-3B); grafos DXNN W8 para NPU DX-M1 |
| Parametros totales | 3B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens en el modelo base (SWA en variantes 1.3B); en esta compilación, contexto de ejecución configurable (ejemplo con --ctx 512) |
| Tipos de cuantizacion | W8 (8-bit weight) en grafos DXNN; KV cache FP32 o int8 (--kv-dtype int8) |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base se evaluó con prompts EN+KO: 33 prompts) |
| Licencia | Kanana Open License Agreement (other) |
| Formato de pesos | Grafos DXNN (49 grafos) + pack; librería dxrt; repo de 3,9 GB |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B-Instruct fue preentrenado desde cero por Kakao Corp. en clústeres TPU y posteriormente sometido a supervised fine-tuning y reinforcement learning para mejorar el seguimiento de instrucciones y el razonamiento. La serie Kanana-2 SLM incluye variantes de 3B, 1,3B y 0,9B; la 1,3B se obtiene mediante un pipeline de poda en cascada y destilación (3B → 2B → 1,3B → 0,9B) y adopta Sliding Window Attention (SWA) con un layout híbrido 3:1 de capas SWA y full-attention, ventana de 1024 tokens y YaRN en las capas full-attention, reduciendo el uso de KV-cache hasta un ~72,7% a 32K de contexto.

La variante DEEPX no modifica el entrenamiento: es una cuantización W8 del modelo base (commit 6a5d7889964c) compilada a 49 grafos DXNN para la NPU DX-M1. La inferencia se realiza con dx_open_llm del repositorio dx-open-runtime (commit d4af7ab3), con opciones como --fast, --spin-us 2000, --async-reap y --kv-dtype int8. La fidelidad frente a PyTorch FP32 se midió con KL 0,00139, cosine 0,99958, top-1 7/8 y top-5 8/8 en 8 prompts; en WikiText-2 (512 tokens, off-device) se obtuvo KL 0,00148, top-1 97,85% y top-5 100,0%.

## Capacidades

- Generación de texto e instrucciones en inglés y coreano (evaluado con 33 prompts EN+KO, 27/33 correctos, igual que FP32).
- Razonamiento y seguimiento de instrucciones mejorados mediante SFT y RL en el modelo base.
- Inferencia local en NPU de borde (DEEPX DX-M1) con 49 grafos residentes en 2,98 GiB de DRAM.
- Decodificación con KV cache FP32 o int8 (--kv-dtype int8), con 9/128 tokens coincidentes con FP32 KV en la prueba reportada.
- Ejecución con opciones de rendimiento: --fast, --spin-us 2000, --async-reap.
- Contexto de ejecución configurable (ejemplo con --ctx 512); el modelo base soporta hasta 32K tokens con SWA en variantes derivadas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede ejecutarse íntegramente en una NPU DX-M1 con 2,98 GiB de DRAM, gestionando conversaciones multi-turno en inglés y coreano sin conexión a la nube, adecuado para kioscos, electrodomésticos o terminales industriales.
- Clasificación y resumen de documentos locales: con contexto configurable (hasta 32K en el modelo base) y 11,23 tok/s de decodificación, permite resumir informes o extraer información de textos en entornos con requisitos de privacidad donde no se puede enviar datos a servidores externos.
- Generación de respuestas en atención al cliente embebida: integrable en sistemas on-premise mediante el runtime dx-open-runtime en Linux, con la salvedad de que el uso en servicios propios está permitido por la licencia Kanana Open License.
- Prototipado de aplicaciones de IA en hardware DEEPX: útil para desarrolladores que evalúan la NPU DX-M1 con un LLM instructivo real, midiendo latencia (TTFT 9,76 s con prompt de 128 tokens) y throughput (11,23 tok/s) antes de escalar a producción.
- Evaluación de cuantización W8 en NPU: los datos de fidelidad (KL 0,00139, top-1 97,85% en WikiText-2) permiten usar este paquete como referencia para validar pipelines de cuantización y comparar con FP32.
- Generación de texto en entornos con restricciones de conectividad: al residir todos los grafos en la NPU y no requerir GPU dedicada, es adecuado para despliegues en campo, vehículos o plantas industriales con hardware embebido.
- Investigación en eficiencia de inferencia: el paquete sirve como caso de estudio de compilación de LLM a grafos DXNN con 49 grafos y 1,95-2,01 s de carga, relevante para investigadores en sistemas de borde.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4, 8 GT/s, firmware 2.7.6) con host Ryzen 5 9600X (B850, 2x32 GB DDR5-5200, NVMe), dxm1-open 3.2.2 y dx_open_llm d4af7ab3; batch size 1, prompt de 128 tokens, 128 tokens greedy, mediana de 3 ejecuciones en frío a 56-62 C. Precisión medida frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decode (--fast --spin-us 2000, FP32 KV) | 11,23 tok/s (89,1 ms/tok) |
| Decode (--async-reap, mismos tokens que FP32 KV) | 11,00 tok/s (90,9 ms/tok) |
| Decode (--kv-dtype int8, primeros 9/128 tokens coinciden con FP32 KV) | 11,14 tok/s (89,8 ms/tok) |
| TTFT (prompt de 128 tokens, FP32 KV serial) | 9,76 s |
| Huella en NPU | 2,98 GiB (49 grafos, carga 1,95-2,01 s) |
| 8 prompts: KL / cosine / top-1 / top-5 | 0,00139 / 0,99958 / 7/8 / 8/8 |
| Answer check (33 prompts EN+KO) | 27/33 (igual que FP32: 27/33) |
| WikiText-2 (512 tokens, off-device) | KL 0,00148, top-1 97,85%, top-5 100,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM de NPU: 2,98 GiB para los 49 grafos DXNN en la NPU DX-M1.
- Acelerador: NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4, 8 GT/s, firmware 2.7.6).
- Host de referencia: Ryzen 5 9600X, placa B850, 2x32 GB DDR5-5200, NVMe.
- No cabe en GPU consumer: el formato DXNN está compilado específicamente para la NPU DX-M1; no se documenta ejecución en RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: dx_open_llm del repositorio dx-open-runtime (Rust, build con cargo), con dxm1-open como driver; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,23 tok/s de decodificación (89,1 ms/tok) y TTFT de 9,76 s con prompt de 128 tokens en la configuración de referencia.
- Carga del modelo: 1,95-2,01 s para los 49 grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-DEEPX | 3B | Hasta 32K en base; configurable en ejecución | 11,23 tok/s en DX-M1; KL 0,00139 vs FP32 | Kanana Open License | Hugging Face (Xylolabs) |
| kakaocorp/kanana-2-3b-instruct | 3B | Hasta 32K | No disponible en la información | Kanana Open License | Hugging Face (Kakao) |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | Hasta 32K (SWA, reducción KV ~72,7%) | No disponible en la información | Kanana Open License | Hugging Face (Kakao) |

No se dispone de datos de benchmarks comparativos con otros modelos de 3B en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; el answer check de 33 prompts EN+KO dio 27/33, lo que indica un 18% de respuestas incorrectas en esa prueba.
- Limitaciones de contexto: en la compilación DEEPX el contexto de ejecución es configurable (ejemplo con --ctx 512); el modelo base soporta hasta 32K, pero no se confirma que esta compilación W8 mantenga el contexto completo.
- Idiomas: la evaluación se realizó en inglés y coreano; no hay datos de rendimiento en español.
- Restricciones de licencia: la Kanana Open License permite desarrollo y servicios propios, pero ofrecer o revender vía API/cloud, soluciones de integración on-premise o embebido en dispositivos de terceros requiere licencia comercial separada de Kakao Corp.; además debe cumplirse la Guía de IA Responsable de Kakao.
- Hardware: los grafos DXNN son específicos de la NPU DEEPX DX-M1; no son portables a GPU ni a otras NPUs.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-20.
- El KV cache int8 solo coincidió en los primeros 9 de 128 tokens con FP32 KV en la prueba reportada, lo que supone una divergencia temprana.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct/tree/6a5d7889964c4c590299d16e309eabab1f73f8a9
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- BENCHMARKS.md y LICENSE/NOTICE: referenciados en el repositorio del modelo.
