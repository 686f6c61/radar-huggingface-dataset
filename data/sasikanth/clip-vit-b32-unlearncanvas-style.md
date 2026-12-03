# Sasikanth/clip-vit-b32-unlearncanvas-style

## Resumen

`clip-vit-b32-unlearncanvas-style` es un checkpoint de CLIP ViT-B/32 (variante quickgelu) afinado por el usuario Sasikanth sobre el corpus UnlearnCanvas con un objetivo contrastivo puramente estilistico. Parte de los pesos originales de OpenAI (entrenados sobre WIT-400M) y los especializa para una tarea muy concreta: recuperar el estilo artistico de una imagen, ignorando deliberadamente su contenido. El modelo se distribuye a traves de la libreria `open_clip` y esta pensado para clasificacion de imagenes zero-shot y recuperacion imagen-estilo.

La innovacion principal es el diseno del objetivo: cada imagen se alinea con su prompt de estilo ("A painting in {style} style.") mientras que la caption de contenido ("An {object} image in {style} style.") actua como negativo en el mismo batch. Esto fuerza al codificador de imagenes a aprender la textura y la paleta del estilo en lugar del objeto representado, con una mejora dramatica en recuperacion de estilo (del 6,52% al 97,50% top-1 sobre el split de evaluacion) a costa de degradar la alineacion con el contenido (de 29,90 a 14,44 de CLIP score medio).

Es relevante en el contexto de investigacion sobre *machine unlearning* y control de atributos en modelos generativos: proporciona un encoder que aisla el estilo como variable latente medible, util para auditar o condicionar modelos de difusion, filtrar datasets por estilo o construir clasificadores de estetica. No es un modelo de proposito general: es una herramienta de investigacion especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-B/32 (vision) + text encoder CLIP, quickgelu |
| Parametros totales | no disponible (ViT-B/32: ~151 M en el par vision+texto, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite estandar de CLIP: 77 tokens de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion generica de open_clip) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

Arquitectura CLIP clasica de dos torres: un Vision Transformer ViT-B/32 que procesa imagenes a 224x224 y un text encoder transformer que procesa prompts de hasta 77 tokens. Los pesos iniciales provienen de `openai/ViT-B-32-quickgelu`, preentrenado sobre WIT-400M. El afinamiento se realiza con un objetivo contrastivo bidireccional en el que el positivo es el prompt de estilo y el negativo es la caption de contenido, con 61 prompts de estilo y 256 captions de contenido en batch por paso.

Detalles de entrenamiento: dataset UnlearnCanvas con 24.400 imagenes deduplicadas (se eliminaron shards parquet duplicados por indice), de las cuales 21.960 se usan para entrenamiento (90%) y 2.440 para evaluacion (10%). 10 epocas, 850 pasos con batch 256, learning rate 2e-05 con AdamW, scheduler coseno y 50 pasos de warmup. Preprocesado a 224x224 con center-crop bicubico y aumento por flip horizontal. No se documenta RLHF ni DPO (no aplica a un modelo contrastivo de recuperacion).

## Capacidades

- Clasificacion zero-shot de imagenes por estilo artistico mediante similitud texto-imagen.
- Recuperacion imagen-estilo (image-to-style retrieval) con top-1 del 97,50% en el split de evaluacion.
- Extraccion de embeddings de imagen orientados a estilo, con baja varianza intra-estilo (std 0,0004).
- Extraccion de embeddings de texto para prompts de estilo en ingles.
- Separacion explicita estilo vs. contenido: el gap estilo-contenido pasa de -4,71 a +16,36.
- Integracion con el ecosistema `open_clip` (create_model_and_transforms, get_tokenizer).
- No soporta tool calling, agentes, vision generativa, audio ni razonamiento multi-paso: es un encoder contrastivo, no un modelo generativo.

## Casos de uso

- Recuperacion de imagenes por estilo en un catalogo: indexar embeddings de imagen y consultar con el prompt "A painting in {style} style." para devolver obras del mismo estilo aunque el contenido sea distinto. Adecuado por su top-1 del 97,50% en estilos de UnlearnCanvas.
- Filtrado y curacion de datasets artisticos: puntuar cada imagen con el CLIP score estilo y descartar o etiquetar las que no alcanzan un umbral, aprovechando la compresion de varianza intra-estilo.
- Audicion de modelos de difusion: usar el encoder como sonda para medir si un modelo generativo ha aprendido o desaprendido un estilo concreto (linea de investigacion de UnlearnCanvas y machine unlearning).
- Condicionamiento de pipelines generativos: emplear el embedding de estilo como senal auxiliar o metrica de evaluacion en sistemas text-to-image que necesiten verificar consistencia estilistica.
- Deteccion de plagio o atribucion estilistica: comparar el embedding de una imagen con los centroides de estilo de una base de referencia para identificar el estilo dominante.
- Clasificacion zero-shot en produccion ligera: al ser un ViT-B/32 de ~1,2 GB, puede desplegarse en CPU o GPU consumer para tareas de etiquetado por estilo en lotes, sin necesidad de fine-tuning adicional.
- Investigacion en representaciones desentrelazadas: usar el par estilo/contenido como caso de estudio para analizar como un objetivo contrastivo sesga el espacio latente.

## Benchmarks y rendimiento

Evaluacion sobre el 10% retenido de UnlearnCanvas (2.440 imagenes, 61 estilos):

| Metrica | Zero-shot OpenAI ViT-B/32 | Este checkpoint |
|---|---|---|
| Top-1 style retrieval | 6,52% | 97,50% |
| CLIP score imagen-estilo medio | 25,20 | 30,80 |
| Desviacion tipica del style score intra-estilo | 0,0160 | 0,0004 |
| CLIP score imagen-contenido medio | 29,90 | 14,44 |
| Gap estilo − contenido | −4,71 | +16,36 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (ImageNet zero-shot, MMLU, HumanEval, GSM8K), lo cual es esperable dado que el modelo no esta disenado para ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5-3 GB en fp16 para el par vision+texto; ~0,6-1 GB si se cuantiza a int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090) es sobredimensionada; tambien funciona en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer (GTX 1650 4 GB en adelante) e incluso en Apple Silicon via MPS.
- Opciones de despliegue: `open_clip` (via `hf-hub:`), exportacion a ONNX, integracion en pipelines de clasificacion con PyTorch. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama (no aplica a un encoder CLIP).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera un throughput alto en GPU (cientos de imagenes por segundo en batch), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sasikanth/clip-vit-b32-unlearncanvas-style` | ViT-B/32 (~151 M) | 77 tokens | Recuperacion de estilo | MIT | Hugging Face |
| `openai/clip-vit-base-patch32` | ViT-B/32 (~151 M) | 77 tokens | Zero-shot general | MIT | Hugging Face |
| `openai/ViT-B-32-quickgelu` (base) | ViT-B/32 (~151 M) | 77 tokens | Zero-shot general | MIT | Hugging Face |
| `laion/CLIP-ViT-B-32-laion2B-s34B-b79K` | ViT-B/32 (~151 M) | 77 tokens | Zero-shot general | MIT | Hugging Face |

Frente a los CLIP generalistas, este checkpoint sacrifica alineacion contenido-texto (29,90 → 14,44) para maximizar recuperacion de estilo (6,52% → 97,50%). No es un sustituto de CLIP para tareas generales; es un especialista. No se dispone de comparativas publicadas con otros encoders especializados en estilo.

## Limitaciones y advertencias

- El modelo degrada deliberadamente la alineacion con el contenido: no debe usarse para clasificacion de objetos, deteccion o captioning.
- La recuperacion de estilo esta validada solo sobre los 61 estilos de UnlearnCanvas; el rendimiento en estilos fuera de ese conjunto no esta documentado y probablemente sea bajo.
- Los prompts de entrenamiento estan en ingles; el comportamiento multilingue no esta evaluado.
- Riesgo de sobreajuste al dataset: la desviacion tipica intra-estilo de 0,0004 sugiere embeddings muy colapsados por estilo, lo que puede reducir la granularidad para distinguir subestilos o matices.
- Sesgos de genero, raza o cultura no documentados; el dataset UnlearnCanvas tiene una composicion artistica concreta que puede no representar estilos globales.
- Licencia MIT permite uso comercial, pero el modelo se distribuye como herramienta de investigacion sin garantias; verificar la licencia del dataset UnlearnCanvas para usos derivados.
- No es un modelo generativo: no produce texto ni imagenes, solo embeddings y puntuaciones de similitud.
- El checkpoint se creo con la herramienta ML Intern (etiqueta `ml-intern`); no hay publicacion revisada por pares asociada al afinamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sasikanth/clip-vit-b32-unlearncanvas-style
- Modelo base: https://huggingface.co/openai/ViT-B-32-quickgelu
- Dataset UnlearnCanvas: https://huggingface.co/datasets/OPTML-Group/UnlearnCanvas
- Paper UnlearnCanvas (arXiv:2402.11846): https://arxiv.org/abs/2402.11846
- Libreria open_clip: https://github.com/mlfoundations/open_clip
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
