# RuSs0913/yui-kon-lora

## Resumen

Yui Kon LoRA es un adaptador LoRA de personaje para modelos de difusion de la familia SDXL, entrenado especificamente sobre el checkpoint base Illustrious XL v0.1. Reproduce el personaje de Yui Hirasawa (平沢唯) del anime K-ON!, y su proposito principal es cubrir un hueco concreto: la mayoria de LoRAs de personajes de K-ON! existentes son de la epoca de SD 1.5 (2022-2023) y no funcionan sobre checkpoints modernos de la familia SDXL. Este adaptador se entrena de forma nativa para el ecosistema Illustrious, NoobAI y Pony Diffusion V6 XL.

El modelo lo publica el usuario RuSs0913 en Hugging Face y se entrena con la herramienta AcademiaSD LoRAlab Trainer Studio. Se trata de un adaptador de bajo rango (rank 16, alpha 16) sobre un dataset muy pequeno de 34 imagenes curadas, con captions generadas por WD14 v2 en estilo danbooru y perdida enmascarada limitada al sujeto. El repositorio ocupa 0,1 GB y no registra descargas en el momento de la consulta.

No es un modelo de lenguaje ni un modelo de proposito general: es un artefacto de generacion de imagen orientado a personaje, con palabra de activacion `yui_k_on` y un rango de peso recomendado de 0,8 a 0,95. Su relevancia es practica para quien genere imagenes de anime con pipelines SDXL modernos y necesite consistencia de personaje sin recurrir a LoRAs antiguos incompatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre difusion latente SDXL; base Illustrious XL v0.1 |
| Parametros totales | no disponible (adaptador LoRA, rank 16 / alpha 16; no se declara numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en el repo, 0,1 GB) |
| Idiomas soportados | no disponible (los prompts se expresan en tags estilo danbooru, principalmente en ingles) |
| Licencia | other |
| Formato de pesos | no disponible de forma explicita; repositorio de 0,1 GB compatible con el ecosistema SDXL (presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo de difusion latente SDXL (Illustrious XL v0.1), que emplea un autoencoder latente y un UNet con bloques transformer para la denoising condicionada por texto. La LoRA inyecta matrices de bajo rango en las capas del UNet mediante rsLoRA, con rank 16 y alpha 16, lo que mantiene el adaptador ligero (0,1 GB) y compatible con checkpoints derivados de Illustrious, como Illustrious-XL v2.0, NoobAI-XL y Pony Diffusion V6 XL.

El entrenamiento se realizo con AcademiaSD LoRAlab Trainer Studio sobre 34 imagenes curadas de fanart, etiquetadas con WD14 v2 en estilo danbooru y a resolucion de 1024 px o superior. Se uso perdida enmascarada limitada al sujeto, learning rate 1e-4 con scheduler coseno, batch 1 con acumulacion de gradiente 4, y el mejor checkpoint se selecciono en el paso 1500 de 2400 (el sobreajuste comienza aproximadamente en el paso 1750). No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un adaptador de personaje.

## Capacidades

- Generacion de imagenes de Yui Hirasawa con consistencia de identidad mediante la palabra de activacion `yui_k_on`.
- Control de expresiones y de ojos abiertos o cerrados por prompt, sin sesgo fijado en el adaptador.
- Generalizacion a vistas de perfil y de espalda, segun las pruebas declaradas por el autor.
- Ausencia declarada de filtracion de rasgos hacia otros personajes no relacionados.
- Compatibilidad con checkpoints SDXL de la familia Illustrious, NoobAI y Pony Diffusion V6 XL.
- Combinacion con LoRAs de estilo, por ejemplo line-art de colores planos a peso 0,6 con la etiqueta `traditional media`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto; es exclusivamente un adaptador de imagen.

## Casos de uso

- Ilustracion de personaje para proyectos de fanart: usar `yui_k_on` con peso 0,85 sobre Illustrious XL para obtener retratos consistentes del personaje en distintas poses y expresiones.
- Generacion de hojas de personaje: combinar el adaptador con etiquetas de vista (`profile`, `from behind`) para producir referencias de perfil y espalda utiles en documentacion de personaje.
- Integracion en pipelines de generacion por lotes: al ser un adaptador ligero de 0,1 GB, se puede cargar y descargar en memoria entre generaciones en un servidor con SDXL, sin reentrenar el modelo base.
- Prototipado de escenas de anime: combinar con LoRAs de estilo para mantener una estetica coherente en una serie de imagenes, ajustando el peso del adaptador de personaje entre 0,8 y 0,95.
- Investigacion sobre entrenamiento de LoRAs de personaje: el repositorio documenta dataset, hiperparametros y punto de sobreajuste, lo que sirve como referencia reproducible para experimentos con datasets pequenos.
- Creacion de contenido para comunidades de K-ON!: generar ilustraciones del personaje sobre checkpoints modernos donde los LoRAs antiguos de SD 1.5 no funcionan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo declara verificaciones cualitativas: similitud facial, control de ojos abiertos y cerrados, generalizacion a perfil y espalda, y ausencia de filtracion de rasgos hacia otros personajes.

## Requisitos de hardware

- VRAM estimada para inferencia: la del checkpoint base SDXL (Illustrious XL), tipicamente 8-12 GB en fp16 con optimizaciones; el adaptador anade solo 0,1 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para generacion por lotes; tarjetas de 8 GB pueden ejecutar SDXL con atencion eficiente y offloading.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con las optimizaciones habituales de SDXL.
- Opciones de despliegue: ComfyUI, Automatic1111/Forge, diffusers con el cargador de LoRA de PEFT, o cualquier runtime compatible con SDXL.
- Latencia y throughput: no disponibles; dependen del checkpoint base, la GPU y los pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yui Kon LoRA (este) | Illustrious XL v0.1 | LoRA de personaje, rank 16 | 34 imagenes | other | Hugging Face, 0 descargas |
| LoRAs de K-ON! de la era SD 1.5 | SD 1.5 | LoRA de personaje | no disponible | variable | ampliamente distribuidas, incompatibles con SDXL |
| LoRAs de personaje en NoobAI-XL | NoobAI-XL | LoRA de personaje | no disponible | variable | ecosistema SDXL, compatibles por familia |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (34 imagenes): riesgo alto de sobreajuste y de memorizacion de las imagenes de entrenamiento; el autor situa el inicio del sobreajuste en el paso 1750.
- Sesgo de composicion hacia primeros planos por la composicion del dataset; para planos amplios hay que forzar etiquetas como `full body` o `standing`.
- Entrenado con fanart recopilado para estudio personal; el autor advierte de tratar las salidas en consecuencia y la licencia es "other", sin aclarar condiciones de uso comercial.
- Riesgo de reproduccion de estilos o rasgos de los artistas originales del fanart de entrenamiento.
- No hay validacion independiente de las capacidades declaradas por el autor.
- Dependencia estricta del ecosistema SDXL/Illustrious; no funciona sobre SD 1.5 ni sobre modelos de difusion de otra familia.
- Modelo sin descargas ni comunidad en el momento de la consulta, lo que reduce la fiabilidad de las garantias declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/RuSs0913/yui-kon-lora
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Herramienta de entrenamiento: https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio
