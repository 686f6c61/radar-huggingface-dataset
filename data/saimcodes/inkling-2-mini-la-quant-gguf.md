# saimcodes/Inkling-2-Mini-LA-Quant-GGUF

## Resumen

Inkling-2-Mini-LA-Quant-GGUF es una cuantización de precisión mixta del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con 128 expertos y 26.070.390.272 parámetros totales (unos 26,1 B), de los cuales aproximadamente 1,6 B están activos por token gracias a un diseño de bucle (Loop Core) que recorre 24 capas físicas como 48 capas virtuales en tres pasadas. El autor de la cuantización es Muhammad Saim (saimcodes), que publica los pesos bajo licencia Apache-2.0 con el objetivo explícito de hacer correr el modelo completo sin podar en una GPU de consumo de 12 GB de VRAM.

La aportación técnica es LA-Quant (Loop-Aware Mixed-Precision Quantization), una metodología que combina cuantización de precisión mixta consciente del bucle con destilación forward-KL diferenciable de escalas de bloque GGUF, más un artefacto imatrix de 618 fragmentos con decontaminación de 13-gramas. El resultado son dos variantes de pesos, de 2,4 bpw (7,74 GB) y 2,6 bpw (8,44 GB), que según el autor retienen entre el 96,9 % y el 98,0 % del rendimiento del Q8_0 original en una batería de cuatro suites.

El paquete incluye además un proyector de visión F16 (mmproj) y un borrador de decodificación especulativa DSpark en Q8_0, lo que permite ejecutar el modelo multimodal completo con decodificación especulativa dentro de 12 GB de VRAM en llama.cpp b12818 o superior. Es relevante para quien necesite un MoE multimodal con razonamiento y tool calling en hardware de gama media, sin depender de GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (Loop Core 3x; 24 capas físicas / 48 virtuales), 128 expertos |
| Parámetros totales | 26.070.390.272 (~26,1 B) |
| Parámetros activos | ~1,6 B por token |
| Longitud de contexto | Hasta 65.536 tokens en 2,4 bpw (10.396 MiB VRAM); 16.384 tokens en la configuración de referencia con DSpark |
| Tipos de cuantización | 2,4 bpw y 2,6 bpw (precisión mixta LA-Quant); proyector de visión F16; borrador especulativo Q8_0; imatrix incluida |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp b12818+) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 128 expertos con 26,1 B de parámetros totales y aproximadamente 1,6 B activos, organizado en un Loop Core que aplica tres pasadas sobre 24 capas físicas para producir 48 capas virtuales efectivas. La cuantización LA-Quant respeta esa estructura recurrente: en lugar de aplicar una única escala global, asigna precisión mixta por bloque teniendo en cuenta el comportamiento del bucle y afina las escalas de bloque mediante destilación forward-KL diferenciable contra el modelo original. El proceso se documenta en el repositorio saim-x/inkling-prune junto con el cuantizador y los benchmarks.

El artefacto imatrix_rich_v200.gguf (618 fragmentos, decontaminación de 13-gramas) permite reproducir la cuantización de forma completa. El paquete incorpora además decodificación especulativa mediante el borrador DSpark en Q8_0, con una tasa de aceptación del 62,2 % a n=2 en la variante 2,4 bpw, y un proyector de visión F16 para entradas de imagen. No se detallan en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de niveles de esfuerzo de razonamiento (thinking effort level) en los prompts nativos de /completion.
- Generación de código: 85,4 % en HumanEval-164 y 82,0-83,0 % en MBPP-100 según variante.
- Matemáticas: 93,3 % en GSM8K-60 (2,4 bpw) y 88,3 % (2,6 bpw).
- Tool calling y function calling: 100 % en Tool-100, tanto en formato no estructurado como gramatical.
- Capacidades de agente: uso de Playwright con grounding visual sobre capturas de 1280x800, en modos som y coords (5/5 en la variante 2,4 bpw a 2,62 s).
- Multimodal imagen-texto: proyector de visión F16 incluido, con grounding de píxeles crudos.
- Decodificación especulativa DSpark integrada (55-62 tok/s en RTX 3060).
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de navegador y agentes web: el modelo resuelve tareas Playwright con grounding visual sobre capturas de 1280x800 (5/5 en som y coords), lo que permite construir agentes que interpretan la interfaz y actúan sobre ella sin depender de selectores frágiles.
- Asistente de código en estación de trabajo: con 85,4 % en HumanEval y soporte de tool calling, puede integrarse en un servidor llama.cpp local para autocompletado, refactorización y generación de tests en un flujo de CI/CD sin salir del equipo del desarrollador.
- Resolución de problemas matemáticos y razonamiento verificable: el 93,3 % en GSM8K-60 y el modo de esfuerzo de razonamiento configurable lo hacen adecuado para tutoría o validación de cálculos en pipelines de datos.
- Atención al cliente con contexto largo: la ventana de hasta 65.536 tokens en la variante 2,4 bpw permite mantener conversaciones multi-turno con historial extenso y documentación adjunta en una sola GPU de 12 GB.
- Análisis de capturas y documentos con componente visual: el proyector mmproj-F16 permite extraer información de imágenes, facturas o pantallas y combinarla con razonamiento textual en el mismo proceso.
- Despliegue en hardware de gama media: cabe completo en una RTX 3060 de 12 GB con menos de 2 GB de RAM de host, lo que habilita prototipos y demos en equipos de consumo sin acceso a A100 ni H100.
- Evaluación e investigación de cuantización: la imatrix y el cuantizador publicados permiten reproducir y comparar variantes de precisión mixta sobre un MoE con bucle, un caso poco cubierto en la literatura de cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor con llama.cpp b12818, prompts nativos de /completion, sobre RTX 3060 12 GB (variantes LA-Quant) y A100-SXM4-40GB (Q8_0 original):

| Modelo | Tamaño | HumanEval-164 | MBPP-100 | Tool-100 (no estr. / gram.) | GSM8K-60 | ARC-C | MMLU-Pro | Retención media 4 suites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Original 128E Q8_0 (A100) | 27,82 GB | 89,0 % | 87,0 % | 100 % / 100 % | 91,7 % | no disponible | no disponible | referencia (100 %) |
| LA-Quant 2,4 bpw | 7,74 GB | 85,4 % | 82,0 % | 100 % / 100 % | 93,3 % | 90,4 % | 41,5 % | 98,0 % |
| LA-Quant 2,6 bpw | 8,44 GB | 85,4 % | 83,0 % | 100 % / 100 % | 88,3 % | 92,4 % | 41,0 % | 96,9 % |

Rendimiento en RTX 3060 12 GB: 61,8 tok/s con DSpark n=2 en 2,4 bpw (aceptación 62,2 %, 11.172 MiB de VRAM) y 55,2 tok/s en 2,6 bpw (11.837 MiB). A 64K de contexto sin DSpark: 10.396 MiB (2,4 bpw) y 11.563 MiB (2,6 bpw). El Q8_0 original no cabe en 12 GB (OOM).

## Requisitos de hardware

- VRAM estimada: 11.172 MiB para 2,4 bpw con DSpark n=2 a 16K de contexto; 11.837 MiB para 2,6 bpw; 10.396 MiB y 11.563 MiB respectivamente a 64K sin DSpark.
- RAM de host: menos de 2 GB con la configuración recomendada (-np 1 -lm none -ctk q8_0 -ctv q8_0 --cache-ram 0).
- GPU recomendadas: RTX 3060 12 GB como objetivo mínimo declarado; cualquier GPU con 12 GB o más de VRAM. El Q8_0 original requiere una A100 de 40 GB o equivalente.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores.
- Opciones de despliegue: llama.cpp b12818+ (llama-server) con soporte de mmproj para visión y --spec-type draft-dspark para decodificación especulativa; endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 61,8 tok/s (2,4 bpw) y 55,2 tok/s (2,6 bpw) con DSpark n=2 en RTX 3060; tarea Playwright som en 2,62 s (2,4 bpw) y coords en 4,78 s (2,6 bpw).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-Quant 2,4 bpw | 26,1 B totales / ~1,6 B activos | hasta 65.536 | 2,4 bpw, 7,74 GB | Apache-2.0 | Hugging Face (saimcodes) |
| Inkling-2-Mini-LA-Quant 2,6 bpw | 26,1 B totales / ~1,6 B activos | hasta 65.536 | 2,6 bpw, 8,44 GB | Apache-2.0 | Hugging Face (saimcodes) |
| Inkling-2-Mini Q8_0 (ggml-org) | 26,1 B totales / ~1,6 B activos | no disponible | Q8_0, 27,82 GB | Apache-2.0 | Hugging Face (ggml-org) |

No se dispone en la información proporcionada de datos sobre otros modelos comparables de la misma categoría (MoE multimodal con bucle y tool calling en el rango de 20-30 B).

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor de la cuantización; no se han verificado de forma independiente y las cifras de retención frente a Q8_0 se calculan sobre una batería de cuatro suites, no sobre evaluaciones estándar completas.
- El rendimiento en MMLU-Pro es bajo en términos absolutos (41,5 % y 41,0 %), lo que sugiere limitaciones en conocimiento enciclopédico y razonamiento de dominio amplio pese al buen resultado en código, matemáticas y tool calling.
- La ventana de 65.536 tokens solo es alcanzable sin decodificación especulativa y con un consumo de VRAM muy próximo al límite de 12 GB; combinada con DSpark, el contexto práctico se reduce a 16.384 tokens.
- Riesgo de alucinación inherente a un modelo de 26 B con aproximadamente 1,6 B de parámetros activos; no se documentan evaluaciones de factualidad ni de calibración.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados; no se puede confirmar un rendimiento fiable fuera del inglés.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos derivados deben verificarse contra la licencia del repositorio original thinkingmachines/Inkling-2-Mini.
- Requiere llama.cpp b12818 o superior sin parches; versiones anteriores pueden no cargar los pesos LA-Quant ni el borrador DSpark.
- El soporte de visión depende de cargar mmproj-F16.gguf con --mmproj; sin él, las entradas de imagen no funcionan.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF oficial del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Código, cuantizador y benchmarks: https://github.com/saim-x/inkling-prune
- Informe técnico: https://github.com/saim-x/inkling-prune/blob/main/docs/TECHNICAL_REPORT.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
