# saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF

## Resumen

Inkling-2-Mini-LA-REAP-64E-GGUF es una cuantización GGUF de un modelo multimodal (image-text-to-text) derivado de `thinkingmachines/Inkling-2-Mini` mediante una técnica de poda de expertos denominada LA-REAP (Loop-Aware REAP), que reduce un MoE de 128 expertos a 64 expertos. El resultado es un modelo de aproximadamente 13.836 millones de parámetros totales que conserva la torre de visión y se distribuye en formato GGUF para su uso con llama.cpp, incluyendo un proyector visual F16 (`mmproj-F16.gguf`) y un drafter de decodificación especulativa DSpark.

El objetivo declarado por el autor (Muhammad Saim) es ejecutar el modelo íntegramente dentro de 12 GB de VRAM (RTX 3060) con menos de 3 GB de RAM de sistema, manteniendo la capacidad de visión y habilitando decodificación especulativa. Para ello publica varias cuantizaciones: IQ4_XS (7,74 GB), LA-Q4_Mix (8,86 GB, mezcla de precisión 4/5 bits), Q4_K_M (9,31 GB) y Q8_0 (14,81 GB).

La relevancia actual radica en que permite desplegar un modelo MoE multimodal con contexto útil de hasta 64K tokens en hardware de consumo, algo poco habitual en esta categoría de tamaño. No obstante, los benchmarks publicados muestran una degradación notable frente al modelo sin podar de 128 expertos, especialmente en tareas de conocimiento (MMLU-Pro) y código (HumanEval), por lo que su idoneidad depende del caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer multimodal, podada de 128 a 64 expertos mediante LA-REAP |
| Parametros totales | 13.836.254.208 (~13,84 B, dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K tokens verificados en telemetría (configuración de servidor a 16K en quickstart) |
| Tipos de cuantizacion | IQ4_XS, LA-Q4_Mix (mezcla 4/5 bits), Q4_K_M, Q8_0; proyector visual F16; drafter DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos nativos safetensors en el repo base `saimcodes/Inkling-2-Mini-LA-REAP-64E` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (128 expertos según las ablaciones publicadas), podado a 64 expertos mediante LA-REAP (Loop-Aware REAP). La técnica combina información de "loops" y una estrategia de selección de expertos basada en masa (mass) frente a media (mean) o frecuencia (freq_only), según se desprende de la tabla de ablaciones. La variante seleccionada (`la_reap_hybrid_64e`) alcanza un KLD medio de 0,5260 y una concordancia top-1 del 73,41% frente al modelo original, con perplejidad WikiText-2 de 12,93. La variante `LA-REAP-64E-tier1_1epoch_step40_disk` logra KLD 0,5193 y concordancia 73,46%, con PPL 12,88.

El modelo conserva la torre de visión (pipeline image-text-to-text) mediante el proyector `mmproj-F16.gguf` (0,639 GB). Incluye un drafter de decodificación especulativa DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`, Q8_0, 0,504 GB) compatible con llama.cpp mediante `--spec-type draft-dspark`. También se publica una importance matrix (`imatrix.gguf`, 392 entradas) para guiar la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos (etiqueta `conversational`).
- Procesamiento de imagen y texto (image-text-to-text), con grounding visual mediante Set-of-Marks validado al 100% (5/5) en pruebas con Playwright.
- Razonamiento matemático (GSM8K 88,3% en configuración `reasoning_effort=low`).
- Generación de código Python (HumanEval 44,0% con tests unitarios ejecutados).
- Decodificación especulativa mediante DSpark, con tasas de aceptación del 45-55% según configuración.
- Soporte de chat con plantilla Jinja (`--jinja`), compatible con endpoints estilo OpenAI (`endpoints_compatible`).
- Capacidad multimodal con proyector visual F16 separado.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Automatización de UI con agentes visuales: el modelo obtiene 5/5 (100%) en grounding Set-of-Marks con Playwright sobre RTX 3060, por lo que puede localizar elementos de interfaz en capturas de pantalla para pipelines de test E2E o RPA. Se recomienda SoM frente a coordenadas crudas (0/5 en regresión de píxeles).
- Asistente conversacional local en estación de trabajo: con IQ4_XS (7,74 GB) cabe en 12 GB de VRAM y mantiene 48,7 tok/s de decodificación, adecuado para chat multi-turno con contexto de 16K tokens en una RTX 3060.
- Procesamiento de documentos con imagen y texto: la torre de visión intacta y el contexto de hasta 64K permiten resumir o extraer información de capturas, formularios o figuras junto con texto largo, con un pico de 11,5 GB de VRAM a 64K.
- Generación de código asistida en local: HumanEval 44,0% lo sitúa como asistente de autocompletado o generación de funciones Python en entornos sin GPU de datacenter; el autor publica además una variante Coder especializada.
- Razonamiento matemático de nivel escolar: GSM8K 88,3% permite resolver problemas aritméticos y de word problems en aplicaciones educativas o de validación de cálculos.
- Despliegue en portátiles o equipos con 16 GB de RAM: el pico de RAM de sistema es de 1,29 GB con IQ4_XS y DSpark, lo que permite ejecutarlo junto a otras aplicaciones.
- Servicio HTTP compatible con OpenAI: `llama-server` expone endpoints compatibles, útil para prototipado de aplicaciones que consuman una API local sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (tamaños de muestra entre paréntesis; comparación con el modelo sin podar de 128 expertos donde se indica):

| Benchmark | Resultado | Referencia (128E sin podar) |
|---|---|---|
| ARC-Challenge (250) | 84,8% | 95,2% |
| HellaSwag (200) | 56,5% | 64,0% |
| MMLU-Pro (200) | 19,0% | 36,5% |
| GSM8K (60) | 88,3% | no disponible |
| HumanEval (50) | 44,0% | no disponible |
| Playwright UI Grounding (Set-of-Marks) | 5/5 (100%) | no disponible |
| Playwright UI Grounding (coordenadas crudas) | 0/5 (0%) | no disponible |

Ablaciones de fidelidad distribucional (KLD, top-1, PPL WikiText-2):

| Variante | KLD medio | Top-1 | PPL |
|---|---|---|---|
| freq_only_64e | 1,0628 | 70,27% | 13,15 |
| pooled_reap_mean_64e | 0,7337 | 66,62% | 14,82 |
| pooled_reap_mass_64e | 0,5793 | 72,47% | 12,94 |
| la_reap_mean_64e | 0,7108 | 67,75% | 14,69 |
| la_reap_mass_64e | 0,5484 | 72,79% | 12,93 |
| la_reap_hybrid_64e | 0,5260 | 73,41% | 12,93 |
| la_reap_max_only_64e | 0,5768 | 72,36% | 13,07 |
| LA-REAP-64E-tier1_1epoch_step40_disk | 0,5193 | 73,46% | 12,88 |

Telemetría en RTX 3060 12 GB + 16 GB RAM (extracto):

| Configuración | VRAM pico (MiB) | RAM pico (MiB) | Decode (tok/s) | DSpark (tok/s) |
|---|---|---|---|---|
| LA-Q4_Mix 4K | 9819 | 1164 | 46,4 | — |
| LA-Q4_Mix 16K | 10175 | 1587 | 42,2 | 46,6 |
| LA-Q4_Mix 32K | 10487 | 1944 | 39,1 | — |
| LA-Q4_Mix 64K | 11551 | 2653 | 33,3 | — |
| IQ4_XS + mmproj + draft_max_2 (16K) | 11780 | 1318 | — | 50,9 (55,3% aceptación) |
| IQ4_XS + mmproj + no_draft (16K) | 10201 | 1092 | 48,7 | — |

## Requisitos de hardware

- VRAM estimada según cuantización: IQ4_XS 7,74 GB (pesos) con pico medido de 10,2-11,8 GB en RTX 3060; LA-Q4_Mix 8,86 GB con pico de 9,8-11,6 GB; Q4_K_M 9,31 GB (recomendado 12-16 GB); Q8_0 14,81 GB (recomendado 24 GB).
- Proyector visual `mmproj-F16.gguf` añade 0,639 GB; drafter DSpark Q8_0 añade 0,504 GB.
- GPU verificada: RTX 3060 12 GB. Por tamaño, Q4_K_M encaja en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080); Q8_0 requiere 24 GB (RTX 3090, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, IQ4_XS y LA-Q4_Mix en RTX 3060 12 GB; Q8_0 en RTX 3090/4090 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`), con soporte de `--spec-type draft-dspark`, `--mmproj`, caché K/V q8_0 y `--jinja`. Compatible con endpoints estilo OpenAI.
- Throughput medido: 48,7 tok/s (IQ4_XS, 16K, sin draft); 50,9 tok/s con DSpark draft_max_2; 33,3 tok/s a 64K con LA-Q4_Mix. Latencia de grounding SoM: 3,01 s/paso (5/5) y 15,48 s/paso en otra medición; coordenadas crudas 20,02 s/paso (0/5).
- RAM de sistema: 1,09-1,32 GB con IQ4_XS; hasta 2,65 GB con LA-Q4_Mix a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E (este) | 13,84 B totales (MoE 64E) | hasta 64K | Apache 2.0 | GGUF + safetensors | Multimodal, podado de 128E, DSpark |
| Inkling-2-Mini (base, 128E) | no disponible | no disponible | Apache 2.0 (según base) | safetensors | Referencia sin podar; MMLU-Pro 36,5%, ARC 95,2%, HellaSwag 64,0% |
| Inkling-2-Mini-LA-REAP-64E-Coder-GGUF | misma base | no disponible | Apache 2.0 | GGUF | Variante especializada en código del mismo autor; 54,0 tok/s medios en RTX 3060 |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación por poda: MMLU-Pro cae de 36,5% a 19,0% y ARC-Challenge de 95,2% a 84,8% respecto al modelo de 128 expertos; el conocimiento factual y el razonamiento avanzado se ven afectados.
- HumanEval 44,0% limita su uso como generador de código en producción; el autor recomienda la variante Coder para ese fin.
- Grounding visual por coordenadas crudas falla (0/5); es necesario usar Set-of-Marks.
- Tamaños de muestra pequeños en benchmarks (50-250 ítems), lo que reduce la significancia estadística de los resultados.
- Riesgo de alucinación no cuantificado en la información disponible; esperable en un modelo de 13,84 B con conocimiento degradado por poda.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- Soporte de tool calling y function calling no documentado explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y la técnica LA-REAP deben verificarse por separado; los pesos derivados heredan la licencia del modelo base según el autor.
- Configuración de servidor ajustada a `-np 1` (un solo slot) en las pruebas; el throughput puede degradarse con concurrencia.
- Requiere llama.cpp con soporte de `--spec-type draft-dspark` y `mmproj`; versiones antiguas pueden no ser compatibles.
- El repositorio ocupa 41,9 GB; la descarga selectiva de ficheros es necesaria para equipos con poco disco.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Pesos nativos safetensors: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Toolkit de poda y reproducción: https://github.com/saim-x/inkling-prune
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto del autor: x_aci@hotmail.com
