# thestashthai/Broot-65B-A6B-GGUF

## Resumen

Broot-65B-A6B es una familia de cuantizaciones GGUF de precisión mixta construida sobre el modelo base GrootTeam/Groot-65B-A6B-261023, un transformer de tipo mixture-of-experts (MoE) con 256 expertos y capacidad de profundidad recurrente. El autor de las cuantizaciones es elstashthai, bajo el paraguas del proyecto Canopy Seed, y el modelo deriva originalmente de Qwen3.8-Flash-Next (un MoE de 512 expertos), del cual Groot conserva una tabla PLE de n-gramas de 51B y un drafter MTP de 1,4B en el bloque 48. La propuesta del modelo es ofrecer una variante "loop-aware" que ejecuta las capas centrales dos veces (T=2) para mejorar el razonamiento, empaquetada en tres niveles de cuantización que caben en equipos de consumo.

El interés actual del modelo radica en su enfoque de cuantización dinámica consciente del bucle (LoopUD): las capas recurrentes L16-L31 se fijan a IQ3_XXS o IQ4_XS para evitar la acumulación de error de cuantización que se produce al ejecutarse dos veces por token, mientras que las capas densas, de atención, compartidas y el MTP se mantienen en Q8_0 bit-exacto. El resultado son ficheros de entre 54,92 y 62,00 GiB que, según el autor, alcanzan hasta un 100% de pass@1 en tareas de código con el nivel Flagship, ejecutándose en una única GPU de 16 GB de VRAM más 64 GB de RAM del sistema.

El modelo se distribuye exclusivamente en formato GGUF y está pensado para inferencia local con llama.cpp y herramientas compatibles. La información disponible sobre idiomas, contexto nativo y datos de entrenamiento es limitada, y buena parte de las cifras de rendimiento provienen de la model card del autor, que incluye tanto benchmarks reales controlados como una sección de "benchmarks" satíricos que deben ignorarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped LLM), 256 expertos, con MTP drafter |
| Parámetros totales | 117.862.668.928 (117,9B) |
| Parámetros activos | 6B (según nomenclatura A6B) |
| Longitud de contexto | 65.536 tokens (configuración de evaluación del autor) |
| Tipos de cuantización | Q2_K_XL, IQ3_XXS, IQ4_XS (precisión mixta con Q8_0 en capas densas/atención/MTP) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Groot-65B-A6B-261023 es un MoE podado de 256 expertos derivado de Qwen3.8-Flash-Next (512 expertos), del que conserva la tabla PLE de n-gramas de 51B y un drafter MTP de 1,4B en el bloque 48. La arquitectura incorpora profundidad recurrente: las capas L16-L31 se ejecutan dos veces (T=2) por token antes de pasar por la coda L37-L47, lo que duplica el cómputo efectivo en el núcleo recurrente. Las cuantizaciones de Broot aplican una estrategia LoopUD que fija el 100% de L16-L31 a IQ3_XXS o IQ4_XS, mantiene las capas densas, de atención, compartidas, HC, SSM, indexer y el MTP en Q8_0 bit-exacto, y solo comprime a baja precisión las capas tempranas no recurrentes (L00-L13).

El autor reporta un descubrimiento de router zero-shot: el mapeo de los pesos mlp.gate.weight [256, 2560] de Groot contra los [512, 2560] de Qwen3.8-Flash-Next recupera una biyección 1-a-1 única en las 48 capas con min_cos = 1.00000 y rel_L2 de 0.0003-0.0005, lo que permitió recortar los tensores LoRA del router y el perfil de expertos sin reentrenamiento. Las cuantizaciones se calibraron con una imatrix IsValorum de 1,25M. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de bucle T=2 que mejora tareas de matemáticas y código.
- Generación de código con soporte de parcheo quirúrgico y tareas con tests unitarios (pass@1 medido).
- Razonamiento matemático multi-paso (10 tareas de matemáticas multi-paso en la evaluación del autor).
- Tool calling paralelo y recuperación de errores en harness tipo BoB/Hermes.
- Verificación de afirmaciones citadas y extracción de aguja en contexto de 6K tokens.
- Planificación de dependencias y scheduling de tareas.
- Decodificación especulativa mediante el drafter MTP de 1,4B incluido en el bloque 48.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia de código en local: el nivel Flagship alcanza un 100% de pass@1 en las 8 tareas de código evaluadas, lo que lo hace adecuado para refactorización y parcheo quirúrgico en entornos sin conexión.
- Razonamiento matemático multi-paso: el bucle T=2 mejora el rendimiento en problemas encadenados, útil para tutoría o verificación de cálculos.
- Agentes con tool calling: el soporte de llamadas paralelas a herramientas y recuperación de errores permite construir agentes que consultan APIs y corrigen fallos en varios pasos.
- Extracción de información en documentos largos: con contexto de 65.536 tokens y la prueba de aguja en 6K tokens, sirve para resumir y extraer datos de contratos o informes.
- Despliegue en estaciones de trabajo con 32 GB de RAM: el nivel Fast (54,92 GiB) está pensado para equipos modestos con velocidad de 75-108 tok/s.
- Prototipado de investigación sobre modelos recurrentes: la familia Broot permite experimentar con profundidad recurrente y cuantización LoopUD sin infraestructura de datacenter.
- Verificación de afirmaciones y auditoría de respuestas: las tareas de cited-claim verification del harness BoB son aplicables a revisión de contenido generado.

## Benchmarks y rendimiento

Resultados reales controlados del autor (temperatura 0, RTX 4070 Ti SUPER 16 GB + Ryzen 9 9950X + 64 GB RAM, contexto 65.536, KV q4_0, MTP 1,4B, 26 tareas):

| Modelo / cuantización | Expertos | Código T=1 | Código T=2 | Ganancia de bucle | Total T=1 | Total T=2 | tok/s T=1 | tok/s T=2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Uniform Groot 8V32D-FIQ (IQ2_XXS) | 20,2 GiB | 4/8 (50%) | 6/8 (75%) | +2 (+25%) | 21/26 | 23/26 | 115,0 | 84,2 |
| Fast: Broot LoopUD-Q2_K_XL | 21,3 GiB | 5/8 (62,5%) | 6/8 (75%) | +1 (+12,5%) | 22/26 | 22/26 | 108,0 | 74,9 |
| Mid: Broot LoopUD-IQ3_XXS | 23,3 GiB | 3/8 (37,5%) | 7/8 (87,5%) | +4 (+50%) | 20/26 | 24/26 | 93,1 | 71,6 |
| Flagship: Broot LoopUD-IQ4_XS | 29,0 GiB | 4/8 (50%) | 8/8 (100%) | +4 (+50%) | 21/26 | 25/26 | 82,4 | 58,4 |
| Ref 125B: QFN UD-IQ2_XS (512 exp) | 38,8 GiB | 7/8 (87,5%) | 8/8 (100%) | +1 (+12,5%) | 25/26 | 26/26 | 101,8 | 74,3 |

Perplejidad WikiText-2 (5.100 tokens puntuados): el Flagship IQ4_XS reporta PPL T=1 de 7,226 ± 0,279. El resto de la tabla de PPL y KLD aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM: el modelo no cabe completo en VRAM de consumo; requiere descarga de capas a RAM del sistema. El autor lo ejecuta con 16 GB de VRAM y 64 GB de RAM.
- RAM del sistema: mínimo 32 GB para el nivel Fast (54,92 GiB); 64 GB recomendado para Mid (56,81 GiB) y Flagship (62,00 GiB).
- GPU recomendadas: RTX 4070 Ti SUPER (16 GB) validada por el autor; GPUs con 24 GB (RTX 4090) o más permiten mayor porcentaje de capas en VRAM y mejor throughput.
- Cabe en GPU de consumo: sí, con descarga parcial a RAM; no cabe íntegro en ninguna GPU de consumo actual.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF; el autor usa Adamant (fork de llama.cpp) con contexto 65.536 y KV q4_0.
- Latencia y throughput: 58,4-108,0 tok/s según nivel y modo T=1/T=2 en la configuración del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código T=2 (pass@1) | Total T=2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Broot-65B-A6B Flagship | 117,9B totales / 6B activos | 65.536 | 8/8 (100%) | 25/26 | qwen-community-1.0 | GGUF en HF |
| Groot-65B-A6B (base) | 117,9B totales / 6B activos | no disponible | no disponible | no disponible | no disponible | safetensors en HF |
| Qwen3.8-Flash-Next (QFN 125B) | 125B (512 expertos) | no disponible | 8/8 (100%) | 26/26 | no disponible | no disponible |
| Looped-Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- La model card incluye una sección de "benchmarks" satíricos con cifras imposibles (104,7%, 16/15); no deben tomarse como datos reales.
- Los benchmarks reales provienen de una única configuración de hardware y 26 tareas, con tamaño de muestra reducido; la generalización es limitada.
- El modo T=2 duplica el cómputo en el núcleo recurrente y reduce el throughput entre un 20% y un 30% respecto a T=1.
- El modelo requiere descarga de capas a RAM; el rendimiento depende críticamente del ancho de banda de memoria del sistema.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del repositorio.
- El modelo base es una poda de Qwen3.8-Flash-Next; la poda de 512 a 256 expertos puede degradar capacidades no evaluadas.
- La información sobre el entrenamiento (tokens, dataset, RLHF/DPO) no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-65B-A6B-261023
- Adaptador de bucle de referencia: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Write-up técnico: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Paper LoopREAP: https://canopyseeds.com/knowledge/loopreap-looped-moe-pruning/
- Repositorio BoB: https://github.com/tyoung515-svg/bob
- Colección de la familia Broot: https://huggingface.co/collections/thestashthai/the-broot-looped-moe-family-6b103189e5212571902dbb5b
- Adamant (runtime): https://github.com/nixcat-dev/adamant
- Proyecto Canopy Seed: https://canopyseeds.com
