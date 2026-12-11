# nodevorg/studio-models-moss

## Resumen

Studio Moss V1 es un checkpoint de generacion de imagenes (text-to-image) derivado de MOSS-Image SFT, empaquetado en un unico archivo de 5,4 GB en el formato de un solo fichero que consume ComfyUI. Lo publica el usuario nodevorg para su servicio studio.no.dev, que lo ejecuta tanto en ComfyUI como en su propio frontend "uncomfy". No es un producto oficial de OpenMOSS: se trata de una fusion de un checkpoint SFT con una destilacion por pasos (step distillation) procedente de un LoRA de 4 pasos, reempaquetada en el layout int8 tensorwise de ComfyUI.

El modelo base es MOSS-Image, un difusor de la familia MOSS de OpenMOSS; el text encoder asociado es `qwen3.5_9b` (tipo CLIP `moss_image`) y el VAE es `flux2-vae`, ambos tomados de Comfy-Org/MOSS-Image. La relevancia practica del checkpoint es que reduce el numero de pasos de muestreo necesarios (8 pasos recomendados, 4 como borrador rapido) manteniendo el flujo de trabajo estandar de ComfyUI con `UNETLoader`, sin necesidad de nodos personalizados.

La ficha se limita a lo que declara la model card y los metadatos del repositorio; no se han publicado especificaciones de arquitectura interna, recuento de parametros ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion text-to-image (familia MOSS-Image); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen; el text encoder es `qwen3.5_9b`) |
| Tipos de cuantizacion | int8 tensorwise con convrot, group size 256 (layout de ComfyUI); unico fichero publicado |
| Idiomas soportados | no disponible (prompts en lenguaje natural; idiomas no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico `StudioMoss-V1.safetensors`, 5,4 GB) |

Otros datos del repositorio: pipeline `text-to-image`, libreria `diffusion-single-file`, tamano del repo 5,4 GB, etiqueta `not-for-all-audiences`, creado el 2026-12-11.

## Arquitectura y entrenamiento

El checkpoint es una derivacion de OpenMOSS-Team/MOSS-Image-SFT a la que se ha fusionado una destilacion por pasos basada en lvladikov/MOSS-SFT-Distill-4step-LoRA. El resultado se ha convertido al layout int8 tensorwise con convrot y group size 256 que usa ComfyUI para modelos de difusion de fichero unico. No se detalla en la model card el numero de parametros, la composicion del dataset de entrenamiento original, ni si hubo etapas de RLHF o preferencias; esa informacion corresponderia a los repositorios de OpenMOSS, no a este derivado.

La innovacion destacable es la destilacion de pasos: el modelo esta pensado para muestrear en 8 pasos con sampler `euler`, scheduler `simple`, CFG 1 y `ModelSamplingAuraFlow` con shift 5, y admite 4 pasos como borrador mas rapido con detalle algo mas suave. A CFG 1 el autor indica que Skip Layer Guidance y el prompt negativo no tienen efecto, por lo que se omiten. El text encoder y el VAE no van incluidos en este repositorio y deben tomarse de Comfy-Org/MOSS-Image.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) en resoluciones tipo retrato, con 896x1280 como ajuste probado.
- Muestreo acelerado por destilacion: 8 pasos para calidad final, 4 pasos para previsualizacion o borrador.
- Integracion directa en ComfyUI mediante el nodo estandar `UNETLoader` (Load Diffusion Model), sin nodos personalizados.
- Compatibilidad con el ecosistema ComfyUI: sampler `euler`, scheduler `simple`, `ModelSamplingAuraFlow`, CFG 1.
- Generacion de contenido adulto (desnudez y sexo explicito) cuando el prompt lo solicita, segun declara el autor; el repositorio esta marcado como `not-for-all-audiences`.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking: es un modelo de generacion de imagen.

## Casos de uso

- Prototipado rapido de conceptos visuales: con 4 pasos y CFG 1 se obtienen borradores en segundos dentro de ComfyUI, utiles para explorar direcciones de arte antes de fijar una composicion.
- Ilustracion de retrato vertical: el ajuste probado de 896x1280 encaja en formatos de story, portada o poster, y el flujo estandar de ComfyUI permite encadenar upscalers y postproceso.
- Generacion por lotes en pipelines de ComfyUI: al cargar con `UNETLoader` y no requerir nodos extra, se puede automatizar mediante la API de ComfyUI o scripts de cola para producir variaciones masivas.
- Contenido editorial para adultos: el modelo genera desnudez y escenas explicitas bajo peticion, lo que lo hace util para ilustracion de ficcion adulta o proyectos de arte erotico con las salvaguardas legales correspondientes.
- Iteracion de prompts en produccion: la combinacion de 8 pasos con CFG 1 reduce el coste por imagen frente a muestreos de 20-50 pasos, lo que abarata la experimentacion con variaciones de prompt.
- Base para fine-tuning o fusiones posteriores: al ser Apache 2.0 y estar en safetensors, sirve como punto de partida para LoRAs o nuevas destilaciones manteniendo el layout int8 de ComfyUI.
- Demostraciones y entornos de prueba: su tamano de 5,4 GB y su carga con nodos estandar facilitan montar demos en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta ajustes de muestreo probados (8 pasos, `euler`, `simple`, CFG 1, shift 5, 896x1280) y la observacion cualitativa de que 4 pasos produce detalle algo mas suave.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero pesa 5,4 GB en int8, por lo que la carga del UNET requiere al menos ese orden de memoria, mas la del text encoder `qwen3.5_9b` y el VAE `flux2-vae`, que no se cuantifican en la informacion disponible.
- GPU recomendadas: no disponibles; por tamano, cabe previsiblemente en GPU consumer de gama alta con 16-24 GB, aunque el autor no lo confirma.
- Cabe en GPU consumer: probable por el tamano del fichero, sin confirmacion oficial.
- Opciones de despliegue: ComfyUI (flujo probado, con `UNETLoader`), y el frontend propio "uncomfy" de studio.no.dev. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un difusor de imagen en este formato.
- Latencia y throughput: no disponibles; solo se indica que 4 pasos es mas rapido que 8.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo se apoya en la familia MOSS-Image de OpenMOSS y en el ecosistema de ComfyUI, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- Contenido para adultos: el modelo genera desnudez y sexo explicito; el repositorio esta marcado `not-for-all-audiences` y su uso en productos publicos exige filtros y verificacion de edad.
- No es un producto oficial de OpenMOSS: el autor declara explicitamente que el equipo OpenMOSS no respalda este derivado; para soporte o garantias, la referencia son los repositorios originales.
- Dependencia de componentes externos: el text encoder (`qwen3.5_9b`, tipo CLIP `moss_image`) y el VAE (`flux2-vae`) deben descargarse de Comfy-Org/MOSS-Image; sin ellos el fichero no funciona.
- Formato unico: solo se publica el layout int8 tensorwise de ComfyUI; no hay variantes GGUF, fp16 ni otros formatos en este repositorio.
- Ajustes fijos: a CFG 1, Skip Layer Guidance y prompt negativo no tienen efecto, lo que limita el control fino sobre el resultado respecto a flujos con CFG clasico.
- Calidad en 4 pasos: el propio autor advierte de detalle mas suave en el modo borrador.
- Idiomas: no declarados; el comportamiento multilingue de los prompts no esta documentado.
- Riesgo de sesgos y alucinacion visual: no documentado en la informacion disponible; como todo difusor, puede reproducir sesgos del dataset original y generar contenido no solicitado.
- Licencia Apache 2.0: permite uso comercial, pero el aviso `NOTICE` del repositorio detalla los cambios respecto al original y debe conservarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nodevorg/studio-models-moss
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio Comfy-Org con text encoder y VAE: https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA de destilacion a 4 pasos: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Servicio del autor: https://studio.no.dev
