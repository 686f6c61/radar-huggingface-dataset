# Saurhb353/Z-Image-Turbo

## Resumen

Z-Image-Turbo es un modelo de generación de imágenes texto-a-imagen de 6.154.908.736 parámetros (aproximadamente 6B) desarrollado por el equipo Tongyi-MAI (Alibaba). Se presenta como una versión destilada de la familia Z-Image, basada en una arquitectura de Diffusion Transformer de flujo único (Single-Stream Diffusion Transformer), y está diseñado para generar imágenes fotorrealistas en tan solo 8 evaluaciones de función (NFE, Number of Function Evaluations), sin necesidad de classifier-free guidance (CFG).

El modelo es relevante porque combina una latencia de inferencia inferior al segundo en GPUs de gama empresarial como la H800 con la capacidad de caber en dispositivos de consumo con 16 GB de VRAM. Además, destaca en generación fotorrealista, renderizado bilingüe de texto (inglés y chino) y una adherencia robusta a las instrucciones. Su licencia Apache 2.0 facilita el uso comercial y la experimentación.

La ficha se basa en la información disponible en el repositorio de Hugging Face `Saurhb353/Z-Image-Turbo`, que replica la model card oficial del proyecto Z-Image de Tongyi-MAI, junto con los metadatos del Hub. No se dispone de datos de benchmarks numéricos en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo único (Single-Stream Diffusion Transformer) |
| Parámetros totales | 6.154.908.736 (~6B) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantización | No disponible (pesos en safetensors; el tamaño del repo es de 32,9 GB) |
| Idiomas soportados | Inglés (en); la model card menciona renderizado bilingüe inglés-chino en las capacidades, pero el metadato de idiomas solo lista inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Z-Image-Turbo emplea una arquitectura de Diffusion Transformer de flujo único, según la model card. Es una versión destilada del modelo base Z-Image, entrenada con pre-entrenamiento, fine-tuning supervisado (SFT) y refuerzo (RL), lo que le permite operar con solo 8 NFE y sin CFG. Esto contrasta con la versión Z-Image base, que utiliza 50 pasos y CFG.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni innovaciones técnicas específicas más allá de la destilación y la eficiencia en pasos de difusión. El modelo está orientado a la generación de imágenes fotorrealistas, con capacidades de renderizado de texto bilingüe (inglés y chino) y adherencia a instrucciones. No se dispone de información sobre sesgos, datos deRLHF/DPO ni otros detalles de entrenamiento.

## Capacidades

- Generación de imágenes texto-a-imagen fotorrealistas de alta calidad.
- Renderizado de texto bilingüe (inglés y chino) dentro de las imágenes generadas.
- Adherencia robusta a instrucciones (instruction adherence) para prompts complejos.
- Inferencia eficiente con 8 NFE y sin CFG, lo que reduce el coste computacional.
- Compatibilidad con la librería `diffusers` mediante `ZImagePipeline`.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni visión (es un modelo de generación, no de comprensión).
- Capacidades multilingües limitadas al inglés en los metadatos, aunque la model card menciona chino para el renderizado de texto.

## Casos de uso

- Generación rápida de imágenes para prototipado de aplicaciones: el modelo produce imágenes en menos de un segundo en GPUs H800 con solo 8 NFE, lo que permite iterar sobre diseños y prompts en tiempo real durante el desarrollo de productos.
- Creación de contenido para marketing y redes sociales: al ser fotorrealista y con buena adherencia a instrucciones, se puede usar para generar imágenes de producto, banners o ilustraciones bajo demanda sin necesidad de CFG.
- Renderizado de texto en imágenes para carteles y anuncios: su capacidad bilingüe (inglés y chino) permite generar rótulos, títulos y textos integrados en la imagen, útil para campañas en mercados anglófonos y chinos.
- Despliegue en dispositivos de consumo: al caber en 16 GB de VRAM, se puede ejecutar en GPUs de gama alta para consumidores (como RTX 4090) para aplicaciones de escritorio o locales de generación de imágenes.
- Generación de imágenes para videojuegos y arte conceptual: la alta calidad visual y la diversidad de estilos (aunque la model card indica diversidad baja para Turbo) permiten crear assets y conceptos artísticos rápidamente.
- Integración en pipelines de automatización de contenido: mediante la librería `diffusers` y el pipeline `ZImagePipeline`, se puede incorporar en flujos de CI/CD o servicios backend para generar imágenes bajo demanda con baja latencia.
- Investigación en modelos de difusión eficientes: al ser una versión destilada con 8 NFE, sirve como referencia para estudiar técnicas de destilación y reducción de pasos en diffusion transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo cabe cómodamente en dispositivos de consumo con 16 GB de VRAM, según la model card. El tamaño del repo es de 32,9 GB (pesos completos en safetensors), por lo que en precisión completa se requeriría más VRAM, pero la inferencia con cuantización o carga optimizada cabe en 16 GB.
- GPU recomendadas: H800 para latencia inferior al segundo (según la model card); GPUs de consumo con 16 GB de VRAM (por ejemplo, RTX 4090) para uso local.
- ¿Cabe en GPU de consumo? Sí, en GPUs con al menos 16 GB de VRAM.
- Opciones de despliegue: librería `diffusers` con `ZImagePipeline`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput estimados: latencia inferior al segundo en H800 con 8 NFE; no se proporcionan datos de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card menciona que Z-Image-Turbo "iguala o supera a los principales competidores" con 8 NFE, pero no se nombran los competidores ni se aportan cifras. Por tanto, la comparativa con alternativas de la misma categoría (modelos texto-a-imagen de ~6B) no está disponible.

## Limitaciones y advertencias

- Diversidad baja: la model card indica que Z-Image-Turbo tiene diversidad "Low" en comparación con Z-Image base, lo que puede limitar la variedad de resultados para un mismo prompt.
- No es apto para fine-tuning: la model card marca "Fine-Tunability: N/A" para Turbo, a diferencia de otras variantes.
- Idiomas: los metadatos solo listan inglés; aunque la model card menciona renderizado bilingüe inglés-chino, no se garantiza soporte completo para otros idiomas.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes o artefactos, especialmente en textos complejos o escenas con muchos elementos.
- Sesgos: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos completos y las condiciones de atribución.
- Caveat de producción: el modelo está destilado para 8 NFE sin CFG, lo que limita el control fino mediante negative prompting (la model card indica que Z-Image base soporta negative prompting, pero Turbo no lo menciona).
- El repositorio `Saurhb353/Z-Image-Turbo` tiene 0 descargas y 0 likes, y parece una réplica no oficial del checkpoint oficial `Tongyi-MAI/Z-Image-Turbo`; se recomienda usar el repositorio oficial para producción.

## Enlaces

- Hugging Face (repositorio citado): https://huggingface.co/Saurhb353/Z-Image-Turbo
- Hugging Face (checkpoint oficial): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- GitHub oficial: https://github.com/Tongyi-MAI/Z-Image
- Blog oficial: https://tongyi-mai.github.io/Z-Image-blog/
- Demo online (Hugging Face Space): https://huggingface.co/spaces/Tongyi-MAI/Z-Image-Turbo
- Demo móvil (Hugging Face Space): https://huggingface.co/spaces/akhaliq/Z-Image-Turbo
- ModelScope (checkpoint): https://www.modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo
- ModelScope (demo): https://www.modelscope.cn/aigc/imageGeneration?tab=advanced&versionId=469191&modelType=Checkpoint&sdVersion=Z_IMAGE_TURBO&modelUrl=modelscope%3A%2F%2FTongyi-MAI%2FZ-Image-Turbo%3Frevision%3Dmaster
- Art Gallery PDF: assets/Z-Image-Gallery.pdf (relativo al repositorio)
- Web Art Gallery: https://modelscope.cn/studios/Tongyi-MAI/Z-Image-Gallery/summary
- Paper (arXiv 2511.22699): https://arxiv.org/abs/2511.22699
- Papers adicionales citados en tags: arxiv:2511.22677, arxiv:2511.13649 (no se proporcionan URLs directas, pero corresponden a https://arxiv.org/abs/2511.22677 y https://arxiv.org/abs/2511.13649)
