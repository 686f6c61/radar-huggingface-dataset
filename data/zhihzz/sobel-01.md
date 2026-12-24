# zhihzz/sobel-01

## Resumen

`zhihzz/sobel-01` es un adaptador LoRA de generación texto-imagen entrenado sobre Stable Diffusion XL Base 1.0 (`stabilityai/stable-diffusion-xl-base-1.0`) y publicado por el usuario `zhihzz` en Hugging Face. No es un modelo completo: se distribuye como pesos de ajuste fino de bajo rango (LoRA) que se cargan sobre el modelo base SDXL para especializarlo en un estilo o dominio concreto. El repo ocupa 1,3 GB y se publica bajo licencia CreativeML OpenRAIL-M.

La model card es la generada automáticamente por el script de entrenamiento de Diffusers: no documenta el dataset, el número de pasos, el rank del LoRA ni la tasa de aprendizaje, y deja secciones con marcadores `TODO` sin completar. Esto limita seriamente cualquier evaluación reproducible. Aun así, el modelo es relevante porque muestra el flujo estándar de ajuste fino de SDXL con LoRA (sin entrenar el text encoder) y sirve como ejemplo operativo de cómo empaquetar adaptadores ligeros que no requieren reentrenar el modelo base.

El autor activó LoRA solo en el UNet (`LoRA for the text encoder was enabled: False`) y usó el VAE de precisión fija `madebyollin/sdxl-vae-fp16-fix` durante el entrenamiento, lo que evita los problemas numéricos conocidos del VAE original de SDXL en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (modelo de difusion latente) |
| Parametros totales | No disponible (adaptador LoRA; el base SDXL tiene ~3,5 mil millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo texto-imagen; resolucion nativa 1024x1024 en SDXL) |
| Tipos de cuantizacion | No disponible en la card; al ser LoRA es compatible con cualquier cuantizacion del modelo base (fp16, fp8, GGUF, NF4) |
| Idiomas soportados | No disponibles (los prompts de SDXL se evaluan en ingles; la card no declara otros) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Pesos de Diffusers (adaptador LoRA); tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre el UNet de SDXL 1.0, un transformer de difusion con bloques de atencion cruzada condicionados por embeddings de texto provenientes de dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG en el modelo base). Al usar LoRA, se insertan matrices de bajo rango en las capas lineales del UNet y se congelan los pesos originales; esto reduce el coste de entrenamiento en varios ordenes de magnitud frente al fine-tuning completo. Según la card, LoRA en el text encoder no se habilitó, por lo que el adaptador solo modifica el UNet.

Los datos de entrenamiento no están documentados: la card indica literalmente que los pesos se ajustaron "on the None dataset", lo que sugiere que el script no recibió metadatos del dataset. No hay informacion sobre número de imagenes, resolucion, pasos de entrenamiento, rank del LoRA, alpha, learning rate ni si hubo regularizacion. Tampoco se documenta si se aplicó alguna tecnica de decodificacion especulativa, discretizacion o destilado (no aplican en un LoRA estándar de difusión). El VAE declarado (`madebyollin/sdxl-vae-fp16-fix`) es una eleccion técnica habitual para estabilidad numérica en fp16.

## Capacidades

- Generacion de imagenes condicionada por prompt de texto en el espacio latente de SDXL, con resolucion de trabajo tipica de 1024x1024.
- Especializacion de estilo o dominio mediante el adaptador LoRA (el efecto concreto no está descrito en la card).
- Compatibilidad con pipelines de Diffusers (`StableDiffusionXLPipeline`), incluido el batching y el control mediante `negative prompt` y `guidance scale`.
- Compatible con la composicion de multiples LoRAs sobre SDXL (via `load_lora_weights`) aunque no está verificado por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni variantes multimodales: es exclusivamente texto-a-imagen.
- Etiquetas think: no aplica.

## Casos de uso

- **Generacion de imagenes de dominio especifico**: el LoRA puede cargarse sobre SDXL para producir imagenes con el estilo aprendido sin modificar el modelo base, lo que abarata el despliegue (solo se distribuye el adaptador, no los 3,5 mil millones de parametros).
- **Prototipado rapido de estilo visual**: un estudio de diseno puede cargar el adaptador en un pipeline de Diffusers y variar el `guidance scale` y el seed para explorar acabados coherentes antes de producir assets finales.
- **Generacion de variaciones de producto**: si el LoRA ha aprendido un objeto concreto (no verificable sin la card), se pueden generar variaciones de fondo, iluminacion y angulo manteniendo la identidad visual.
- **Creacion de assets para videojuegos o ilustraciones**: la condicion de resolucion 1024x1024 de SDXL permite generar texturas y conceptos de nivel medio sin reentrenar.
- **Investigacion sobre fine-tuning eficiente**: el repo sirve como referencia practica de un flujo LoRA de Diffusers sobre SDXL con VAE fp16-fix, util para replicar protocolos.
- **Integracion en pipelines de generacion masiva**: al ser un adaptador ligero, puede combinarse con servicios como Replicate, modal o un servidor local con vLLM-diffusers/ComfyUI para generar lotes con un coste computacional menor que un modelo fine-tuneado completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card no incluye FID, CLIP score, alignment score ni comparativas cuantitativas frente a SDXL base u otros LoRAs.

## Requisitos de hardware

- **VRAM estimada en inferencia**: SDXL base en fp16 requiere aproximadamente 8-10 GB de VRAM para generar 1024x1024 en un solo paso; el adaptador LoRA anade unos pocos cientos de MB. Con cuantizacion NF4 o GGUF se puede bajar a ~6-7 GB.
- **GPU recomendadas**: RTX 4090 (24 GB) o RTX 3090 (24 GB) para generacion comoda a 1024x1024; A100 40/80 GB o H100 para lotes grandes; RTX 3060 (12 GB) o RTX 4070 (12 GB) funcionan en fp16 con `enable_model_cpu_offload`.
- **Consumer GPU**: sí cabe en GPUs de 8 GB si se usa `--fp16` con offload de atencion o cuantizacion, aunque la latencia empeora.
- **Opciones de despliegue**: Diffusers (Python), ComfyUI, Automatic1111/Forge (como LoRA extra), InvokeAI, replicate/modal para serverless. No usa llama.cpp por no ser un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la card; como referencia, SDXL 1.0 con LoRA en RTX 4090 a 1024x1024 y 25-30 pasos suele tardar 4-6 s por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhihzz/sobel-01` | LoRA sobre SDXL | Adaptador (base 3,5 MM) | 1024x1024 | CreativeML OpenRAIL-M | Hugging Face (0 descargas) |
| `stabilityai/stable-diffusion-xl-base-1.0` | Difusion completa | ~3,5 mil millones | 1024x1024 | CreativeML OpenRAIL-M | Hugging Face |
| `madebyollin/sdxl-vae-fp16-fix` | VAE auxiliar | No disponible | No aplica | OpenRAIL-M | Hugging Face |
| `stabilityai/stable-diffusion-3-medium` | Difusion completa (MMDiT) | ~2 mil millones | 1024x1024 | Stability Community License | Hugging Face |

La comparativa se limita a la familia SDXL porque no se han publicado comparativas cuantitativas del LoRA frente a otros adaptadores de la misma categoria.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta dataset, hiperparametros ni efectos esperados del LoRA; el usuario debe probar el adaptador empíricamente antes de confiar en resultados.
- Riesgo de alucinacion visual y de artefactos propios de SDXL: manos, texto en imagen, geometrias finas y composiciones complejas.
- Sesgos de SDXL base heredados (estereotipos de genero, raza y profesion, sesgo hacia estilos fotograficos occidentales); el LoRA puede amplificarlos.
- Idiomas: el base SDXL rinde mejor con prompts en ingles; la card no declara soporte multilingue.
- La licencia CreativeML OpenRAIL-M permite uso comercial pero impone restricciones de uso (prohibicion de contenido ilegal, CSAM, vigilancia masiva, etc.) y exige cumplir los terminos de uso de Stability AI; no es una licencia permisiva tipo MIT.
- Repo con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni soporte del autor.
- Los 1,3 GB del repo sugieren que puede contener también imagenes de ejemplo y pesos auxiliares; conviene inspeccionar el contenido antes de desplegar.
- No se especifica el rank del LoRA, lo que dificulta combinar el adaptador con otros LoRAs sin conflicto de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihzz/sobel-01
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE fp16-fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Documentacion Diffusers LoRA: https://huggingface.co/docs/diffusers/training/lora
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
