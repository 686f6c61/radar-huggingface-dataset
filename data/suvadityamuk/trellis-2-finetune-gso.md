# suvadityamuk/trellis-2-finetune-gso

## Resumen

`trellis-2-finetune-gso` es un conjunto de adaptadores LoRA (PEFT) para el modelo generativo 3D `microsoft/TRELLIS.2-4B`, publicados por el usuario `suvadityamuk`. Su proposito es especializar la reconstruccion de geometria 3D a partir de una sola imagen en la categoria de calzado (zapatos, zapatillas y botas), un dominio donde el modelo base produce mallas de baja fidelidad. Los adaptadores se entrenaron sobre 188 objetos de calzado procedentes de Google Scanned Objects (GSO), con un 5 % reservado para evaluacion.

El repositorio no contiene una copia del modelo base: incluye dos adaptadores de aproximadamente 37 MB cada uno (flujo de estructura dispersa y flujo de forma) que se aplican sobre TRELLIS.2-4B en modo `--pipeline-type 512`. La mejora reportada es notable en el split de validacion de 9 zapatos: la distancia de Chamfer baja de 0,174 a 0,033 y el F-score@0.02 sube de 0,276 a 0,803. Las texturas siguen generandose con el modelo base, ya que el ajuste afecta solo a los flujos de geometria.

Es relevante porque demuestra un flujo de trabajo reproducible de fine-tuning LoRA para modelos de generacion 3D, con codigo abierto, dataset publicado, kernels nativos (CUDA, Metal, ROCm) y una via de ejecucion sin configuracion local mediante HF Jobs. Para equipos que necesiten reconstruccion de producto en 3D (e-commerce, catalogos, AR), este tipo de adaptador reduce drasticamente el coste frente a entrenar un modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre el modelo base `microsoft/TRELLIS.2-4B` (flujos de rectified flow para estructura dispersa y forma) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B. Cada adaptador pesa aproximadamente 37 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica; entrada multimodal imagen) |
| Licencia | MIT (adaptadores); GSO CC-BY-4.0; DINOv3 bajo licencia propia de Meta |
| Formato de pesos | safetensors (adaptadores PEFT); mallas de salida en GLB |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre dos flujos de TRELLIS.2-4B: el flujo de estructura dispersa (`ss_lora`), con rango 8, alpha 16 y modulos de atencion mas MLP, y el flujo de forma (`shape_lora`), con rango 16, alpha 32 y solo atencion. El primero corrige la forma global de la malla; el segundo anade detalle de superficie. Ambos deben usarse de forma conjunta y con `--pipeline-type 512`, ya que se entrenaron sobre latentes de 512.

El entrenamiento consistio en 3000 pasos por flujo con AdamW (lr 1e-4), batch efectivo de 16, precision bf16 y una unica A100 de 80 GB (7,2 h para el flujo de estructura dispersa y 3,6 h para el de forma). Se utilizo perdida de velocidad de rectified flow con un 10 % de probabilidad de descartar la condicion de imagen para permitir classifier-free guidance. El dataset son 188 zapatos de Google Scanned Objects, con un 5 % reservado para evaluacion y manteniendo las variantes de color de un mismo modelo en el mismo lado del split. El codigo de entrenamiento esta publicado en el repositorio `suvadityamuk/trellis2-finetuning`.

## Capacidades

- Reconstruccion de geometria 3D de calzado a partir de una unica imagen (pipeline `image-to-3d`).
- Generacion de mallas en formato GLB, con comparacion opcional frente al modelo base usando la misma semilla (`--compare`).
- Mejora especifica de la forma global (adaptador de estructura dispersa) y del detalle de superficie (adaptador de forma).
- Texturas generadas por el modelo base TRELLIS.2-4B (no modificadas por el LoRA).
- Ejecucion en remoto mediante HF Jobs con imagen preconstruida, sin necesidad de compilar extensiones CUDA en local.
- Compatibilidad con kernels nativos CUDA, Metal y ROCm publicados por el autor.
- Soporte de entrenamiento adicional sobre conjuntos propios de mallas mediante el codigo liberado y el Space `hugging-3d/3d-model-lora-trainer`.
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Catalogos de e-commerce en 3D: generar una malla de un zapato a partir de una foto de producto para visores web o configuradores, aprovechando que el adaptador reduce la distancia de Chamfer de 0,174 a 0,033 en el dominio de calzado.
- Realidad aumentada para prueba virtual de calzado: producir geometria fiable de la horma y la suela a partir de una imagen del vendedor, con detalle de superficie suficiente (normal consistency de 0,804) para renderizado con iluminacion realista.
- Digitalizacion de inventario de segunda mano: reconstruir zapatos a partir de fotos de usuarios para publicaciones en marketplaces, usando HF Jobs para procesar lotes sin infraestructura propia.
- Prototipado de diseno industrial: generar variantes geometricas de un modelo de zapato a partir de renders de concepto y comparar frente al modelo base con `--compare` para validar la mejora.
- Investigacion en generacion 3D: usar el par de adaptadores como referencia reproducible de fine-tuning LoRA sobre TRELLIS.2, con dataset, metricas y mallas de evaluacion publicadas en `footwear/eval/`.
- Pipeline de aumento de datos 3D: generar mallas de calzado para entrenar otros modelos (segmentacion, estimacion de pose, simulacion de fisica) partiendo de imagenes de catalogo.
- Formacion y transferencia de conocimiento: emplear el repositorio de codigo y el Space de entrenamiento para adaptar TRELLIS.2 a otras categorias de producto (muebles, electrodomesticos) con el mismo procedimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de 9 zapatos de GSO (una renderizacion de condicionamiento por objeto y la misma semilla para ambos modelos; metricas no verificadas de forma independiente):

| Modelo | Chamfer distance (menor es mejor) | F-score@0.02 (mayor es mejor) | Normal consistency (mayor es mejor) |
|---|---|---|---|
| TRELLIS.2-4B (base) | 0,174 | 0,276 | 0,530 |
| TRELLIS.2-4B + este LoRA | 0,033 | 0,803 | 0,804 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se realizo en una unica A100 de 80 GB (7,2 h para el flujo de estructura dispersa, 3,6 h para el de forma).
- Para inferencia se necesita cargar el modelo base TRELLIS.2-4B (4B parametros) mas el codificador de imagen DINOv3; no se especifica la VRAM exacta en la informacion disponible.
- La via recomendada por el autor es HF Jobs con el flavor `l4x1` (una GPU L4) y un timeout de 1 hora, lo que sugiere que la inferencia cabe en una GPU de 24 GB.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) en la informacion disponible, aunque el pipeline base de 4B y el uso de L4 hacen plausible su ejecucion en GPUs de 24 GB.
- Opciones de despliegue: HF Jobs con la imagen `cr.hf.co/suvadityamuk/trellis2-finetuning:latest`, script `generate.py` del repositorio de codigo, kernels nativos CUDA, Metal (Apple Silicon) y ROCm, y el port a Diffusers `suvadityamuk/TRELLIS.2-4B-diffusers-3d`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en calzado (Chamfer) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRELLIS.2-4B (base) | 4B | Imagen unica | 0,174 | MIT | Hugging Face, abierto |
| TRELLIS.2-4B + este LoRA | 4B + ~74 MB de adaptadores | Imagen unica | 0,033 | MIT (adaptadores) | Hugging Face, abierto |
| Otras alternativas de image-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros modelos de image-to-3D en la informacion proporcionada; la unica comparacion publicada es frente al modelo base.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se entrena exclusivamente con 188 zapatos de GSO; el rendimiento fuera de la categoria de calzado no esta caracterizado y probablemente degrade respecto al modelo base.
- Solo se ajusta la geometria: las texturas siguen dependiendo de TRELLIS.2-4B y no se benefician del LoRA.
- Evaluacion con muestra pequena: 9 objetos de validacion, una renderizacion por objeto y metricas marcadas como no verificadas.
- Requiere `--pipeline-type 512`; usar otra configuracion invalida el ajuste.
- Dependencia de DINOv3, que esta bajo licencia propia de Meta y es un modelo con acceso restringido (gated); el token usado debe tener acceso.
- Restricciones de licencia: los adaptadores son MIT, pero el dataset GSO es CC-BY-4.0 (requiere atribucion) y DINOv3 tiene su propia licencia no incluida en el repositorio.
- El repositorio no incluye el modelo base; es necesario descargar TRELLIS.2-4B y sus extensiones CUDA.
- Riesgo de artefactos geometricos en objetos con oclusiones fuertes o vistas muy alejadas de las condiciones de entrenamiento; no se documentan tasas de fallo.
- Sin datos sobre sesgos, idiomas ni comportamiento en produccion a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suvadityamuk/trellis-2-finetune-gso
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Paper: https://huggingface.co/papers/2512.14692
- Dataset: https://huggingface.co/datasets/suvadityamuk/gso-footwear-trellis2-latents
- Codigo de entrenamiento: https://github.com/suvadityamuk/trellis2-finetuning
- Script de generacion: https://github.com/suvadityamuk/trellis2-finetuning/blob/master/skills/trellis2-lora/scripts/generate.py
- Guia de fine-tuning 3D: https://huggingface.co/blog/3d-lora-finetuning
- Space de entrenamiento: https://huggingface.co/spaces/hugging-3d/3d-model-lora-trainer
- Constructor de subconjuntos: https://huggingface.co/spaces/hugging-3d/data-finetuning-subset-builder
- Coleccion TRELLIS.2: https://huggingface.co/collections/hugging-3d/trellis2-everywhere-6b062cf7d5ae3eca49def35b
- Port a Diffusers: https://huggingface.co/suvadityamuk/TRELLIS.2-4B-diffusers-3d
- Kernels CUDA: https://huggingface.co/kernels/suvadityamuk/trellis2-cuda
- Space de kernels CUDA: https://huggingface.co/spaces/suvadityamuk/trellis2-cuda
- Kernels Metal: https://huggingface.co/kernels/suvadityamuk/trellis2-metal
- Kernels ROCm: https://huggingface.co/kernels/suvadityamuk/trellis2-rocm
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Documentacion de HF Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
