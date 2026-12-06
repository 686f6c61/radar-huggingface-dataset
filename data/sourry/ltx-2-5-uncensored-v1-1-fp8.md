# Sourry/LTX-2.5-uncensored-v1.1-FP8

## Resumen

LTX-2.5-uncensored-v1.1-FP8 es una compilacion pre-fusionada del modelo de generacion de video LTX Video-2.5 de Lightricks, publicada por el usuario Sourry (con espejo en ChrisColeTech). Se distribuye como un checkpoint FP8 escalado con pesos en formato GGUF y un text encoder Gemma4 12B en int8 con las proyecciones de LTX ya integradas, de modo que no requiere ficheros adicionales para funcionar. El modelo incorpora cinco fine-tunes fusionados directamente en los pesos: el LoRA Eros10 NSFW (a fuerza 0.7), el LoRA destilado DMD (a 1.0), el IC-LoRA oficial de LTXV (0.7), el IC-LoRA Detailer (0.45) y un adaptador Img2Vid (0.45).

El objetivo declarado del autor es ofrecer generacion de video turbo (4 pasos, 8 para mejor calidad) con contenido sin censura y control multimodal: texto a video, imagen a video, video a video, audio a video y variantes con audio (FL2VA, T2VA, I2VA, REF2VA). La fusion de los LoRA evita al usuario tener que encadenar adaptadores manualmente en ComfyUI, y la cuantizacion FP8 busca reducir el coste de inferencia manteniendo precision aceptable.

El modelo parte de LTX-2.5 (arquitectura de difusion para video de Lightricks) y hereda el pipeline text-to-video. El checkpoint reporta 21.004.025.600 parametros reales en safetensors y un repositorio de 166,9 GB, aunque la mayor parte de ese peso corresponde a los pesos en precision alta y a las variantes GGUF. La licencia figura como "unknown" y la model card incluye la etiqueta not-for-all-audiences por su contenido explicito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de video (base Lightricks/LTX-2.5), con text encoder Gemma4 12B integrado |
| Parametros totales | 21.004.025.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 escalado (checkpoint principal) y GGUF (variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | unknown |
| Formato de pesos | safetensors (FP8 escalado) y GGUF |
| Text encoder | Gemma4 12B sin censura, int8, con proyecciones LTX integradas |
| Fine-tunes fusionados | Eros10 NSFW (0.7), DMD distilled (1.0), IC-LoRA LTXV (0.7), IC-LoRA Detailer (0.45), Img2Vid LoRA (0.45) |
| Pasos de inferencia | 4 (rapido) / 8 (mejor calidad) |
| Modos | txt2video, img2video, video2video, audio2video, FL2VA, T2VA, I2VA, REF2VA |
| Tamano del repo | 166,9 GB |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusion para video derivado de Lightricks/LTX-2.5, no un transformer autoregresivo de texto. Sobre esa base se han fusionado cinco adaptadores: un LoRA de estilismo NSFW (Eros10), un LoRA destilado DMD que reduce el numero de pasos de muestreo necesarios (de ahi el modo turbo a 4 pasos) y mejora la preservacion facial en image-to-video y el seguimiento de instrucciones, el IC-LoRA oficial de LTXV para adherencia a imagenes de referencia, el IC-LoRA Detailer para control video-a-video sobre las salidas de texto e imagen, y un adaptador Img2Vid especifico para coherencia en image-to-video.

El text encoder es un Gemma4 12B sin censura, cuantizado a int8, con las proyecciones de LTX ya horneadas en los pesos, lo que elimina la necesidad de cargar un encoder separado. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible. La innovacion practica principal es la fusion de todos los adaptadores en un unico checkpoint FP8/GGUF para simplificar el despliegue en ComfyUI.

## Capacidades

- Generacion de video a partir de texto (txt2video) con soporte de multiples planos y movimientos de camara descritos en el prompt.
- Generacion de video a partir de imagen (img2video) con mejor preservacion facial gracias al LoRA DMD.
- Video a video (video2video) mediante el IC-LoRA Detailer, que permite aplicar control sobre una secuencia existente.
- Audio a video (audio2video) y variantes con audio integrado (FL2VA, T2VA, I2VA, REF2VA).
- Generacion de voz y sonido sincronizados: el modelo acepta descripciones de habla y efectos en el prompt y produce audio asociado.
- Control fino mediante plantilla de prompt con etiquetas [VISUAL], [SPEECH] y [SOUNDS] para separar lo que se ve, lo que se dice y lo que se oye.
- Soporte de multi-shot: el prompt puede describir cortes entre planos (por ejemplo, "start off front view close-up, then cut to a rear wide-view").
- Modo turbo a 4 pasos de muestreo (8 para maxima calidad).
- Contenido sin censura (NSFW) por diseno, con la etiqueta not-for-all-audiences.

## Casos de uso

- Prototipado rapido de anuncios: con 4 pasos de muestreo y el LoRA DMD fusionado, un equipo de marketing puede generar variantes de un spot de pocos segundos en minutos y descartar las malas antes de una produccion real.
- Generacion de video con locucion integrada: usando la plantilla [SPEECH] y [SOUNDS], el modelo produce clips con dialogo y efectos, util para demos de producto o contenido para redes sin pipeline de audio separado.
- Previsualizacion de storyboards: un guionista puede convertir una imagen clave (img2video) en una secuencia animada con movimiento de camara descrito, acelerando la validacion de escenas antes del rodaje.
- Control video-a-video para postproduccion: el IC-LoRA Detailer permite reestilizar o corregir una secuencia existente manteniendo la estructura, util para efectos de bajo coste.
- Creacion de contenido para adultos: el fine-tune Eros10 y la ausencia de censura hacen el modelo adecuado para plataformas NSFW que necesitan generar clips explicitos con coherencia temporal.
- Iteracion de audio a video: dada una pista de audio, el modo audio2video genera video sincronizado, aplicable a visualizaciones musicales o doblaje de clips.
- Experimentacion en investigacion de difusion: al estar en FP8 y GGUF, sirve para probar tecnicas de cuantizacion y destilacion en modelos de video sobre hardware de gama alta consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 21.000 millones de parametros y pesos FP8, el checkpoint principal ronda los 21 GB en memoria solo para los pesos del modelo de difusion, mas el text encoder Gemma4 12B en int8 (unos 12 GB adicionales), por lo que se recomienda un minimo de 40-48 GB de VRAM para el pipeline completo.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para el pipeline completo sin offload. En consumer, una RTX 4090 (24 GB) o RTX 5090 requerira offload a RAM del text encoder o del VAE.
- Cabe en consumer GPU: parcialmente; las variantes GGUF cuantizadas a Q4/Q5 pueden reducir el peso del modelo de difusion, pero el text encoder de 12B sigue siendo el cuello de botella.
- Opciones de despliegue: ComfyUI (flujo nativo segun la model card), llama.cpp/GGUF para las variantes cuantizadas, y potencialmente vLLM o TGI no estan documentados para este pipeline de video.
- Latencia y throughput: no disponibles. La model card solo indica que 4 pasos producen resultados aceptables y 8 pasos los mejores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Modos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-uncensored-v1.1-FP8 | 21,0 B | no disponible | txt2video, img2video, video2video, audio2video | unknown | Hugging Face (Sourry) |
| Lightricks/LTX-2.5 (base) | no disponible | no disponible | txt2video, img2video | licencia de Lightricks (no verificada) | Hugging Face (Lightricks) |
| TenStrip/LTX2.3-10Eros | no disponible | no disponible | txt2video, img2video | no disponible | Hugging Face (TenStrip) |
| TenStrip/LTX2.3_DMD_Lora | no disponible | no disponible | adaptador LoRA | no disponible | Hugging Face (TenStrip) |

La comparativa con modelos de la competencia (Sora, Veo, Kling, Wan) no esta disponible en la informacion proporcionada; solo se pueden contrastar las variantes de la propia familia LTX.

## Limitaciones y advertencias

- Contenido explicito: la model card lleva la etiqueta not-for-all-audiences y el fine-tune Eros10 esta disenado para generar NSFW; no es apto para entornos corporativos sin filtrado.
- Licencia "unknown": no hay terminos claros de uso comercial. Al derivar de Lightricks/LTX-2.5, la licencia original del modelo base puede imponer restricciones adicionales que no se detallan.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible en pantalla y fisicas inconsistentes, especialmente en clips largos o con muchos planos.
- El text encoder es una version "uncensored" de Gemma4 12B: puede producir contenido no filtrado en las descripciones y no se documenta su procedencia ni los datos de entrenamiento.
- Idiomas: no se especifican los idiomas soportados; la model card solo ofrece ejemplos en ingles.
- Dependencia de ComfyUI: la model card asume un flujo de ComfyUI y no documenta integracion con otras herramientas.
- Repositorio de 166,9 GB: el despliegue requiere almacenamiento considerable y la descarga completa incluye todas las variantes.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Fecha de creacion futura (2026-12-05) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sourry/LTX-2.5-uncensored-v1.1-FP8
- Espejo del autor: https://huggingface.co/ChrisColeTech/LTX-2.5-uncensored-v1.1-FP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Fine-tune Eros10: https://huggingface.co/TenStrip/LTX2.3-10Eros
- LoRA DMD: https://huggingface.co/TenStrip/LTX2.3_DMD_Lora
