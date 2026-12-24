# QuestaLab/qwen4-llamacpp-rdna2

## Resumen

QuestLab/qwen4-llamacpp-rdna2 es un repositorio de tipo model card que documenta un conjunto de parches (v1.0 a v1.5) sobre el fork de llama.cpp para ejecutar el modelo Qwen4-35B-A3B (`qwen4exp`) en GPUs integradas AMD RDNA2 (concretamente una Radeon 680M en un mini PC Ryzen 7 7735HS con 32 GB de RAM DDR5) mediante el backend Vulkan (RADV). No contiene pesos: solo describe cómo compilar el fork parcheado, qué variables de entorno y flags de ejecución usar, y los resultados de rendimiento medidos frente al llama.cpp upstream.

El objetivo es hacer viable un modelo MoE de 35B parámetros totales (con ~3B activos) con ventana de contexto de hasta 262144 tokens en un equipo de escritorio con 26 GiB de GTT y menos de 1 GiB de VRAM dedicada, consiguiendo tasas de prefill de ~233 tok/s (pp512) y de decodificación de ~21 tok/s (tg128) en `llama-bench`. Las mejoras clave incluyen ajuste de la profundidad top-k de expertos MoE por capa, decodificación especulativa híbrida (SuffixDecoding + MTP), restauración de LoRA en slots, drenaje por submit en prefill Vulkan y una optimización específica de AMD para `mul_mat_vec_q`.

Es relevante porque demuestra que un modelo de 35B parámetros MoE puede ser utilizable en hardware consumer de gama baja (APUs AMD) sin depender de CUDA ni de GPUs dedicadas, aunque exige desactivar el dot product entero de Mesa RADV para evitar cuelgues del driver.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen/Qwen4-35B-A3B; inferida por los tags y descripción del MoE) |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | ~3B (A3B en el nombre del modelo) |
| Longitud de contexto | Hasta 262144 tokens (`-c 262144`) con KV cache cuantizada q8_0 |
| Tipos de cuantizacion | GGUF: UD-IQ3_S (adoptada en producción), UD-IQ4_XS; KV cache q8_0; Engram PLE en Q8_0 |
| Idiomas soportados | No disponible (no se especifica; el README incluye ejemplos en inglés y japonés) |
| Licencia | MIT (parches y documentación del repo; los pesos siguen la licencia de cada distribuidor) |
| Formato de pesos | GGUF (shards), no incluidos en el repositorio |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: aplica una serie de parches sobre el commit `bca9a7498343cf3d1cad20b44190d10b91b04db3` de llama.cpp (12 ficheros modificados, +1255/-37 líneas) para adaptar la ejecución del modelo base Qwen4-35B-A3B (arquitectura MoE, ~3B parámetros activos) al backend Vulkan en RDNA2. Los parches cubren: (1) calibración del top-k de expertos MoE por capa (`QWEN4_MOE_K_EXEC`, `QWEN4_MOE_K_NORM`, `QWEN4_MOE_MIN_LAYER`, `QWEN4_MOE_MAX_TOKENS`), usando top-10 expertos en capas ≥16 durante decode; (2) decodificación especulativa híbrida que combina SuffixDecoding sobre coincidencias de historial con MTP (multi-token prediction) seleccionando según coste; (3) sidecar de LoRA por slot para recuperar la configuración al hacer restore en frío; (4) drenaje por submit en prefill Vulkan para eliminar una regresión del 35 % en prefills de 24K; (5) un ajuste específico para `rm_kq=4`/`rm_iq=8` en mat-vec AMD.

Los datos de entrenamiento del modelo base no se detallan en la información proporcionada. En cuanto a innovaciones de ejecución, el fork utiliza `--fa on`, KV cache q8_0 (`-ctk q8_0 -ctv q8_0`), carga por mmap con lazy mode, offload de la embedding table por capa a CPU (`-ot per_layer_token_embd=CPU`), y un módulo Engram (PLE) en Q8_0 cargado como fichero GGUF adicional. La decodificación especulativa usa MTP con `--spec-draft-n-max 2` combinado con SuffixDecoding (`QWEN4_HYBRID_SUFFIX=1`).

## Capacidades

- Generación de texto en inglés y japonés (los evaluados en los reportes del repo), con soporte explícito de contexto largo (hasta 262K tokens).
- Razonamiento de múltiples pasos mediante modo thinking (MTP y reasoning observados en las pruebas E2E del repo).
- Carga de LoRA externa en runtime (por ejemplo `qwen4-35b-a3b-multilingual-fix.gguf` para corregir capacidades multilingües).
- Decodificación especulativa híbrida (SuffixDecoding + MTP) para incrementar throughput en tareas con repetición léxica.
- Capacidad de ejecutar en GPUs integradas RDNA2 con menos de 1 GiB de VRAM dedicada mediante GTT (26 GiB en el equipo de referencia).
- API compatible con servidor llama.cpp (`--api-key-file`, `--slot-save-path`, `--cache-ram`, `-np 1`), lo que habilita uso en modo servidor local.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente local de propósito general en mini PC: el modelo se ejecuta en un Ryzen 7 7735HS con Radeon 680M y 32 GB de RAM, ofreciendo generación a ~21-30 tok/s sin GPU dedicada, lo que permite tener un LLM privado sin costes de nube.
- Procesamiento de documentos largos con ventana de 262144 tokens: útil para resumir o consultar manuales extensos, ya que el fork evita la degradación de prefill observada en upstream para contextos de 24K o superiores (+35 % de mejora por drenaje por submit).
- Autocompletado o generación de código asistida con decodificación especulativa: la combinación SuffixDecoding+MTP acelera la generación cuando el texto de salida repite patrones del contexto, como en ficheros fuente con estructuras repetitivas.
- Servidor de inferencia local con API HTTP: llama.cpp expone el modelo como servicio con `--api-key-file`, lo que permite integrarlo en aplicaciones internas sin necesidad de GPU NVIDIA.
- Corrección lingüística multilingüe mediante sidecar LoRA: la arquitectura de carga de LoRA por slot permite alternar un LoRA de corrección multilingüe (`qwen4-35b-a3b-multilingual-fix.gguf`) sin reinstanciar el modelo.
- Reproducción y estudio de cuantizaciones GGUF en hardware Red Team/consumo: los scripts permiten comparar UD-IQ3_S frente a UD-IQ4_XS o evaluar el impacto de Engram PLE en Q8_0 sobre la calidad del modelo.
- Benchmarking de drivers Vulkan en RDNA2: el repo ofrece metodología comparativa upstream vs fork y métricas registradas (pp512, tg128, E2E con 24K), útil para validar actualizaciones de Mesa/RADV antes de desplegar.

## Benchmarks y rendimiento

El repositorio publica mediciones propias comparando upstream vs fork v1.5-rmkq4 en el mismo hardware (Ryzen 7 7735HS, Radeon 680M con Mesa 26.3.2 RADV, 32 GB DDR5-4800, GTT 26 GiB, VRAM 0,50 GiB):

| Metrica | Upstream | v1.5-rmkq4 | Delta |
|---|---:|---:|---:|
| `llama-bench` pp512 (tok/s) | 165,014 ± 1,513 | 233,110 ± 2,635 | +41,27 % |
| `llama-bench` tg128 (tok/s) | 20,783 ± 0,036 | 21,083 ± 0,012 | +1,44 % |
| E2E `lcb:abc397_c` (tok/s) | 28,518 | 27,598 | −3,23 % |
| E2E inglés, 3 preguntas (tok/s) | 29,153 (2/3 correctas) | 30,653 (3/3 correctas) | +5,15 % |
| E2E japonés epoll (tok/s) | 21,369 | 20,096 | −5,96 % |
| E2E prefill 24K×2 Run2 (s) | 100,55 | 103,12 | +2,55 % |
| E2E decode tras 24K (tok/s) | 27,802 | 27,907 | +0,38 % |

`llama-bench` se ejecutó sin `--ple`, `--lora` ni MTP; los E2E con la configuración de producción (PLE + LoRA + MTP n2, CTX 262144). En ambas condiciones, dmesg registró 2 anomalías GPU en cada caso y 0 eventos DeviceLost. No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta con `-ngl 999` sobre GTT (26 GiB configurados en el equipo de referencia) y VRAM dedicada de solo 0,50 GiB; UD-IQ3_S (cuantización de producción) es la que entra en 32 GB de RAM totales.
- GPU recomendadas: Radeon 680M (RDNA2, GFX1033, 12 CU) es el objetivo explícito; cualquier GPU AMD con soporte Vulkan RADV debería funcionar en principio, aunque solo se han publicado mediciones para 680M.
- Compatibilidad con GPU consumer: sí, en APUs AMD RDNA2 con al menos 32 GB de RAM (requiere GTT ampliado a ~26 GiB). No se documenta compatibilidad con NVIDIA/Apple.
- Opciones de despliegue: llama.cpp con backend Vulkan (build con `-DGGML_VULKAN=ON -DGGML_NATIVE=ON -DGGML_OPENMP=ON`), servidor HTTP integrado con `--api-key-file` y `--slot-save-path`. No se menciona soporte vLLM, TGI ni Ollama.
- Latencia y throughput: pp512 ~233 tok/s, tg128 ~21 tok/s en `llama-bench`; E2E de producción ~27-31 tok/s con contexto 262144 y decodificación especulativa activa; prefill de 24K en ~100-103 s.
- Advertencia crítica de hardware: es obligatorio exportar `GGML_VK_DISABLE_INTEGER_DOT_PRODUCT=1` bajo Mesa 26.3.2 RADV, o se produce un fault de protección de GPU (`GCVM_L2_PROTECTION_FAULT` sobre VA `0x8000f0000000`) con reset y dispositivo bloqueado.

## Comparativa con modelos similares

| Aspecto | QuestLab/qwen4-llamacpp-rdna2 (fork sobre Qwen4-35B-A3B) | llama.cpp upstream + Qwen4-35B-A3B | Otras builds Qwen4-35B-A3B GGUF (p. ej. Unsloth) |
|---|---|---|---|
| Tipo de artefacto | Parches + config + reportes (sin pesos) | Build oficial del motor | Pesos GGUF |
| Parametros | 35B totales / ~3B activos | 35B / ~3B | 35B / ~3B |
| Contexto máximo documentado | 262144 tokens | Limitado por memoria y rendimiento de prefill | Depende del runtime |
| Rendimiento en Radeon 680M | pp512 233 tok/s (+41,27 % vs upstream), tg128 21,08 tok/s | pp512 165 tok/s, tg128 20,78 tok/s | No disponible en esta información |
| Optimizaciones específicas | Top-k MoE por capa, SuffixDecoding+MTP híbrido, drain por submit en prefill, `rm_kq=4` AMD | Ninguna específica para RDNA2 | No disponibles |
| Licencia | MIT (parches/documentación) | MIT | Licencia del respectivo repo |
| Disponibilidad | GitHub `lykeion-dev/llama-cpp-qwen4-rdna2` y `qwen4-llamacpp-tuning` | Repositorio oficial ggml-org/llama.cpp | Hugging Face |

No hay un modelo equivalente comparable en la información proporcionada que ofrezca este conjunto de optimizaciones para ejecutar Qwen4-35B-A3B en APUs AMD; el propio repo presenta la comparativa contra llama.cpp upstream como referencia principal.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; dependen del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no evaluado en los benchmarks del repo; las métricas son de rendimiento, no de calidad factual (salvo el 3/3 en preguntas en inglés frente a 2/3 en upstream).
- Limitaciones de idioma: los ejemplos de evaluación son en inglés y japonés; no hay evaluación publicada de castellano. El autor recomienda cargar un LoRA multilingüe específico, lo que sugiere debilidades multilingües en el modelo base.
- Limitaciones de contexto: aunque el modelo configura 262144 tokens, el rendimiento depende del GTT disponible; en 24K se requiere ~100 s de prefill en el hardware de referencia.
- Restricción de licencia para uso comercial: los parches son MIT, pero los pesos (Qwen4-35B-A3B, GGUF de Unsloth, Engram PLE, LoRA multilingüe) tienen licencias propias que el usuario debe verificar antes de uso comercial.
- Caveat crítico de producción: `GGML_VK_DISABLE_INTEGER_DOT_PRODUCT=1` es obligatorio con Mesa 26.3.2 RADV. Omitirlo puede colgar el dispositivo GPU.
- Compatibilidad: todas las mediciones se han realizado en una única configuración (Ryzen 7 7735HS / Radeon 680M / Mesa 26.3.2 / kernel 7.3.9). No hay datos en otras GPUs o versiones de driver, por lo que la reproducibilidad en otros equipos no está garantizada.
- El repositorio no contiene pesos; el usuario debe obtener Qwen4-35B-A3B, su GGUF cuantizado, el Engram PLE y el LoRA de los distribuidores indicados.
- Estado del proyecto: primera versión creada el 2026-12-24, con 0 descargas y 0 likes; se trata de un trabajo reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QuestaLab/qwen4-llamacpp-rdna2
- Código y parches: https://github.com/lykeion-dev/llama-cpp-qwen4-rdna2
- Reportes de tuning y benchmarks: https://github.com/lykeion-dev/qwen4-llamacpp-tuning
- Dataset de tuning: https://huggingface.co/datasets/QuestaLab/qwen4-llamacpp-tuning
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF cuantizados: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Reporte final upstream vs v1.5: https://github.com/lykeion-dev/qwen4-llamacpp-tuning/blob/main/reports/final-bench-vanilla-v15/REPORT.md
- Reporte v1.5-k8: https://github.com/lykeion-dev/qwen4-llamacpp-tuning/blob/main/reports/final-bench-v15-k8/REPORT.md
- Reporte task33: https://github.com/lykeion-dev/qwen4-llamacpp-tuning/blob/main/reports/task33-v15-final/REPORT.md
