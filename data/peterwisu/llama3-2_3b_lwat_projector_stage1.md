# peterwisu/Llama3.2_3B_LWAT_projector_stage1

## Resumen

Llama3.2_3B_LWAT_projector_stage1 es el checkpoint de la fase 1 (alineamiento) del modelo vision-language LW-AT (layer-wise attention injection), desarrollado por el autor peterwisu y presentado en el articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). Se construye sobre el LLM meta-llama/Llama-3.2-3B-Instruct congelado y el codificador visual google/siglip2-so400m-patch16-384, tambien congelado durante esta fase.

El repositorio no contiene un modelo completo utilizable para inferencia: solo incluye `mm_projector.bin`, un fichero de aproximadamente 0,7 GB con 28 conectores especificos de capa (uno por cada una de las 28 capas del LLM). En LW-AT el LLM parte unicamente de texto y, en cada capa, las caracteristicas visuales se proyectan mediante el conector de esa capa y se inyectan en las claves y valores de la atencion existente. Este checkpoint es el punto de partida para entrenar la fase 2 (SFT multimodal).

Es relevante por su caracter de investigacion: compara paradigmas de integracion visual en LLMs pequenos (3B) y publica los pesos intermedios junto con el codigo de entrenamiento, lo que permite reproducir y extender el estudio. No obstante, al ser un artefacto intermedio con 0 descargas y licencia Llama 3.2, su uso esta orientado a entrenamiento e investigacion, no a despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inyeccion visual por atencion capa a capa (LW-AT): conectores especificos por capa que proyectan caracteristicas de SigLIP2 a claves y valores de la atencion de Llama-3.2-3B-Instruct |
| Parametros totales | No disponible (el repo contiene solo `mm_projector.bin`, 0,7 GB; el LLM y el encoder no se incluyen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Llama-3.2-3B-Instruct, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License (encoder SigLIP2 bajo Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (binario PyTorch; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

LW-AT (layer-wise attention injection) sustituye el esquema clasico de proyector unico por un conjunto de 28 conectores, uno por cada capa del transformer de Llama-3.2-3B-Instruct. En cada capa, las caracteristicas visuales extraidas por SigLIP2 se proyectan con el conector correspondiente y se inyectan en las claves y valores de la atencion auto-regresiva existente, mientras el LLM procesa solo texto en su flujo principal. Esta variante forma parte de un estudio comparativo que incluye tambien los paradigmas IN-CT y LW-GC.

El entrenamiento de la fase 1 (alineamiento) congela tanto el LLM como el codificador visual y entrena unicamente los nuevos modulos sobre el conjunto de preentrenamiento LLaVA (558K imagenes, `blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se especifica numero de tokens, composicion detallada del dataset, ni si hubo RLHF o DPO en esta fase. La fase 2 (SFT multimodal) entrena conjuntamente encoder visual, modulos nuevos y LLM, partiendo de este checkpoint, con datos LLaVA-NeXT (700K / noOCR) o LLaVA-OneVision.

## Capacidades

- El checkpoint aislado no es capaz de realizar inferencia: solo aporta los conectores de la fase 1.
- Los modelos completos derivados (Llama3.2_3B_LWAT_700K, 700K_2ep y noOCR) soportan entrada imagen-texto y generacion de texto multimodal, segun el pipeline `image-text-to-text`.
- Procesamiento de imagenes mediante SigLIP2-so400m-patch16-384 (resolucion de parche 16, 384 px).
- Razonamiento y generacion de texto heredados de Llama-3.2-3B-Instruct en los modelos de fase 2.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado en la informacion disponible para estos checkpoints.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repo.
- No se documentan modos de razonamiento especiales (thinking, vision profunda, audio) en la informacion proporcionada.

## Casos de uso

- Reproduccion de investigacion en integracion visual: usar este checkpoint como base para repetir los experimentos de la fase 2 del paper y comparar LW-AT frente a IN-CT y LW-GC con Llama-3.2-3B.
- Entrenamiento de modelos VLM pequenos con datos propios: partir de `mm_projector.bin` y ejecutar `stage2_sft.sh` con un dataset de instrucciones en formato LLaVA para obtener un VLM de 3B ajustado a un dominio concreto (por ejemplo, inspeccion de documentos o imagenes medicas).
- Experimentos de ablacion sobre el numero de capas con inyeccion visual: modificar los 28 conectores o desactivar capas selectivas para medir el impacto en tareas de VQA.
- Investigacion sobre eficiencia de conectores: comparar el coste de un proyector unico frente a 28 conectores especificos por capa en terminos de parametros y rendimiento.
- Generacion de checkpoints derivados para benchmarks academicos: entrenar variantes con subconjuntos de LLaVA-NeXT o LLaVA-OneVision y evaluar en tareas estandar de VLM.
- Base para estudios de alineacion vision-lenguaje en modelos de 3B: analizar como evoluciona la representacion visual a lo largo de las capas del LLM cuando se inyecta en keys y values.
- Docencia y formacion tecnica: material reproducible (codigo en GitHub, contenedor Apptainer) para explicar paradigmas de integracion visual en LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del checkpoint aislado: no aplica, no es un modelo ejecutable; `mm_projector.bin` ocupa 0,7 GB en disco.
- Para la fase 2 (entrenamiento conjunto de SigLIP2-so400m, conectores y Llama-3.2-3B) se requiere GPU con memoria suficiente para el modelo completo mas activaciones y datos; el autor remite a la seccion Training del repositorio de GitHub para detalles de GPU y batch, no disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explicita; por tamano del LLM (3B) y del encoder (SigLIP2-so400m), cabria esperar GPUs de gama alta (A100/H100) para entrenamiento y GPUs consumer de 16-24 GB para inferencia de los modelos de fase 2, pero no se confirma en la informacion.
- Cabe en GPU consumer para los modelos de fase 2: no confirmado en la informacion.
- Opciones de despliegue: el flujo documentado usa el repositorio `hidden_evo` con Apptainer (`apptainer exec --nv ../train.sif bash scripts/train/stage2_sft.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de integracion visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3.2_3B_LWAT_projector_stage1 (este) | No disponible (solo conectores, 0,7 GB) | No disponible | LW-AT: 28 conectores, inyeccion en K/V por capa | Llama 3.2 Community License | Repo HF, 0 descargas |
| Llama3.2_3B_LWAT_700K | No disponible | No disponible | LW-AT, fase 2 entrenada con LLaVA-NeXT 700K | Llama 3.2 Community License | Repo HF del mismo autor |
| Llama3.2_3B_LWAT_700K_2ep | No disponible | No disponible | LW-AT, fase 2 con 2 epocas | Llama 3.2 Community License | Repo HF del mismo autor |
| Llama3.2_3B_LWAT_noOCR | No disponible | No disponible | LW-AT, fase 2 sin datos OCR | Llama 3.2 Community License | Repo HF del mismo autor |

No se dispone de datos de benchmarks para comparar rendimiento numeico con otros VLM de 3B (por ejemplo, LLaVA-OneVision-0.5B/7B o Llama-3.2-11B-Vision) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: sin el LLM y el encoder visual no se puede ejecutar inferencia directamente; solo sirve como inicializacion de la fase 2.
- Solo admite ingles segun la etiqueta de idioma del repo; no se documenta soporte multilingue.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no se puede evaluar su calidad frente a alternativas.
- No se documenta el riesgo de alucinacion especifico de este checkpoint; en modelos de fase 2 con base Llama-3.2-3B es esperable, pero no se cuantifica.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial esta sujeto a los terminos de Meta, no es una licencia permisiva tipo Apache/MIT. El encoder SigLIP2 es Apache 2.0.
- El paper figura como "coming soon" en la model card aunque se referencia arXiv 2606.20077; la cita formal no esta disponible.
- Al ser un artefacto de investigacion con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- El formato `mm_projector.bin` es binario y requiere el codigo del repositorio `hidden_evo`; no es directamente compatible con pipelines estandar de inferencia sin adaptacion.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Llama3.2_3B_LWAT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Project page: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base LLM: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset LLaVA-Pretrain: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
- Checkpoints etapa 2: https://huggingface.co/peterwisu/Llama3.2_3B_LWAT_700K, https://huggingface.co/peterwisu/Llama3.2_3B_LWAT_700K_2ep, https://huggingface.co/peterwisu/Llama3.2_3B_LWAT_noOCR
- Licencia y policy: LICENSE.txt y USE_POLICY.md en el repositorio de Hugging Face
