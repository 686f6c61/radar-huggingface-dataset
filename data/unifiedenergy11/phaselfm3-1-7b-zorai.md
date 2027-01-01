# unifiedenergy11/PhaseLFM3-1.7B-Zorai

## Resumen

PhaseLFM3-1.7B-Zorai es una cuantización GGUF publicada por el usuario `unifiedenergy11` sobre `mkurman/lfm3-1.7b-zorai`, un ajuste post-entrenamiento sin retropropagación de `LiquidAI/LFM3-1.7B`. El modelo base es un transformer híbrido de 1.728.801.600 parámetros y 24 capas que combina 13 capas de convolución corta con compuerta (shortconv), 5 capas de atención de ventana deslizante de 256 tokens y 6 capas de atención global con contexto declarado de 256K tokens (`262.144`). El repositorio incluye únicamente los pesos en formato GGUF, sin modificar respecto al modelo fuente, y una propuesta de parche para `llama.cpp` que implementa un motor denominado PhaseAttn Engine v14.1.

La relevancia del proyecto radica en su objetivo declarado: ejecutar el contexto nativo de 256K en hardware de borde con una huella de memoria total inferior a 2 GiB. El autor reporta, en una Radeon 8060S con Vulkan 1.4, una reducción del KV cache global de 6 capas de 3.000 GiB a 271,50 MiB mediante una estrategia de memoria fractal en tres niveles, manteniendo las capas de ventana deslizante y convolución en FP16 exacto (18 de 24 capas). Todo ello sin reentrenamiento de pesos y con soporte declarado de tool calling y cargas agénticas de múltiples turnos.

Conviene señalar que el repositorio presenta un perfil de publicación atípico: 0 descargas y 0 likes en el momento de la consulta, licencia `lfm-open-1.0` con campo `license: other`, idioma declarado únicamente inglés y métricas publicadas exclusivamente por el propio autor sin validación independiente. Las cifras de rendimiento y de perplejidad deben tratarse como afirmaciones del autor, no como resultados reproducidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 24 capas: 13 capas shortconv con compuerta, 5 capas de atención de ventana deslizante de 256 tokens y 6 capas de atención global NeoX con Partial-RoPE `64\|64`, QK-Norm, sandwich norm y puertas sigmoideas por cabeza |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) declarados en el modelo base |
| Tipos de cuantizacion | GGUF `Q8_0` y `Q4_K_M`; el motor propuesto añade cuantización del KV cache en `q3/e8` y `q2/e8` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `lfm-open-1.0` (campo `license: other`, con enlace `LICENSE`) |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama-cpp`) |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM3-1.7B` emplea una arquitectura híbrida de tres tipos de capa: convoluciones cortas con compuerta (estado de 0,61 MiB), atención de ventana deslizante de 256 tokens (7,50 MiB en FP16 exacto para las 5 capas) y atención global de 256K sobre 6 capas con RoPE parcial `64|64` y normalización QK. Sobre esa base, `mkurman/lfm3-1.7b-zorai` aplica lo que el autor describe como ajuste post-entrenamiento "backprop-free", es decir, sin retropropagación y sin actualizar los pesos. El repositorio de `unifiedenergy11` no modifica los pesos: empaqueta dos cuantizaciones GGUF verificadas con SHA-256 y distribuye un parche de 7.473 líneas contra el commit `1579b0254` de `ggml-org/llama.cpp` que implementa el motor de inferencia PhaseAttn v14.1.

La innovación técnica declarada no está en los pesos sino en la gestión del KV cache y en el kernel de atención de Vulkan. El llamado "3-Tier Fractal Memory" comprime únicamente el estado global de las 6 capas de contexto largo, dejando intactas las 18 capas restantes. El autor acompaña el repositorio con dos documentos técnicos (`physics_of_intelligence_monograph.pdf` y `phase_memory_physics_whitepaper.pdf`), un recibo criptográfico SHA-256 verificable mediante un binario Rust `phaseattn-gpu.exe verify-receipt`, y métricas de perplejidad sobre WikiText-2 a 16K y 32K. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional en inglés (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Soporte de tool calling y function calling, con formato XML y JSON según las pruebas del autor.
- Razonamiento agéntico de múltiples turnos: el autor reporta 16 de 16 llamadas a herramientas válidas en una sesión agéntica de 34K tokens y 22 de 22 saltos entre turnos.
- Recuperación en contexto largo ("needle in a haystack"): el autor reporta 10 de 10 aciertos exactos a 128K y 9 de 10 sobre un contexto vivo de 237.673 tokens.
- Capacidad de contexto nativo de 256K tokens sin ventanas deslizantes artificiales, según la documentación del repositorio.
- Ejecución orientada a borde: el objetivo declarado es inferencia en iGPU y GPU de consumo mediante kernels Vulkan.
- No se declara soporte de visión, audio, modo de pensamiento explícito ni capacidades multimodales.

## Casos de uso

- Atención al cliente con memoria de conversación extensa: el modelo puede mantener un historial de decenas o cientos de miles de tokens en la misma pasada, lo que evita resúmenes intermedios y pérdida de contexto en hilos de soporte largos.
- Agentes de automatización con tool calling: las pruebas declaradas de 16 turnos con XML y JSON lo sitúan como candidato para orquestadores que encadenan búsquedas, consultas a APIs y escritura de resultados en pasos sucesivos.
- Análisis de documentos largos en local: informes, expedientes o bases de código de hasta 256K tokens procesados íntegros en un equipo sin GPU dedicada, aprovechando la huella de 1,297 GiB declarada con `Q4_K_M` para el contexto completo.
- Generación y revisión de código Python: el autor publica resultados sobre `CODE-EXEC-24` (13 de 24 en `Q8_0`, 12 de 24 en `Q4_K_M`), lo que lo hace útil como asistente de código en entornos con recursos limitados, no como generador de referencia.
- Asistente de escritorio o embebido en aplicaciones nativas: el parche Vulkan y los tamaños de cuantización permiten integrarlo en herramientas de escritorio con iGPU (por ejemplo, portátiles con gráficos integrados AMD) como motor de texto local sin conexión.
- Búsqueda y recuperación sobre corpus personales: la capacidad de recuperación en ventanas de 128K declarada permite indexar libros, notas o transcripciones y consultarlos sin infraestructura de RAG completa.
- Evaluación de investigación sobre gestión de KV cache: el repositorio aporta parche, recibo SHA-256 y bancos de perplejidad que lo convierten en material de estudio para quienes investigan compresión de caché y atención de largo contexto.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los publicados por el autor en la model card, medidos en una AMD Radeon 8060S con Vulkan 1.4. No hay validación independiente.

| Prueba (Radeon 8060S) | Stock FP16 | v14.1 `q2/e8` | v14.1 3-Tier Fractal |
|---|---|---|---|
| KV VRAM a 256K (6 capas globales) | 3.000 GiB | 398,00 MiB | 271,50 MiB |
| KV VRAM total a 256K | 3,007 GiB | 0,396 GiB | 0,273 GiB |
| Huella total `Q4_K_M` / `Q8_0` a 256K | 4,031 / 4,727 GiB | 1,420 / 2,115 GiB | 1,297 / 1,992 GiB |
| Perplejidad WikiText-2 a 16K (`Q8_0`) | 19,4417 | 18,3774 | 13,4787 |
| Perplejidad WikiText-2 a 32K (`Q8_0`) | 51,2253 | 50,89 | 31,0864 |
| `llama-bench` tg128 a 32K / 64K / 128K (`Q4_K_M`) | 55,15 / 70,33 / 10,56 t/s | 37,45 / 24,79 / 28,78 t/s | 103,19 / 89,48 / 22,77 t/s |
| CODE-EXEC-24 (Python, `Q8_0`) | 13/24 | 13/24 | 13/24 |
| Agente 16 turnos, 34K, sin GBNF (`Q8_0`) | 16/16 XML, 7/7 JSON, 22/22 saltos | 16/16 XML, 7/7 JSON, 21/22 saltos | 16/16 XML, 7/7 JSON, 17/22 saltos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: aproximadamente 1,05 GiB con `Q4_K_M` (`1.048,69 MiB`) y 1,72 GiB con `Q8_0` (`1.760,72 MiB`).
- VRAM para KV cache a 256K: 0,273 GiB con la configuración 3-Tier Fractal, 0,396 GiB con `q2/e8` y 0,459 GiB con `q3/e8`, según las cifras del autor.
- Huella total declarada a 256K: 1,297 GiB en `Q4_K_M` + 3-Tier y 1,992 GiB en `Q8_0` + 3-Tier.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GiB o más de VRAM en FP16 convencional y en iGPU con 2 GiB asignables usando las configuraciones comprimidas. El autor reporta ejecución en una Radeon 8060S (gráficos integrados de AMD).
- Opciones de despliegue: `llama.cpp` con el parche `phaseattn_llamacpp_vulkan_v14_1_1579b0254.patch` aplicado sobre el commit `1579b0254`; backend Vulkan. No se documenta compatibilidad con vLLM, TGI ni Ollama en la información disponible.
- Rendimiento declarado: 103,19 t/s en generación a 32K con `Q4_K_M` y 3-Tier, 28,78 t/s a 128K con `q2/e8`, y 22,77 t/s a 128K con 3-Tier, todos en Radeon 8060S.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PhaseLFM3-1.7B-Zorai (este) | 1,73B | 256K | `lfm-open-1.0` | GGUF en Hugging Face; requiere parche de `llama.cpp` para el motor PhaseAttn |
| LiquidAI/LFM3-1.7B | 1,73B | 256K | `lfm-open-1.0` | Modelo base oficial de Liquid AI, pesos originales |
| mkurman/lfm3-1.7b-zorai | no disponible | 256K | no disponible | Ajuste post-entrenamiento del autor del método, pesos de referencia para la cuantización |
| Otros modelos de 1-2B con contexto extendido (por ejemplo, la familia Qwen o Llama de tamaño equivalente) | ~1-3B | variable, típicamente 32K-128K | variable según familia | No se dispone de comparación medida en esta información |

No se dispone de una comparación con resultados empíricos frente a modelos de la misma categoría; las cifras de la model card se limitan a contrastar las variantes del propio motor PhaseAttn frente al modelo en FP16.

## Limitaciones y advertencias

- Los resultados de rendimiento, perplejidad y recuperación provienen exclusivamente del autor y no han sido replicados por terceros.
- El repositorio no añade datos de entrenamiento propios: los pesos son una cuantización del modelo base, por lo que hereda sus sesgos y tasas de alucinación.
- Idioma declarado únicamente inglés; el rendimiento fuera de inglés no está documentado y no debería asumirse.
- El motor PhaseAttn requiere aplicar un parche de 7.473 líneas sobre un commit concreto de `llama.cpp` (`1579b0254`) y compilar con backend Vulkan; sin ese parche, el modelo funciona como una cuantización GGUF convencional con el KV cache estándar.
- Las afirmaciones sobre el motor ("física de la memoria de fase", "fractal memory") no están sujetas a revisión por pares en la información disponible y deben evaluarse con escepticismo.
- La licencia `lfm-open-1.0` se declara con el campo `license: other`; es necesario leer el archivo `LICENSE` para conocer las restricciones de uso comercial antes de desplegar el modelo en producción.
- El repositorio presenta 0 descargas y 0 likes y una diferencia de 31 segundos entre creación y actualización, lo que sugiere un proceso de publicación automatizado sin comunidad de usuarios que lo valide.
- El modelo está marcado como `base_model_relation: quantized`: las modificaciones de calidad se deben al ajuste Zorai subyacente, no a este repositorio.
- Los benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado, lo que impide una evaluación comparativa convencional frente a modelos alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/PhaseLFM3-1.7B-Zorai
- Modelo base ajustado: https://huggingface.co/mkurman/lfm3-1.7b-zorai
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del motor PhaseAttn: https://github.com/jacksonjp0311-gif/phase-attn
- Repositorio upstream de `llama.cpp`: https://github.com/ggml-org/llama.cpp (commit `1579b0254`)
- Lanzamientos hermanos: https://huggingface.co/unifiedenergy11/PhaseGemma4-26B-A4B, https://huggingface.co/unifiedenergy11/PhaseGemma4-31B, https://huggingface.co/unifiedenergy11/PhaseQwen4-35B-A3B
- Documentación técnica y recibos: `paper/physics_of_intelligence_monograph.pdf`, `paper/phase_memory_physics_whitepaper.pdf`, `receipts/phaseattn_v14_1_lfm3_17b_zorai_receipt.json`, `llamacpp/phaseattn_llamacpp_vulkan_v14_1_1579b0254.patch` (todos dentro del repositorio de Hugging Face)
