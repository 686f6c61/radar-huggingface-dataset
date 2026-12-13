# ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-SDXL-ConvRot-INT8

## Resumen

HSWQ (Hybrid-Sensitivity-Weighted Quantization) es una colección de checkpoints de SDXL cuantizados en INT8 mediante una técnica de cuantización híbrida inversa basada en la sensibilidad por capa. La publica el usuario ussoewwin en Hugging Face y no entrena modelos nuevos: parte de checkpoints SDXL ya existentes (RealVisXL, WAI, Illustrious, Pony, animemix, etc.) y los reempaqueta para el runtime Nunchaku. El problema que aborda es el consumo de VRAM en la generación de imágenes con SDXL, que en FP16 ronda los 6-7 GB solo para el UNet.

La innovación es el criterio de selección de capas: en lugar de convertir uniformemente todas las capas a INT8 (lo que degrada la calidad), mide el impacto en la trayectoria de activaciones de cada capa y convierte únicamente las K capas de menor impacto a ConvRot INT8, manteniendo el resto en FP16 con corrección de sesgo activada. El resultado son ficheros con sufijo `re<K>` donde K varía entre 550 y 720 según el modelo base.

Es relevante para quien despliega SDXL en GPUs con VRAM ajustada y quiere conservar fidelidad visual: permite elegir el punto de compromiso entre ahorro de memoria y calidad. La colección incluye 20 variantes, cubriendo estilos fotorrealistas, anime e ilustración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion SDXL (transformer convolucional, base SDXL) |
| Parametros totales | no disponible (heredados del checkpoint SDXL base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin contexto de texto autoregresivo) |
| Tipos de cuantizacion | ConvRot INT8 selectivo por capa (capas de bajo impacto) + FP16 en el resto, correccion de sesgo activada |
| Idiomas soportados | no disponible (prompts en ingles por convencion de los modelos base) |
| Licencia | other (varia por checkpoint: Fair AI Public License 1.0-SD, CreativeML Open RAIL++-M, terminos de Civitai) |
| Formato de pesos | safetensors (compatible con runtime Nunchaku) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de un proceso de cuantizacion post-entrenamiento aplicado sobre checkpoints SDXL de terceros. SDXL usa una arquitectura de difusion latente con un UNet que combina bloques convolucionales y de atencion, mas un VAE y dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG). HSWQ no modifica la topologia: sustituye pesos del UNet por versiones ConvRot INT8 en un subconjunto de capas.

El metodo mide el "trajectory impact" de cada capa, es decir, la influencia de esa capa en la propagacion de activaciones a lo largo del paso de difusion. Con esa metrica ordena las capas por sensibilidad y convierte solo las K menos sensibles (`re550` a `re720` en los ficheros publicados). El resto permanece en FP16, y se aplica correccion de sesgo (`1on`) para compensar el error de cuantizacion. La implementacion se apoya en el trabajo SVDQ del equipo Nunchaku. No se documentan datos de entrenamiento, tokens ni fases de RLHF/DPO porque no hay reentrenamiento.

## Capacidades

- Generacion de imagenes text-to-image a resoluciones SDXL (1024x1024 y variantes).
- Estilos especializados segun el checkpoint base: fotorrealismo (RealVisXL, epiCRealism), anime e ilustracion (Illustrious, Noobai, animemix, WAI-ANI), realismo CN (WAI-REAL_CN).
- Compatibilidad con ControlNet y pipelines de ComfyUI (segun los tags de la model card).
- Ejecucion en runtime Nunchaku con pesos cuantizados INT8.
- Integracion con VAE "baked" en varias variantes (RealVisXL V4/V5).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Despliegue de SDXL en GPUs de 8-12 GB: al convertir solo las capas de bajo impacto, se reduce el peso del UNet manteniendo calidad, lo que permite generar a 1024x1024 en tarjetas consumer donde el FP16 completo no cabe con comodidad.
- Servicios de generacion de imagenes por API con muchas peticiones concurrentes: el menor uso de VRAM por instancia permite mayor batching o mas workers por GPU.
- Pipelines de ComfyUI para produccion artistica: los checkpoints se cargan directamente con los nodos Nunchaku y se combinan con ControlNet para control de pose y composicion.
- Generacion de retratos y fotografia sintetica: las variantes RealVisXL y epiCRealism estan afinadas para realismo y se usan en catalogos de producto o avatares.
- Ilustracion y contenido anime: las variantes Illustrious, Noobai y animemix cubren produccion de arte estilo anime con prompts de personaje.
- Prototipado rapido en estaciones de trabajo modestas: permite evaluar varios estilos SDXL sin descargar los pesos FP16 completos ni reservar grandes cantidades de VRAM.
- Investigacion sobre cuantizacion: sirve como referencia practica para comparar calidad FP16 frente a INT8 selectivo con distintos valores de K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas FID, CLIP score, SSIM ni comparativas cuantitativas entre los niveles `re<K>` y el modelo FP16 original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el diseno (solo K capas en INT8, resto FP16) el ahorro es parcial respecto al checkpoint FP16 de SDXL, que ronda 6-7 GB para el UNet.
- GPU recomendadas: no especificadas en la model card; por la naturaleza de SDXL, tarjetas con 8 GB o mas son el objetivo razonable, aunque no se confirma.
- Cabe en GPU consumer: si, segun el planteamiento del autor (gestion estricta de VRAM), aunque sin cifras concretas.
- Opciones de despliegue: runtime Nunchaku (libreria `nunchaku`), ComfyUI con nodos Nunchaku. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSWQ (esta coleccion) | SDXL cuantizado selectivo | ConvRot INT8 por capas + FP16 | 1024x1024 (SDXL) | other (varia por base) | Hugging Face, 20 variantes |
| nunchaku-tech/nunchaku-sdxl | SDXL cuantizado SVDQ | SVDQ (INT4/FP4) | 1024x1024 (SDXL) | segun checkpoint base | Hugging Face |
| SDXL original (Stability AI) | SDXL FP16 | ninguna | 1024x1024 | CreativeML Open RAIL++-M | Hugging Face |
| Checkpoints base de Civitai (RealVisXL, WAI, etc.) | SDXL FP16 afinado | ninguna | 1024x1024 | CreativeML / Fair AI | Civitai |

La diferencia clave frente a nunchaku-sdxl es el esquema de cuantizacion: SVDQ frente a ConvRot INT8 selectivo por sensibilidad. Frente a los checkpoints FP16 originales, HSWQ ofrece menor huella de VRAM a costa de una perdida de calidad no cuantificada en la documentacion.

## Limitaciones y advertencias

- No es un modelo entrenado: la calidad final depende enteramente del checkpoint base; HSWQ solo introduce error de cuantizacion.
- No se publican metricas de degradacion respecto a FP16, por lo que el impacto real de cada nivel `re<K>` es desconocido sin evaluacion propia.
- Licencias heterogeneas: algunos checkpoints usan Fair AI Public License 1.0-SD, otros CreativeML Open RAIL++-M y varios anaden terminos de Civitai (credito requerido, prohibicion de derivados). El uso comercial exige revisar la licencia de cada fichero.
- Varios modelos base prohiben derivados (`allowDerivatives: false`), lo que puede afectar a la redistribucion de los pesos cuantizados.
- Dependencia del runtime Nunchaku: no son ficheros utilizables en diffusers estandar sin conversion.
- Riesgo de sesgos y alucinacion visual inherente a los checkpoints SDXL de origen (sesgos de representacion, artefactos en manos y texto).
- Prompts en ingles por convencion; no se documenta soporte multilingue.
- Repositorio de gran tamano (250,5 GB) por acumular 20 checkpoints; la descarga selectiva es imprescindible.
- Fecha de creacion indicada como 2026-07-21, posterior a la actualizacion; conviene verificar metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization-SDXL-ConvRot-INT8
- Repositorio del proyecto (icono referenciado): https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization
- Nunchaku SDXL (modelos originales): https://huggingface.co/nunchaku-tech/nunchaku-sdxl
- Modelos base en Civitai: enlaces individuales listados en la model card (JANKU, animemix, blue_pencil-XL, epiCRealism XL, koronemix, Nova Anime XL, Nova Asian XL, One obsession, Prefect illustrious XL, RealVisXL V3/V5, Unholy Desire Mix, UwazumiMix_ILL, WAI-ANI-PONYXL, WAI-illustrious-SDXL, WAI-REAL_CN, WAI-REALISM-Illustrious)
- Paper o blog tecnico de HSWQ: no disponible
