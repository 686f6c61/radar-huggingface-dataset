# theokiGuyOKI/K2-Horizon-Vision-0.9B

## Resumen

K2-Horizon-Vision-0.9B es un modelo vision-lenguaje de tipo "bolt-on" al estilo LLaVA, desarrollado por el usuario theokiGuyOKI, que anade comprension de imagenes al modelo de texto K2-Horizon-0.9B de IFM. La arquitectura combina un codificador visual SigLIP2 congelado (google/siglip2-so400m-patch14-384), un proyector MLP de dos capas entrenado y el LLM base con LoRA en las proyecciones de atencion. Se distribuye como una prueba de concepto de investigacion "finalizable", pensada como base generalista sobre la que apilar futuros adaptadores de dominio.

El modelo procesa imagenes de 384x384 que se mapean a 729 tokens visuales insertados en la secuencia de texto mediante el token especial de imagen. Soporta subtitulado de imagenes y preguntas visuales (VQA) en formato imagen + texto a texto. No es un VLM entrenado desde cero, sino una alineacion de componentes preentrenados, en la misma categoria que LLaVA, MiniGPT-4 o InstructBLIP.

Es relevante ahora como ejemplo reproducible de bajo coste: el entrenamiento completo se realizo en una RTX 3060 de 12 GB, con un total de aproximadamente 744.000 filas de datos de dos etapas. Su interes es metodologico y educativo, no competitivo frente a VLMs de mayor escala. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje bolt-on tipo LLaVA: SigLIP2 congelado + proyector MLP 2 capas + LLM K2-Horizon-0.9B con LoRA |
| Parametros totales | 0.9B en el LLM base; el repo completo ocupa 6.8 GB (LLM ~2.1 GB + vision encoder ~4.3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (729 tokens de imagen insertados en el contexto del LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | other: research-poc-with-upstream-dataset-terms |
| Formato de pesos | safetensors; proyector en projector.pt |

## Arquitectura y entrenamiento

La arquitectura sigue el patron LLaVA: un codificador visual SigLIP2 So400m/14 a 384x384 congelado durante todo el entrenamiento, un proyector MLP de dos capas entrenable y el LLM K2-Horizon-0.9B. En la etapa 1 (alineacion del proyector) el LLM permanece congelado y solo se entrena el proyector; en la etapa 2 (ajuste por instrucciones) se anade LoRA con r=16 y alpha=32 sobre q_proj, k_proj, v_proj y o_proj, manteniendo el proyector en entrenamiento continuo.

Los datos de entrenamiento son LLaVA-Pretrain-558K (558.128 filas) en la etapa 1 y Vision-Flan 191-task-1k (185.986 filas) en la etapa 2, una epoca en cada caso. La etapa 1 se inicio en una GTX 1060 de 6 GB (3,32 s/paso) y se finalizo en una RTX 3060 de 12 GB (0,25 s/paso), con AdamW, lr=1e-3, schedule coseno y warmup del 3% (16.743 pasos). La etapa 2 uso LoRA simple (no QLoRA, ya que a 0,9B la cuantizacion no aporta ventaja de VRAM), con 0,313 s/paso, pico de VRAM de 6,4 GB y unas 16,2 horas de entrenamiento. Se usaron checkpoints reanudables cada 500 pasos y se corrigio un desajuste de argumentos de cache en generate (cache frente a past_key_values) mediante un parche en el wrapper del proyecto.

## Capacidades

- Generacion de texto a partir de imagenes (image-text-to-text) y subtitulado de imagenes.
- Respuesta a preguntas visuales (VQA) en formato imagen + texto a texto.
- Instrucciones visuales genericas: Vision-Flan cubre 191 tareas, lo que aporta cierta generalidad en tareas visuales diversas.
- Anclaje visual medible: en VQAv2 la precision con imagen (0,573) supera ampliamente la linea base ciega (0,113).
- Deteccion de presencia de objetos (POPE), con F1 global de 0,826.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Prototipado de subtitulado automatico: el modelo genera descripciones concisas de imagenes (CIDEr 1,247 en COCO clean 75 con prompt de caption), adecuado para experimentos de etiquetado o accesibilidad en entornos de investigacion.
- Respuesta a preguntas visuales en demos: con 0,573 de soft accuracy en VQAv2 clean 400, sirve para validar pipelines de VQA antes de escalar a modelos mayores.
- Base para adaptadores de dominio: su diseno explicito como base generalista permite apilar LoRA especificos (medico, industrial, retail) sobre el mismo modelo, reutilizando el proyector entrenado.
- Verificacion de presencia de objetos: con F1 de 0,826 en POPE, puede usarse en tareas de comprobacion "hay o no hay" un objeto en una imagen, siempre con supervision humana por el sesgo afirmativo medido.
- Educacion e investigacion en arquitecturas VLM: el repo es autocontenido (LLM, vision encoder y proyector incluidos), lo que facilita reproducir el pipeline LLaVA completo en hardware de consumo.
- Filtrado y preetiquetado de datasets de imagen: generar captions iniciales en ingles para grandes colecciones y revisar despues manualmente, dado su bajo coste de inferencia a 0,9B.
- Experimentos de alineacion multimodal en una sola GPU: el entrenamiento completo cabe en una RTX 3060 de 12 GB, util para cursos y laboratorios.

## Benchmarks y rendimiento

Subtitulado COCO Captions (subconjunto clean de 75, sin contaminacion):

| Ejecucion | CIDEr | BLEU-4 | BLEU-1 | METEOR | SPICE |
|---|---:|---:|---:|---:|---:|
| Etapa 1 (prompt de caption) | 1.141 | 0.277 | 0.708 | 0.253 | 0.178 |
| Etapa 2 (prompt de caption) | 1.247 | 0.292 | 0.732 | 0.265 | 0.204 |
| Etapa 2 (prompt de instruccion) | 0.731 | 0.110 | 0.260 | 0.168 | 0.132 |

VQAv2 (etapa 2, clean 400):

| Condicion | Soft accuracy |
|---|---:|
| Con imagen | 0.573 |
| Ciega (solo texto, sin tokens de imagen) | 0.113 |
| Diferencia | +0.459 |

GQA (etapa 2, clean 312): accuracy 0.436.

POPE (etapa 2, clean 5.904 preguntas / 331 imagenes):

| Split | Acc | Precision | Recall | F1 | Ratio de "si" | n |
|---|---:|---:|---:|---:|---:|---:|
| random | 0.874 | 0.842 | 0.929 | 0.883 | 0.567 | 1932 |
| popular | 0.803 | 0.742 | 0.929 | 0.825 | 0.626 | 1986 |
| adversarial | 0.734 | 0.668 | 0.929 | 0.777 | 0.695 | 1986 |
| global | 0.803 | 0.744 | 0.929 | 0.826 | 0.630 | 5904 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 6.8 GB (LLM ~2.1 GB + encoder visual ~4.3 GB + proyector); en precision completa se necesita algo mas de 7 GB, por lo que cabe en GPUs de 8 GB o superiores.
- GPU recomendadas: RTX 3060 12 GB (usada en el entrenamiento), RTX 4060 Ti 16 GB, RTX 4090; para produccion, A100 o H100 si se sirve en lote.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponible; el entrenamiento reporto 0,313 s/paso en etapa 2 con RTX 3060, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Vision encoder | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-Vision-0.9B | 0.9B (LLM) | SigLIP2 So400m/14 @384 | no disponible | research-poc-with-upstream-dataset-terms | Hugging Face, 0 descargas |
| LLaVA-1.5-7B | 7B | CLIP ViT-L/14 @336 | 4K tokens aprox. | LLama 2 (uso comercial con condiciones) | ampliamente disponible |
| MiniGPT-4 | 7B (Vicuna) | BLIP-2 ViT + Q-Former | no disponible | no comercial en su version original | disponible en repositorios de investigacion |
| InstructBLIP | 7B-13B | ViT + Q-Former | no disponible | research (segun variante) | disponible |

La comparativa directa con VLMs de 7B no es apropiada segun el propio autor: la escala de 0,9B situa al modelo en otra liga. Frente a alternativas bolt-on como MiniGPT-4 o InstructBLIP, comparte el enfoque de conector entrenado, pero con un LLM mucho menor y un unico idioma.

## Limitaciones y advertencias

- Escala de 0,9B: es una prueba de concepto de investigacion; sus cifras no son comparables con leaderboards de modelos de 7B o superiores.
- Alucinacion: se documenta invencion de nombres de lugares en la etapa 1 y un sesgo afirmativo en POPE adversarial (ratio de "si" del 69,5%, con 458 falsos positivos frente a 71 falsos negativos).
- Errores de grano fino: confusiones de rol o atributo en subtitulos (por ejemplo, bateador frente a lanzador, o ceramica frente a animal vivo).
- Arquitectura bolt-on: vision preentrenada congelada y LLM congelado o con LoRA a traves de un conector entrenado; no es un VLM entrenado de forma conjunta.
- Idioma: solo ingles declarado; no hay soporte verificado de castellano.
- Licencia: "other" con terminos de los datasets de origen (LLaVA-Pretrain y Vision-Flan); requiere revisar el archivo LICENSE antes de cualquier uso comercial, que no esta garantizado.
- Sin datos publicados sobre contexto maximo, cuantizaciones ni latencia de inferencia en produccion.
- Sin senales de adopcion (0 descargas en el momento de la consulta), lo que limita el soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theokiGuyOKI/K2-Horizon-Vision-0.9B
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Vision encoder: https://huggingface.co/google/siglip2-so400m-patch14-384
- Dataset etapa 1: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Dataset etapa 2: https://huggingface.co/datasets/Vision-Flan/vision-flan_191-task_1k
- Paper de referencia citado en los tags: https://arxiv.org/abs/2402.11690
