# peterwisu/Llama3.2_1B_LWGC4_projector_stage1

## Resumen

Llama3.2_1B_LWGC4_projector_stage1 es el checkpoint de la fase 1 (alineamiento) del modelo de vision-lenguaje LW-GC (layer-wise gated cross-attention injection) construido sobre meta-llama/Llama-3.2-1B-Instruct y el codificador visual google/siglip2-so400m-patch16-384, publicado por el autor peterwisu. Acompana al articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027, arXiv:2606.20077).

LW-GC integra la vision en el LLM mediante conectores especificos por capa que alimentan bloques de atencion cruzada con compuerta al estilo Flamingo y capas feed-forward con compuerta situadas antes de cada cuarta capa (capas 3, 7, 11, ...). En la fase 1 tanto el LLM como el codificador visual permanecen congelados y solo se entrenan los modulos nuevos (4 conectores y 4 bloques) sobre los 558K pares imagen-texto del conjunto LLaVA-Pretrain.

Es relevante porque documenta una alternativa a la inyeccion temprana de tokens visuales (estilo LLaVA) y publica los pesos de la fase de alineamiento para que cualquiera pueda reproducir la fase 2 de SFT. Conviene subrayar que este repositorio no contiene un modelo utilizable de extremo a extremo: solo incluye `mm_projector.bin`, es decir, los conectores y los bloques de atencion cruzada, sin el LLM ni el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Llama-3.2-1B-Instruct) con inyeccion visual LW-GC: conectores por capa y bloques de atencion cruzada con compuerta + capa feed-forward con compuerta cada 4 capas (capas 3, 7, 11, ...) |
| Parametros totales | No disponible (el repositorio solo contiene el proyector `mm_projector.bin`, 0,5 GB; no incluye el LLM ni el codificador visual) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del LLM base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License (el codificador visual SigLIP2 es Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (checkpoint binario propio del pipeline hidden_evo); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El LLM parte unicamente de texto. Las caracteristicas visuales, extraidas por google/siglip2-so400m-patch16-384, se proyectan con un conector especifico por capa y entran en el modelo a traves de un bloque de atencion cruzada con compuerta al estilo Flamingo mas una capa feed-forward con compuerta, situados antes de cada cuarta capa (capas 3, 7, 11, ...). El articulo compara este paradigma, LW-GC, con otras dos formas de introducir la vision en el LLM (IN-CT y LW-AT).

En la fase 1 (este checkpoint) el LLM meta-llama/Llama-3.2-1B-Instruct y el codificador SigLIP2 estan congelados y solo se entrenan los modulos nuevos: 4 conectores especificos por capa y 4 bloques de atencion cruzada con compuerta (atencion cruzada + feed-forward con compuerta). Los datos son los 558K pares imagen-texto de LLaVA-Pretrain (blip_laion_cc_sbu_558k.json) con la plantilla `plain`. No se indica en la informacion disponible que se haya empleado RLHF o DPO en esta fase.

La fase 2, que parte de estos pesos, entrena conjuntamente el codificador visual, los modulos nuevos y el LLM con datos de instrucciones en formato LLaVA (LLaVA-NeXT 700K, variante noOCR, o LLaVA-OneVision). El repositorio publica los resultados de esa fase como Llama3.2_1B_LWGC4_700K y Llama3.2_1B_LWGC4_noOCR.

## Capacidades

- El checkpoint distribuido en este repositorio **no es un modelo completo**: solo contiene los conectores y bloques de atencion cruzada de la fase 1. No puede ejecutarse por si solo para generar respuestas.
- Al combinarse con Llama-3.2-1B-Instruct y SigLIP2-so400m en la fase 2, el diseno LW-GC habilita entrada de tipo imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de pares imagen-texto para tareas de descripcion, respuesta a preguntas visuales y conversacion multimodal, segun la arquitectura declarada.
- Generacion de texto y razonamiento heredados del LLM base Llama-3.2-1B-Instruct (no documentados de forma especifica para este checkpoint).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`).
- Capacidad especial: inicializacion reproducible de la fase 2 de SFT sobre LW-GC, con codigo y contenedor Apptainer publicados.

## Casos de uso

- **Reproduccion de la fase 1 y de la fase 2 del articulo**: cargar `mm_projector.bin` como punto de partida en `scripts/train/stage2_sft.sh` o `stage2_sft_onevision.sh` junto con Llama-3.2-1B-Instruct y SigLIP2 para entrenar el modelo completo bajo el paradigma LW-GC.
- **Investigacion comparativa de paradigmas de integracion visual**: usar este checkpoint como base experimental para contrastar LW-GC con IN-CT y LW-AT bajo el mismo presupuesto de datos (558K de LLaVA-Pretrain) y las mismas condiciones de congelado.
- **Estudio de atencion cruzada con compuerta por capa**: inspeccionar los 4 bloques (capas 3, 7, 11, ...) para analizar como evoluciona la inyeccion de informacion visual a lo largo de la profundidad del LLM.
- **Alineamiento de un LLM pequeno con un codificador SigLIP2**: caso de laboratorio para validar el conector especifico por capa antes de escalar a modelos mayores o a otros datasets de instrucciones.
- **Base para modelos VLM ligeros en ingles**: al estar construido sobre un LLM de 1B parametros, encaja en escenarios con restricciones de memoria donde se necesite un VLM pequeno tras completar la fase 2.
- **Formacion y docencia sobre tecnicas tipo Flamingo**: el codigo y los pesos de proyector permiten reproducir paso a paso la inyeccion de vision en un LLM congelado sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio solo contiene los modulos del proyector, 0,5 GB; la inferencia real requiere ademas Llama-3.2-1B-Instruct y SigLIP2-so400m-patch16-384).
- GPU recomendadas: no se especifican en la informacion proporcionada. La card indica un contenedor Apptainer (`apptainer exec --nv ../train.sif`) para el entrenamiento de la fase 2, sin detallar GPU ni ajustes de lote.
- Encaje en GPU de consumo: no disponible de forma explicita; los datos de GPU y batch se remiten a la seccion Training del repositorio de GitHub.
- Opciones de despliegue: no se publican instrucciones de despliegue con vLLM, llama.cpp, Ollama ni TGI. El flujo descrito es de entrenamiento (Apptainer + scripts de `hidden_evo`) y requiere el LLM y el codificador visual externos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura de integracion visual | Base LLM | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Llama3.2_1B_LWGC4_projector_stage1 (este) | LW-GC: conectores por capa + atencion cruzada con compuerta cada 4 capas | Llama-3.2-1B-Instruct | Llama 3.2 Community License | Solo proyector `mm_projector.bin` |
| Llama3.2_1B_LWGC4_700K | LW-GC (fase 2 sobre LLaVA-NeXT 700K) | Llama-3.2-1B-Instruct | Llama 3.2 Community License | Checkpoint completo de fase 2 |
| Llama3.2_1B_LWGC4_noOCR | LW-GC (fase 2 sobre datos noOCR) | Llama-3.2-1B-Instruct | Llama 3.2 Community License | Checkpoint completo de fase 2 |
| Llama 3.2 1B Instruct | Solo texto, sin vision | Llama-3.2-1B-Instruct | Llama 3.2 Community License | Pesos completos |

No se dispone en la informacion proporcionada de comparativas con otros VLM de 1B-2B parametros ni de metricas que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- **No es un modelo utilizable de extremo a extremo**: sin Llama-3.2-1B-Instruct y SigLIP2-so400m, el fichero `mm_projector.bin` no puede generar texto ni procesar imagenes.
- **Restriccion de acoplamiento**: la configuracion exige que el LLM sea exactamente Llama-3.2-1B-Instruct y que `GCA_LAYERS=4`, por lo que no es portable a otros LLM sin reentrenar los modulos.
- **Idioma**: solo se declara soporte de ingles; no hay evidencia publicada de rendimiento en castellano.
- **Sesgos y alucinacion**: no disponibles en la informacion proporcionada; son riesgos propios del LLM base y de la etapa de datos LLaVA-Pretrain, pero no se documentan experimentos concretos.
- **Datos de evaluacion ausentes**: no se publican benchmarks en esta ficha; el autor indica que el articulo esta "coming soon" en la model card, aunque existe referencia a arXiv:2606.20077.
- **Licencia**: Llama 3.2 Community License, con Acceptable Use Policy asociada (ficheros `LICENSE.txt` y `USE_POLICY.md` en el repositorio); su uso comercial queda sujeto a los terminos de dicha licencia. El codificador SigLIP2 es Apache 2.0.
- **Adopcion muy baja**: 0 descargas y 0 likes en el momento de la consulta, lo que reduce las garantias de mantencion o soporte de la comunidad.
- **Repositorio ligero (0,5 GB)**: no incluye safetensors ni GGUF, por lo que no se pueden usar directamente herramientas de cuantizacion o servidores estandar de inferencia sobre estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peterwisu/Llama3.2_1B_LWGC4_projector_stage1
- Articulo (arXiv): https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo (GitHub): https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Checkpoint fase 2 (700K): https://huggingface.co/peterwisu/Llama3.2_1B_LWGC4_700K
- Checkpoint fase 2 (noOCR): https://huggingface.co/peterwisu/Llama3.2_1B_LWGC4_noOCR
- LLM base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset LLaVA-Pretrain: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
