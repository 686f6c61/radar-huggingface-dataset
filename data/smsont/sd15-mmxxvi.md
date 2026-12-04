# smsont/sd15-MMXXVI

## Resumen

sd15-MMXXVI es un ajuste fino completo (full fine-tune) del U-Net de Stable Diffusion 1.5, publicado por el usuario smsont en Hugging Face. Se trata de un modelo de texto a imagen derivado del checkpoint `analogMadness_v60.safetensors` de digiplay/AnalogMadness-realistic-model-v6, orientado a la generacion de retratos fotorrealistas de un unico sujeto. El autor lo entreno con el script `fine_tune.py` de kohya sobre una instancia de Google Colab con GPU T4.

El modelo no introduce arquitectura nueva: mantiene la del transformer U-Net de SD 1.5 con un VAE y un text encoder CLIP congelado durante el entrenamiento. Su interes es acotado: es un experimento de ajuste de estilo sobre un dataset pequeno (389 imagenes) que busca integrar el perfil visual "photoreal_subject" directamente en los pesos, sin necesidad de palabra de activacion en el prompt.

Por su naturaleza (fine-tune de SD 1.5 con 0 descargas y 0 likes en el momento de la consulta), debe considerarse un checkpoint de nicho, no un modelo listo para produccion. Es relevante como ejemplo de pipeline de ajuste fino completo de bajo coste y como base para experimentar con generacion de retratos en resolucion 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer U-Net de Stable Diffusion 1.5 (difusion latente) con VAE y text encoder CLIP |
| Parametros totales | no disponible (heredados de SD 1.5; el repo ocupa 2,1 GB en fp16) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; limite de tokens del text encoder CLIP de SD 1.5 (77 tokens) |
| Tipos de cuantizacion | pesos guardados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el prompting de SD 1.5 es predominantemente en ingles) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (checkpoint completo, no LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del U-Net de Stable Diffusion 1.5, no un LoRA ni un adaptador. El text encoder permanecio congelado durante todo el entrenamiento, de modo que los cambios se concentran en los pesos del U-Net. El entrenamiento se realizo con `fine_tune.py` de kohya sobre 389 imagenes, durante 8 epocas (aproximadamente 784 pasos de optimizador), con un learning rate de 3e-06 para el U-Net, resolucion 512 con bucketing entre 256 y 768, batch de 1 con acumulacion de gradientes de 4, optimizador AdamW8bit con schedule coseno, 39 pasos de warmup y min-SNR gamma 5. Se uso precision mixta fp16 y los pesos se guardaron en fp16.

No se documenta el numero de tokens de entrenamiento (en difusion no aplica del mismo modo), la composicion del dataset ni si hubo etapas de RLHF o DPO, algo que no es habitual en este tipo de ajustes. La innovacion tecnica es minima: se limita al uso de min-SNR weighting y bucketing de resolucion, tecnicas estandar en el ecosistema kohya. El resultado es un checkpoint de 2,1 GB que incorpora el estilo "photoreal_subject" en los pesos, sin trigger word.

## Capacidades

- Generacion de imagenes de texto a imagen (text-to-image) a resolucion nativa de 512, con bucketing de entrenamiento entre 256 y 768.
- Retratos fotorrealistas de un unico sujeto, el perfil de estilo declarado por el autor.
- Estilo integrado en los pesos: no requiere palabra de activacion en el prompt.
- Compatible con el ecosistema diffusers mediante `StableDiffusionPipeline.from_single_file`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el text encoder CLIP de SD 1.5 esta orientado al ingles.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de texto a imagen.

## Casos de uso

- Generacion de retratos para prototipado: el modelo produce retratos fotorrealistas de un unico sujeto a 512 px, adecuado para maquetas y pruebas de concepto visuales antes de invertir en modelos de mayor resolucion.
- Experimentacion con ajuste fino de bajo coste: sirve como referencia reproducible de un pipeline kohya completo (389 imagenes, 8 epocas, T4) para quienes quieran replicar el proceso con su propio dataset.
- Base para nuevos fine-tunes: al ser un checkpoint completo y no un LoRA, puede usarse como punto de partida para posteriores ajustes de estilo o de sujeto con kohya.
- Generacion de avatares o imagenes de perfil: con prompts descriptivos y sin trigger word, encaja en flujos que necesitan retratos consistentes de un mismo tipo de sujeto.
- Pruebas de integracion con diffusers: util para validar pipelines de inferencia (`from_single_file`, fp16, VAE en fp32) en entornos de desarrollo antes de pasar a modelos mayores.
- Investigacion sobre estilos integrados en pesos: permite estudiar como un fine-tune completo sobre un dataset pequeno modifica el comportamiento del U-Net frente al checkpoint base AnalogMadness v6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, un checkpoint de SD 1.5 de 2,1 GB requiere del orden de 4-6 GB de VRAM para generar a 512 px con batch 1; el autor entreno en una T4 de Colab (16 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el autor uso una NVIDIA T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, 4060, 4070 o superiores con 8 GB o mas; en GPUs con menos VRAM puede requerir atencion optimizada o `enable_model_cpu_offload`.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline.from_single_file`), Automatic1111/Forge, ComfyUI y otras interfaces compatibles con checkpoints de SD 1.5 en safetensors.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd15-MMXXVI (este) | no disponible (SD 1.5) | 512 px nativo | sin benchmarks publicados | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| digiplay/AnalogMadness-realistic-model-v6 (base) | no disponible (SD 1.5) | 512 px nativo | sin benchmarks publicados en la informacion disponible | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion 1.5 original | no disponible | 512 px nativo | benchmarks publicados en su model card original (no incluidos aqui) | CreativeML OpenRAIL-M | Hugging Face |

La comparativa se limita a los modelos de la misma familia (SD 1.5) porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (389 imagenes) y solo 8 epocas: riesgo alto de sobreajuste al sujeto y de perdida de diversidad frente al checkpoint base.
- Resolucion nativa de 512 px: los retratos a resoluciones mayores requeriran upscaling externo, con posible perdida de detalle.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a AnalogMadness v6 ni frente a SD 1.5.
- Riesgo de alucinacion visual y de artefactos propios de SD 1.5, especialmente en manos, texto y composiciones complejas.
- Sesgos conocidos de SD 1.5: el dataset original presenta sesgos demograficos y culturales que el fine-tune no corrige y puede amplificar al estar centrado en un unico sujeto.
- Idiomas: el text encoder CLIP de SD 1.5 responde mejor en ingles; el rendimiento en castellano no esta documentado.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibicion de usos daninos descritos en la licencia); es necesario revisar sus terminos antes de desplegar en produccion.
- Modelo sin descargas ni validacion de la comunidad en el momento de la consulta: no hay evidencia de uso en produccion ni reportes de calidad.
- El autor indica que es un checkpoint completo, no un LoRA; no debe cargarse como adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smsont/sd15-MMXXVI
- Modelo base: https://huggingface.co/digiplay/AnalogMadness-realistic-model-v6
- Script de entrenamiento kohya: https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
