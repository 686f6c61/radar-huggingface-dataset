# rayryz/imprint-learning

## Resumen

Imprint Learning es un conjunto de checkpoints de destilación para generación de imágenes texto-a-imagen, publicado por Ray Zhang (MIT CSAIL) bajo el usuario rayryz en Hugging Face. Se trata de un estudiante de 4 pasos obtenido a partir de Stable Diffusion 3.5 Medium mediante una técnica denominada "imprint learning", orientada a la generación en pocos pasos (few-step). El repositorio incluye el estudiante final (`imprint-sd35m/`), la inicialización DMD de 4 pasos desde la que parte el post-entrenamiento (`dmd-init/`), su estado de entrenamiento en DeepSpeed ZeRO-2 (`dmd-init/state/`) y los 197.695 prompts de entrenamiento filtrados de text-to-image-2M.

El modelo resuelve el problema del coste computacional de la inferencia en modelos de difusión: en lugar de decenas de pasos con guidance, el estudiante genera una imagen limpia en 4 pasos sin guidance, usando su propio calendario de ruido σ = (1, 0.93, 0.79, 0.49) con simulación hacia atrás (cada paso predice una imagen limpia y la vuelve a ruidificar con ruido nuevo). No está pensado para el scheduler estándar del pipeline SD3, sino para el sampler incluido en el repositorio de GitHub del autor.

La relevancia actual es doble: por un lado, reduce drásticamente el coste de inferencia (4 pasos frente a los ~28-40 habituales de SD3.5 Medium); por otro, publica la inicialización y el estado de entrenamiento completos, lo que permite reproducir y extender el método. El repositorio ocupa 41,8 GB en total y los pesos están derivados de Stability Diffusion 3.5 Medium bajo la licencia Stability AI Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SD3Transformer2DModel (transformer de difusión, MMDiT) derivado de Stable Diffusion 3.5 Medium |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; ventana de texto del codificador T5/CLIP de SD3.5 Medium, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en bf16) |
| Idiomas soportados | no disponible (prompts en inglés en el dataset de entrenamiento; no se declara cobertura multilingüe) |
| Licencia | Stability AI Community License (etiqueta `license: other`, `license_name: stabilityai-ai-community`) |
| Formato de pesos | safetensors (checkpoints diffusers en bf16) |

Desglose del repositorio:

| Ruta | Contenido | Tamano |
|---|---|---|
| `imprint-sd35m/` | Estudiante final de 4 pasos (diffusers `SD3Transformer2DModel`, bf16) | 5 GB |
| `dmd-init/` | Inicialización DMD de 4 pasos desde la que parte el post-entrenamiento | 5 GB |
| `dmd-init/state/` | Estado de entrenamiento de la inicialización (DeepSpeed ZeRO-2, 2 GPUs, pesos + Adam) | 32 GB |
| `train_prompts.jsonl` | 197.695 prompts de entrenamiento filtrados de text-to-image-2M | 48 MB |

## Arquitectura y entrenamiento

El estudiante es un `SD3Transformer2DModel` en bf16, es decir, el transformer de difusión de Stable Diffusion 3.5 Medium (arquitectura MMDiT con atención conjunta texto-imagen). El entrenamiento parte de una inicialización DMD (Distribution Matching Distillation) de 4 pasos y aplica el método "imprint learning" descrito en el artículo *Imprint Learning for Few-Step Generative Modeling* (Zhang y Ye, MIT CSAIL, 2026). No se detalla en la model card el número de tokens de imagen, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; lo único que se especifica es que los prompts de entrenamiento son 197.695, filtrados del dataset text-to-image-2M.

La innovación técnica destacable es el muestreo en 4 pasos sin guidance con simulación hacia atrás: cada paso predice una imagen limpia y la vuelve a ruidificar con ruido nuevo, siguiendo un calendario propio σ = (1, 0.93, 0.79, 0.49). Este esquema no es compatible con el scheduler estándar del pipeline SD3, por lo que debe usarse el sampler del repositorio de GitHub. El estado de entrenamiento se publica en DeepSpeed ZeRO-2 con pesos y estado de Adam, entrenado en 2 GPUs, lo que facilita la reproducción del post-entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen en 4 pasos sin classifier-free guidance.
- Muestreo con calendario de ruido propio y simulación hacia atrás (predicción de imagen limpia y re-ruidificado).
- Destilación few-step: el estudiante imita el comportamiento de un modelo de difusión de más pasos con un coste de inferencia mucho menor.
- No se declaran capacidades de edición de imagen, inpainting, outpainting, visión, audio ni tool calling.
- No se declara soporte multilingüe explícito; los prompts de entrenamiento están en inglés.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Generación de imágenes en producción con latencia baja: el estudiante produce una imagen en 4 pasos sin guidance, lo que reduce el coste por imagen frente a SD3.5 Medium con su scheduler habitual. Es adecuado para servicios de generación de imágenes a demanda donde el throughput importa.
- Prototipado rápido de pipelines de difusión: al publicarse la inicialización DMD y su estado de entrenamiento (ZeRO-2, pesos + Adam), investigadores pueden reproducir el post-entrenamiento y experimentar con variantes del método sin partir de cero.
- Investigación en destilación few-step: el par `dmd-init/` + `imprint-sd35m/` permite comparar la inicialización DMD con el estudiante final y medir la contribución de imprint learning.
- Generación de ilustraciones y assets a 512×512: los resultados reportados (FID-30k 15,08, CLIP 27,13, LPIPS 0,711 en COCO; 0,685 en GenEval) indican una calidad razonable para imágenes de resolución moderada en flujos de creación de contenido.
- Evaluación comparativa de modelos few-step: el checkpoint sirve como referencia para comparar contra otros estudiantes de 4 pasos derivados de SD3.5 Medium en métricas FID, CLIP, LPIPS y GenEval.
- Filtrado y curación de datasets de prompts: el archivo `train_prompts.jsonl` con 197.695 prompts filtrados de text-to-image-2M puede reutilizarse como conjunto de prompts de entrenamiento o evaluación para otros modelos texto-a-imagen.
- Despliegue en entornos con GPU limitada: al requerir solo 4 pasos de inferencia, el coste por imagen es menor, lo que facilita servir el modelo en GPUs de gama media siempre que se use el sampler del repositorio.

## Benchmarks y rendimiento

Resultados reportados en la model card para el estudiante de 4 pasos a 512×512:

| Benchmark | Metrica | Valor |
|---|---|---|
| COCO | FID-30k | 15,08 |
| COCO | CLIP | 27,13 |
| COCO | LPIPS | 0,711 |
| GenEval | Score | 0,685 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos few-step ni frente a SD3.5 Medium con su scheduler estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint del estudiante pesa 5 GB en bf16, por lo que se necesita al menos esa cantidad de VRAM para los pesos, más la memoria del codificador de texto (T5/CLIP de SD3.5 Medium) y de los buffers de activación; no se especifica una cifra concreta.
- GPU recomendadas: no disponible. El estado de entrenamiento se generó en 2 GPUs con DeepSpeed ZeRO-2, pero no se indica el modelo de GPU.
- Cabe en GPU consumer: no disponible; no se confirma ni descarta.
- Opciones de despliegue: el autor indica usar el sampler del repositorio de GitHub (`sample.py`) y descargar los checkpoints con `huggingface-cli`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a un transformer de difusión). Tampoco se confirma compatibilidad con el pipeline estándar de diffusers para SD3, ya que la model card advierte explícitamente que no está pensado para el scheduler estándar.
- Latencia y throughput estimados: no disponibles. La única referencia es que la generación se realiza en 4 pasos sin guidance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Imprint Learning (SD3.5 Medium, 4 pasos) | no disponible | 4 pasos, sin guidance, σ propio | FID-30k 15,08; CLIP 27,13; LPIPS 0,711; GenEval 0,685 (512×512) | Stability AI Community License | Hugging Face (rayryz/imprint-learning) |
| Stable Diffusion 3.5 Medium (base) | no disponible | scheduler estándar (más pasos, con guidance) | no disponible en esta ficha | Stability AI Community License | Hugging Face (stabilityai/stable-diffusion-3.5-medium) |
| dmd-init (inicialización DMD de 4 pasos) | no disponible | 4 pasos | no disponible en esta ficha | Stability AI Community License | Incluido en el mismo repo |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa más allá de los resultados del estudiante.

## Limitaciones y advertencias

- El estudiante no es compatible con el scheduler estándar del pipeline SD3; debe usarse el sampler del repositorio de GitHub. Usarlo con el pipeline estándar producirá resultados incorrectos.
- Los resultados reportados son a 512×512; no se declara comportamiento a resoluciones mayores.
- No se declara soporte multilingüe; los prompts de entrenamiento están en inglés, por lo que el rendimiento con prompts en castellano u otros idiomas no está garantizado.
- Riesgo de sesgos y alucinación visual: no se documentan análisis de sesgos ni de fidelidad semántica más allá de las métricas CLIP y GenEval.
- Licencia: Stability AI Community License, con restricciones de uso comercial que deben consultarse en el enlace de licencia; no es una licencia open source permisiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el artículo asociado figura como arXiv preprint con identificador pendiente (`arXiv:xxxx.xxxxx`), por lo que no hay revisión por pares ni validación externa documentada.
- El estado de entrenamiento (`dmd-init/state/`) está ligado a DeepSpeed ZeRO-2 y a 2 GPUs; reproducirlo requiere infraestructura compatible.
- No se especifican parámetros totales, VRAM mínima ni GPU recomendadas, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/rayryz/imprint-learning
- Repositorio de código, entrenamiento y evaluación: https://github.com/rayryz/imprint-learning
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Licencia: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium/blob/main/LICENSE.md
- Dataset de prompts: https://huggingface.co/datasets/jackyhate/text-to-image-2M
- Artículo: *Imprint Learning for Few-Step Generative Modeling* (Zhang y Ye, MIT CSAIL, 2026), arXiv preprint con identificador pendiente.
