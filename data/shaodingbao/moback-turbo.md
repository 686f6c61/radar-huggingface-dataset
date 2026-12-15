# ShaoDingBao/MoBack-Turbo

## Resumen

MoBack-Turbo es un modelo de edición de vídeo extremo a extremo orientado a la sustitución de fondos y la relocalización (relighting) del sujeto, desarrollado por el equipo Orange-3DV (Dingbao Shao, Bojun Xiong y colaboradores). Se construye sobre dos modelos base: Wan-AI/Wan2.2-T2V-A14B como generador de vídeo y Qwen/Qwen3-VL-8B-Instruct como codificador de texto/visión para la guía multimodal. Su propuesta diferencial es realizar la sustitución de fondo y el relighting en tan solo 4 pasos de difusión y sin necesidad de máscara de segmentación.

El modelo se distribuye en formato safetensors dentro de la librería diffusers, con pipeline `video-to-video`, y ocupa un repositorio de 160,1 GB que incluye pesos en varias precisiones (FP8 escalado, BF16 y BF16 fragmentado) junto con adaptadores LoRA específicos de la variante Turbo. Acepta tres modalidades de guía: texto, imágenes de referencia de fondo (1-3 imágenes) y keyframes editados (1-3 fotogramas) que se propagan por todo el plano.

Su relevancia actual radica en que reduce drásticamente el coste computacional de la edición de vídeo guiada (4 pasos frente a los habituales 20-50 de los modelos de difusión de vídeo) y elimina la dependencia de máscaras manuales o de segmentadores externos, lo que facilita su integración en flujos de producción y en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con doble experto (high noise / low noise) derivado de Wan2.2-T2V-A14B, con adaptadores LoRA Turbo y codificador multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible (el repo pesa 160,1 GB; los pesos base provienen de Wan2.2-T2V-A14B, ~14B, y Qwen3-VL-8B-Instruct, ~8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 escalado y BF16 (ambos con adaptadores Turbo incluidos); pesos sharded BF16 para Python |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (high_noise_model, low_noise_model, adapters, query_ema.safetensors) y archivos auxiliares (query_contract.json, Wan2.1_VAE.pth) |

## Arquitectura y entrenamiento

MoBack-Turbo se apoya en la arquitectura de Wan2.2-T2V-A14B, un modelo de difusión de vídeo con dos expertos separados (high noise y low noise) que se alternan según el nivel de ruido del paso de denoising. Sobre esta base se añaden adaptadores LoRA de la variante Turbo que permiten reducir la inferencia a 4 pasos de difusión. La guía multimodal se obtiene mediante Qwen3-VL-8B-Instruct, que procesa texto e imágenes de referencia (fondo o keyframes) para condicionar la generación.

El pipeline incorpora un mecanismo de consulta (`query_ema.safetensors` y `query_contract.json`) que gestiona la interacción entre la guía y el modelo de difusión. El modelo no requiere máscara: la sustitución de fondo y el relighting se realizan de forma implícita a partir de la guía proporcionada. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación destacable es la combinación de decodificación en 4 pasos con guía multimodal sin máscara y la posibilidad de propagar ediciones de keyframes a lo largo de todo el plano.

## Capacidades

- Edición de vídeo vídeo-a-vídeo con sustitución de fondo y relighting del sujeto sin máscara.
- Tres modalidades de guía: texto descriptivo, imágenes de referencia de fondo (1-3 imágenes) y keyframes editados (1-3 fotogramas).
- Propagación de ediciones de keyframes a lo largo del plano completo.
- Generación de vídeo a partir de texto (la etapa Stage-1, con 845 MB de pesos, habilita text-to-video).
- Inferencia en 4 pasos de difusión gracias a los adaptadores Turbo.
- Integración con ComfyUI mediante el nodo ComfyUI-MoBack (versión 1.0.1 o superior).
- Ejecución en GPU de 24 GB mediante layer offloading (`--low-vram`).
- Soporte de precisión FP8 escalado para reducir el peso de descarga y el uso de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Sustitución de fondos en producción audiovisual: el modelo permite cambiar el fondo de un plano por una localización descrita en texto o por imágenes de referencia (1-3 imágenes) sin necesidad de máscaras de segmentación, lo que agiliza el trabajo de postproducción y reduce el tiempo de rotoscopia.
- Relighting de sujetos: a partir de un prompt que describa cómo incide la luz sobre el sujeto, el modelo regenera la iluminación del plano en 4 pasos de difusión, útil para igualar la iluminación entre planos rodados en condiciones distintas.
- Propagación de ediciones por keyframes: un editor puede retocar 1-3 fotogramas completos y el modelo propaga esos cambios a lo largo de todo el plano, lo que resulta adecuado para corregir continuidad visual o introducir elementos en secuencias largas.
- Integración en flujos de ComfyUI: al existir el nodo ComfyUI-MoBack y workflows de ejemplo para las tareas A (texto), B (fondo) y C (keyframes), el modelo se puede incorporar en pipelines de creación de contenido sin escribir código.
- Generación de vídeo a partir de texto (Stage-1): la etapa Stage-1 permite crear planos desde cero con un prompt de texto, útil para previsualizaciones y prototipado rápido de escenas.
- Edición de vídeo para publicidad y redes sociales: la inferencia en 4 pasos y la opción FP8 escalado (34,09 GB de descarga) permiten procesar clips cortos en GPUs de 24 GB con layer offloading, lo que encaja en flujos de producción con plazos ajustados.
- Investigación en edición de vídeo guiada: el modelo sirve como referencia reproducible para experimentar con guía multimodal (texto, imagen, keyframe) y con reducción de pasos de difusión sin máscara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo oficial con `--low-vram` (layer offloading) está pensado para una GPU de 24 GB. La variante FP8 escalado reduce el peso de descarga a 34,09 GB (52,15 GB con dependencias); la variante BF16 requiere 62,19 GB (80,25 GB con dependencias).
- GPU recomendadas: se requiere una GPU CUDA con soporte BF16; por el perfil de memoria, encajan tarjetas de 24 GB (RTX 4090, A5000) con layer offloading, y tarjetas de mayor VRAM (A100, H100, L40S) para ejecución sin offloading y precisiones BF16.
- Cabe en consumer GPU: sí, en GPUs de 24 GB como la RTX 4090 siempre que se use `--low-vram` y la variante FP8 escalado.
- Opciones de despliegue: Python 3.10+ con el script `infer.py` del repositorio Orange-3DV-Team/MoBack, ComfyUI mediante ComfyUI-MoBack (1.0.1 o superior), y descarga de pesos con `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusión de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de difusión | Guía | Máscara requerida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MoBack-Turbo | Edición de vídeo (vídeo-a-vídeo) | 4 | Texto, imágenes de fondo, keyframes | No | Apache 2.0 | Hugging Face, ComfyUI, ModelScope |
| Wan2.2-T2V-A14B | Generación de vídeo (texto-a-vídeo) | No disponible | Texto | No aplica | No disponible | Hugging Face |
| Qwen3-VL-8B-Instruct | Modelo multimodal de texto y visión | No aplica | Texto e imagen | No aplica | No disponible | Hugging Face |

MoBack-Turbo se diferencia de Wan2.2-T2V-A14B en que añade edición de vídeo guiada por imagen y keyframes con 4 pasos de difusión, mientras que Wan2.2-T2V-A14B es un generador texto-a-vídeo. Frente a Qwen3-VL-8B-Instruct, que actúa como codificador multimodal en este pipeline, MoBack-Turbo es el modelo generativo de vídeo. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en dominios sensibles.
- Riesgo de alucinación visual: al ser un modelo de difusión de vídeo, puede generar artefactos o inconsistencias temporales en planos largos o con movimientos complejos; no se documentan métricas de fidelidad temporal.
- Limitaciones de idioma: la lista de idiomas soportados figura como no disponible, por lo que no se garantiza el soporte multilingüe en los prompts de texto.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, pero los modelos base (Wan2.2-T2V-A14B y Qwen3-VL-8B-Instruct) tienen sus propias licencias que deben verificarse antes de un despliegue comercial.
- El repositorio ocupa 160,1 GB y las descargas completas con dependencias alcanzan entre 52,15 GB (FP8) y 133,21 GB (Stage-1), lo que exige planificación de almacenamiento.
- Para las tareas B y C es necesario igualar la resolución del vídeo fuente y asignar a cada imagen un fotograma muestreado distinto contando desde cero; un incumplimiento de este contrato puede degradar el resultado.
- La inferencia en 4 pasos puede sacrificar calidad frente a configuraciones con más pasos; no se documentan comparativas de calidad.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de ese tipo.

## Enlaces

- Hugging Face: https://huggingface.co/ShaoDingBao/MoBack-Turbo
- Demo interactiva: https://orange-3dv-team.github.io/MoBack/
- Quickstart: https://orange-3dv-team.github.io/MoBack/start/?mode=python&hub=hf
- GitHub (inferencia): https://github.com/Orange-3DV-Team/MoBack
- ComfyUI-MoBack: https://github.com/ShaoDingBao/ComfyUI-MoBack
- Paper (arXiv): https://arxiv.org/abs/2612.03507
- ModelScope: https://www.modelscope.cn/models/lalaalla/MoBack-Turbo
- Modelo base Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Plantillas de trabajos de ejemplo: https://github.com/Orange-3DV-Team/MoBack/blob/main/examples/jobs.jsonl
- Guía de instalación: https://github.com/Orange-3DV-Team/MoBack/blob/main/guides/setup.md#installation
