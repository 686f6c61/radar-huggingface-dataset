# saimcodes/Inkling-2-Mini-LA-REAP-64E

## Resumen

Inkling-2-Mini-LA-REAP-64E es un checkpoint podado del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicado por el desarrollador independiente Muhammad Saim (usuario `saimcodes`). Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) y capas recurrentes ("looped transformer") que procesa entradas de imagen y texto (pipeline `image-text-to-text`). La poda aplica la técnica Loop-Aware REAP (LA-REAP) para reducir uniformemente los expertos enrutados de 128 a 64 por capa, lo que supone una esparsidad del 50 % en expertos y deja el modelo en aproximadamente 14,15 mil millones de parámetros totales.

El objetivo del autor es hacer viable el modelo en GPU de consumo con 12 GB de VRAM sin recurrir a cuantizaciones extremas de 2 bits. Para ello preserva la precisión de almacenamiento nativa NVFP4/MXFP8, el proyector de visión y el borrador especulativo DSpark (`mtp.safetensors`). El checkpoint se distribuye en safetensors de 8 bits y cuenta también con una versión GGUF (incluida variante con visión y DSpark) y una variante especializada en código.

Es relevante porque documenta de forma inusualmente detallada el compromiso entre poda de expertos y calidad: el autor publica ablaciones de fidelidad distribucional (KLD, acuerdo top-1, perplejidad en WikiText-2), benchmarks de capacidades y telemetría real de VRAM y throughput en una RTX 3060 de 12 GB. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas recurrentes ("looped transformer"), multimodal con proyector de visión |
| Parametros totales | 14.154.512.936 (~14,15 B) |
| Parametros activos | no disponible (el modelo base usa 64 expertos enrutados por capa tras la poda; el número de expertos activos por token no se indica) |
| Longitud de contexto | no disponible de forma explícita; la telemetría del autor evalúa configuraciones de 4K, 16K, 32K y 64K tokens |
| Tipos de cuantizacion | Pesos nativos NVFP4/MXFP8 (8-bit, modelopt); GGUF con LA-Q4_Mix, IQ4_XS, mmproj-F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 24,0 GB), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capas recurrentes ("looped transformer") y capacidad multimodal (visión y texto). Thinking Machines ya aplicó en su mid-training una poda de expertos de 384 a 128 por capa; sobre ese checkpoint, este release aplica una segunda poda uniforme de 128 a 64 expertos enrutados por capa mediante LA-REAP, una variante de REAP que tiene en cuenta el comportamiento de las capas recurrentes al puntuar la importancia de cada experto. Se conservan el proyector de visión, la precisión de almacenamiento NVFP4/MXFP8 y el borrador especulativo DSpark (`mtp.safetensors`), lo que permite decodificación especulativa.

El autor documenta una comparación de métodos de selección de expertos a 64E: `freq_only` (KLD 1,0628; PPL 13,15), `pooled_reap_mean` (0,7337; 14,82), `pooled_reap_mass` (0,5793; 12,94), `la_reap_mean` (0,7108; 14,69), `la_reap_mass` (0,5484; 12,93), `la_reap_hybrid` (0,5260; 12,93) y la variante final `LA-REAP-64E-tier1_1epoch_step40_disk` (KLD 0,5193; acuerdo top-1 73,46 %; PPL 12,88). No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos.
- Procesamiento de imagen y texto (image-text-to-text): grounding de interfaz de usuario mediante Set-of-Marks y, con menor fiabilidad, regresión de coordenadas en píxeles.
- Razonamiento matemático (GSM8K) y generación de código verificable (HumanEval con tests unitarios de Python).
- Conocimiento enciclopédico general (ARC-Challenge, HellaSwag, MMLU-Pro), aunque degradado respecto al modelo sin podar.
- Decodificación especulativa DSpark integrada (borrador MTP) para acelerar la inferencia.
- Compatible con endpoints (`endpoints_compatible`) y con la librería `transformers`.
- Existe una variante hermana especializada en código (`-Coder`) y versiones GGUF con visión.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantización IQ4_XS (7,74 GB) cabe en una RTX 3060 de 12 GB con 16 GB de RAM, alcanzando 48,7 tok/s sin borrador y 50,9 tok/s con DSpark (55,3 % de aceptación) a 16K de contexto.
- Automatización de interfaz web (UI grounding): el modelo localiza elementos en capturas de pantalla con Set-of-Marks (5/5 en la prueba Playwright del autor), útil para agentes de navegación o testing E2E; conviene usar SoM en lugar de coordenadas en píxeles.
- Asistente multimodal con contexto largo: soporta ventanas de hasta 64K tokens en la telemetría publicada, adecuado para analizar documentos extensos con imágenes adjuntas.
- Generación de código en pipelines locales: la variante Coder casi triplica el pass@1 de HumanEval-164 a la misma esparsidad; el checkpoint base obtiene 44-50 % en HumanEval (n=50) según cuantización.
- Razonamiento matemático de nivel escolar: 85-93 % en GSM8K (n=60) según variante, útil para tutores o validadores de problemas aritméticos.
- Prototipado e investigación sobre poda de expertos: el repo `inkling-prune` y las ablaciones publicadas permiten reproducir y extender el método LA-REAP.
- Servicio de inferencia con vLLM/llama.cpp en hardware modesto: al preservar el borrador DSpark y el proyector de visión, se puede montar un servidor multimodal (`llama-server + mmproj`) con ~10,2 GB de VRAM pico.

## Benchmarks y rendimiento

| Benchmark | Este modelo (pruned 64E) | Modelo sin podar 128E |
|---|---|---|
| ARC-Challenge (250, zero-shot) | 84,8 % (LA-Q4_Mix: 86,0 %; IQ4_XS: 85,2 %) | 95,2 % (BF16); 94,4 % (UD-IQ2_XXS) |
| HellaSwag (200, zero-shot) | 56,5 % (LA-Q4_Mix: 54,0 %; IQ4_XS: 48,5 %) | 64,0 % (BF16); 64,5 % (UD-IQ2_XXS) |
| MMLU-Pro (200, 10-way zero-shot) | 19,0 % (LA-Q4_Mix: 18,5 %; IQ4_XS: 18,0 %) | 36,5 % (BF16); 33,5 % (UD-IQ2_XXS) |
| GSM8K (60, reasoning_effort=low) | 88,3 % (LA-Q4_Mix: 85,0 %; IQ4_XS: 86,7 %) | 90,0 % (UD-Q4_K_XL); 93,3 % (UD-IQ2_XXS) |
| HumanEval (50, tests unitarios) | 44,0 % (LA-Q4_Mix: 46,0 %; IQ4_XS: 50,0 %) | 44,0 % (UD-IQ2_XXS) |
| Playwright UI Grounding (SoM) | 5/5 (LA-Q4_Mix: 15,48 s; IQ4_XS: 3,01 s) | 5/5 (UD-IQ2_XXS: 2,90 s) |
| Playwright UI Grounding (coords) | 0/5 (LA-Q4_Mix); 2/5 (IQ4_XS) | 5/5 (UD-IQ2_XXS: 5,29 s) |

Fidelidad distribucional frente al modelo sin podar (64E): la variante final `LA-REAP-64E-tier1_1epoch_step40_disk` obtiene KLD medio 0,5193, acuerdo top-1 del 73,46 % y perplejidad WikiText-2 de 12,88, la mejor de la tabla de ablaciones.

## Requisitos de hardware

- VRAM estimada: ~9,5-10,5 GB para IQ4_XS a 4K-32K; ~11,8 GB con DSpark activo a 16K; ~11,5 GB para LA-Q4_Mix a 64K (medido en RTX 3060 12 GB).
- GPU recomendadas: RTX 3060 12 GB (mínimo verificado por el autor), RTX 4070/4080, RTX 4090, A100, H100 para mayor margen y throughput.
- Cabe en GPU de consumo de 12 GB con cuantización IQ4_XS o LA-Q4_Mix; la versión sin podar de 4 bits (17,63 GB) provoca OOM en 12 GB.
- Despliegue: `llama.cpp`/`llama-server` con `mmproj` para visión y borrador DSpark; `transformers` para pesos safetensors; vLLM no está confirmado en la información disponible.
- Rendimiento medido: 48,7 tok/s (no_draft) y 50,9 tok/s (DSpark, 55,3 % de aceptación) a 16K en RTX 3060; 33,3 tok/s a 64K; 46,4 tok/s a 4K. RAM de host pico: ~1,1-2,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E (este) | ~14,15 B totales, 64 expertos/capa | hasta 64K en pruebas | Apache 2.0 | safetensors + GGUF |
| Inkling-2-Mini (sin podar) | 128 expertos/capa, tamaño total no disponible | no disponible | Apache 2.0 (según base) | Hugging Face |
| Inkling-2-Mini-LA-REAP-64E-Coder | misma arquitectura, especializado en código | no disponible | Apache 2.0 | GGUF |

Frente al modelo sin podar, este checkpoint sacrifica conocimiento enciclopédico (MMLU-Pro 19,0 % frente a 36,5 %) y precisión en coordenadas de píxeles a cambio de caber en 12 GB de VRAM con cuantización de 4 bits; en HumanEval iguala o supera a la versión sin podar en 2 bits (44-50 % frente a 44,0 %) y en GSM8K queda ligeramente por debajo (85-88 % frente a 93,3 %). No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La poda uniforme del 50 % de expertos degrada el conocimiento de cola larga: MMLU-Pro cae de 36,5 % a ~19 % y HellaSwag de 64,0 % a ~56,5 %.
- La regresión de coordenadas en píxeles sin calibrar es poco fiable (0/5 con LA-Q4_Mix, 2/5 con IQ4_XS); se recomienda usar Set-of-Marks.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe fuera del inglés evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas aquí.
- El rendimiento medido se limita a una RTX 3060 con 16 GB de RAM; otros entornos pueden variar.
- Las cifras de benchmarks usan muestras pequeñas (n=50-250), por lo que la varianza es alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Variante Coder GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- GGUF con visión y DSpark: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Toolkit de poda y reproducción: https://github.com/saim-x/inkling-prune
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
