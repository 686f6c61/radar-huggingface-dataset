# peterwisu/Qwen2.5_0.5B_LWGC4_projector_stage1

## Resumen

Qwen2.5_0.5B_LWGC4_projector_stage1 es el checkpoint de la fase 1 (alineamiento) del modelo vision-language LW-GC (layer-wise gated cross-attention injection) desarrollado por peterwisu, presentado en el articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). El modelo combina el LLM Qwen/Qwen2.5-0.5B-Instruct con el codificador visual google/siglip2-so400m-patch16-384 mediante seis conectores especificos por capa y bloques de atencion cruzada con compuerta (estilo Flamingo) insertados antes de cada cuarta capa (capas 3, 7, 11, etc.).

Este repositorio contiene unicamente el archivo `mm_projector.bin` (0,1 GB), es decir, los seis conectores por capa y los seis bloques de atencion cruzada con compuerta; no incluye ni el LLM ni el codificador visual, por lo que no es un modelo completo ni utilizable directamente para inferencia. Su proposito es servir como punto de partida de la fase 2 de entrenamiento (SFT sobre datos de instrucciones en formato LLaVA). Es relevante para investigadores que estudian paradigmas de inyeccion de vision en modelos de lenguaje y quieran reproducir o extender el entrenamiento en dos fases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen2.5-0.5B-Instruct) + codificador visual SigLIP2 (so400m-patch16-384) + conectores por capa y bloques de atencion cruzada con compuerta (LW-GC) antes de cada cuarta capa |
| Parametros totales | No disponible (el repo solo contiene `mm_projector.bin`, 6 conectores y 6 bloques de atencion cruzada con compuerta; ~0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `mm_projector.bin` (binario de PyTorch); no incluye pesos del LLM ni del codificador visual |

## Arquitectura y entrenamiento

El paradigma LW-GC (layer-wise gated cross-attention injection) parte de un LLM que procesa inicialmente solo texto. Las caracteristicas visuales se proyectan mediante un conector especifico por capa y entran en el modelo a traves de un bloque de atencion cruzada con compuerta al estilo Flamingo y una capa feed-forward con compuerta, insertados antes de cada cuarta capa (capas 3, 7, 11, etc.; `GCA_LAYERS=4`). En esta fase 1, tanto el LLM (Qwen2.5-0.5B-Instruct) como el codificador visual (SigLIP2 so400m-patch16-384) permanecen congelados y solo se entrenan los modulos nuevos.

El entrenamiento de la fase 1 se realizo exclusivamente sobre los datos de preentrenamiento de LLaVA (558K pares imagen-texto, `liuhaotian/LLaVA-Pretrain`, archivo `blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas adicionales de alineamiento en esta fase. La fase 2 entrena de forma conjunta el codificador visual, los modulos nuevos y el LLM sobre datos de instrucciones (LLaVA-NeXT 700K, noOCR o LLaVA-OneVision).

## Capacidades

- El checkpoint en si no es un modelo ejecutable: contiene solo los modulos de proyeccion e inyeccion visual, sin LLM ni codificador visual.
- Tras completar la fase 2, el modelo resultante es un VLM de tipo image-text-to-text orientado a comprension y descripcion de imagenes.
- Capacidad de inyeccion visual por capas mediante atencion cruzada con compuerta, lo que permite al LLM condicionar cada cuarta capa con caracteristicas visuales.
- Soporte de plantilla de conversacion `qwen_1_5` para el LLM base.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada (dependerian del LLM base y del entrenamiento de fase 2).
- Capacidades multilingues: solo se declara ingles.
- No se documenta modo thinking ni soporte de audio.

## Casos de uso

- Investigacion sobre paradigmas de inyeccion visual: el checkpoint permite reproducir la fase 1 del articulo ICLR 2027 y comparar LW-GC frente a otros paradigmas (IN-CT, LW-AT) usando el mismo LLM y codificador.
- Entrenamiento de modelos VLM pequenos en dos fases: como inicializacion para SFT de fase 2 sobre LLaVA-NeXT 700K, LLaVA-NeXT noOCR o LLaVA-OneVision, util en entornos con presupuesto limitado de GPU gracias al LLM de 0,5B.
- Experimentos academicos de interpretabilidad: al insertar la informacion visual en capas concretas (3, 7, 11, ...), permite analizar en que capas el modelo integra las caracteristicas visuales.
- Prototipado de asistentes de descripcion de imagenes: tras la fase 2, sirve como base para tareas de captioning y respuesta visual a preguntas (VQA) en ingles sobre hardware modesto.
- Base para modelos especializados por dominio: la fase 2 admite datos de instrucciones propios en formato LLaVA, lo que permite adaptar el VLM a dominios concretos (documentos, radiologia, etc.) partiendo de este projector.
- Docencia y replicacion de investigacion: el ejemplo del repositorio incluye contenedores Apptainer y scripts de entrenamiento que facilitan montar el pipeline completo en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint, ya que no es un modelo completo. Para el modelo final de fase 2 (LLM de 0,5B en precision bf16 mas codificador SigLIP2 so400m) se puede estimar el orden de unos 2-4 GB, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Los scripts de entrenamiento usan Apptainer con soporte `--nv` (GPU NVIDIA) y los ajustes de GPU y batch se remiten a la seccion Training del repositorio de GitHub.
- Cabe en GPU de consumo: no disponible (depende de la etapa de entrenamiento o inferencia).
- Opciones de despliegue: el flujo documentado es Apptainer para entrenamiento (`scripts/train/stage2_sft.sh`, `scripts/train/stage2_sft_onevision.sh`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen2.5_0.5B_LWGC4_projector_stage1 | Solo modulos LW-GC (~0,1 GB); LLM 0,5B + SigLIP2 no incluidos | No disponible | Apache 2.0 | Checkpoint parcial (fase 1) |
| Qwen2.5_0.5B_LWGC4_700K | LLM 0,5B + SigLIP2 + modulos LW-GC | No disponible | Apache 2.0 | Modelo completo de fase 2 |
| Qwen2.5_0.5B_LWGC4_noOCR | LLM 0,5B + SigLIP2 + modulos LW-GC | No disponible | Apache 2.0 | Modelo completo de fase 2 |
| Alternativas externas de la misma categoria | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo completo: faltan los pesos del LLM (Qwen2.5-0.5B-Instruct) y del codificador visual (SigLIP2 so400m-patch16-384); no puede usarse para inferencia directa.
- Requiere respetar la configuracion exacta: LLM `Qwen/Qwen2.5-0.5B-Instruct`, plantilla `qwen_1_5` y `GCA_LAYERS=4`; otra configuracion no es compatible con este checkpoint.
- Solo se declara soporte de ingles; no hay datos de capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el LLM base de 0,5B tiene capacidad limitada de razonamiento y conocimiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los datos de pretraining (LLaVA-Pretrain, derivado de LAION/CC/SBU) pueden introducir sesgos de distribucion web.
- Licencia: Apache 2.0, compatible con uso comercial, pero sujeta tambien a la licencia del LLM base y del codificador visual (ambos Apache 2.0).
- El articulo indica "Paper coming soon" en la model card, aunque enlaza a arXiv 2606.20077; la citacion formal puede cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGC4_projector_stage1
- Articulo (arXiv): https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base (LLM): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset de pretraining: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Checkpoint de fase 2 (700K): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGC4_700K
- Checkpoint de fase 2 (noOCR): https://huggingface.co/peterwisu/Qwen2.5_0.5B_LWGC4_noOCR
