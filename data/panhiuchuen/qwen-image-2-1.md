# panhiuchuen/Qwen-Image-2.1

## Resumen

Qwen-Image-2.1 es un modelo de generación y edición de imágenes de la familia Qwen, publicado como un espejo no oficial por el usuario `panhiuchuen` en Hugging Face (el repositorio original es `Qwen/Qwen-Image-2.1`). Se trata de un modelo unificado de text-to-image e image-to-image que genera tanto imágenes convencionales como imágenes con transparencia nativa (RGBA) y que incorpora edición guiada por anotaciones o máscaras, así como la posibilidad de combinar hasta 10 imágenes de referencia para preservar identidad en personas y productos.

Su componente de generación visual consta de 7.000 millones de parámetros distribuidos en 32 capas DiT de flujo único (single-stream), lo que lo sitúa en un rango compacto para la tarea. Emplea atención de granularidad mixta y reutilización de caché KV de prefijo para reducir el coste computacional, con resoluciones nativas de hasta 2752x1536 en formato 16:9 y bfloat16 como precisión de referencia en los ejemplos oficiales.

La relevancia inmediata del modelo reside en la combinación de transparencia nativa, edición unificada y soporte multi-referencia en un único checkpoint bajo licencia Qwen Research, lo que permite generar assets con canal alfa (stickers, capas, recortes de producto) sin pipelines auxiliares de segmentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de flujo único, 32 capas; atencion de granularidad mixta y cache KV de prefijo |
| Parametros totales | 7B en el componente de generacion visual (parametros totales del checkpoint no disponibles) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no aplica ventana de texto estandar) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada; bfloat16 en los ejemplos oficiales |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos de la model card) |
| Licencia | Qwen Research License (`license: other`, licencia declarada `qwen-research`) |
| Formato de pesos | Safetensors (libreria `diffusers`, pipeline `QwenImage21Pipeline`) |

## Arquitectura y entrenamiento

El componente de generacion visual es un Diffusion Transformer de flujo unico con 32 capas y 7.000 millones de parametros. El diseno prioriza eficiencia: la atencion de granularidad mixta y la reutilizacion de cache KV de prefijo reducen el coste de inferencia en tarjetas de consumo o de gama media. El modelo no es un MoE, por lo que todos los parametros participan en cada paso de denoising.

Los ejemplos oficiales emplean 40 pasos de inferencia (`num_inference_steps=40`) con `torch.bfloat16` y `QwenImage21Pipeline` de `diffusers`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, por lo que esos datos deben considerarse no disponibles. Tampoco se detalla el componente codificador de texto asociado.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a resoluciones de hasta 2752x1536 en formato 16:9.
- Generacion nativa de imagenes con transparencia (RGBA), incluyendo canal alfa, mediante prompt especifico con formato recomendado.
- Extraccion de sujetos de fotografias (matting) y edicion de capas transparentes.
- Edicion de imagenes unificada: cambio de fondo, edicion local mediante circulos, anotaciones pintadas o mascaras separadas.
- Soporte de hasta 10 imagenes de referencia simultaneas, con preservacion de identidad en personas y productos.
- Renderizado de texto dentro de la imagen (tipografia y letreros), segun los ejemplos de la model card.
- Relaciones de aspecto soportadas: 1:1 (2048x2048), 4:3 (2400x1792), 3:4 (1792x2400), 3:2 (2528x1696), 2:3 (1696x2528), 16:9 (2752x1536) y 9:16 (1536x2752).
- Segun la documentacion oficial, mejoras en texturas, iluminacion en retrato y detalle fino.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento textual: es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion de stickers y assets con canal alfa: produccion directa de RGBA con fondo transparente, evitando un segundo paso de segmentacion y recorte.
- Edicion de producto con preservacion de identidad: hasta 10 imagenes de referencia permiten mantener el aspecto de un producto en distintas variantes de fondo o iluminacion.
- Fotografia compuesta de grupo: la model card muestra una imagen generada a partir de seis referencias de retrato, util para composiciones editoriales o de e-commerce.
- Diseno de rotulos y carteles con texto integrado: el modelo renderiza tipografia con mayor fidelidad, aplicable a carteleria publicitaria y redes sociales.
- Flujos de edicion local en produccion: anotaciones por circulo o mascara permiten cambios quirurgicos sin regenerar toda la imagen, reduciendo coste de inferencia.
- Extraccion de sujetos de fotografias: generacion de recortes transparentes a partir de fotos para catalogos o bases de datos de assets.
- Generacion de fondos y escenas a resolucion alta (hasta 2752x1536) para material promocional y web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 33,1 GB, lo que impide inferir el tamano real de los pesos a partir del recuento de parametros; no debe asumirse un checkpoint de 7B en bfloat16 sin verificar.
- No se dispone de cifras de VRAM oficiales para este modelo en la informacion proporcionada.
- La model card documenta `pipe.enable_model_cpu_offload()` como mecanismo de ahorro de memoria, lo que sugiere que la ejecucion puede requerir offload en tarjetas con memoria limitada.
- Formatos de despliegue documentados: `diffusers` (pipeline `QwenImage21Pipeline`), con dependencias `torch>=2.4.0`, `transformers>=5.17`, `accelerate` y `pillow`. No se documentan pesos GGUF ni soporte en llama.cpp, Ollama o vLLM.
- No se documentan latencias ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1 | 7B en el componente visual | Hasta 2752x1536, RGBA nativo, 10 imagenes de referencia | Qwen Research | Hugging Face, ModelScope |
| Qwen-Image (v1) | No disponible en la informacion | No disponible | Qwen Research | Hugging Face |
| Playground v2.5 | No disponible | No disponible | No disponible | No disponible |
| FLUX.1 (dev, schnell) | No disponible en la informacion | No disponible | No comercial / Apache 2.0 segun variante | Hugging Face |

La informacion proporcionada no incluye datos comparativos de rendimiento de Qwen-Image-2.1 frente a alternativas. La model card solo referencia a la familia Qwen Image y a los modelos Qwen; no se aportan cifras de benchmarks ni comparativas cuantitativas. Considerese esta tabla un marco orientativo y no un analisis de rendimiento.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; no es una licencia permisiva. Verificar los terminos del archivo `LICENSE` antes de cualquier uso en produccion.
- El repositorio `panhiuchuen/Qwen-Image-2.1` es un espejo no oficial con 0 descargas y 0 likes; el autor no esta verificado. Debe preferirse el repositorio original `Qwen/Qwen-Image-2.1` para cualquier evaluacion o despliegue.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar texto, rostros y detalles inconsistentes; no hay informes de benchmarks publicados que cuantifiquen esta fidelidad.
- La model card no documenta sesgos linguisticos ni de representacion; los prompts de ejemplo estan en ingles.
- La cuantizacion a 8 o 4 bits no esta documentada y puede degradar la salida de texto integrado.
- El tamano del repositorio (33,1 GB) es mucho mayor de lo esperado para 7B en bfloat16; no asumir requisitos de memoria en funcion del recuento de parametros sin verificar la composicion real del checkpoint.
- No hay datos de latencia ni de requisitos de VRAM; cualquier planificacion de despliegue debe medirse en hardware propio.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/panhiuchuen/Qwen-Image-2.1
- Repositorio oficial en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Discord: https://discord.gg/BEYSk3pkSu
- Formulario de feedback: https://alidocs.dingtalk.com/notable/share/form/v01WgZOZA5DaVQPeqLX_dv19yqvsgs3oebp3pcjys_1qX0QQ0?source=link
