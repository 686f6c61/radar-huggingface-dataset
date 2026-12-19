# theunlikely/ForceEdit-ComfyUI

## Resumen

ForceEdit-ComfyUI es un repositorio de adaptadores LoRA (no un modelo base) que redistribuye los LoRA Debiased Self-Forcing (DSF) del proyecto ForceEdit, convertidos para que el cargador nativo de ComfyUI (`LoraLoaderModelOnly`) pueda aplicarlos. El autor del repositorio es `theunlikely`, y el trabajo original procede de `ming0531/ForceEdit`, asociado al paper arXiv:2612.16323. El problema que resuelve es de interoperabilidad: los LoRA originales se entrenaron con nombres de capa de `diffusers`, que el cargador de ComfyUI no puede mapear en varios backbones (flux-3, Fibo 2.0, JoyAI, SenseNova), por lo que aqui cada fichero emplea los nombres de capa propios de ComfyUI.

El repositorio contiene diez ficheros `.safetensors` (tamano total del repo: 0,8 GB) que cubren diez modelos base de edicion de imagen: FLUX.2-klein-4B, FLUX.2-klein-9B, flux-3-image-klein, FLUX.1-Kontext-dev, Fibo-2.0-edit-turbo, Qwen-Image-Edit-2511, Qwen-Image-2.1-Turbo, JoyAI-Image-Edit, SenseNova-U1.5-8B-MoT y SenseNova-U1.6-8B-MoT. No son pesos nuevos: cada fichero aplica las mismas actualizaciones de peso que el LoRA original, verificadas capa por capa durante la conversion. Su relevancia es practica: permite usar la tecnica ForceEdit de edicion multi-turno con Progressive Anchor Blending directamente en flujos de ComfyUI, sin reentrenar ni reescribir los LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos base de difusion para edicion de imagen; no es un modelo autonomo |
| Parametros totales | No disponible (depende del backbone; el repo pesa 0,8 GB en total para 10 ficheros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | Pesos almacenados en bfloat16 (los originales de SenseNova eran float32, convertidos a bfloat16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 para los LoRA (redistribuidos en forma modificada); cada modelo base mantiene su propia licencia |
| Formato de pesos | safetensors (compatible con el cargador de ComfyUI) |

Rango de los adaptadores: rango 16 en la mayoria de capas; rango 48 en capas con tres proyecciones fusionadas (qkv) y rango 32 donde se fusionan dos proyecciones.

## Arquitectura y entrenamiento

Los ficheros son LoRA de bajo rango derivados de los DSF LoRA de ForceEdit, una tecnica de edicion de imagen multi-turno con "Debiased Self-Forcing". No se entrena ningun modelo nuevo en este repositorio: se reempaquetan los adaptadores originales. La conversion resuelve el problema de que ComfyUI almacena algunas proyecciones de forma fusionada (por ejemplo, query, key y value como un unico peso `qkv`), mientras que los LoRA originales se entrenaron con esas proyecciones separadas. Para esas capas, las matrices A se concatenan y B se construye en bloque diagonal, de modo que B·A reproduce cada actualizacion original en sus filas correspondientes; esto eleva el rango de esas capas de 16 a 48 (o 32 cuando se fusionan dos proyecciones). El resto de capas conserva sus matrices de rango 16.

El script de conversion lee la disposicion de capas de cada backbone desde la cabecera del checkpoint de ComfyUI, sin necesitar los pesos del modelo, y despues verifica que las actualizaciones calculadas por ComfyUI coincidan con las del fichero original. La unica excepcion documentada es SenseNova, cuyos originales en float32 se almacenan aqui en bfloat16, con una diferencia maxima declarada del 0,4 % de la mayor actualizacion. No se documentan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible, ya que corresponden al trabajo original de ForceEdit y no a esta redistribucion.

## Capacidades

- Edicion de imagen multi-turno sobre los backbones soportados, aplicando los LoRA DSF de ForceEdit.
- Compatibilidad con Progressive Anchor Blending mediante el paquete de nodos ComfyUI-ForceEdit (`comfyui-forceedit` en el Comfy Registry).
- Carga directa con `LoraLoaderModelOnly` de ComfyUI (o `LoraLoaderBypassModelOnly` para Qwen-Image-Edit-2511, recomendado para no fusionar el LoRA en pesos bf16/fp8).
- Soporte de diez backbones distintos: familia FLUX (FLUX.2-klein-4B, FLUX.2-klein-9B, flux-3-image-klein, FLUX.1-Kontext-dev), Fibo-2.0-edit-turbo, Qwen-Image-Edit-2511, Qwen-Image-2.1-Turbo, JoyAI-Image-Edit y SenseNova U1.5/U1.6-8B-MoT.
- Metadatos embebidos en cada safetensors: fuerza recomendada (`forceedit.recommended_strength`), fichero origen y revision.
- No es un modelo de texto: no hay generacion de lenguaje, tool calling, agentes ni capacidades multilingues en el sentido de LLM.

## Casos de uso

- Edicion de imagen multi-turno en ComfyUI: cargar el backbone correspondiente (por ejemplo FLUX.2-klein-4B) y anadir `LoraLoaderModelOnly` con el fichero `forceedit_flux2_klein_4b.safetensors` a fuerza 0,75 para encadenar ediciones sucesivas sobre una misma imagen manteniendo coherencia entre turnos.
- Flujos de trabajo con Progressive Anchor Blending: usar el nodo pack ComfyUI-ForceEdit, cuyos workflows de ejemplo enlazan estos ficheros, para aplicar la tecnica de ForceEdit sin reescribir los LoRA originales.
- Edicion de imagen con Qwen-Image-Edit-2511: aplicar `forceedit_qwen_image_edit_2511.safetensors` con `LoraLoaderBypassModelOnly` (no fusionado) para preservar la precision de la actualizacion sobre un modelo de 20B en bf16 o fp8.
- Edicion con SenseNova U1.6-8B-MoT: aplicar primero el LoRA de 8 pasos `sensenova_u1.6_8b_mot_8step_lora_bf16.safetensors` y despues `forceedit_sensenova_u16_8b.safetensors`, ambos con el cargador de ComfyUI.
- Prototipado rapido de pipelines de edicion de imagen en local: al ser LoRA de rango bajo y en bfloat16, el coste adicional sobre el backbone es minimo frente a reentrenar o cambiar de modelo.
- Integracion en produccion de edicion de imagen: usar los ficheros con backbones de licencia Apache-2.0 (FLUX.2-klein-4B, Qwen-Image-Edit-2511, JoyAI-Image-Edit, SenseNova U1.5/U1.6) para evitar restricciones no comerciales de otros backbones.
- Evaluacion comparativa de backbones: el mismo LoRA ForceEdit esta disponible para diez backbones, lo que permite comparar calidad de edicion multi-turno entre familias (FLUX, Qwen, Fibo, JoyAI, SenseNova) con el mismo metodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del backbone. El repo de LoRA ocupa 0,8 GB en disco (10 ficheros).
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del backbone elegido (por ejemplo, Qwen-Image-Edit-2511 se describe como modelo de 20B, lo que implica requisitos de VRAM elevados).
- Cabe en GPU consumer: no disponible; depende del backbone y de su cuantizacion (bf16 o fp8).
- Opciones de despliegue: ComfyUI con `LoraLoaderModelOnly` o `LoraLoaderBypassModelOnly`; nodo pack ComfyUI-ForceEdit para Progressive Anchor Blending.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | ForceEdit-ComfyUI (este repo) | ForceEdit original (`ming0531/ForceEdit`) | LoRA de terceros para ComfyUI |
|---|---|---|---|
| Tipo | Redistribucion convertida de LoRA DSF | LoRA DSF originales (nombres de capa diffusers) | No disponible |
| Backbones soportados | 10 (FLUX, Qwen, Fibo, JoyAI, SenseNova) | Los mismos, mas GLM-Image | No disponible |
| Cargador | `LoraLoaderModelOnly` / `LoraLoaderBypassModelOnly` | Requiere conversion o cargador diffusers | No disponible |
| Licencia | Apache-2.0 (LoRA); licencia del backbone aparte | Apache-2.0 | No disponible |
| Verificacion | Comprobacion capa por capa de las actualizaciones | No aplica | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un backbone compatible y su licencia correspondiente; varios backbones (FLUX.2-klein-9B, flux-3-image-klein, FLUX.1-Kontext-dev, Fibo-2.0-edit-turbo) tienen licencias no comerciales o con restricciones, por lo que hay que revisarlas antes de uso comercial.
- El LoRA de GLM-Image de ForceEdit no esta incluido porque ComfyUI no puede cargarlo.
- Para Qwen-Image-Edit-2511 se recomienda no fusionar el LoRA (`LoraLoaderBypassModelOnly`); fusionarlo en pesos bf16/fp8 redondea parte de la actualizacion.
- SenseNova requiere aplicar antes su LoRA de 8 pasos; los originales en float32 se almacenan en bfloat16 (diferencia maxima declarada del 0,4 % de la mayor actualizacion).
- El rango de algunas capas fusionadas sube de 16 a 48 (o 32), lo que aumenta el coste de esas capas respecto al LoRA original.
- No hay datos de benchmarks, latencia, throughput ni sesgos en la informacion disponible; no se debe asumir rendimiento sin evaluarlo en el backbone concreto.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica adopcion muy limitada y ausencia de validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theunlikely/ForceEdit-ComfyUI
- ForceEdit original en Hugging Face: https://huggingface.co/ming0531/ForceEdit
- Paper: https://arxiv.org/abs/2612.16323
- Codigo: https://github.com/ming053l/ForceEdit
- Pagina del proyecto: https://ming053l.github.io/ForceEdit/
- Coleccion ForceEdit: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Nodo pack ComfyUI-ForceEdit: https://github.com/drphero/ComfyUI-ForceEdit
- Script de conversion: https://github.com/drphero/ComfyUI-ForceEdit/blob/main/scripts/convert_loras.py
- LoRA de 8 pasos para SenseNova: https://huggingface.co/Comfy-Org/SenseNova-U1/blob/main/loras/sensenova_u1.6_8b_mot_8step_lora_bf16.safetensors
