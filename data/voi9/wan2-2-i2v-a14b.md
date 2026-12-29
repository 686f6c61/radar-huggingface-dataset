# VOI9/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusión vídeo generativa de la familia Wan2.2, desarrollada por Wan-AI (Alibaba), especializado en generación de vídeo a partir de una imagen (image-to-video, I2V). Esta réplica concreta está publicada en Hugging Face bajo el identificador VOI9/Wan2.2-I2V-A14B y redistribuye los pesos del modelo oficial I2V-A14B, que soporta resoluciones de 480P y 720P.

La innovación principal de la familia Wan2.2 es la incorporación de una arquitectura Mixture-of-Experts (MoE) al proceso de difusión: distintos expertos se especializan en tramos diferentes del proceso de denoising a lo largo de los timesteps, ampliando la capacidad efectiva sin incrementar proporcionalmente el coste computacional. El modelo I2V-A14B está diseñado para una síntesis de vídeo más estable, con menos movimientos de cámara irreales y mejor soporte de escenas estilizadas.

El modelo es relevante porque combina pesos abiertos (licencia Apache 2.0), integración con Diffusers y ComfyUI, y una arquitectura MoE aplicada a difusión de vídeo, un enfoque poco común en modelos abiertos de generación de vídeo. El repositorio ocupa 126,2 GB, lo que refleja que se trata de un modelo de gran tamaño pensado para inferencia multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión vídeo con Mixture-of-Experts (MoE) sobre transformer de difusión |
| Parametros totales | 14B (denominación A14B; el desglose exacto total/activos no está detallado en la información disponible) |
| Parametros activos | No disponible (arquitectura MoE por timesteps; número exacto de expertos activos no especificado) |
| Longitud de contexto | No disponible (modelo de difusión vídeo, no de texto; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones comunitarias no listadas en la información) |
| Idiomas soportados | Inglés (en) y chino (zh) para los prompts de texto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 126,2 GB) |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea una arquitectura de difusión vídeo basada en transformer con un diseño Mixture-of-Experts. La idea central es separar el proceso de denoising entre timesteps mediante expertos especializados y potentes, de modo que se amplía la capacidad total del modelo manteniendo el mismo coste computacional por paso. El modelo está entrenado para generar vídeo a partir de una imagen de entrada, con soporte para 480P y 720P.

El entrenamiento de la familia Wan2.2 amplía significativamente los datos respecto a Wan2.1: un 65,6 % más de imágenes y un 83,2 % más de vídeos. Además, se incorporaron datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que permite un control más preciso del estilo cinematográfico. La model card no detalla el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO (no disponible). El informe técnico asociado es arXiv:2503.20314.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) en resoluciones de 480P y 720P.
- Síntesis de vídeo estable con reducción de movimientos de cámara irreales respecto a versiones anteriores.
- Soporte de escenas estilizadas y diversas gracias al entrenamiento con datos estéticos etiquetados.
- Generación de movimiento complejo, con mejor generalización en movimiento, semántica y estética.
- Prompts en inglés y chino.
- Integración con Diffusers, ComfyUI y código de inferencia multi-GPU del repositorio oficial.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso

- Prototipado de vídeo publicitario: a partir de una imagen de producto o de un fotograma clave, el modelo genera clips de 480P o 720P con movimiento de cámara controlado, útil para validar conceptos creativos antes de una producción real.
- Animación de retratos y personajes: convertir una ilustración o fotografía fija en un clip animado con movimiento natural, aprovechando el soporte de escenas estilizadas.
- Previsualización de escenas para cine y animación: generar animáticas (previz) a partir de storyboards o concept art, reduciendo el coste frente a una animación tradicional.
- Creación de contenido para redes sociales: transformar imágenes estáticas en clips breves con estética cinematográfica ajustable mediante los datos estéticos del entrenamiento.
- Efectos visuales y transiciones: generar transiciones y movimientos de cámara a partir de fotogramas base, integrándolo en pipelines de postproducción con ComfyUI.
- Investigación en difusión de vídeo: servir como base para estudiar arquitecturas MoE en modelos de difusión y para experimentar con variantes de cuantización o fine-tuning.
- Generación de material para videojuegos y experiencias interactivas: animar assets 2D o conceptos de personajes para prototipos jugables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card afirma rendimiento "TOP" frente a modelos abiertos y cerrados, pero no incluye tablas numéricas de métricas (FVD, CLIP score, VBench u otras) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 126,2 GB y el modelo se denomina A14B, por lo que la inferencia en precisión completa requiere múltiples GPU de gran memoria.
- GPU recomendadas: el código oficial soporta inferencia multi-GPU; se esperan A100/H100 para el modelo A14B. La model card menciona que el modelo TI2V-5B (no este I2V-A14B) puede ejecutarse en tarjetas de consumo como la RTX 4090.
- ¿Cabe en GPU de consumo? Para el I2V-A14B no está documentado en la información disponible; el modelo de 5B de la familia sí está indicado para RTX 4090.
- Opciones de despliegue: código de inferencia multi-GPU del repositorio Wan2.2, integración con Diffusers (Wan-AI/Wan2.2-I2V-A14B-Diffusers) y ComfyUI. No se documentan opciones como llama.cpp, Ollama o TGI (no aplicables a un modelo de difusión vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | 14B (A14B) | 480P y 720P | Difusión MoE | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (A14B) | 480P y 720P | Difusión MoE | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-TI2V-5B | 5B | 720P a 24fps | Difusión con VAE de alta compresión | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.1 | No disponible en la información | No disponible | Difusión (predecesor) | No disponible en la información | GitHub, Hugging Face |

La comparativa se limita a los modelos de la propia familia Wan2.2, ya que la información proporcionada no incluye datos de modelos competidores de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación visual: como modelo generativo de vídeo, puede producir artefactos, movimientos incoherentes o detalles irreales; la model card indica que reduce movimientos de cámara irreales, pero no los elimina.
- Limitaciones de idioma: los prompts de texto están soportados en inglés y chino; no se documenta soporte de otros idiomas como el español.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio oficial y del código de inferencia.
- Caveat de producción: este repositorio (VOI9/Wan2.2-I2V-A14B) tiene 0 descargas y 0 likes y no está verificado como el repositorio oficial de Wan-AI; para uso en producción se recomienda partir del repositorio oficial Wan-AI/Wan2.2-I2V-A14B y validar la integridad de los pesos.
- Tamaño del repositorio (126,2 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No se documentan requisitos de VRAM ni latencias para el A14B en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/VOI9/Wan2.2-I2V-A14B
- Hugging Face oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Hugging Face oficial I2V-A14B Diffusers: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Hugging Face oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Hugging Face oficial TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub: https://github.com/Wan-Video/Wan2.2
- GitHub Wan2.1: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web: https://wan.video
- Blog: https://wan.video/welcome
- Documentación ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentación ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
