# tahamajs/llava-qwen-0.5b-samba-m3-scienceqa

## Resumen

`llava-qwen-0.5b-samba-m3-scienceqa` es un checkpoint multimodal vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una "cirugía de atención" del framework NeuralOps. El autor, tahamajs, sustituye las capas de auto-atención cuadrática en 18 de las 24 capas del decodificador Qwen2 por bloques híbridos `SAMBAM3Block` (atención local de ventana deslizante combinada con un componente SSM tipo Mamba espectral), manteniendo 6 capas de anclaje cuadráticas. El objetivo es reducir el coste computacional y el tamaño del artefacto en disco sin perder demasiada precisión en razonamiento visual STEM.

El modelo está especializado en ScienceQA, un conjunto de preguntas de ciencias con imágenes, y se ha ajustado mediante destilación de conocimiento (KD) en dos etapas sobre una RTX 3090. El artefacto serializado ocupa 296,34 MB (frente a 1,66 GB del base completo en FP16), lo que supone una reducción del 82,6 %. Es relevante como ejemplo reproducible de cirugía arquitectónica sobre VLM pequeños y como material de estudio para técnicas de compresión de atención en modelos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas sustituidas por bloques híbridos `SAMBAM3Block` (atención local de ventana deslizante + SSM tipo Mamba espectral) y 6 capas de anclaje cuadráticas en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | no disponible (el modelo base es de 0,5B; el artefacto guarda solo los pesos modificados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, 296,34 MB; formato `attention_only_fp16` con 660 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas. La cirugía NeuralOps reemplaza las capas `self_attn` de 18 de esas 24 capas por `SAMBAM3Block`, una variante híbrida que combina atención local de ventana deslizante con un módulo SSM espectral (Mamba). Las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) conservan atención cuadrática como anclas, siguiendo un patrón `hybrid_3_1`. La torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings permanecen congelados y no se incluyen en el artefacto serializado.

El ajuste se realizó mediante destilación de conocimiento en dos etapas (31 + 60 pasos de optimización, 91 en total) sobre ScienceQA, con un tiempo total de entrenamiento de 120,7 s y un pico de VRAM de 15.121 MB en una NVIDIA GeForce RTX 3090. La destilación recupera la precisión perdida tras la cirugía: la precisión pasa del 33,75 % en zero-shot (pre-KD) al 56,88 % tras KD, frente al 63,75 % del profesor original. La perplejidad baja de 3,23 a 2,54 (el profesor marca 2,45).

## Capacidades

- Generación de texto condicionada por imagen (`image-text-to-text`) en inglés.
- Razonamiento visual sobre preguntas de ciencias STEM con imágenes (ScienceQA).
- Respuesta a preguntas de opción múltiple con formato de letra de opción.
- Conversación multimodal básica mediante plantilla de chat (`chat_template.json`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso explícito.
- No se documenta modo de pensamiento ni capacidades de audio o vídeo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por bloques SSM híbridos en un VLM pequeño, comparando precisión y perplejidad antes y después de KD.
- Investigación en destilación de conocimiento para modelos multimodales: los datos de telemetría (91 pasos, 120,7 s, 15.121 MB de VRAM) permiten replicar el protocolo de KD en dos etapas sobre hardware de consumo.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas de ciencias con soporte de imagen en inglés, adecuado para demos de bajo coste en entornos académicos.
- Compresión de artefactos en despliegues con almacenamiento limitado: el artefacto de 296,34 MB (frente a 1,66 GB del base) reduce el coste de distribución en repositorios y contenedores.
- Benchmarking interno de VLM de 0,5B: útil como línea base en comparativas de modelos pequeños con atención híbrida frente a atención cuadrática completa.
- Docencia sobre arquitecturas híbridas transformer-SSM: el manifiesto `surgical_manifest.json` documenta la topología exacta de capas modificadas y congeladas, lo que facilita explicar el patrón `hybrid_3_1`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (baseline) | Pre-KD (zero-shot) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Precisión ScienceQA (%) | 63,75 | 33,75 | 56,88 | +23,13 |
| Perplejidad ScienceQA | 2,45 | 3,23 | 2,54 | -0,69 |

Dataset: `derek-thomas/ScienceQA`, subconjunto STEM con imágenes, split de validación. Tarea: visual question answering.

## Requisitos de hardware

- VRAM de entrenamiento observada: 15.121 MB de pico en una RTX 3090 (24 GB) durante la KD en dos etapas.
- VRAM de inferencia estimada: no disponible de forma explícita; el artefacto de 296,34 MB en FP16 más el base congelado (torre SigLIP, proyector y embeddings) sugiere que cabe en GPUs de consumo de 8-12 GB, aunque no se publica una cifra exacta.
- GPU recomendadas: RTX 3090 (usada en entrenamiento); GPUs consumer de gama media-alta para inferencia.
- Opciones de despliegue: el modelo se carga mediante la API pública de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-samba-m3-scienceqa` | 0,5B (base) | no disponible | 56,88 % (validación, subconjunto con imágenes) | MIT | Hugging Face (83 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | no disponible | 63,75 % (misma evaluación) | no disponible en la información | Hugging Face |
| Otras variantes del zoo NeuralOps | no disponible | no disponible | no disponible | MIT (según repo) | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- La precisión final (56,88 %) queda 6,87 puntos por debajo del profesor (63,75 %), por lo que la cirugía introduce una pérdida de calidad medible.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El artefacto contiene solo los pesos modificados (`attention_only_fp16`, 660 tensores); requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar, lo que condiciona el despliegue.
- La librería `neuralops` es necesaria para cargar el checkpoint; no hay soporte documentado en ecosistemas estándar como transformers, vLLM o llama.cpp.
- No se documentan sesgos, tasas de alucinación ni evaluación fuera de ScienceQA.
- La licencia MIT permite uso comercial, pero la dependencia del modelo base impone verificar la licencia de `llava-hf/llava-interleave-qwen-0.5b-hf` (no disponible en la información proporcionada).
- El ejemplo de la model card usa la ruta `Hooshaai/llava-qwen-0.5b-samba-m3-scienceqa`, distinta del ID del repositorio (`tahamajs/llava-qwen-0.5b-samba-m3-scienceqa`), lo que puede causar confusión al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-samba-m3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación `samba_m3`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/samba_m3.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
