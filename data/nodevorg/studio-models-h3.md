# nodevorg/studio-models-h3

## Resumen

`nodevorg/studio-models-h3` es un repositorio de redistribución de pesos del modelo de generación de vídeo MiniMax H3, empaquetados en el formato de un solo archivo (`diffusion-single-file`) que consumen ComfyUI y la plataforma studio.no.dev. Lo publica el usuario nodevorg (NoDevOrg) y no es un producto oficial de MiniMax: agrupa checkpoints derivados de MiniMax H3 junto con adaptadores de destilación (HyperFlow H3 Flash, pi-H3, H3-Tiny FewStep) y una fusión con un LoRA de realismo facial.

El interés práctico del repositorio es que concentra en un único lugar variantes listas para cargar en ComfyUI con cuantización int8 (`int8_tensorwise` con convrot, group size 256), cubriendo los dos flujos principales del modelo base: `fl2va` (texto a vídeo e imagen a vídeo con primer y último fotograma) y `ref2va` (vídeo a partir de imágenes y audio de referencia). El repositorio ocupa 121,3 GB y cada checkpoint individual pesa entre 16 y 20 GB.

La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales, términos comerciales y política de uso aceptable, por lo que cualquier uso en producción exige revisar el acuerdo upstream antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo (MiniMax H3) con torres `fl2va` y `ref2va`; arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible (los checkpoints int8 pesan entre 16,3 y 20,2 GB; la variante H3-Tiny FewStep se etiqueta como "17b") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 tensorwise con convrot, group size 256 (formato ComfyUI); pesos copiados sin cambios desde los repositorios upstream |
| Idiomas soportados | No disponible (el prompt textual depende del codificador de texto MiniMax H3 de Comfy-Org) |
| Licencia | minimax-h3-community-license-agreement (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors de un solo archivo (`diffusion-single-file`), más adaptadores LoRA en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye derivados de MiniMax H3 en el layout int8 de ComfyUI. Los dos checkpoints de HyperFlow H3 Flash (16,3 GB para `fl2va` y 16,8 GB para `ref2va`) son las dos torres de Video Rebirth en formato int8, con 3 bloques eliminados y 102 capas lineales en low-rank en el caso de `fl2va`, y 1 bloque eliminado y 114 capas lineales en low-rank en `ref2va`. Ambos muestrean en 6 u 8 pasos sin PDD.

`StudioH3-V1.safetensors` (20,2 GB) es un checkpoint MiniMax H3 en layout int8 con convrot. `StudioH3-V2.safetensors` (20,2 GB) es idéntico a V1 salvo en las 100 capas que entrena el LoRA `MiniMax-H3-Facial-Realism-CloseUp` (proyecciones de atención y MLP de los bloques 25 a 49), fusionado a fuerza 1.0 y sin necesidad de palabras de activación tras la fusión. `AlarianH3-V1.safetensors` (20,1 GB) es un checkpoint `ref2va` en el mismo layout int8.

Los adaptadores `pi-H3` (2-step y 4-step DWD, 2,2 GB cada uno) destilan la torre `fl2va` estándar a 2 o 4 pasos de muestreo y decodifican el vídeo desde el último paso sin VAE (DWD). Por su parte, `minimax_h3_tiny_17b_fewstep_ref2va_int8_convrot.safetensors` (18,1 GB) es el estudiante FewStep Ref2VA de H3-Tiny. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con la torre `fl2va`.
- Generación de vídeo a partir de una imagen (image-to-video) y a partir de primer y último fotograma, mediante el nodo `MiniMaxH3ImageToVideo`.
- Generación de vídeo condicionada por imágenes de referencia y audio, mediante el nodo `MiniMaxH3ReferenceToVideo` con la torre `ref2va`.
- Muestreo rápido: 6 u 8 pasos con HyperFlow H3 Flash; 2 o 4 pasos con los adaptadores pi-H3 DWD; variante FewStep en H3-Tiny.
- Decodificación sin VAE en el último paso cuando se usan los adaptadores pi-H3 (DWD).
- Mejora de realismo facial en primeros planos gracias a la fusión del LoRA `MiniMax-H3-Facial-Realism-CloseUp` en Studio H3 V2.
- Integración con ComfyUI mediante `HyperFlowInt8Loader` (ComfyUI-Studio-HyperFlow) y cargadores estándar `UNETLoader` para los checkpoints Studio H3 y Alarian H3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Texto a vídeo en pipelines de ComfyUI: cargar `minimax_h3_fl2va_hyperflow_flash_int8_convrot_comfy.safetensors` con `HyperFlowInt8Loader` y el schedule de ComfyUI-HyperFlow-Flash para generar clips en 6 u 8 pasos, aprovechando el formato int8 para reducir huella de memoria frente a pesos en precisión completa.
- Imagen a vídeo con control de primer y último fotograma: usar la torre `fl2va` con `MiniMaxH3ImageToVideo` para animar una fotografía fija o interpolar entre dos fotogramas clave, un flujo habitual en publicidad y contenido para redes.
- Vídeo con personajes y audio de referencia: emplear `AlarianH3-V1.safetensors` o la torre `ref2va` de HyperFlow con `MiniMaxH3ReferenceToVideo` para mantener la identidad de un personaje entre planos y sincronizar con una pista de audio dada.
- Generación ultrarrápida en producción interactiva: aplicar los adaptadores pi-H3 de 2 o 4 pasos sobre el checkpoint `fl2va` estándar de Comfy-Org para reducir el coste de muestreo en prototipado y vistas previas.
- Retrato y primeros planos con acabado realista: usar `StudioH3-V2.safetensors`, que incorpora el LoRA de realismo facial fusionado, para escenas de close-up con piel más uniforme tras el reescalado.
- Iteración con modelos reducidos: emplear H3-Tiny FewStep Ref2VA (18,1 GB) como estudiante destilado cuando se busca menor coste por generación manteniendo el flujo `ref2va`.
- Despliegue en la plataforma studio.no.dev: el repositorio está empaquetado específicamente para esa plataforma, de modo que sus checkpoints actúan como modelo H3 por defecto sin reconfiguración adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints int8 pesan entre 16,3 y 20,2 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, más el codificador de texto y los VAE de Comfy-Org/MiniMax-H3.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los pesos, GPUs de 24 GB o más son el mínimo razonable y las de 40-80 GB (A100, H100) permiten mayor margen.
- Compatibilidad con GPU de consumo: no confirmada; encajan en teoría en tarjetas de 24 GB solo si el resto del pipeline (text encoder, VAE, activaciones) cabe en el espacio restante.
- Opciones de despliegue: ComfyUI con `HyperFlowInt8Loader` (ComfyUI-Studio-HyperFlow) y ComfyUI-HyperFlow-Flash para los checkpoints HyperFlow; `UNETLoader` estándar para Studio H3 V1/V2 y Alarian H3 V1; ComfyUI-piFlow con `Load LakonLab Adapter` para los adaptadores pi-H3. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles; solo se indica el número de pasos de muestreo (6-8 en HyperFlow, 2-4 con pi-H3).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Studio H3 V2 (este repo) | Checkpoint MiniMax H3 int8 con LoRA facial fusionado | 20,2 GB | No especificado (hereda el del modelo base) | MiniMax H3 Community License | Hugging Face, ComfyUI |
| HyperFlow H3 Flash (este repo) | Torres `fl2va` y `ref2va` destiladas int8 | 16,3 GB / 16,8 GB | 6 u 8 | MiniMax H3 Community License | Hugging Face, ComfyUI |
| MiniMax-H3 original (MiniMaxAI) | Modelo base de generación de vídeo | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| H3-Tiny FewStep Ref2VA (este repo) | Estudiante destilado `ref2va` | 18,1 GB | FewStep (número no especificado) | MiniMax H3 Community License | Hugging Face, ComfyUI |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base como para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License Agreement incluye restricciones territoriales, términos comerciales y una política de uso aceptable; es obligatorio revisar el LICENSE upstream antes de cualquier uso comercial.
- El repositorio no es un producto oficial de MiniMax, Video Rebirth, pi-H3, H3-Tiny, Lovart ni prithivMLmods; es una redistribución de terceros y no hay garantías de soporte.
- Los checkpoints HyperFlow requieren cargadores específicos (`HyperFlowInt8Loader` y el schedule de ComfyUI-HyperFlow-Flash); el cargador H3 estándar de ComfyUI no los carga.
- Los adaptadores pi-H3 están pensados para el checkpoint `minimax_h3_fl2va_pruned_int8_convrot.safetensors` de Comfy-Org/MiniMax-H3, no para los checkpoints de este repositorio.
- La fusión del LoRA facial en Studio H3 V2 se validó en pruebas propias del autor; no hay evaluación independiente publicada.
- No hay información sobre sesgos, tasas de alucinación visual, idiomas soportados ni límites de duración o resolución del vídeo generado.
- El tamaño del repositorio (121,3 GB) implica descargas muy pesadas; conviene descargar solo los archivos necesarios.
- Al ser modelos de difusión de vídeo, no ofrecen tool calling ni razonamiento multi-paso; no deben evaluarse con los criterios de un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nodevorg/studio-models-h3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia upstream: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- HyperFlow H3 Flash (Video Rebirth): https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash
- pi-H3: https://huggingface.co/Lakonik/pi-H3
- H3-Tiny: https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI
- H3-VAE-MT: https://huggingface.co/lovartai/H3-VAE-MT
- LoRA de realismo facial: https://huggingface.co/prithivMLmods/MiniMax-H3-Facial-Realism-CloseUp
- Checkpoints y VAE de Comfy-Org para MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- ComfyUI-Studio-HyperFlow: https://github.com/NoDevOrg/ComfyUI-Studio-HyperFlow
- ComfyUI-HyperFlow-Flash: https://github.com/Video-Rebirth/ComfyUI-HyperFlow-Flash
- ComfyUI-piFlow y guía pi-H3: https://github.com/Lakonik/ComfyUI-piFlow y https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- MiniMax-H3-Tiny (código): https://github.com/fuyi25/MiniMax-H3-Tiny
- Plataforma del autor: https://studio.no.dev
