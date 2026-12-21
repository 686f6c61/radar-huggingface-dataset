# SnideSpider/HunyuanVideo-1.5-Diffusers-720p_t2v

## Resumen

HunyuanVideo-1.5-Diffusers-720p_t2v es un modelo de generación de vídeo a partir de texto (text-to-video) en formato Diffusers, publicado en el Hub por el usuario SnideSpider. Se trata de una conversión del modelo HunyuanVideo 1.5 de Tencent en su variante de 720p para text-to-video, empaquetada para su uso con la clase `HunyuanVideo15Pipeline` de la librería Diffusers. El repositorio contiene pesos en formato safetensors con un total de 8.326.608.160 parámetros (aproximadamente 8,33 mil millones) y ocupa 53,4 GB.

El modelo resuelve la generación de vídeo sintético a partir de descripciones textuales, con soporte para secuencias de longitud variable mediante máscaras de atención. Su relevancia radica en que permite a desarrolladores e investigadores ejecutar inferencia de un modelo de vídeo de última generación dentro del ecosistema Diffusers, con integración de backends de atención optimizados (FlashAttention 3 en H100/H800 y alternativas para otras GPU) y técnicas de ahorro de memoria como el offload a CPU y el tiling del VAE.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor. No se dispone de información sobre la arquitectura interna detallada, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión para text-to-video; pipeline Diffusers `HunyuanVideo15Pipeline`) |
| Parametros totales | 8.326.608.160 (aproximadamente 8,33 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (genera vídeos de 121 fotogramas a 24 fps en los ejemplos de la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card usa `torch.bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos indican que se trata de un modelo de difusión para generación de vídeo a partir de texto, ejecutable mediante la clase `HunyuanVideo15Pipeline` de Diffusers. La model card menciona que Hunyuan 1.5 utiliza máscaras de atención con secuencias de longitud variable, y recomienda backends de atención que gestionen el padding de forma eficiente, como FlashAttention 3 (`_flash_3_hub`) en GPU H100/H800 o el backend `flash_hub` en otras GPU. También se recomienda instalar el paquete `kernels` para acceder a kernels de atención precompilados.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del soporte de atención con secuencias de longitud variable y las optimizaciones de memoria del pipeline (offload a CPU y tiling del VAE).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a resolución 720p.
- Generación de secuencias de 121 fotogramas exportables a 24 fps mediante `export_to_video`.
- Inferencia con 50 pasos de denoising en los ejemplos de la model card.
- Soporte de máscaras de atención para secuencias de longitud variable.
- Integración con backends de atención optimizados (FlashAttention 3 en H100/H800, `flash_hub` en otras GPU).
- Optimizaciones de memoria: offload de modelo a CPU (`enable_model_cpu_offload`) y tiling del VAE (`enable_tiling`).
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión, audio u otras modalidades.

## Casos de uso

- Generación de vídeo publicitario y de marketing: el modelo permite crear clips de 720p a partir de descripciones textuales, útil para prototipado rápido de anuncios y contenido para redes sociales sin necesidad de rodaje.
- Prototipado de storyboards y previsualización cinematográfica: guionistas y directores pueden generar secuencias de 121 fotogramas a 24 fps para visualizar escenas antes de la producción.
- Creación de contenido para videojuegos y animación: generación de clips de referencia o material de fondo a partir de prompts, integrable en pipelines de preproducción.
- Investigación en generación de vídeo: el formato Diffusers facilita la experimentación con distintos backends de atención, pasos de inferencia y estrategias de memoria para estudiar el comportamiento del modelo.
- Automatización de contenido educativo: generación de vídeos explicativos breves a partir de texto para plataformas de formación.
- Pruebas de concepto en entornos con GPU limitada: gracias al offload a CPU y al tiling del VAE, el modelo puede ejecutarse en configuraciones de memoria reducidas, lo que facilita la evaluación inicial en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 53,4 GB, por lo que los pesos completos en bfloat16 requieren del orden de 53 GB de almacenamiento.
- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de aproximadamente 8,33 mil millones de parámetros en bfloat16 (unos 16,6 GB solo en pesos) más las activaciones del pipeline de difusión y el VAE, se requiere una GPU con memoria suficiente o el uso de `enable_model_cpu_offload` para descargar componentes a CPU.
- GPU recomendadas: H100/H800 para el backend FlashAttention 3 (`_flash_3_hub`); otras GPU NVIDIA para el backend `flash_hub`.
- No se dispone de información sobre si cabe en GPU de consumo (por ejemplo, RTX 4090); el offload a CPU y el tiling del VAE están pensados para reducir el pico de memoria.
- Opciones de despliegue: Diffusers con `HunyuanVideo15Pipeline`, con soporte de backends de atención mediante el paquete `kernels` o los backends integrados de Diffusers.
- Latencia y throughput: no disponibles. Los ejemplos de la model card usan 50 pasos de inferencia y 121 fotogramas a 24 fps.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas de la misma categoría (modelos text-to-video de tamaño y propósito similares), ya que no se incluyen datos de rendimiento ni especificaciones de modelos comparables.

## Limitaciones y advertencias

- La licencia es "other"; no se detallan en la información disponible las condiciones exactas de uso comercial, por lo que debe consultarse el texto completo de la licencia antes de un uso en producción.
- No se dispone de información sobre sesgos conocidos del modelo.
- No se dispone de información sobre la tasa de alucinación o fidelidad prompt-vídeo.
- No se especifican los idiomas soportados para los prompts.
- El modelo está orientado a generación de vídeo; no se documentan capacidades de texto, código o razonamiento.
- La model card recomienda backends de atención específicos para un rendimiento óptimo; el uso de backends por defecto puede ser menos eficiente con secuencias de longitud variable.
- El repositorio pertenece a un usuario tercero (SnideSpider) que ha empaquetado el modelo en formato Diffusers; conviene verificar la procedencia y la integridad de los pesos frente al repositorio oficial de HunyuanVideo.
- El modelo se publicó con 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SnideSpider/HunyuanVideo-1.5-Diffusers-720p_t2v
- Documentación de backends de atención de Diffusers: https://huggingface.co/docs/diffusers/main/en/optimization/attention_backends
- Repositorio del paquete kernels: https://github.com/huggingface/kernels
