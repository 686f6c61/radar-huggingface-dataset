# y0urOy/Mirai

## Resumen

Mirai es una familia de generadores de imagenes autorregresivos desarrollada por y0urOy (investigacion academica publicada en CVPR 2026) que introduce un objetivo de entrenamiento basado en "prevision" (foresight): el modelo aprende a alinear sus estados ocultos en la rejilla 2D de la imagen con representaciones que contienen informacion sobre tokens futuros que aun no ha generado. Existen dos variantes, Mirai-I (objetivo tomado de un encoder de imagen bidireccional en la misma posicion espacial) y Mirai-E (objetivo tomado de varias posiciones por delante en una secuencia causal).

La arquitectura subyacente es LlamaGen, un transformer autorregresivo sobre tokens visuales discretizados con un tokenizador VQ-16 (VQGAN). Se ofrecen tres tamanos: B (111M parametros), L (343M) y XL (775M), y el modelo se evalua en generacion condicional por clase sobre ImageNet a 256x256. La relevancia principal es que el metodo mejora el FID de forma consistente sin coste adicional en inferencia: la generacion sigue siendo token a token, y el entrenamiento con foresight reduce el FID de LlamaGen-B de 5.34 a 4.34.

El modelo se distribuye bajo licencia MIT en formato safetensors (pesos de inferencia) y requiere el tokenizador VQ de LlamaGen para funcionar. No es un modelo de lenguaje: no procesa texto ni genera descripciones, solo imagenes condicionadas por clase de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (LlamaGen) sobre tokens VQ-16 |
| Parametros totales | 111M (B), 343M (L), 775M (XL) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de tokens visuales de la imagen, 256x256) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan GGUF ni int8/int4) |
| Idiomas soportados | no aplica (generacion de imagenes; sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (inferencia); tokenizador VQ en .pt |

## Arquitectura y entrenamiento

Mirai emplea un generador autorregresivo tipo LlamaGen que predice tokens visuales discretos uno a uno sobre una rejilla 2D, usando un tokenizador VQ-16 (VQGAN de FoundationVision) para discretizar la imagen. La innovacion es el objetivo de entrenamiento: durante el entrenamiento se alinean los estados ocultos del generador con representaciones que codifican informacion sobre tokens posteriores. En Mirai-I esas representaciones provienen de un encoder de imagen bidireccional en la misma posicion espacial; en Mirai-E provienen de varias posiciones por delante en una secuencia causal. En inferencia no se anade computo extra: el muestreo es identico al de LlamaGen (temperatura 1.0, top-k 0, top-p 1.0, guidance scale 1.75 para L/XL y 2.0 para B).

El entrenamiento se realiza sobre ImageNet a 256x256 en modo condicional por clase (1000 clases, IDs 0-999). No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO (no aplica a generacion de imagenes). La evaluacion se realiza generando 50.000 imagenes por checkpoint y puntuandolas con el evaluador ADM frente al batch de referencia de ImageNet 256x256.

## Capacidades

- Generacion de imagenes condicional por clase (ImageNet, 1000 clases) a 256x256.
- Generacion autorregresiva token a token sobre tokens VQ-16.
- Dos variantes de entrenamiento con foresight: Mirai-I (objetivo bidireccional) y Mirai-E (objetivo causal).
- Tres tamanos escalables: B (111M), L (343M) y XL (775M).
- Sin soporte de texto, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa lenguaje).
- Sin modo thinking, vision de entrada ni audio.
- Control de calidad mediante guidance scale (CFG) configurable en el sampler.

## Casos de uso

- Generacion de imagenes sinteticas para aumento de datos: el modelo puede generar imagenes etiquetadas por clase de ImageNet (IDs 0-999) para ampliar datasets de entrenamiento de clasificadores, con FID competitivo (2.59 en XL) que reduce el sesgo de datos reales.
- Investigacion en generacion autorregresiva: sirve como baseline reproducible para estudiar objetivos de entrenamiento con foresight, comparando Mirai-I frente a Mirai-E y frente a LlamaGen sin foresight.
- Evaluacion de tokenizadores visuales: al usar el tokenizador VQ-16 de LlamaGen, permite aislar el efecto del objetivo de entrenamiento respecto al tokenizador en experimentos controlados.
- Prototipado de pipelines de generacion condicional: el sampler de ejemplo (sample_c2i.py) permite integrar generacion por clase en scripts de investigacion con PyTorch 2.6 y CUDA bfloat16.
- Benchmarking de metricas generativas: los checkpoints estan pensados para reproducir la evaluacion ADM con 50.000 imagenes, util para validar implementaciones de FID/sFID/IS/Precision/Recall.
- Educacion y divulgacion: el codigo de inferencia y evaluacion publico permite estudiar en detalle como funciona un generador autorregresivo de imagenes sin dependencias propietarias.
- Comparativa de arquitecturas: al compartir tokenizador y arquitectura base con LlamaGen, es adecuado para comparar variantes de entrenamiento en condiciones equivalentes.

## Benchmarks y rendimiento

Resultados en ImageNet 256x256 condicional por clase (Tabla 6 del paper CVPR 2026):

| Modelo | FID ↓ | sFID ↓ | IS ↑ | Precision ↑ | Recall ↑ |
|---|---:|---:|---:|---:|---:|
| Mirai-I-B | 4.34 | 7.13 | 226.8 | 0.84 | 0.47 |
| Mirai-I-L | 3.07 | 6.72 | 263.7 | 0.83 | 0.53 |
| Mirai-I-XL | 2.59 | 6.60 | 286.9 | 0.82 | 0.56 |
| Mirai-E-B | 4.49 | 6.78 | 225.7 | 0.84 | 0.47 |
| Mirai-E-L | 3.29 | 6.64 | 262.3 | 0.84 | 0.52 |
| Mirai-E-XL | 2.76 | 6.48 | 296.7 | 0.84 | 0.55 |

Referencia del paper: Mirai-I reduce el FID de LlamaGen-B de 5.34 a 4.34. No se proporcionan en la informacion disponible resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 9.8 GB en total (incluye los seis checkpoints). El checkpoint XL (775M) en bfloat16 requiere aproximadamente 1.5-2 GB de pesos mas el tokenizador y buffers de activacion, por lo que cabe con holgura en GPUs consumer.
- GPU recomendadas: cualquier GPU CUDA con soporte de bfloat16 (el ejemplo usa CUDA con bfloat16). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, dado el tamano de los checkpoints (111M-775M) y el uso de bfloat16; se requiere soporte de bfloat16 en la GPU.
- Opciones de despliegue: el sampler oficial es un script de PyTorch (sample_c2i.py) con safetensors y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a generacion de imagenes autorregresiva de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste de inferencia es el de LlamaGen (generacion token a token), sin computo extra por el objetivo de foresight.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | FID (ImageNet 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirai-I-XL | 775M | 256x256 | 2.59 | MIT | Hugging Face (safetensors) |
| Mirai-E-XL | 775M | 256x256 | 2.76 | MIT | Hugging Face (safetensors) |
| LlamaGen-B (referencia) | 111M | 256x256 | 5.34 | no disponible en la informacion | FoundationVision/LlamaGen |
| LlamaGen-L / XL | 343M / 775M | 256x256 | no disponible en la informacion | no disponible en la informacion | FoundationVision/LlamaGen |

La comparativa se limita a LlamaGen, del que Mirai hereda arquitectura y tokenizador. No se dispone de datos de otros generadores autorregresivos comparables (p. ej. VQGAN, MaskGIT, VAR) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de generacion de imagenes: no procesa ni genera texto, por lo que no sirve para tareas de lenguaje.
- Condicionado por clase de ImageNet (1000 clases): no admite prompts de texto ni control fino por atributos.
- Resolucion fija de 256x256 en los resultados publicados; no se documenta soporte para otras resoluciones.
- Riesgo de sesgos heredados de ImageNet (desequilibrios de clases, sesgos demograficos y culturales del dataset).
- Riesgo de alucinacion visual: como todo generador, puede producir imagenes plausibles pero incorrectas respecto a la clase solicitada; el recall moderado (0.47-0.56) indica cobertura limitada de la distribucion real.
- Dependencia obligatoria del tokenizador VQ-16 de LlamaGen (vq_ds16_c2i.pt) con una revision concreta; sin el, los pesos no son utilizables.
- Requiere GPU CUDA con bfloat16; no se documenta soporte CPU ni cuantizacion para hardware limitado.
- Licencia MIT: permite uso comercial, pero el tokenizador de LlamaGen tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.
- Los resultados de benchmarks provienen del paper y de la model card; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/y0urOy/Mirai
- Project page y muestras generadas: https://y0uroy.github.io/Mirai/
- Codigo oficial: https://github.com/y0urOy/Mirai
- Instrucciones de evaluacion: https://github.com/y0urOy/Mirai/blob/main/evaluations/README.md
- Paper CVPR 2026: https://openaccess.thecvf.com/content/CVPR2026/html/Yu_Mirai_Autoregressive_Visual_Generation_Needs_Foresight_CVPR_2026_paper.html
- arXiv: https://arxiv.org/abs/2601.14671
- Hugging Face Papers: https://huggingface.co/papers/2601.14671
- Tokenizador VQ-16 (LlamaGen): https://huggingface.co/FoundationVision/LlamaGen/blob/81e41139272c038412e4fe8f1c52a51ebbf95b8b/vq_ds16_c2i.pt
