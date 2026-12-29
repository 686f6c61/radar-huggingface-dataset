# saimcodes/Inkling-2-Mini-LA-REAP-64E

## Resumen

Inkling-2-Mini-LA-REAP-64E es una versión podada (*pruned*) del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por Muhammad Saim (`saimcodes`) bajo el marco metodológico *Loop-Aware REAP* (LA-REAP). Se trata de una arquitectura MoE de transformer con bucles (*looped transformer*) de carácter multimodal —procesa imagen y texto conjuntamente, con pipeline `image-text-to-text`— a la que se han reducido los expertos enrutados de 128 a 64 por capa, lo que supone un 50 % de dispersión experta y un total aproximado de 14,15 mil millones de parámetros. El checkpoint conserva además el proyector de visión original, el formato de almacenamiento NVFP4/MXFP8 y el borrador especulativo DSpark (`mtp.safetensors`).

El modelo resuelve el problema de desplegar un MoE multimodal de tamaño medio en hardware de consumo: mantiene la inteligencia del modelo base en tareas de razonamiento, visión y grounding de interfaz gráfica, a cambio de una pérdida de calidad en tareas de conocimiento general y código tal como reflejan las evaluaciones publicadas.

Su relevancia ahora radica en que acompaña a una publicación formal (arXiv:2612.43567) con ablaciones detalladas de método de poda y ofrece versiones GGUF, cuantizadas y especializadas, además de una guía telemetría para servir en una RTX 3060 de 12 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal con transformer en bucle (*looped transformer*), proyector de visión y borrador especulativo DSpark (MTP) |
| Parámetros totales | ~14,15B (según model card; recuento sin verificar en el propio anuncio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (modelopt), NVFP4/MXFP8 en pesos nativos, además de versiones GGUF publicadas aparte (`LA-Q4_Mix`, `mmproj-F16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), más GGUF en repositorio separado |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado desde cero: es una poda del modelo base `thinkingmachines/Inkling-2-Mini` (revisión `c9d028302cd0`) aplicando *Loop-Aware REAP*, una variante de poda de expertos que considera la naturaleza en bucle de la red. La poda reduce los expertos enrutados de 128 a 64 por capa de forma uniforme (50 % de dispersión experta) y la model card indica que se preservan la compatibilidad del proyector de visión, el formato de almacenamiento NVFP4/MXFP8 y el borrador especulativo DSpark.

El entrenamiento consiste en un proceso de calibración y ajuste posterior sobre un conjunto de 240 secuencias, con selección de expertos guiada por contribución en modo *hybrid* o *tier-1*. El paper报告的 un ajuste que reduce la KL en validación un 10,4 % respecto a la masa de contribución combinada, impulsado por seis *prompts* sintéticos de interfaz, mientras que la KL sobre WikiText-2 aumenta ligeramente. El repositorio incluye referencias al proyecto de código abierto `inkling-prune` para reproducción.

## Capacidades

- Generación de texto y razonamiento de conversación multi-turno.
- Comprensión visual: el modelo acepta imagen y texto como entrada (`image-text-to-text`), con soporte de *grounding* de interfaz de usuario mediante Set-of-Marks (validado con Playwright).
- Razonamiento matemático: 88,3 % en GSM8K (60 problemas) con la variante GGUF `LA-Q4_Mix` y `reasoning_effort=low`.
- Generación y ejecución de código Python: 44,0 % *pass@1* en HumanEval (50 problemas, pruebas unitarias ejecutadas).
- Capacidad especulativa: incluye `mtp.safetensors` (DSpark) para decodificación especulativa, lo que mejora el rendimiento en inferencia.
- Capacidades multilingües: no disponibles (la model card no declara idiomas).
- Etiquetas *think*: no se documenta un modo de razonamiento explícito en el material disponible.

## Casos de uso

- **Automación de tareas de interfaz gráfica (UI grounding)**: el modelo localiza elementos de pantalla a partir de descripciones en lenguaje natural y un mapa Set-of-Marks; la model card valida 5/5 pasos en Playwright con una RTX 3060 de 12 GB y el borrador DSpark, lo que lo hace directamente aplicable a diagnóstico de regresiones visuales y agentes de escritorio.
- **Agente de escritorio o automatización de pruebas**: combinando el borrador especulativo (`mtp.safetensors`) y la ventana de ejecución de 15,48 s/paso en GPU de consumo, es viable en pipelines de CI de UI de bajo presupuesto.
- **Asistente de razonamiento matemático de baja latencia**: con `reasoning_effort=low` y GGUF `LA-Q4_Mix`, obtiene 88,3 % en GSM8K, adecuado para resolución de problemas aritméticos en entornos con recursos limitados (12 GB de VRAM).
- **Generación de código puntual en entornos domésticos**: 44,0 % *pass@1* en HumanEval (50 problemas) permite su uso como autocompletado o generación de scripts en estaciones de trabajo sin GPU de datacenter.
- **Visual question answering y extracción de información de capturas**: el pipeline `image-text-to-text` permite consultar capturas de pantalla o diagramas técnicos en castellano u otros idiomas sin declarar soporte oficial de idioma.
- **Investigación reproducible sobre compresión de MoE**: el repositorio `inkling-prune` y las ablaciones comparativas permiten reproducir los métodos de poda (`freq_only`, `pooled_reap_mean`, `la_reap_hybrid`, etc.) y auditar el efecto sobre la KL.
- **Punto de partida para cuantización y despliegue industrial**: combinado con la versión GGUF y `mmproj-F16`, se puede desplegar mediante llama.cpp/Ollama en máquinas de 12 GB para prototipado de asistentes multimodales.

## Benchmarks y rendimiento

Los resultados disponibles corresponden a una comparativa del propio autor entre la variante podada y el modelo base sin podar. Los tamaños de muestra son reducidos (entre 25 y 200 ejemplos).

| Benchmark | LA-REAP-64E | Inkling-2-Mini 128E (sin podar) | Notas |
|---|---|---|---|
| ARC-Challenge (250) | 84,8 % | 95,2 % | Preguntas de razonamiento científico |
| HellaSwag (200) | 56,5 % | 64,0 % | Sentido común |
| MMLU-Pro (200) | 19,0 % | 36,5 % | Subconjunto de preguntas de negocio |
| GSM8K (60) | 88,3 % | no disponible | Variante `LA-Q4_Mix GGUF`, `reasoning_effort=low` |
| HumanEval (50) | 44,0 % | no disponible | Pruebas unitarias Python ejecutadas |
| Playwright UI Grounding (Set-of-Marks) | 5/5 (100 %) | no disponible | RTX 3060 12 GB + mmproj-F16 + DSpark, 15,48 s/paso |
| Playwright UI Grounding (coordenadas crudas) | 0/5 (0 %) | no disponible | 20,02 s/paso; se recomienda Set-of-Marks |

Ablaciones de fidelidad distribucional (variantes de poda a 64 expertos):

| Variante | KLD medio ↓ | Top‑1 agreement ↑ | PPL WikiText‑2 ↓ |
|---|---|---|---|
| freq_only_64e | 1,0628 | 70,27 % | 13,15 |
| pooled_reap_mean_64e | 0,7337 | 66,62 % | 14,82 |
| pooled_reap_mass_64e | 0,5793 | 72,47 % | 12,94 |
| la_reap_mean_64e | 0,7108 | 67,75 % | 14,69 |
| la_reap_mass_64e | 0,5484 | 72,79 % | 12,93 |
| la_reap_hybrid_64e | 0,5260 | 73,41 % | 12,93 |
| la_reap_max_only_64e | 0,5768 | 72,36 % | 13,07 |
| la_reap_hybrid_64e_tier0_disk | 0,5255 | 73,36 % | 12,94 |
| LA-REAP-64E-tier1_1epoch_step40_disk | 0,5193 | 73,46 % | 12,88 |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita en el material; el tamaño del repositorio es 24 GB en pesos `safetensors` sin cuantizar. La model card indica que la variante GGUF `LA-Q4_Mix` permite servir en GPUs de consumo de 12 GB.
- **GPU recomendadas**: la model card valida directamente una RTX 3060 de 12 GB con 16 GB de RAM del sistema y el `mmproj-F16` + DSpark, con un paso de 15,48 s facilitado. Para producción con mayor throughput se requieren GPUs de mayor VRAM (no se especifican modelos como A100/H100 en el material).
- **GPU de consumo**: sí, cabe en RTX 3060 12 GB usando la versión GGUF; en `safetensors` nativos (24 GB de repositorio) no cabe en GPUs de consumo.
- **Opciones de despliegue**: transformers (formato nativo), llama.cpp/Ollama a través del repositorio GGUF `saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF`; no se documento vLLM, TGI ni inferencia multimodal en esas plataformas.
- **Latencia / throughput**: 15,48 s/paso en grounding de UI con Set-of-Marks y 20,02 s/paso con coordenadas crudas, medidos con RTX 3060 12 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E | ~14,15B totales, MoE 64 expertos | no disponible | ARC-C 84,8 %, HellaSwag 56,5 %, MMLU-Pro 19,0 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| thinkingmachines/Inkling-2-Mini (128E, base) | 128 expertos/layer (total no disponible) | no disponible | ARC-C 95,2 %, HellaSwag 64,0 %, MMLU-Pro 36,5 % | Apache-2.0 (según forks) | Hugging Face |
| saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder | 64 expertos (misma dispersión) | no disponible | HumanEval-164 casi triplicado respecto a la base podada | Apache-2.0 | Hugging Face (+ GGUF) |
| saimcodes/Inkling-2-Mini-LA-Quant-GGUF | no disponible | no disponible | Recomendado por el autor para GPU de consumo de 12 GB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Deterioro notable en conocimiento general y código: MMLU-Pro cae del 36,5 % al 19,0 % y HellaSwag del 64,0 % al 56,5 % tras la poda al 50 %, con ARC-Challenge del 95,2 % al 84,8 %. No es un modelo de uso general para tareas de conocimiento factual.
- Muestras de evaluación muy reducidas (25–250 ejemplos en la mayoría de benchmarks); los resultados tienen poca potencia estadística y no son extrapolables a un benchmark completo.
- Los resultados de GSM8K y HumanEval se midieron con la variante *GGUF LA-Q4_Mix*, no con este checkpoint `safetensors` nativo; pueden no ser reproducibles en la misma configuración.
- Grounding de UI: con coordenadas crudas el resultado es 0/5, por lo que se recomienda siempre el modo Set-of-Marks; la regresión de coordenadas pixel a pixel no está calibrada.
- La nota de alineación con el paper indica que el subconjunto MMLU-Pro (n=200) sólo cubre preguntas de negocio y que los perfiles `64E-Coder` y *sparsity-sweep* v1.1.0 quedaron excluidos de arXiv por entradas de saliencia no finitas en las capas L6–L23.
- No hay datos declarados de idiomas soportados ni de sesgos conocidos; al ser un fork comunitario autopublicado (no el autor original de Inkling-2-Mini) la reproducibilidad depende de la codebase externa `inkling-prune`.
- Riesgo de alucinación inherente a modelos de este tamaño sin verificación adicional; no se han publicado evaluaciones de seguridad ni de sesgo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la cadena de licencias del modelo base `thinkingmachines/Inkling-2-Mini`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- arXiv (paper): https://arxiv.org/abs/2612.43567
- PDF del paper: https://arxiv.org/pdf/2612.43567
- AlphaXiv: https://www.alphaxiv.org/abs/2612.43567
- DOI: https://doi.org/10.48550/arXiv.2612.43567
- Preprint Zenodo: https://doi.org/10.5281/zenodo.25058774
- Código y benchmarks (GitHub): https://github.com/saim-x/inkling-prune
- Colección Hugging Face (5 repos): https://huggingface.co/collections/saimcodes/inkling-2-mini-loop-aware-compression-la-quant-and-la-reap-6b216e0be882b9463fb23586
- Variante GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- Variante Coder GGUF: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- Variante recomendada para 12 GB: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-Quant-GGUF
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- Perfil del autor en X: https://x.com/saimcodes
