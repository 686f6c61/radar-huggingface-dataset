# seanlab007/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusion de video para la tarea de image-to-video (I2V) desarrollado por Wan-AI (Alibaba). Forma parte de la familia Wan2.2, una actualizacion mayor de los modelos fundacionales de video de Wan, e incorpora por primera vez una arquitectura Mixture-of-Experts (MoE) en modelos de difusion de video: el proceso de denoising se separa por timesteps con expertos especializados, lo que amplia la capacidad total del modelo manteniendo el mismo coste computacional.

El modelo genera video a partir de una imagen de entrada y una descripcion textual, con soporte para resoluciones de 480P y 720P. Segun la model card, la arquitectura MoE reduce movimientos de camara irreales y mejora el soporte de escenas estilizadas. Esta version A14B esta integrada en Diffusers y ComfyUI, y cuenta con codigo de inferencia multi-GPU.

El repositorio `seanlab007/Wan2.2-I2V-A14B` es una copia subida por un tercero (seanlab007) de los pesos originales de `Wan-AI/Wan2.2-I2V-A14B`, con licencia Apache 2.0. El repo ocupa 126,2 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion con Mixture-of-Experts (MoE); denoising separado por timesteps con expertos especializados |
| Parametros totales | 14B (denominacion A14B; desglose exacto de parametros activos no disponible) |
| Parametros activos | No disponible (arquitectura MoE, pero la model card no detalla el numero exacto de parametros activos por paso) |
| Longitud de contexto | No aplica de forma directa (modelo de difusion de video); no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea una arquitectura de difusion con Mixture-of-Experts. A diferencia de los modelos de difusion de video convencionales con un unico conjunto de parametros, Wan2.2 separa el proceso de denoising por timesteps, asignando expertos especializados a distintas fases del proceso. Esto incrementa la capacidad total del modelo sin aumentar el coste computacional por paso. La model card indica que este diseno, junto con un mayor volumen de datos, logra sintesis de video mas estable y reduce movimientos de camara irreales.

El entrenamiento se realizo sobre un conjunto de datos significativamente mayor que Wan2.1: +65,6 % de imagenes y +83,2 % de videos, con datos esteticos curados y etiquetados (iluminacion, composicion, contraste, tono de color, etc.) para un control preciso del estilo cinematografico. La model card no detalla el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo utiliza el VAE de Wan2.2 y, en la version hermana TI2V-5B, un VAE de alta compresion con ratio 16x16x4; para el I2V-A14B no se especifica en la informacion disponible un detalle adicional del VAE.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) en resoluciones 480P y 720P.
- Sintesis de video con movimiento complejo y mayor generalizacion en movimientos, semantica y estetica respecto a Wan2.1.
- Control de estetica cinematografica: iluminacion, composicion, contraste y tono de color.
- Soporte de escenas estilizadas y reduccion de movimientos de camara irreales.
- Procesamiento de prompts en ingles y chino.
- Integracion con Diffusers y ComfyUI.
- Inferencia multi-GPU disponible en el codigo oficial.
- No se mencionan capacidades de tool calling, function calling, agentes ni modo de razonamiento (no aplicable a un modelo de difusion de video).

## Casos de uso

- Produccion audiovisual y storyboarding: generar clips de video a partir de fotogramas clave o imagenes de referencia para previsualizar escenas antes del rodaje, aprovechando el control de estetica cinematografica.
- Marketing y publicidad: animar imagenes de producto o creatividades estaticas en videos cortos a 480P o 720P para campanas en redes sociales.
- Animacion de personajes y escenas estilizadas: la model card destaca mejor soporte para escenas estilizadas y movimiento complejo, util en animacion 2D/3D y contenido artistico.
- Prototipado de videojuegos y contenido interactivo: generar cinemáticas o animaciones de fondo a partir de concept art, integrándose via Diffusers o ComfyUI en pipelines de produccion.
- Flujos de trabajo creativos en ComfyUI: al estar integrado en ComfyUI, permite a artistas y disenadores encadenar nodos de generacion de video con otros modelos dentro de un mismo grafo.
- Investigacion en generacion de video: al ser Apache 2.0 y con codigo de inferencia multi-GPU publicado, sirve como base para experimentar con arquitecturas MoE en difusion de video y para comparativas academicas.
- Generacion de contenido educativo o divulgativo: animar ilustraciones o diagramas estaticos en clips explicativos, con la ventaja de que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

La model card de Wan2.2-I2V-A14B no publica resultados numericos de benchmarks (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo de difusion de video) en la informacion disponible. La model card afirma que Wan2.2 alcanza "TOP performance entre todos los modelos open-source y closed-source", pero no se proporcionan cifras concretas en el material disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 126,2 GB en safetensors; se recomienda disponer de ese espacio en disco para los pesos completos.
- La model card del modelo hermano TI2V-5B indica que este ultimo puede ejecutarse en GPUs de consumo como la RTX 4090 a 720P@24fps; para el I2V-A14B no se especifica en la informacion disponible si cabe en GPU de consumo.
- Para el I2V-A14B se publica codigo de inferencia multi-GPU, lo que sugiere que la configuracion recomendada es de varias GPUs; no se detallan modelos concretos (A100, H100, etc.) en la informacion disponible.
- Opciones de despliegue: Diffusers, ComfyUI y el repositorio oficial Wan2.2 (requiere torch >= 2.4.0 y flash_attn). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | 14B (MoE) | 480P y 720P, image-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P, text-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-TI2V-5B | 5B | 720P@24fps, text-to-video e image-to-video | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.1 | No disponible en la informacion | No disponible en la informacion | Apache 2.0 (segun modelo predecesor citado) | GitHub Wan-Video/Wan2.1 |

Nota: la comparativa se limita a miembros de la misma familia Wan; no se dispone de datos de benchmarks ni de parametros detallados de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio (`seanlab007/Wan2.2-I2V-A14B`) es una copia subida por un tercero, no el repositorio oficial de Wan-AI. Para produccion conviene usar el repositorio oficial `Wan-AI/Wan2.2-I2V-A14B` y verificar la integridad de los pesos.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos; como todo modelo generativo de video, puede producir contenido visual inexacto o no fiel a la imagen de entrada.
- La longitud de contexto no aplica de forma directa; la limitacion practica esta en la resolucion (480P/720P) y en la duracion del video que se pueda generar, no detallada en la informacion disponible.
- El soporte de idiomas para prompts se limita a ingles y chino.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del proyecto original y las condiciones de los datos de entrenamiento no publicadas.
- El modelo requiere torch >= 2.4.0 y flash_attn; la instalacion de dependencias puede ser problematica en entornos sin GPU compatible.
- No hay datos de latencia, throughput ni requisitos minimos de VRAM para el I2V-A14B en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (copia de tercero): https://huggingface.co/seanlab007/Wan2.2-I2V-A14B
- Repositorio oficial Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Version Diffusers oficial: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B
- Documentacion ComfyUI: https://docs.comfy.org/tutorials/video/wan/wan2_2
- Blog: https://wan.video/welcome
- Discord: https://discord.gg/AKNgpMK4Yj
