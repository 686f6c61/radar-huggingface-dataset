# nxtlvltech/B-Line-Mini-Inkling-2-Mini

## Resumen

B-Line Mini Inkling-2 Mini es un paquete de cuantizaciones y complementos opcionales para el modelo `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `nxtlvltech` bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada del modelo base (26,4B parámetros totales, aproximadamente 3B activos, arquitectura de transformer con bucles) orientada a su ejecución en GPUs Intel Arc mediante el runtime B-Line (v1.5.0+ / v1.5.1+). El repositorio incluye varias carpetas con cuantizaciones específicas por tarjeta gráfica (NVFP4/MXFP8/Q8, IQ3_S, IQ2_S) y módulos adicionales como un drafter especulativo, un injerto de engramas, atención dispersa KVQSA y una LoRA de auto-especulación.

La relevancia de este paquete radica en que demuestra una vía práctica para ejecutar un modelo MoE de 26,4B con contexto largo (hasta 256K) en GPUs de consumo y gama profesional de Intel, con cuantizaciones que reducen el peso de 16,20 GiB a 9,19 GiB y con complementos que mejoran el throughput mediante decodificación especulativa y atención dispersa. Todos los componentes son opcionales, con interruptores verificados bit-exactos, y no contienen pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 24 capas fisicas / 48 visitas en bucle, MoE |
| Parametros totales | 26,4B |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | Hasta 256K (segun cuantizacion y configuracion DFlare) |
| Tipos de cuantizacion | NVFP4, MXFP8, Q8_0, IQ3_S, IQ2_S, BF16/F32 para controladores recurrentes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura de transformer con bucles: 24 capas fisicas que se recorren 48 veces (dos visitas por capa), lo que permite aumentar la profundidad efectiva sin incrementar el numero de parametros. Es un modelo MoE con 26,4B parametros totales y aproximadamente 3B activos por token. El paquete de `nxtlvltech` no entrena el modelo, sino que lo cuantiza y lo acompaña de modulos opcionales: un tronco denso Q8_0 protegido frente a outliers (1,602 GiB, SQNR minimo de 43,00 dB y medio de 44,96 dB), controladores recurrentes en BF16/F32 exactos y shards de expertos MoE en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) sin recuantizacion adicional (KL de 0,0000).

Los complementos incluyen un drafter especulativo `DBlaze-FT V4` (317,90M parametros, 606,35 MiB en BF16) afinado con Bounded-TV, un injerto de engramas post-bucle en la capa 18 (`Engram-L18-Coda-V3`, 54,04 MiB), atencion dispersa KVQSA con top-k 512 (45,02 MiB en F32), una LoRA de auto-especulacion de un bucle (`SelfSpec-1Loop-LoRA`, 61,89 MB) y una torre de vision Q8 en vista previa para B-Line v1.6.0. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think) segun la model card del modelo base.
- Razonamiento multi-paso y resolucion de problemas, con mejoras notables en matematicas al usar el drafter especulativo (hasta 123,35 tok/s en tareas de matematicas).
- Generacion de codigo, con ganancias de throughput del 4,18% en tareas de codigo con `DBlaze-FT V4`.
- Contexto largo: hasta 256K tokens con atencion dispersa KVQSA, con rendimiento estable entre 64K y 256K (45,2-46,8 tok/s).
- Decodificacion especulativa integrada mediante `DBlaze-FT V4` y `SelfSpec-1Loop-LoRA`.
- Capacidades multimodales en vista previa (torre de vision Q8, `--vision 1`), incluyendo imagenes en mensajes con rol `tool`.
- Soporte de tool calling y function calling segun la model card del modelo base (no detallado en la informacion proporcionada).
- Capacidad de streaming NIAH (Needle In A Haystack) zero-shot de 8K a 128K con KL de 0,00925 a 64K.

## Casos de uso

- Inferencia local en GPUs Intel Arc de gama profesional: el paquete `B70-B60-NVFP4-MXFP8-Q8` ocupa 16,20 GiB en disco y 18,03 GiB de VRAM residente con 32K de contexto int8, lo que permite ejecutar el modelo completo en una Arc Pro B70 (32 GB) o B60 (24 GB) con velocidades de 77,5-81,0 tok/s a temperatura 1,0 y 89,6 tok/s en modo greedy.
- Despliegue en GPUs de consumo Intel Arc B580 (12 GB): la cuantizacion `B580-12GB-IQ2_S-Mix` ocupa 9,84 GiB en disco y 11,18 GiB de VRAM con 32K de contexto, alcanzando 63,85 tok/s a temperatura 1,0, lo que hace viable la ejecucion de un MoE de 26,4B en una tarjeta de 12 GB.
- Procesamiento de documentos largos: la variante `B580-12GB-IQ2_S-128K` con 11,22 GiB de VRAM y 128K de contexto permite analizar contratos, informes o codebases extensos en una sola pasada, manteniendo 51,2 tok/s a temperatura 1,0.
- Generacion de codigo asistida en produccion: el drafter `DBlaze-FT V4` mejora el throughput un 4,18% en tareas de codigo y un 9,42% en chat, lo que reduce la latencia en asistentes de programacion integrados en IDE.
- Razonamiento matematico y resolucion de problemas: con `DBlaze-FT V4` el rendimiento en matematicas alcanza 123,35 tok/s (mejora del 13,46% frente al drafter base), adecuado para tutoria automatica o verificacion de calculos.
- Atencion al cliente automatizada con contexto largo: la atencion dispersa KVQSA mantiene 45,2-46,8 tok/s de forma estable entre 64K y 256K tokens, lo que permite gestionar conversaciones multi-turno con historial extenso sin degradacion de velocidad.
- Recuperacion aumentada (RAG) sobre corpus extensos: el injerto de engramas `Engram-L18-Coda-V3` reduce la perplejidad en prosa factual un 0,799% y mejora el Top-1 un 0,13 pp, lo que ayuda en tareas de recuperacion y respuesta factual.
- Analisis multimodal en vista previa: la torre de vision Q8 (316,15 MiB, 10,8 ms de codificacion en GPU) permite procesar imagenes junto con texto en una Arc B580 con 11,028 GiB de VRAM pico.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del paquete cuantizado, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion las metricas de calidad de cuantizacion y velocidad reportadas por el autor:

| Configuracion | KL Top-5 (int8 / int4) | VRAM residente + contexto | Velocidad T=1.0 / greedy (tok/s) | Throughput 4K (tok/s) | Concurrencia C=8 (tok/s) |
|---|---|---|---|---|---|
| B70-B60-NVFP4-MXFP8-Q8 | 0,0003 / 0,0025 | 18,03 GiB (32K int8) | 77,5-81,0 / 89,6 | 2.206 | 142-145 |
| B50-16GB-IQ3_S | 0,078 / 0,103 | 14,87 GiB (256K int4) | 50,1 / 54,2 | 1.191 | 129,5 |
| B580-12GB-IQ2_S-Mix | 0,115 / 0,135 | 11,18 GiB (32K int8) / 11,34 GiB (64K int4) | 63,85 (32K) / 58,06 (64K) | 1.197 | 128,8 |
| B580-12GB-IQ2_S-128K | 0,128 / 0,157 | 11,22 GiB (128K int4) | 51,2 / 56,5 | 1.200 | 128,6 |

Rendimiento de los complementos sobre una Arc Pro B70:

| Complemento | Beneficio medido |
|---|---|
| DBlaze-FT V4 | 77,16 tok/s T=1.0 (+2,20% medio, +3,01% agregado); 86,06 tok/s greedy (+3,62%); chat +9,42%; codigo +4,18%; matematicas +13,46% hasta 123,35 tok/s |
| Engram-L18-Coda-V3 | -1,84% PPL Dev; -0,799% PPL prosa factual (+0,13 pp Top-1); -0,072% prosa de codigo; -0,098% prosa general |
| KVQSA-Global | 2,06x T=1.0 (46,40 vs 22,51) y 2,68x greedy (79,32 vs 29,64) a 128K + DFlare; 2,10x a 256K (46,15 vs 21,99); 4/4 NIAH C=4 a 32K (75,14 tok/s) |
| SelfSpec-1Loop-LoRA | +25,1% en NIAH a 32K (51,75 vs 41,38 tok/s); +7,7% T=1.0 y +10,1% greedy en 128K IQ2_S-Mix |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,18 GiB (B580 con IQ2_S-Mix a 32K) y 18,03 GiB (B70/B60 con NVFP4/MXFP8/Q8 a 32K int8).
- GPUs recomendadas: Intel Arc Pro B70 (32 GB), Intel Arc Pro B60 (24 GB), Intel Arc Pro B50 (16 GB), Intel Arc B580 (12 GB) e Intel Panther Lake Arc B390.
- Cabe en GPU de consumo: si, en Intel Arc B580 (12 GB) con las cuantizaciones IQ2_S-Mix (11,18 GiB) o IQ2_S-128K (11,22 GiB).
- Opciones de despliegue: runtime B-Line (v1.5.0+ / v1.5.1+), con soporte SYCL y kernels ESIMD SOA-16 BF16-XOR para IQ3_S/IQ2_S. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 77,5-89,6 tok/s en B70 con NVFP4/MXFP8/Q8; 50,1-54,2 tok/s en B50 con IQ3_S; 63,85 tok/s en B580 con IQ2_S-Mix a 32K; 51,2-56,5 tok/s en B580 con IQ2_S-128K.
- Descarga selectiva: se recomienda descargar solo la subcarpeta necesaria con `hf download --include "<subfolder>/*"`, dado que el repo completo ocupa 38,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| B-Line Mini Inkling-2 Mini (este paquete) | 26,4B totales / ~3B activos | Hasta 256K | Apache 2.0 | Hugging Face (nxtlvltech) | Cuantizaciones para Intel Arc; complementos opcionales |
| thinkingmachines/Inkling-2-Mini (modelo base) | 26,4B totales / ~3B activos | No disponible | No disponible | Hugging Face | Modelo original sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | Hugging Face | Modelo base secundario citado; sus tablas de engramas se usan en el injerto L18 |

No se dispone de datos de benchmarks estandar ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (en); no hay capacidades multilingues documentadas.
- El paquete esta disenado especificamente para GPUs Intel Arc y el runtime B-Line; no se documenta compatibilidad con CUDA, ROCm ni otros backends.
- El injerto de engramas `Engram-L18-Coda-V3` requiere tablas de engramas locales del usuario procedentes de `deepseek-ai/DeepSeek-V4.1-Flash-1214`; no se redistribuyen pesos de terceros.
- La torre de vision Q8 esta en vista previa y solo se distribuye con B-Line v1.6.0.
- Las cuantizaciones agresivas (IQ2_S) introducen perdida de calidad medible: KL Top-5 de 0,115-0,157 frente a 0,0003-0,0025 de la variante NVFP4/MXFP8/Q8.
- El repo completo ocupa 38,5 GB; es necesario descargar solo la subcarpeta correspondiente a la GPU objetivo.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar el rendimiento en tareas generales con otros modelos.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero aplicable a cualquier modelo generativo de texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros pueden tener condiciones adicionales no detalladas.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/B-Line-Mini-Inkling-2-Mini
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
