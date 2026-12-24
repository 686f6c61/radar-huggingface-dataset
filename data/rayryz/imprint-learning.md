# rayryz/imprint-learning

## Resumen

Imprint Learning es un conjunto de checkpoints para generación text-to-image derivados de Stability AI SD 3.5 Medium, publicados por rayryz (Ray Zhang, con Weirui Ye, MIT CSAIL) como material del artículo *Imprint Learning for Few-Step Generative Modeling* (arXiv:2612.35006). El modelo resuelve el problema de la inferencia lenta en modelos de difusión: destila el SD 3.5 Medium a un estudiante que genera imágenes en 4 pasos sin guidance.

El repositorio incluye el estudiante final (`imprint-sd35m/`, 5 GB), la inicialización DMD de 4 pasos desde la que parte el post-entrenamiento (`dmd-init/`), el estado de entrenamiento de esa inicialización (DeepSpeed ZeRO-2, 2 GPUs, pesos + Adam, 32 GB) y los 197.695 prompts de entrenamiento filtrados de `text-to-image-2M`.

Es relevante ahora porque reduce drásticamente el coste de muestreo (4 pasos frente a los ~28-40 típicos de SD 3.5 con guidance) manteniendo métricas competitivas: FID-30k 15,08 a 512×512. Es un modelo de nicho de investigación con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (SD3Transformer2DModel de diffusers), destilado few-step |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el conditioning depende del codificador de texto de SD 3.5 Medium) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (etiqueta `license: other`, `license_name: stabilityai-ai-community`) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

Arquitectura de difusión basada en SD 3.5 Medium (`SD3Transformer2DModel` de diffusers), con una destilación few-step a un estudiante de 4 pasos. El estudiante parte de una inicialización DMD de 4 pasos (`dmd-init/`), entrenada con DeepSpeed ZeRO-2 en 2 GPUs; el estado de esa inicialización (pesos + optimizador Adam, 32 GB) se publica para reproducir el post-entrenamiento.

La innovación técnica es el esquema de muestreo "imprint": el estudiante genera en 4 pasos sin guidance usando su propia programación σ = (1, 0,93, 0,79, 0,49) con simulación hacia atrás, donde cada paso predice una imagen limpia y la re-ruida con ruido nuevo. No está pensado para el scheduler estándar del pipeline SD3, por lo que se debe usar el sampler del repositorio. El entrenamiento usa 197.695 prompts filtrados del dataset `text-to-image-2M`. No se detalla en la información disponible el número de tokens ni el uso de RLHF/DPO.

## Capacidades

- Generación text-to-image en 4 pasos sin classifier-free guidance.
- Muestreo con programación σ personalizada y simulación hacia atrás (sampler propio en el repositorio).
- Salida a 512×512 evaluada en COCO y GenEval.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión puro.
- Capacidades multilingües: no disponibles (el codificador de texto subyacente es el de SD 3.5 Medium, pero no se especifica cobertura idiomática).
- Modo "thinking" ni capacidades de visión/audio: no disponibles.

## Casos de uso

- Generación rápida de imágenes en investigación: el estudiante produce imágenes en 4 pasos, lo que permite iterar sobre experimentos de destilación y evaluación con una fracción del coste computacional de SD 3.5 Medium estándar.
- Prototipado de pipelines text-to-image: al integrarse con `diffusers` y un sampler propio de 4 pasos, sirve para validar ideas de generación antes de escalar a modelos con guidance.
- Benchmarking de métodos few-step: al publicar la inicialización DMD y el estado de entrenamiento, permite reproducir y comparar técnicas de destilación sobre una misma base (SD 3.5 Medium).
- Evaluación académica de la calidad few-step: los números a 512×512 (FID-30k 15,08, CLIP 27,13, LPIPS 0,711, GenEval 0,685) permiten comparar directamente contra otros métodos de destilación.
- Generación de datasets sintéticos a bajo coste: con 4 pasos por imagen y sin guidance, es adecuado para producir lotes de imágenes a escala cuando la calidad no exige el pipeline completo.
- Reproducción de resultados del artículo: el repositorio GitHub incluye código, entrenamiento y evaluación, lo que permite replicar los experimentos de *Imprint Learning*.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FID-30k | 15,08 | 512×512, COCO |
| CLIP score | 27,13 | 512×512, COCO |
| LPIPS | 0,711 | 512×512, COCO |
| GenEval | 0,685 | 4 pasos |

No se han publicado en la información disponible comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible por cuantización; los pesos del estudiante ocupan 5 GB en bf16, por lo que en inferencia se estima un consumo algo superior por activaciones.
- Estado de entrenamiento (`dmd-init/state/`): 32 GB, entrenado en 2 GPUs con DeepSpeed ZeRO-2.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `diffusers` + sampler del repositorio (`sample.py`); compatible con descarga mediante `huggingface-cli`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de difusión).
- Latencia y throughput: no disponibles; solo se conoce el número de pasos (4) y que no requiere guidance.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | FID-30k (512, COCO) | Licencia |
|---|---|---|---|---|
| Imprint Learning (SD 3.5 Medium) | Destilado few-step | 4 | 15,08 | Stability AI Community License |
| SD 3.5 Medium | Difusión base | no disponible (~28-40 con guidance, según documentación estándar) | no disponible en esta ficha | Stability AI Community License |
| DMD-init (mismo repo) | Inicialización DMD 4 pasos | 4 | no disponible | Stability AI Community License |
| Otros destilados few-step | Destilados | no disponible | no disponible | variable |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho de investigación: 0 descargas y 0 likes; sin validación comunitaria ni mantenimiento confirmado.
- El estudiante no funciona con el scheduler estándar del pipeline SD3; hay que usar el sampler del repositorio (`sample.py`) con la programación σ propia y simulación hacia atrás.
- Sesgos conocidos: heredados de SD 3.5 Medium y de los prompts de `text-to-image-2M`; no se detallan en la información disponible.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar imágenes incoherentes; no se reportan tasas específicas.
- Limitaciones de idioma/contexto: no especificadas.
- Licencia: Stability AI Community License; es necesario revisar sus restricciones para uso comercial y el archivo `NOTICE.txt` (que documenta los cambios respecto a SD 3.5 Medium).
- Evaluado principalmente a 512×512; el rendimiento a resoluciones mayores no está publicado.

## Enlaces

- Hugging Face: https://huggingface.co/rayryz/imprint-learning
- Repositorio GitHub: https://github.com/rayryz/imprint-learning
- Artículo arXiv:2612.35006: https://arxiv.org/abs/2612.35006
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia Stability AI Community: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
- Dataset de prompts: https://huggingface.co/datasets/jackyhate/text-to-image-2M
