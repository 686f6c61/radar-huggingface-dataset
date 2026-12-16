# saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder

## Resumen

Inkling-2-Mini-LA-REAP-64E-Coder es un checkpoint derivado de thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos (MoE) y arquitectura de bucle iterativo (looped transformer), podado y especializado por Muhammad Saim (saimcodes) mediante la tecnica Loop-Aware REAP (LA-REAP). El modelo reduce los expertos enrutados de 128 a 64 por capa (50% de esparsidad de expertos), quedando en aproximadamente 14,15 mil millones de parametros totales, y se presenta como especialista en generacion de codigo, tool calling y agentes de terminal.

El checkpoint conserva la precision nativa NVFP4/MXFP8 del modelo base, la compatibilidad con el proyector de vision y el borrador especulativo DSpark (mtp.safetensors). Se calibro con 600 secuencias descontaminadas (60% codigo, 20% tool calling, 10% matematicas, 10% UI) y se ajusto con destilacion KL de router y cross-pass en 80 pasos, reduciendo el CodeKLD de 0,2147 a 0,1879. Es relevante ahora porque demuestra una via practica de comprimir modelos MoE con bucles reutilizando solo el 50% de los expertos y manteniendo un comportamiento razonable en tareas de codigo y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura de bucle (looped transformer); multimodal image-text-to-text |
| Parametros totales | ~14,15 mil millones (segun model card del autor) |
| Parametros activos | No disponible |
| Longitud de contexto | 64K (segun la tabla GGUF del autor) |
| Tipos de cuantizacion | NVFP4, MXFP8 (nativos); GGUF: IQ4_XS, LA-Q4_Mix, Q4_K_M, Q8_0; 8-bit (modelopt) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, 12,3 GB); GGUF en repositorio companion |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con transformer de bucles: las capas se aplican de forma iterativa, lo que permite reutilizar parametros en varios pases. LA-REAP realiza un podado estratificado por pase que elimina expertos enrutados de forma uniforme (128 -> 64 expertos por capa), una tecnica que el autor describe en el preprint "Loop-Aware Compression for Looped Mixture-of-Experts: Pass-Stratified Expert Pruning and L2-Anchored Differentiable GGUF Block-Scale Distillation". El checkpoint conserva la cuantizacion nativa NVFP4/MXFP8, el proyector de vision y el borrador especulativo DSpark para decodificacion especulativa.

El ajuste posterior se realizo en dos fases: una calibracion con 600 secuencias descontaminadas ponderadas hacia codigo y tool calling, y una destilacion KL de router y cross-pass de 80 pasos sin sobreajuste. El autor reporta una trayectoria de healing que reduce el CodeKLD de 0,2147 (Tier-0 direct slice) a 0,1879 (Step 80), con Code PPL de 1,5463 a 1,5017 y Code Top-1 de 91,52% a 92,27%. Tambien publica una escalera de cuantizacion GGUF con una matriz de importancia ponderada por codigo (392 entradas) y un formato propietario LA-Q4_Mix que protege el nucleo de 4/5 bits en las capas con bucles.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en tareas de programacion.
- Tool calling / function calling, con evaluacion especifica en modo no restringido y con `json_schema`.
- Razonamiento multi-paso y soporte para agentes de terminal, segun la especializacion del autor.
- Capacidades multimodales de vision (pipeline image-text-to-text y proyector de vision compatible).
- Decodificacion especulativa mediante el borrador DSpark incluido en el repositorio.
- Modo de razonamiento configurable mediante el parametro nativo "Thinking effort level" (los benchmarks se reportan con effort=0 y effort=0,2).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo esta calibrado con 60% de secuencias de codigo y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests o revision de parches con llamadas a herramientas externas.
- Agentes de terminal y automatizacion de shell: la especializacion en tool calling y agentes de terminal permite encadenar comandos y decisiones multi-paso con un contexto de 64K tokens.
- Copiloto de programacion con entrada visual: al mantener el proyector de vision, puede recibir capturas de pantalla de errores, diagramas o interfaces y generar codigo o diagnosticos a partir de ellas.
- Atencion a desarrolladores con function calling estructurado: la evaluacion con `json_schema` (100% en Tool-100) lo hace adecuado para APIs que exigen salidas JSON validadas.
- Despliegue en hardware de consumo: la variante GGUF IQ4_XS (7,74 GB) cabe en una RTX 3060 de 12 GB con 54 tok/s segun el autor, lo que permite prototipos locales de asistentes de codigo.
- Razonamiento asistido en tareas de matematicas basicas: con effort=0,2 reporta 33,3% en GSM8K-60, util como apoyo en calculos integrados en flujos de codigo.
- Investigacion sobre compresion de MoE: el checkpoint y su toolkit de reproduccion sirven como referencia para estudiar el impacto del podado de expertos en modelos con bucles.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (harness nativo `/completion`, llama-server b12818):

| Modelo | Tamano | HumanEval-164 (effort=0) | MBPP-100 (effort=0) | Tool-100 sin restriccion | Tool-100 `json_schema` | HumanEval-164 (effort=0,2) | GSM8K-60 (effort=0,2) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 128E sin podar UD-IQ2_XXS | 8,49 GB | 88,4% | 82,0% | 100,0% | 100,0% | 60,4% | no disponible |
| LA-REAP-64E-Coder (`LA-Q4_Mix`) | 8,86 GB | 57,3% | 38,0% | 71,0% | 100,0% | 58,5% | 33,3% |
| LA-REAP-64E-Coder (`IQ4_XS`) | 7,74 GB | 61,6% | 46,0% | 75,0% | 100,0% | 55,5% | 25,0% |
| Wave 1 LA-REAP-64E General (`IQ4_XS`) | 7,74 GB | 18,9% | no disponible | no disponible | no disponible | no disponible | no disponible |

Escalera de esparsidad del autor (Wave 2, Tier-0 sin healing):

| Expertos (esparsidad) | Mean KLD | Top-1 Agree | WikiText-2 PPL | Code KLD | ARC-Challenge (250) | MMLU-Pro 10-way (200) |
|---|---:|---:|---:|---:|---:|---:|
| 128E (0,0%) | 0,0496 | 98,47% | 9,092 | 0,0034 | 95,2% | 36,5% |
| 96E (25,0%) | 0,4397 | 83,12% | 10,945 | 0,0760 | 93,6% | 15,0% |
| 80E (37,5%) | 0,6503 | 78,83% | 12,726 | 0,1682 | 92,0% | 11,5% |
| 64E (50,0%) | 0,8451 | 74,04% | 15,724 | 0,3189 | 71,6% | 12,5% |

Trayectoria de healing del checkpoint publicado:

| Etapa | Code KLD | Code PPL | Code Top-1 | Mean KLD | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|
| Tier-0 direct slice | 0,2147 | 1,5463 | 91,52% | 1,1081 | 25,001 |
| Tier-1 router/cross-pass KL (paso 50) | 0,1961 | 1,5127 | 92,21% | 1,0917 | 24,656 |
| Router/cross-pass KL extendido (paso 80, publicado) | 0,1879 | 1,5017 | 92,27% | 1,0843 | 24,468 |

## Requisitos de hardware

- VRAM estimada: alrededor de 8-10 GB para IQ4_XS (7,74 GB de pesos), 9-11 GB para LA-Q4_Mix (8,86 GB), 10-12 GB para Q4_K_M (9,31 GB) y 15-16 GB para Q8_0 (14,81 GB), mas el proyector de vision F16 (0,639 GB) y el borrador DSpark Q8_0 (0,504 GB) si se usan.
- GPU recomendadas por el autor: RTX 3060 12 GB para IQ4_XS (54,0 tok/s con DSpark, 10,94 GiB de VRAM, 1,29 GiB de RSS, contexto 64K); 12 GB en Linux o 16 GB para LA-Q4_Mix y Q4_K_M; 24 GB para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con cuantizaciones de 4 bits; las de 8 GB no estan recomendadas por el autor.
- Opciones de despliegue: llama.cpp / llama-server (usado en los benchmarks, build b12818), GGUF en el repositorio companion; el repo principal usa transformers con safetensors; endpoints compatibles segun los tags.
- Latencia y throughput: 54,0 tok/s con DSpark en RTX 3060 12 GB segun el autor; no se publican mas mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E-Coder | ~14,15B totales (64E) | 64K | HumanEval-164 61,6% (IQ4_XS); Tool-100 json_schema 100% | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| Inkling-2-Mini 128E sin podar (UD-IQ2_XXS) | No disponible (128E) | No disponible | HumanEval-164 88,4%; MBPP-100 82,0%; ARC-Challenge 94,4% | No disponible en la informacion | Referenciado en la model card |
| Inkling-2-Mini-LA-REAP-64E General (Wave 1) | No disponible (64E) | No disponible | HumanEval-164 18,9% (IQ4_XS) | No disponible en la informacion | Referenciado en la model card |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El podado al 50% de expertos degrada de forma notable el rendimiento general: en la escalera del autor, el 64E sin healing baja ARC-Challenge de 95,2% a 71,6% y MMLU-Pro de 36,5% a 12,5%.
- Frente al modelo sin podar, el checkpoint pierde bastante en codigo: HumanEval-164 cae de 88,4% a 61,6% (IQ4_XS) y MBPP-100 de 82,0% a 46,0%.
- El tool calling sin restricciones baja al 71-75%, aunque con `json_schema` se mantiene en 100%; en produccion conviene forzar esquemas JSON.
- GSM8K-60 con effort=0,2 es bajo (25-33,3%), por lo que no es fiable para matematicas.
- Los resultados provienen del harness y las metricas del propio autor; no hay evaluaciones independientes ni datos de benchmarks en la informacion proporcionada.
- Los idiomas soportados no estan disponibles; no se puede asumir buen rendimiento multilingue.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.
- El modelo es un checkpoint de investigacion con 106 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion a gran escala.
- El tag de parametros no esta verificado por Hugging Face; el tamano de ~14,15B proviene de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- GGUF companion: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25058774
- PDF del paper en GitHub: https://github.com/saim-x/inkling-prune/blob/main/paper/saim2026_loop_aware_moe_compression.pdf
- Codigo y benchmarks: https://github.com/saim-x/inkling-prune
- Perfil del autor en ORCID: https://orcid.org/0009-0002-0077-6012
- Perfil del autor en X: https://x.com/saimcodes
