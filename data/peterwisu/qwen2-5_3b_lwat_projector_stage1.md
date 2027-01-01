# peterwisu/Qwen2.5_3B_LWAT_projector_stage1

## Resumen
Qwen2.5_3B_LWAT_projector_stage1 es un checkpoint de la fase 1 (alineamiento) del paradigma de inyeccion de vision LW-AT (layer-wise attention injection), presentado en el articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). Lo publica el usuario peterwisu sobre el LLM base Qwen/Qwen2.5-3B-Instruct y el codificador visual google/siglip2-so400m-patch16-384.

En LW-AT, el LLM parte solo de texto y, en cada capa, las caracteristicas visuales se proyectan mediante un conector propio de esa capa y se inyectan en las claves y valores de la atencion existente. El repositorio contiene unicamente `mm_projector.bin`, con 36 conectores (uno por cada capa del LLM), y no incluye ni el LLM ni el codificador visual: es el punto de partida de la fase 2, no un modelo completo.

Es relevante por su caracter pionero: se trata de un adaptador experimental de investigacion que solo resulta util si se completa el entrenamiento de la fase 2 con el codigo del autor. No esta pensado para inferencia directa ni para uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conectores visuales por capa (LW-AT) acoplados a la atencion de un LLM transformer Qwen2.5-3B-Instruct |
| Parametros totales | No disponible (el repo pesa 0,5 GB; solo incluye `mm_projector.bin`) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (no comercial); el codificador SigLIP2 es Apache 2.0 |
| Formato de pesos | `mm_projector.bin` (binario PyTorch); no se publican pesos safetensors ni GGUF |

## Arquitectura y entrenamiento
El componente clave es un conjunto de 36 conectores, uno por cada capa del LLM Qwen2.5-3B-Instruct. Cada conector proyecta las caracteristicas visuales del codificador SigLIP2 y las inyecta en las matricas de claves (K) y valores (V) de la atencion de esa capa, de modo que el LLM procesa texto de forma nativa y recibe informacion visual a traves de su atencion existente en lugar de concatenando tokens de imagen al inicio de la secuencia.

En la fase 1 solo se entrenan los modulos nuevos; tanto el LLM (Qwen/Qwen2.5-3B-Instruct) como el codificador visual (google/siglip2-so400m-patch16-384) permanecen congelados. Los datos de entrenamiento son el conjunto de preentrenamiento de LLaVA (LLaVA-Pretrain, 558K muestras BLIP-LAION-CC-SBU) con la plantilla `plain`. No se documenta en la model card el uso de RLHF/DPO ni otros detalles de composicion del dataset.

## Capacidades
- Proporciona la base de alineamiento para construir un modelo vision-language (VLM) multimodal mediante la fase 2.
- No es un modelo completo: no puede realizar inferencias por si mismo sin el LLM y el codificador visual.
- En LW-AT, el LLM maneja texto de forma nativa y accede a caracteristicas visuales a traves de la atencion de cada capa.
- Capacidades finales de vision-language (descripcion de imagenes, VQA, etc.) solo seran observables tras la fase 2 con datos de instrucciones.
- Soporte multilingue limitado al ingles segun la model card.
- No se documentan capacidades especiales como modo "thinking", audio o tool calling; se heredarian, en su caso, del LLM base tras completar el entrenamiento.

## Casos de uso
- Investigacion sobre integracion de vision: punto de partida reproducible para comparar el paradigma LW-AT frente a alternativas (por ejemplo, inyeccion temprana de tokens visuales), reentrenando la fase 2 con el codigo de GitHub del autor y datos en formato LLaVA.
- Reproduccion de los resultados del articulo ICLR 2027: cargar este checkpoint como `PROJECTOR` en `scripts/train/stage2_sft.sh` o `stage2_sft_onevision.sh` y ejecutar la fase 2 con LLaVA-NeXT 700K, noOCR o LLaVA-OneVision.
- Desarrollo de VLM ligeros de 3B parametros: la base Qwen2.5-3B es adecuada para prototipar asistentes multimodales de bajo coste en investigacion, con un codificador SigLIP2 de 400M.
- Experimentos de ablacion sobre fusion por capa: permite estudiar que capas del LLM aportan mas a la representacion visual modificando/analizando los 36 conectores.
- Generacion de checkpoints de fase 2 como material para evaluacion academica (benchmarks de VQA, OCR) en entornos no comerciales.
- Formacion y publicacion de articulos: base para comparaciones metodicas entre paradigmas de inyeccion visual en el marco del estudio citado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica, ya que el checkpoint no es un modelo completo (o, si se interpreta como modelo base, alrededor de 8-10 GB para Qwen2.5-3B en bf16 mas 400M del codificador SigLIP2, valor orientativo y no documentado).
- GPU recomendadas: no se especifican en la model card. Por tamanos, el entrenamiento completo de la fase 2 (3B parametros + 400M visual) precisara probablemente GPU de 40-80 GB (A100/H100) o varias consumer de gama alta, aunque el autor remite a la seccion "Training" del repositorio de GitHub.
- Si cabe en consumer GPU: no documentado. El archivo de conectores (`mm_projector.bin`, ~0,5 GB) es muy ligero, pero la inferencia requiere el LLM y el codificador.
- Opciones de despliegue: contenedor Apptainer del autor (`apptainer build train.sif apptainer/train.def`) para entrenamiento; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se ha publicado informacion comparativa detallada en la model card. Comparativa metodica a partir de los datos disponibles:

| Modelo | Tipo | Parametros (documentados) | Contexto | Licencia | Uso directo |
|---|---|---|---|---|---|
| Qwen2.5_3B_LWAT_projector_stage1 | Adaptador de proyecto (LW-AT, fase 1) | Solo `mm_projector.bin` (~0,5 GB) | No disponible | Qwen Research (no comercial) | No, requiere fase 2 |
| Qwen/Qwen2.5-3B-Instruct | LLM base | 3B | No disponible en esta ficha | Qwen (segun base) | Si |
| google/siglip2-so400m-patch16-384 | Codificador visual | 400M | No disponible | Apache 2.0 | Si (como encoder) |
| Otros VLM LLaVA-style | VLM completo | No disponible | No disponible | Variable | Si (tras fine-tuning) |

## Limitaciones y advertencias
- El checkpoint es solo la fase 1 de alineamiento; no es un modelo funcional para inferencia ni estan incluidos el LLM ni el codificador visual.
- Licencia Qwen Research: uso no comercial exclusivamente; existe una restriccion relevante para produccion y despliegue empresarial.
- Solo se documenta soporte de ingles.
- Sesgos potenciales del LLM base o de los datos LLaVA-Pretrain (BLIP-LAION-CC-SBU) no se detallan en la model card; cabria esperar los sesgos habituales de los datasets LAION.
- Riesgo de alucionacion inherente al LLM base Qwen2.5-3B; sin evaluacion cuantitativa publicada.
- No se documentan resultados de benchmarks, contexto maximo, cuantizaciones ni rendimiento; cualquier afirmacion de capacidad deberia validarse empiricamente.
- No dispone apenas de traccion comunitaria (0 descargas, 0 likes en el momento de la consulta); es un artefacto de investigacion reciente (enero de 2027).

## Enlaces
- Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_3B_LWAT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- LLM base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
- Stage 2: https://huggingface.co/peterwisu/Qwen2.5_3B_LWAT_700K
