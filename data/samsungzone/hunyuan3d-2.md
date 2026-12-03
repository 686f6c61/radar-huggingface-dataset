# samsungzone/Hunyuan3D-2

## Resumen

Hunyuan3D 2.0 es un sistema de síntesis 3D a gran escala desarrollado por Tencent, diseñado para generar activos 3D texturizados de alta resolución a partir de una imagen de condición. El sistema se compone de dos modelos fundamentales: Hunyuan3D-DiT, un transformer de difusión basado en flow matching que genera la geometría (malla sin textura), y Hunyuan3D-Paint, un modelo de síntesis de texturas que produce mapas de textura de alta resolución sobre mallas generadas o creadas manualmente. Esta separación en dos etapas desacopla las dificultades de la generación de forma y de textura, y permite texturizar mallas ajenas al sistema.

Este repositorio concreto (samsungzone/Hunyuan3D-2) es una réplica del modelo oficial de Tencent, con un tamaño de 58,4 GB y formato safetensors. La relevancia del modelo radica en que supera a los principales modelos open source y closed source en métricas de calidad geométrica, alineación con la condición de entrada y calidad de textura, según la evaluación publicada por sus autores. El sistema se distribuye bajo licencia comunitaria de Tencent, con restricciones geográficas (excluye usuarios de la UE) y de uso comercial.

La información disponible no detalla el número de parámetros ni la longitud de contexto, ya que se trata de un modelo de difusión para 3D y no de un modelo de lenguaje. La model card se centra en la arquitectura de dos etapas y en los resultados de benchmarks de generación 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Hunyuan3D-DiT (flow-based diffusion transformer) para geometría + Hunyuan3D-Paint para texturas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de difusión 3D) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | tencent-hunyuan-community (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hunyuan3D 2.0 emplea una pipeline de generación en dos etapas. La primera etapa, Hunyuan3D-DiT, es un transformer de difusión basado en flow matching (flow-based diffusion transformer) escalable, que genera la geometría de la malla condicionada por una imagen de entrada. La segunda etapa, Hunyuan3D-Paint, aprovecha los priors geométricos y de difusión para sintetizar mapas de textura de alta resolución y colorido sobre la malla generada o sobre mallas creadas manualmente. Esta separación permite texturizar mallas ajenas al sistema y simplifica el proceso de recreación de activos 3D.

El sistema se complementa con Hunyuan3D-Studio, una plataforma de producción que permite manipular e incluso animar las mallas de forma eficiente, tanto a usuarios profesionales como amateurs. La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que se trata de un modelo generativo 3D y no de un modelo de lenguaje. Tampoco se detallan innovaciones como decodificación especulativa o attention linear.

## Capacidades

- Generación de mallas 3D a partir de una imagen de condición (image-to-3D), con geometría alineada a la imagen de entrada.
- Generación de texturas de alta resolución sobre mallas generadas o creadas manualmente (texture synthesis).
- Pipeline de dos etapas que permite texturizar mallas ajenas al sistema.
- Soporte de texto a 3D (text-to-3D) según los tags del repositorio, aunque la model card se centra en image-to-3D.
- Integración con Hunyuan3D-Studio para manipulación y animación de mallas.
- Capacidades multilingües limitadas a inglés y chino en la documentación y prompts.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Creación de activos 3D para videojuegos: el modelo genera mallas texturizadas a partir de concept art o imágenes de referencia, lo que acelera la producción de props y entornos. La etapa de textura permite aplicar materiales de alta resolución sobre la geometría generada.
- Diseño de producto y prototipado: a partir de una imagen de un objeto, Hunyuan3D-DiT genera la geometría y Hunyuan3D-Paint añade texturas realistas, útil para visualizaciones preliminares antes de modelado CAD.
- Comercio electrónico y realidad aumentada: generación de modelos 3D texturizados de productos para vistas 3D en tiendas online o experiencias AR, partiendo de fotografías del producto.
- Texturizado de mallas existentes: la etapa Hunyuan3D-Paint puede aplicarse a mallas creadas manualmente por artistas, añadiendo texturas de alta resolución sin necesidad de regenerar la geometría.
- Animación y previsualización: mediante Hunyuan3D-Studio, las mallas generadas pueden manipularse y animarse para previsualizaciones rápidas en pipelines de animación o motion graphics.
- Investigación en generación 3D: el modelo sirve como baseline open source para experimentos de difusión 3D, evaluación de métricas como CMMD o FID_CLIP, y desarrollo de técnicas de flow matching aplicadas a geometría.

## Benchmarks y rendimiento

Los autores publican una comparativa frente a modelos open source y closed source de generación 3D. No se identifican los nombres concretos de los modelos comparados en la información disponible.

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top Open-source Model1 | 3.591 | 54.639 | 289.287 | 0.787 |
| Top Close-source Model1 | 3.600 | 55.866 | 305.922 | 0.779 |
| Top Close-source Model2 | 3.368 | 49.744 | 294.628 | 0.806 |
| Top Close-source Model3 | 3.218 | 51.574 | 295.691 | 0.799 |
| Hunyuan3D 2.0 | 3.193 | 49.165 | 282.429 | 0.809 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 58,4 GB, lo que incluye los pesos de Hunyuan3D-DiT, Hunyuan3D-Paint y Hunyuan3D-Delight; la VRAM necesaria dependerá de la etapa y de la resolución de la malla.
- GPU recomendadas: no disponible. Por el tamaño del sistema y la naturaleza de los modelos de difusión 3D, se requiere una GPU con memoria suficiente para cargar los pesos y ejecutar el pipeline de difusión; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. No se confirma que quepa en GPU consumer como RTX 4090.
- Opciones de despliegue: la model card menciona el uso mediante código Python (librería hunyuan3d-2) y una aplicación Gradio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La información proporcionada incluye una comparativa de benchmarks frente a modelos open source y closed source, pero no identifica sus nombres ni especificaciones. No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados.

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hunyuan3D 2.0 | 3.193 | 49.165 | 282.429 | 0.809 | tencent-hunyuan-community | Hugging Face (tencent/Hunyuan3D-2) |
| Top Open-source Model1 | 3.591 | 54.639 | 289.287 | 0.787 | no disponible | no disponible |
| Top Close-source Model2 | 3.368 | 49.744 | 294.628 | 0.806 | no disponible | no disponible |
| Top Close-source Model3 | 3.218 | 51.574 | 295.691 | 0.799 | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia tencent-hunyuan-community: restringe el uso comercial y excluye a usuarios de la Unión Europea (campo extra_gated_eu_disallowed: true). Es imprescindible revisar el texto completo de la licencia antes de cualquier uso en producción.
- El repositorio samsungzone/Hunyuan3D-2 es una réplica no oficial del modelo de Tencent; se recomienda usar el repositorio oficial tencent/Hunyuan3D-2 para garantizar la integridad de los pesos y la licencia.
- Riesgo de alucinación geométrica: como modelo generativo, puede producir geometrías o texturas que no se correspondan fielmente con la imagen de condición, especialmente en objetos complejos u oclusiones.
- Limitaciones de idioma: la documentación y los prompts están disponibles solo en inglés y chino.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; los casos de uso deben centrarse en generación 3D.
- No se dispone de información sobre sesgos conocidos, latencia, requisitos exactos de VRAM ni límites de resolución de malla en la información proporcionada.
- El tamaño del repositorio (58,4 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Repositorio de Hugging Face (réplica): https://huggingface.co/samsungzone/Hunyuan3D-2
- Repositorio oficial del modelo: https://huggingface.co/tencent/Hunyuan3D-2
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
- Paper Hunyuan3D 2.0: https://huggingface.co/papers/2501.12202
- Paper referenciado (arXiv 2411.02293): https://arxiv.org/abs/2411.02293
- Repositorio GitHub: https://github.com/Tencent/Hunyuan3D-2
- Informe técnico: https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- Página oficial del producto: https://3d.hunyuan.tencent.com
- Página de modelos 3D: https://3d-models.hunyuan.tencent.com/
- Discord: https://discord.gg/GuaWYwzKbX
