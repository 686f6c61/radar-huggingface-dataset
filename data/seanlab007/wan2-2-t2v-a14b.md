# seanlab007/Wan2.2-T2V-A14B

## Resumen
Wan2.2-T2V-A14B es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por Wan-AI (Alibaba), distribuido en un repositorio replicado por el usuario seanlab007 en Hugging Face. Emplea una arquitectura de difusión con Mezcla de Expertos (MoE) aplicada al proceso de eliminación de ruido (denoising), con un total de 14.000 millones de parámetros, y genera clips de 5 segundos en resoluciones de 480P y 720P.

La relevancia técnica del modelo reside en la introducción de MoE en modelos de difusión de vídeo: se separa el proceso de denoising por pasos temporales con expertos especializados, lo que amplía la capacidad total del modelo manteniendo el mismo coste computacional. Respecto a Wan2.1, el entrenamiento incorpora un 65,6 % más de imágenes y un 83,2 % más de vídeos, además de datos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color para un control estético de nivel cinematográfico.

El repositorio se publica bajo licencia Apache 2.0, está integrado en Diffusers y ComfyUI, y dispone de código de inferencia multi-GPU. La versión T2V-A14B aquí descrita complementa a las variantes I2V-A14B y TI2V-5B de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video con Mezcla de Expertos (MoE) en el proceso de denoising |
| Parametros totales | 14.000 millones (A14B) |
| Parametros activos | No disponible (no se detalla el reparto de expertos activos por paso) |
| Longitud de contexto | No disponible (modelo de difusion, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria wan2.2; tamano del repo 126,2 GB) |
| Tarea (pipeline) | Text-to-video |
| Resoluciones | 480P y 720P |
| Duracion del video | 5 segundos |
| Framework | Diffusers, ComfyUI, codigo de inferencia multi-GPU oficial |

## Arquitectura y entrenamiento
Wan2.2-T2V-A14B es un modelo de difusión para vídeo que introduce una arquitectura MoE en el denoising. En lugar de un único bloque de parámetros para todos los pasos, el proceso se divide entre expertos especializados por rango temporal: cada experto atiende los pasos de denoising que le corresponden, de modo que el modelo gana capacidad efectiva sin incrementar el coste computacional por paso. La familia Wan2.2 incluye además una variante TI2V-5B con un VAE propio de ratio de compresión 16×16×4, capaz de operar a 720P y 24 fps en GPUs de consumo como la RTX 4090; la variante A14B aquí descrita se orienta a 480P y 720P con clips de 5 segundos.

En cuanto a datos, el entrenamiento de Wan2.2 amplía sustancialmente el volumen de Wan2.1 (+65,6 % de imágenes y +83,2 % de vídeos) e incorpora datos estéticos curados con etiquetas de iluminación, composición, contraste y tono de color, que permiten condicionar el estilo de forma controlada. El modelo se evalúa en el benchmark propio Wan-Bench 2.0. No se especifica en la información disponible el número total de tokens o frames de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) en 480P y 720P, con clips de 5 segundos.
- Arquitectura MoE con expertos especializados por paso temporal, orientada a mantener calidad con coste computacional contenido.
- Control estético cinematográfico mediante condicionamiento de iluminación, composición, contraste y tono de color.
- Generación de movimiento complejo, con mejora explícita en motiones, semántica y estética frente a Wan2.1.
- Integración con Diffusers y ComfyUI para pipelines de generación.
- Código de inferencia multi-GPU oficial.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni entrada de audio o imagen en esta variante T2V (la entrada de imagen corresponde a la variante I2V-A14B).
- Capacidades multilingües y soporte de idiomas: no disponible.

## Casos de uso
- Prototipado de publicidad y contenido audiovisual: generar clips cortos (5 s) a 480P o 720P desde una descripción textual, con control de estilo mediante etiquetas de iluminación y tono, útil para previsualizar conceptos antes de producción real.
- Producción de b-roll y fondos para vídeo social: crear planos de 5 segundos que se concatenan o editan como recursos de stock, aprovechando la capacidad de control estético para mantener coherencia visual entre clips.
- Previsualización de guiones (storyboard animado): convertir descripciones de escena en clips de referencia para equipos de dirección, dado que el repositorio soporta extensión de prompt (prompt extension) en la inferencia.
- Investigación en generación de vídeo: el modelo es referencia abierta bajo Apache 2.0 con código multi-GPU, adecuado para reproducir resultados, analizar MoE en difusión y comparar contra Wan-Bench 2.0.
- Integración en herramientas de creación: al soportar Diffusers y ComfyUI, puede insertarse en nodos de flujos de trabajo existentes para generación automatizada por lotes de cortos a partir de prompts exportados desde una base de datos.
- Demostraciones y aplicaciones interactivas: desplegar una API interna que reciba texto y devuelva un clip de 5 s a 480P, suficiente para pruebas de concepto en educación o marketing.
- Generación de banco de datos sintéticos de vídeo para entrenamiento de modelos de visión: producir clips controlados por estética y semántica para aumentar datasets privados.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica que, en el benchmark propio Wan-Bench 2.0, el modelo supera a modelos comerciales líderes en la mayoría de dimensiones clave, pero no se incluyen cifras en el material proporcionado.

| Benchmark | Wan2.2-T2V-A14B | Modelos comparados |
|---|---|---|
| Wan-Bench 2.0 | Sin cifras publicadas en la información disponible | Sin cifras publicadas en la información disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio ocupa 126,2 GB en safetensors, lo que obliga a repartir pesos entre varias GPU o a cuantizar; no se publican cifras oficiales de VRAM.
- GPUs recomendadas: el código oficial es multi-GPU; la model card no lista GPUs concretas para A14B. Para la variante TI2V-5B de la familia se indica explícitamente compatibilidad con GPUs de consumo como la RTX 4090 a 720P 24 fps, pero no se aporta el requisito equivalente para T2V-A14B.
- ¿Cabe en GPU de consumo? No confirmado para A14B; para TI2V-5B sí se indica RTX 4090. No se aporta dato para A14B en RTX 4090, 3090 u otras.
- Opciones de despliegue: Diffusers, ComfyUI, código de inferencia oficial multi-GPU del repositorio Wan-Video/Wan2.2; no se mencionan vLLM, Ollama ni TGI (no aplican o no disponibles para difusión de vídeo).
- Latencia y throughput: no disponible. La model card solo califica a TI2V-5B como uno de los modelos 720P@24fps más rápidos disponibles, sin cifras para A14B.
- Dependencias: torch >= 2.4.0, instalación vía pip requirements del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / duracion | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B | 14B | 480P y 720P, 5 s | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Wan2.2-I2V-A14B | 14B | 480P y 720P | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P a 24 fps | Difusion con VAE de compresion 16×16×4 | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | No disponible en la informacion | No disponible | No disponible | No disponible | GitHub Wan-Video/Wan2.1 |

Otros comparables (por ejemplo, otros modelos text-to-video abiertos o cerrados): no disponible en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como modelo entrenado a gran escala, cabe esperar sesgos heredados de los datos de entrenamiento.
- Riesgo de alucinación visual: los modelos de difusión de vídeo pueden generar artefactos, incoherencias físicas y detalles inexistentes en el prompt; no se aportan tasas de error.
- Limitaciones de contexto o idioma: no se especifica soporte de idiomas ni longitud de prompt máxima; el idioma de los prompts queda sujeto al entrenamiento, no documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios; el código y pesos derivados deben conservar la licencia.
- Duración y resolución máximas: clips de 5 segundos a 480P o 720P; no se describe capacidad de vídeo de mayor duración sin extensión externa.
- Coste de despliegue: con 126,2 GB de pesos en safetensors, el despliegue exige hardware de gama alta o multi-GPU, o cuantización (no documentada oficialmente), lo que puede degradar la calidad.
- Repositorio replicado: la ficha corresponde a una copia de terceros (seanlab007) sin descargas ni likes; conviene verificar los pesos frente al repositorio oficial Wan-AI/Wan2.2-T2V-A14B antes de usarlos en producción.
- Integración: requiere Diffusers actualizado compatible con Wan2.2 y PyTorch >= 2.4.0; ComfyUI depende de soporte de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/seanlab007/Wan2.2-T2V-A14B
- Repositorio oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Repositorio TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv 2503.20314): https://arxiv.org/abs/2503.20314
- Referencia adicional (arXiv 2309.14509): https://arxiv.org/abs/2309.14509
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome?spm=a2ty_o02.30011076.0.0.6c9ee41eCcluqg
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
- Grupo WeChat: https://gw.alicdn.com/imgextra/i2/O1CN01tqjWFi1ByuyehkTSB_!!6000000000015-0-tps-611-1279.jpg
