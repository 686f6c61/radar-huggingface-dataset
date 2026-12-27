# xThr45hx/Qwen4-35B-A3B-Tensor_G6

## Resumen

Qwen4-35B-A3B-Tensor_G6 es una cuantizacion especializada de Qwen4-35B-A3B (modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado por el equipo Qwen de Alibaba) realizada por el usuario xThr45hx para ejecutarse de forma nativa en la NPU Tensor G6 de Google Pixel 11. El paquete combina expertos en 2 bits, capas densas y KV cache en 4 bits, y un drafter especulativo MTP destilado, con el objetivo de eliminar por completo el fallback de computo en CPU.

El modelo esta disenado para inferencia en dispositivo (on-device): el README reporta 20,2-24,1 tok/s en Pixel 11 Pro XL (16 GB) y 11,1-14,8 tok/s en Pixel 11 estandar (12 GB), con un consumo de bateria sostenido de 5,06 W y unos 0,31-0,34 J/token en una ejecucion continua de 21.022 tokens. Es relevante porque demuestra la viabilidad de ejecutar un MoE de 35B en 2 bits sobre una NPU movil con ventana de contexto configurable hasta 131.072 tokens.

La ficha se basa exclusivamente en la model card del autor (publicada el 27 de diciembre de 2026) y en los metadatos de Hugging Face; no hay informacion independiente sobre el modelo base Qwen4-35B-A3B en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE: 30 capas DeltaNet + 11 capas de atencion con sparse-pool; mezclador de cabezales, bloque de lookup N-gram (PLE) y drafter especulativo MTP |
| Parametros totales | 35B (segun nombre del modelo y model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Configurable por el runtime: 16.384 (12 GB, 48-64 slots) hasta 73.720 (16 GB, 128-152 slots); opcion de 131.072 en dispositivos de 16 GB |
| Tipos de cuantizacion | Expertos en 2 bits (FreeTPU, order=2, per-row scales fp16); capas densas y KV cache en 4 bits; pool selection en 8 bits; tabla N-gram en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario del bundle FreeTPU: `experts_ft.q4x`, `scales.q4s`, `ngram.q4.q4ng`, `p1c/L00..L40.p1`, `slim/`, programas NPU en `eng/`, `ctx/`, `npool/` y `ft/`; incluye `vocab.gguf` (tokenizer Qwen4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35B totales, 3B activos) y la reestructura para ejecucion en la NPU Tensor G6. El grafo de inferencia comprende 30 capas DeltaNet y 11 capas de atencion con sparse-pool (implementadas con `atchain` de envio unico a la NPU y `skip-WK1`), un bloque de lookup N-gram (`ple`) en la capa 1, un mezclador de cabezales, una cabeza de salida en 2 bits y un drafter especulativo multi-token (`L40`, `sp_mtp`, `sp_hmm`). El runtime `q4serve` / `qwen-web` detecta el tier de memoria (16 GB o 12 GB) mediante `MemTotal`/`MemAvailable` y ajusta automaticamente el numero de slots de cache de expertos en RAM (`--slots`) y la ventana de contexto (`--ctx`) sin descargar pesos adicionales.

El proceso de cuantizacion y destilacion se realizo en tres componentes contra el forward exacto de la Tensor G6 (expertos 2 bits, KV 4 bits, seleccion de pool 8 bits hasta 128k): el Job E actualizo 1.371 de 10.240 expertos (KL a ~60k de 2,09 a 1,70; top-1 de 66,7% a 69,1%); el Job S entreno escalas per-row fp16 (KL 0,578→0,480 en <2k; 2,091→1,842 en ~60k; 0,720→0,708 en ~128k); y el Job D destilo el drafter L40 MTP (top-1 greedy de 56,5% a 78,0% en <2k, de 23,4% a 72,7% en ~60k y de 40,6% a 73,8% en ~128k). No se detalla en la informacion disponible el dataset de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con esfuerzo configurable (`reasoning_effort`: `off`, `low`, `high`, `xhigh`).
- Modo de pensamiento (etiquetas think) con ejecuciones sostenidas de decenas de miles de tokens (se cita una ejecucion continua de 21.022 tokens).
- Soporte nativo de `tools`/`tool_calls` y de la API OpenAI `/v1/chat/completions` con streaming SSE.
- Decodificacion especulativa multi-token integrada en la NPU (`L40` + `sp_mtp` + `sp_hmm`), con tasas de aceptacion del 57,4% al 86,2% segun configuracion.
- Contexto largo configurable (hasta 73.720 tokens por defecto en 16 GB; opcion de 131.072) mediante programas de atencion dividida (`ctx/`).
- Cache automatico de snapshots de system prompt.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo gestiona dialogos multi-turno con contexto de hasta 73.720 tokens (131.072 en dispositivos de 16 GB), lo que permite mantener historiales largos y documentos de referencia sin salir del telefono ni depender de la nube.
- Razonamiento extendido con modo de pensamiento: con `reasoning_effort` en `high` o `xhigh` y un drafter especulativo con 86,2% de aceptacion en ejecuciones sostenidas, es adecuado para tareas de analisis paso a paso ejecutadas localmente durante periodos largos (mas de 20 minutos sin fallos ni OOM segun el autor).
- Agentes locales con tool calling: el servidor compatible con OpenAI expone `tools`/`tool_calls`, lo que permite integrar el modelo con automatizaciones personales (calendario, notas, busquedas locales) mediante un endpoint en `127.0.0.1:8106`.
- Prototipado de aplicaciones moviles sin servidor: el runtime `qwen-web` ofrece una UI de navegador y API compatible con OpenAI, util para desarrolladores que quieran probar flujos de IA generativa en Android sin infraestructura cloud.
- Uso en entornos sin conectividad o con requisitos de privacidad: al ejecutarse integramente en la NPU con pesos en almacenamiento local y fallback cero de CPU, es aplicable a escenarios con datos sensibles que no pueden salir del dispositivo.
- Experimentacion con cuantizacion extrema en NPU: el bundle y el kernel FreeTPU (Apache-2.0) sirven como referencia para investigadores interesados en expertos MoE en 2 bits, destilacion de drafters y ejecucion bare-metal sobre la NPU Tensor G6.
- Evaluacion de eficiencia energetica en movilidad: con mediciones de 5,06 W y 0,31-0,34 J/token a nivel de dispositivo, resulta util para estudios de consumo energetico de inferencia local en moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de destilacion y de rendimiento del runtime:

| Metrica | Valor |
|---|---|
| Decode 16 GB (128-152 slots, 73.720 ctx) | 20,2 - 24,1 tok/s |
| Decode 12 GB (64 slots, 16.384 ctx) | 14,8 tok/s (primer turno en frio) |
| Decode 12 GB (48 slots, 16.384 ctx) | 11,1 tok/s (primer turno en frio) |
| Aceptacion del drafter (16 GB) | 70 - 86% |
| Aceptacion del drafter (12 GB) | 57,4 - 67,1% |
| Ejecucion sostenida (21.022 tokens, 21 min 28,9 s) | 16,3 tok/s de media; 0 crashes, 0 OOMs |
| Bateria y termica en ejecucion sostenida | 5,06 W; 42,2 °C en plateau; NPU a 467 MHz en equilibrio |
| Energia por token (dispositivo completo) | ~0,31 - 0,34 J/token |
| KL tras Job E (expertos 2 bits, ~60k) | 2,09 → 1,70 |
| Top-1 greedy del drafter tras Job D | <2k: 56,5% → 78,0%; ~60k: 23,4% → 72,7%; ~128k: 40,6% → 73,8% |

## Requisitos de hardware

- Hardware objetivo: NPU Tensor G6 de Google Pixel 11 (Pro XL/Fold de 16 GB o estandar de 12 GB), con Termux y root para ejecutar el motor C nativo.
- Memoria en RAM retenida: ~6,2 GB (16 GB, 128-152 slots), ~4,25 GB (12 GB, 64 slots) y ~3,67 GB (12 GB, 48 slots).
- Tamano del bundle en almacenamiento: 10,0 GB en el repositorio (experts_ft.q4x 7,8 GB; ngram.q4.q4ng 9,9 GB; p1c 1,2 GB; slim 860 MB; etc.).
- Tiempo de carga: 1,5-4,2 s en 16 GB; 0,9-1,6 s en 12 GB.
- GPU de escritorio: no disponible; el formato propietario del bundle no indica soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU de consumo generica: los pesos estan en formatos privativos de FreeTPU/NPU Tensor G6 y requieren el motor `qwen4-tensor-g6`.
- Despliegue: `./web/qwen-web` (UI de navegador + servidor OpenAI en `http://127.0.0.1:8106/`); variables de entorno `QWEN_CTX` y `QWEN_SLOTS` para ajustar contexto y slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tensor_G6 | 35B totales / 3B activos | Hasta 73.720 (131.072 opcional) en Pixel 11 16 GB | 20,2-24,1 tok/s en NPU Tensor G6 | Apache-2.0 | Hugging Face (`xThr45hx`), runtime propio y FreeTPU en GitHub |
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | No disponible (requiere GPU de escritorio) | No disponible en la informacion | No disponible en la informacion |
| Alternativas on-device de 35B en 2 bits | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos sobre otros modelos comparables (mismo tamano o misma tarea en NPU movil) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware y software especificos: el bundle solo funciona en Pixel 11 con Tensor G6, Termux y root, y con el motor `qwen4-tensor-g6`; no hay evidencia de soporte en CPU, GPU de escritorio ni otros chips.
- Formato no estandar: los pesos no estan en safetensors ni GGUF (salvo el tokenizer), lo que impide usarlos directamente con vLLM, llama.cpp, Ollama o TGI.
- Cuantizacion agresiva: expertos en 2 bits y KV en 4 bits implican perdida de precision; la propia model card registra KL de 1,70 a ~60k tras destilacion y top-1 greedy del drafter del 78,0% en <2k, lo que sugiere degradacion en contextos largos.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones independientes ni benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Idiomas no declarados: no se documenta que idiomas soporta; el uso en castellano u otros idiomas fuera del caso de uso original no esta verificado.
- Repositorio con 0 descargas y 0 likes y muy reciente (creado y actualizado el 27 de diciembre de 2026): no hay validacion externa de la comunidad ni resultados reproducidos por terceros.
- Termica y rendimiento dependientes de la configuracion: el throughput varia de 11,1 a 24,1 tok/s segun tier de memoria, slots y contexto; el NPU hace throttling a 467 MHz en equilibrio.
- Licencia Apache-2.0 declarada para el bundle, pero las dependencias (modelo base Qwen4-35B-A3B, FreeTPU) deberian verificarse por separado antes de uso comercial; los derechos del modelo base no se detallan en la informacion.
- El runtime expone un servidor OpenAI local en `127.0.0.1:8106`; cualquier exposicion fuera del dispositivo queda fuera del proposito declarado y no se documentan modelos de seguridad de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xThr45hx/Qwen4-35B-A3B-Tensor_G6
- Repositorio del motor C nativo: https://github.com/Thr45hx/qwen4-tensor-g6
- FreeTPU (entorno bare-metal Tensor G6): https://github.com/Thr45hx/freetpu
- Proyecto original dedicado a 2-bit MoE experts (referenciado en la model card): `https://github.com/Thr45hx/freetpu` / proyecto upstream FreeTPU (sin URL adicional en la informacion disponible)
- Otros enlaces (paper, blog, demo): no disponibles en la informacion proporcionada.
