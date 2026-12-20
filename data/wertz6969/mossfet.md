# wertz6969/MOSSFET

## Resumen

MOSSFET es un VAE (autoencoder variacional) alternativo para el modelo de generacion de imagenes MOSS-Image, desarrollado por el usuario wertz6969 y publicado bajo licencia Apache 2.0. No es un modelo generativo completo, sino un componente de decodificacion de latentes: sustituye al VAE original de FLUX.2 que emplea MOSS-Image por uno con un decoder mas profundo, con 38 bloques adicionales respecto al decoder estandar de FLUX.2.

El modelo reutiliza el encoder original de FLUX.2 e incorpora un decoder ampliado, lo que permite decodificar los mismos latentes de MOSS-Image con mayor fidelidad. Se distribuye en dos versiones (v1 y v2) y en formato safetensors, con una variante "pruned" que elimina los bloques extra para poder cargarse con el nodo estandar de ComfyUI. El repositorio ocupa 2,0 GB y acumula 3412 descargas y 42 likes en el momento de la consulta.

Su relevancia es practica: para usuarios de MOSS-Image en ComfyUI o diffusers que quieran mejorar la calidad de decodificacion sin cambiar el pipeline de generacion, MOSSFET ofrece un reemplazo directo del VAE con integracion documentada tanto en ComfyUI (nodo personalizado) como en diffusers (script `mossfet_vae.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (encoder FLUX.2 original + decoder ampliado con 38 bloques extra) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de diffusers usa bfloat16 para el pipeline y float32 para el VAE) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mossfet_v2.safetensors`, `mossfet_v2_pruned.safetensors`, `mossfet.safetensors`) |

## Arquitectura y entrenamiento

MOSSFET es un VAE para el espacio latente de MOSS-Image. Mantiene el encoder original de FLUX.2 y sustituye el decoder por uno mas profundo, con 38 bloques adicionales respecto al decoder estandar de FLUX.2. Esta asimetria encoder/decoder busca mejorar la reconstruccion de la imagen decodificada a partir de los mismos latentes producidos por MOSS-Image, sin modificar el proceso de generacion.

La version 2 es la recomendada por el autor. Existe una variante "pruned" que elimina los 38 bloques extra del decoder: el nodo integrado **Load VAE** de ComfyUI 0.48.0 espera el decoder estandar de FLUX.2 y, por tanto, omite esos bloques al cargar la version completa; la version pruned evita ese problema y funciona con el cargador nativo. Para la version completa en ComfyUI se proporciona el nodo personalizado **Load MOSSFET VAE**.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, la funcion de perdida ni si hubo fine-tuning supervisado o tecnicas de regularizacion. El autor describe el modelo como un fine-tune de `OpenMOSS-Team/MOSS-Image-Base` en el campo `base_model` de los metadatos.

## Capacidades

- Decodificacion de latentes de MOSS-Image a imagenes RGB con mayor fidelidad que el VAE original de FLUX.2, segun la comparativa visual incluida en la model card.
- Codificacion de imagenes a latentes mediante el encoder original de FLUX.2 (necesaria para tareas de img2img o inpainting en pipelines MOSS-Image).
- Integracion con ComfyUI mediante nodo personalizado **Load MOSSFET VAE** (version completa) o cargador nativo **Load VAE** (version pruned).
- Integracion con diffusers mediante el script `mossfet_vae.py` y la funcion `load_mossfet_vae`.
- Compatibilidad con el pipeline `pipeline_moss_image` de `OpenMOSS-Team/MOSS-Image-Base`.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Mejora de calidad en generacion de imagenes con MOSS-Image: reemplazar el VAE de FLUX.2 por MOSSFET v2 en un pipeline diffusers existente para obtener decodificaciones con mayor detalle, manteniendo el mismo modelo generador y los mismos prompts.
- Flujos de trabajo en ComfyUI: instalar el nodo **Load MOSSFET VAE**, colocar el safetensors en `ComfyUI/models/vae/` y conectarlo al nodo **VAE Decode** para mejorar la salida de cualquier grafo basado en MOSS-Image.
- Decodificacion rapida con la version pruned: usar `mossfet_v2_pruned.safetensors` con el cargador nativo de ComfyUI 0.48.0 cuando no se quiera instalar nodos personalizados, aceptando la perdida de los 38 bloques extra.
- Investigacion sobre decoders de VAE: comparar la reconstruccion de los mismos latentes con el VAE original de FLUX.2 y con MOSSFET v2 para estudiar el impacto de un decoder mas profundo en la fidelidad de imagen.
- Evaluacion de pipelines img2img: usar el encoder de FLUX.2 incluido en MOSSFET para codificar imagenes de entrada y el decoder ampliado para reconstruirlas, midiendo diferencias de calidad frente al VAE estandar.
- Prototipado de modelos derivados: servir como componente base para otros fine-tunes de MOSS-Image que necesiten un VAE con mejor reconstruccion sin reentrenar el generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una comparativa visual cualitativa (imagen `07-red-hair-freckles.png`) entre el VAE original de FLUX.2 y MOSSFET v2 sobre el mismo latente de MOSS-Image, sin metricas numericas como PSNR, SSIM, LPIPS o FID.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 2,0 GB, por lo que los pesos completos en bfloat16 requieren aproximadamente 2 GB de VRAM solo para el VAE; el ejemplo de diffusers carga el VAE en float32, lo que duplica ese requisito a unos 4 GB.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con al menos 4-6 GB de VRAM libre deberia poder cargar el VAE en float32; el pipeline MOSS-Image completo requiere VRAM adicional para el modelo generador.
- GPU de consumo: cabe en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se disponga de VRAM suficiente para el pipeline completo; el VAE por si solo es ligero.
- Opciones de despliegue: diffusers (con `mossfet_vae.py`), ComfyUI (nodo personalizado o cargador nativo para la version pruned). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSSFET (wertz6969) | VAE para MOSS-Image | no disponible (repo 2,0 GB) | no aplica | Apache 2.0 | Hugging Face, ComfyUI, diffusers |
| VAE original de FLUX.2 | VAE estandar | no disponible | no aplica | segun FLUX.2 | incluido en pipelines FLUX.2 |
| MOSS-Image-Base (OpenMOSS-Team) | Modelo generativo completo | no disponible | no aplica | no disponible en la informacion | Hugging Face |

La comparativa relevante es frente al VAE original de FLUX.2 que usa MOSS-Image: MOSSFET anade 38 bloques al decoder, lo que segun el autor mejora la decodificacion de los mismos latentes. No se dispone de datos cuantitativos para comparar rendimiento numerico con otros VAEs.

## Limitaciones y advertencias

- La version completa de MOSSFET no funciona correctamente con el nodo **Load VAE** integrado en ComfyUI 0.48.0, que omite los 38 bloques extra del decoder; es necesario el nodo personalizado **Load MOSSFET VAE** o usar la version pruned.
- La version pruned elimina los bloques adicionales, por lo que su mejora respecto al VAE original sera menor que la de la version completa.
- No se han publicado metricas objetivas (PSNR, SSIM, LPIPS) que cuantifiquen la mejora; la evidencia es una comparativa visual.
- No hay informacion sobre sesgos, comportamiento en dominios concretos (rostros, texto en imagen, escenas complejas) ni sobre el dataset de entrenamiento.
- El modelo esta disenado exclusivamente para el espacio latente de MOSS-Image y FLUX.2; no es compatible con otros modelos generativos.
- Aunque la licencia es Apache 2.0, el modelo deriva de `OpenMOSS-Team/MOSS-Image-Base`; conviene verificar las condiciones de la licencia del modelo base antes de uso comercial.
- El autor no documenta el proceso de entrenamiento ni el numero de pasos, lo que dificulta evaluar la robustez del fine-tune.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wertz6969/MOSSFET
- Pesos v2: https://huggingface.co/wertz6969/MOSSFET/resolve/main/mossfet_v2.safetensors
- Pesos v2 pruned: https://huggingface.co/wertz6969/MOSSFET/resolve/main/mossfet_v2_pruned.safetensors
- Pesos v1: https://huggingface.co/wertz6969/MOSSFET/resolve/main/mossfet.safetensors
- Nodo ComfyUI: https://huggingface.co/wertz6969/MOSSFET/resolve/main/comfyui_mossfet.py
- Workflow de ejemplo (JSON): https://huggingface.co/wertz6969/MOSSFET/resolve/main/mossfet_workflow.json
- Workflow de ejemplo (PNG): https://huggingface.co/wertz6969/MOSSFET/resolve/main/mossfet_workflow.png
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
