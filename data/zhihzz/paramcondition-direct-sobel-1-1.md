# zhihzz/paramcondition-direct-sobel-1-1

## Resumen

`zhihzz/paramcondition-direct-sobel-1-1` es un adaptador LoRA de texto a imagen para Stable Diffusion XL base 1.0, publicado por el usuario `zhihzz` y entrenado mediante un script de `diffusers`. El repositorio ocupa 3,8 GB e incluye los pesos del adaptador más ocho imágenes de ejemplo (`image_0.png` a `image_7.png`); la model card está generada automáticamente y conserva secciones sin completar ("How to use", "Limitations and bias", "Training details"), lo que indica un experimento de ajuste fino todavía sin documentar.

El modelo no parte de cero: hereda toda la arquitectura del UNet latente de SDXL y aplica un LoRA únicamente sobre ese componente (el LoRA del codificador de texto está desactivado: `LoRA for the text encoder was enabled: False`). Durante el entrenamiento se empleó el VAE `madebyollin/sdxl-vae-fp16-fix`, una variante de precisión media pensada para evitar artefactos numéricos en fp16.

Su relevancia es limitada: tiene 0 descargas y 0 likes, no publica el dataset ("fine-tuned on the None dataset") y la licencia CreativeML OpenRAIL-M impone restricciones de uso. Es un artefacto útil únicamente como referencia experimental de un pipeline `diffusers-training` con LoRA y condicionamiento de parámetros, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (Stable Diffusion XL base 1.0: UNet con atencion cruzada, dual text encoder CLIP ViT-L y OpenCLIP ViT-bigG, VAE) mas adaptador LoRA sobre el UNet |
| Parametros totales | No disponible el recuento exacto; el repositorio ocupa 3,8 GB e incluye el adaptador y ocho imagenes de ejemplo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el prompt se procesa con los encoders de texto de SDXL (77 tokens por chunk en la configuracion estandar) |
| Tipos de cuantizacion | No disponible en la documentacion; el ecosistema `diffusers` permite fp16, bf16 y fp32, y GGUF/onnx mediante herramientas de terceros |
| Idiomas soportados | No disponible (SDXL base soporta prompts mayoritariamente en ingles; el adaptador no declara idiomas) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Pesos de `diffusers` (safetensors), tag `lora` |
| Modelo base | stabilityai/stable-diffusion-xl-base-1.0 |
| VAE de entrenamiento | madebyollin/sdxl-vae-fp16-fix |
| LoRA en text encoder | No (desactivado) |

## Arquitectura y entrenamiento

El adaptador se acopla al UNet de SDXL, un difusor de ruido condicionado por embedding de texto y por condicionamiento de tamaño y recorte, entrenado para predecir ruido en el espacio latente. El nombre del repositorio (`paramcondition-direct-sobel`) sugiere un condicionamiento por parametros con una-componente "direct" y un filtro Sobel, pero la model card no detalla ni la perdida ni el esquema de condicionamiento, de modo que esos detalles no estan disponibles. El LoRA solo afecta al UNet: el codificador de texto permanece congelado en su configuracion original de SDXL.

No se documenta el numero de pasos, el learning rate, el rango del adaptador ni el conjunto de datos: la propia model card indica que el ajuste se hizo sobre el dataset "None", es decir, sin dataset identificado. Tampoco se menciona RLHF, DPO ni preferencias humanas (no aplica en difusion de este tipo). El unico detalle tecnico relevante es el uso del VAE `madebyollin/sdxl-vae-fp16-fix` para entrenamiento estable en fp16.

## Capacidades

- Generacion de imagenes texto a imagen a partir de prompts en lenguaje natural, heredada de SDXL base 1.0.
- Aplicacion de un adaptador LoRA sobre el UNet que modula la generacion segun el condicionamiento con el que fue entrenado.
- Compatible con el pipeline `StableDiffusionXLPipeline` de `diffusers`, cargando el LoRA con `load_lora_weights`.
- Resoluciones de SDXL base (1024x1024 nativo) y relaciones de aspecto derivadas de la configuracion estandar.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo puramente generativo de imagenes.
- No se documenta ningun modo especial (ningun "thinking mode" ni funcionalidad adicional).

## Casos de uso

- Prototipado de un pipeline de ajuste fino con LoRA en `diffusers`: sirve como referencia reproducible de como se estructura un repositorio de adaptador SDXL con este script de entrenamiento (configuracion, carpeta de imagenes de ejemplo, VAE fp16).
- Investigacion sobre condicionamiento por parametros en difusion: el nombre del repositorio apunta a experimentos de condicionamiento tipo Sobel; puede usarse como punto de partida para comparar variantes del mismo esquema.
- Generacion de imagenes con carga de adaptadores en memoria: al ser un LoRA sobre SDXL, permite cambiar de estilo o comportamiento sin recargar los 6,9 GB del modelo base, util en entornos con VRAM ajustada.
- Evaluacion comparativa de adaptadores: con 8 imagenes de ejemplo publicadas en el repo, se puede inspeccionar cualitativamente el efecto del LoRA frente al modelo base antes de integrarlo en otro flujo.
- Integracion en pruebas de regresion visual: el pipeline `text-to-image` con `diffusers` permite fijar semillas y comprobar que una actualizacion del adaptador no rompe la generacion.
- Docencia y formacion interna sobre `diffusers-training`: el repositorio muestra la estructura minima de un adaptador LoRA, aunque la model card este incompleta, lo que obliga a revisar la configuracion del script antes de reutilizarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, comparaciones con SDXL base u otros LoRA) ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: con SDXL base en fp16 se necesita del orden de 8-10 GB en 1024x1024 con `enable_model_cpu_offload`; con el LoRA cargado el incremento de memoria es de unos cientos de MB, pero no se ha medido para este adaptador concreto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para lotes grandes y resoluciones altas; RTX 4090 (24 GB) ejecuta SDXL fp16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y con cuantizacion/offload en RTX 3090 (24 GB) o RTX 4080 (16 GB); en GPUs de 8-12 GB es necesario usar offload a CPU o variantes cuantizadas (fp16/GGUF) del modelo base, no incluidas en este repositorio.
- Opciones de despliegue: `diffusers` en Python (ruta principal, segun los tags), `stable-diffusion-webui`/ComfyUI mediante el cargador LoRA, y por conversión del modelo base a ONNX o TensorRT. No se documenta soporte para vLLM, TGI ni llama.cpp, que no aplican a difusion.
- Latencia y throughput: no disponibles; la model card no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Basado en | Licencia | Distribucion | Rendimiento publicado |
|---|---|---|---|---|---|
| zhihzz/paramcondition-direct-sobel-1-1 | LoRA de texto a imagen | stabilityai/stable-diffusion-xl-base-1.0 | CreativeML OpenRAIL-M | Repo individual, 0 descargas | No disponible |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo completo | Arquitectura SDXL original | CreativeML OpenRAIL-M | Modelo oficial, muy usado | No disponible en la informacion facilitada |
| adaptadores LoRA oficiales de SDXL (por ejemplo, `stabilityai/stable-diffusion-xl-base-1.0` con LoRA de estilo de la comunidad) | LoRA de texto a imagen | SDXL base 1.0 | Habitualmente CreativeML OpenRAIL-M | Repositorios comunitarios | No disponible |

La comparacion con otros adaptadores de la comunidad no puede hacerse con numeros porque no hay benchmarks publicados; la diferencia observable es que este repositorio no documenta dataset, configuracion de entrenamiento ni uso, y no tiene comunidad asociada.

## Limitaciones y advertencias

- Dataset no declarado ("None dataset"): se desconoce con que imagenes se entreno, por lo que no se pueden evaluar sesgos ni sobreajuste.
- Riesgo de alucinacion visual y artefactos propio de SDXL: anatomias incorrectas, texto ilegible y composiciones incoherentes en prompts ambiguos.
- Model card incompleta: las secciones de uso, limitaciones y entrenamiento tienen marcadores de plantilla sin rellenar; el snippet de uso es un "TODO".
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial, pero impone restricciones de uso en el espacio de despliegue y obliga a propagar las condiciones; verificar la licencia del modelo base y de las imagenes de entrenamiento.
- LoRA del codificador de texto desactivado: el adaptador solo afecta al UNet, por lo que cualquier comportamiento aprendido que dependa de embeddings de texto propios no se reproducira.
- Repositorio de 3,8 GB para un adaptador LoRA: conviene revisar que archivos contiene antes de descargarlo si solo se quiere el adaptador final.
- Sin versionado ni registro de revistas: fecha de creacion 2026-12-26 y actualizacion 2026-12-27, lo que indica un experimento reciente y no validado.
- Uso de `madebyollin/sdxl-vae-fp16-fix`: si se ejecuta con otro VAE (por ejemplo el original de SDXL) el resultado puede diferir del obtenido en entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso por terceros ni de que el adaptador funcione como esperaba el autor.
- Idiomas no soportados declarados: los prompts en castellano pueden rendir peor que en ingles, ya que SDXL esta mayoritariamente entrenado en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhihzz/paramcondition-direct-sobel-1-1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE utilizado en entrenamiento: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Libreria de inferencia: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
