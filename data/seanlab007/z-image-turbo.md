# seanlab007/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de generación de imágenes texto-a-imagen de 6.154.908.736 parámetros (aproximadamente 6.000 millones) desarrollado dentro del proyecto Z-Image (造相) de Tongyi-MAI. Es la variante destilada de la familia Z-Image, diseñada para obtener una latencia de inferencia inferior al segundo en GPU de clase empresarial H800 y para caber en dispositivos de consumo con 16 GB de VRAM. Los pesos se distribuyen en formato safetensors para la librería diffusers, con licencia Apache 2.0 y anotaciones en inglés (soporta renderizado bilingüe inglés-chino según la model card).

La familia Z-Image comprende cuatro variantes: Z-Image-Omni-Base (generación y edición), Z-Image (modelo base), Z-Image-Turbo (variante destilada con 8 NFEs) y Z-Image-Edit (edición de imágenes). Z-Image-Turbo aplica destilación con refuerzo (RL) tras pre-entrenamiento y SFT, lo que reduce el número de evaluaciones de función (NFEs) a 8 en lugar de los 50 pasos con CFG que requieren las variantes base.

Su relevancia actual estriba en combinar calidad fotorrealista, adherencia a instrucciones y capacidad de renderizado de texto bilingüe con un coste de inferencia muy bajo (8 NFEs), lo que lo hace adecuado para producción a gran escala sin necesidad de GPU de gama empresarial. El repo pesa 32,9 GB y el checkpoint es una conversión publicada por el usuario seanlab007; no se registran descargas ni «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo único (Single-Stream Diffusion Transformer), según la model card |
| Parametros totales | 6.154.908.736 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión texto-a-imagen; no aplica ventana de contexto de token) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | en (según la model card, renderizado de texto bilingüe inglés-chino; metadatos del Hub solo declarar «en») |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline `ZImagePipeline`) |

## Arquitectura y entrenamiento

Z-Image-Turbo es un Diffusion Transformer de flujo único (Single-Stream Diffusion Transformer), según describe la model card, con aproximadamente 6.150 millones de parámetros. La familia Z-Image se presenta como modelo base de generación de imágenes eficiente, con cuatro variantes derivadas del mismo tronco.

El proceso de entrenamiento de Z-Image-Turbo acumula tres fases: pre-entrenamiento, SFT y RL (refuerzo). La combinación de SFT y RL produce la variante «Turbo», que reduce la evaluación de la función a 8 NFEs sin necesidad de CFG (en la tabla de la model card figura con Step 8 y CFG no soportado), frente a los 50 pasos con CFG de las variantes Z-Image y Z-Image-Omni-Base. No se especifican en la información disponible el número de tokens, la composición del dataset, ni el detalle de los métodos de RL empleados.

## Capacidades

- Generación de imágenes fotorrealistas texto-a-imagen con calidad «Very High» según la tabla de variantes de la model card.
- Renderizado de texto bilingüe inglés-chino y adherencia robusta a instrucciones.
- Inferencia en 8 NFEs sin CFG, con latencia inferior al segundo en H800 y encaje en 16 GB de VRAM de consumo.
- Soporte de la librería diffusers con el pipeline `ZImagePipeline`.
- No se documentan capacidades de tool calling, agentes, contexto multi-turno, visión, audio ni modo «thinking»; es un modelo exclusivamente de texto-a-imagen.
- Fine-tuning no aplicable según la tabla de la model card (columna Fine-Tunability marcada como «N/A» para Turbo).

## Casos de uso

- Generación de material publicitario a escala: se puede desplegar Z-Image-Turbo con 8 NFEs por imagen sobre GPUs de 16 GB, lo que permite producir banners y creatividades en lotes sin uso intensivo de VRAM.
- Ilustración y assets para videojuegos: la generación fotorrealista con adherencia a instrucciones permite iterar sobre conceptos visuales rápidamente, aprovechando la latencia inferior al segundo en H800.
- Renderizado de carteles con texto bilingüe: la capacidad bilingüe inglés-chino y la adherencia a instrucciones permiten generar anuncios con texto incrustado.
- Prototipado de interfaces con imágenes de producto: la generación de mockups con los modelos de 6B y 8 pasos encaja en pipelines donde se necesita rendimiento y no disponibilidad de GPUs de gama alta.
- Edición sobre flujos existentes no es tarea de esta variante, pero el ecosistema Z-Image incluye Z-Image-Edit para ese caso; Z-Image-Turbo se usaría como base de generación en el mismo pipeline.
- Inferencia en entornos con recursos limitados: la compatibilidad con 16 GB de VRAM permite ejecutarlo en estaciones de trabajo de consumo o en instancias de nube de precio moderado.
- Generación de imágenes en aplicaciones móviles o web ligeras: la model card enlaza una demo móvil en Spaces (`akhaliq/Z-Image-Turbo`), lo que sugiere servido a baja latencia para clientes finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card afirma que cabe «comfortably» en dispositivos de consumo con 16 GB de VRAM; no se detallan requisitos por precisión, y no hay datos de cuantización disponibles en la información proporcionada.
- GPUs recomendadas: H800 (gama empresarial) con latencia inferior al segundo; se infiere que funciona en GPUs de consumo con 16 GB o más, aunque la model card no enumera modelos concretos.
- ¿Cabe en GPU de consumo? Sí, según la model card, en equipos con 16 GB de VRAM.
- Opciones de despliegue: librería diffusers (`ZImagePipeline`); no se detallan integraciones en vLLM, Ollama, TGI ni llama.cpp (de hecho, llama.cpp no aplica a modelos de difusión).
- Latencia y throughput: inferior al segundo por imagen en H800 con 8 NFEs; no hay datos de throughput más allá de esa referencia.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La familia Z-Image incluye cuatro variantes cuyas diferencias sí son conocidas:

| Modelo | Fase | Steps | CFG | Calidad visual | Diversidad | Fine-tuning |
|---|---|---|---|---|---|---|
| Z-Image-Omni-Base | Pre-training | 50 | Sí | Media | Alta | Fácil |
| Z-Image | SFT | 50 | Sí | Alta | Media | Fácil |
| Z-Image-Turbo | SFT + RL | 8 | No | Muy alta | Baja | N/A |
| Z-Image-Edit | Edición | 50 | Sí | Alta | Media | Fácil |

Respecto a alternativas externas (por ejemplo, семейство SDXL, FLUX.1, etc.), no se dispone de datos comparativos en la información proporcionada, por lo que no se establece una comparativa numérica que no esté respaldada.

## Limitaciones y advertencias

- Diversidad baja: la tabla de la model card marca Diversity como «Low» para Z-Image-Turbo, consecuencia de la destilación con RL.
- No permite fine-tuning (Fine-Tunability: N/A); para fine-tuning se recomienda usar la variante Z-Image o Z-Image-Omni-Base.
- No usa CFG: la ausencia de classifier-free guidance puede limitar el control fino sobre la generación en comparación con variantes que sí lo soportan.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero hay que mantener avisos de copyright y exención de responsabilidad; no hay restricciones extra conocidas.
- Idioma: los metadatos del Hub solo declaran inglés, aunque la model card menciona renderizado bilingüe inglés-chino; el soporte multilingüe amplio (por ejemplo, español) no está documentado.
- El checkpoint listado corresponde al usuario seanlab007 con 0 descargas y 0 likes; conviene verificar que los pesos coinciden con el repo oficial de Tongyi-MAI antes de usarlos en producción.
- No se dispone de información sobre sesgos, filtrado de contenido ni riesgos de alucinación visual; en un modelo de texto-a-imagen el «riesgo de alucinación» se traduce en resultados que no coinciden con el prompt, sin datos publicados en la información disponible.
- El repo pesa 32,9 GB, lo que requiere espacio en disco suficiente y ancho de banda para descarga.

## Enlaces

- Modelo en Hugging Face (copia bajo el usuario): https://huggingface.co/seanlab007/Z-Image-Turbo
- Repositorio oficial en Hugging Face: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Demo online: https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo móvil: https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- GitHub del proyecto: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial: https://tongyi-mai.github.io/Z-Image-blog/
- Paper (arXiv:2511.22699): https://arxiv.org/abs/2511.22699
- Paper arXiv:2511.22677: https://arxiv.org/abs/2511.22677
- Paper arXiv:2511.13649: https://arxiv.org/abs/2511.13649
- Checkpoint en ModelScope: https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- Demo en ModelScope: https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image-Turbo%3Frevision%3Dmaster
- Galería de arte (PDF): https://huggingface.co/seanlab007/Z-Image-Turbo/blob/main/assets/Z-Image-Gallery.pdf
- Galería web: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
