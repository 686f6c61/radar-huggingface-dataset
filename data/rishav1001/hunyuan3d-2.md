# Rishav1001/Hunyuan3D-2

## Resumen

Hunyuan3D-2 es un sistema de generación de activos 3D con textura de alta resolución desarrollado por Tencent. Se compone de dos modelos fundamentales: Hunyuan3D-DiT, un transformer de difusión basado en flujo para la generación de geometría (malla sin textura), y Hunyuan3D-Paint, un modelo de síntesis de texturas que genera mapas de textura de alta resolución para mallas generadas o creadas manualmente. El sistema también incluye Hunyuan3D-Studio, una plataforma de producción que facilita la manipulación y animación de mallas.

La arquitectura sigue un pipeline de generación en dos etapas que desacopla la dificultad de generar forma y textura, lo que proporciona flexibilidad para texturizar mallas generadas o artesanales. El modelo acepta imágenes como condición de entrada (image-to-3D) y también soporta generación text-to-3D. Los idiomas soportados son inglés y chino. El repositorio ocupa 58,4 GB y los pesos están en formato safetensors.

Es relevante ahora porque la generación de activos 3D texturizados de alta calidad ha sido tradicionalmente dominio de modelos propietarios; Hunyuan3D-2 se publica como modelo abierto bajo licencia comunitaria de Tencent, con resultados que superan a los mejores modelos open-source y close-source en métricas como CMMD, FID_CLIP, FID y CLIP-score según la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: Hunyuan3D-DiT (flow-based diffusion transformer) para geometria + Hunyuan3D-Paint para sintesis de texturas |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | tencent-hunyuan-community (licencia "other") |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Hunyuan3D-2 emplea un pipeline de generacion en dos etapas. La primera etapa, Hunyuan3D-DiT, es un modelo generativo basado en un transformer de difusion con formulacion de flujo (flow-based diffusion transformer) que genera una malla 3D sin textura alineada con la imagen de condicion. La segunda etapa, Hunyuan3D-Paint, es un modelo de sintesis de texturas que aprovecha priors geometricos y de difusion para producir mapas de textura de alta resolucion para mallas generadas o artesanales. Este desacoplamiento entre forma y textura permite texturizar tanto mallas generadas por el modelo como mallas creadas manualmente.

El sistema incluye ademas Hunyuan3D-Studio, una plataforma de produccion que permite a usuarios profesionales y amateur manipular y animar sus mallas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La documentacion indica que el sistema se evaluo sistematicamente contra modelos open-source y close-source, superando a todos los baselines en calidad de activos 3D texturizados y capacidad de seguimiento de condicion.

## Capacidades

- Generacion de geometria 3D a partir de imagen (image-to-3D) mediante Hunyuan3D-DiT.
- Generacion de activos 3D a partir de texto (text-to-3D) segun los tags del repositorio.
- Sintesis de mapas de textura de alta resolucion para mallas generadas o artesanales mediante Hunyuan3D-Paint.
- Pipeline de dos etapas que desacopla forma y textura para mayor flexibilidad.
- Integracion con la libreria hunyuan3d-2 y compatibilidad con diffusers.
- Incluye Hunyuan3D-Studio para manipulacion y animacion de mallas.
- Soporte multilingue limitado a ingles y chino.
- No se dispone de informacion sobre tool calling, function calling ni capacidades de agentes.

## Casos de uso

- Generacion de activos 3D para videojuegos: el pipeline de dos etapas permite crear mallas con textura a partir de imagenes de referencia, adecuado para prototipado rapido de assets en produccion.
- Texturizado de mallas artesanales: Hunyuan3D-Paint puede aplicar mapas de textura de alta resolucion a mallas creadas manualmente, lo que resulta util en flujos de trabajo de artistas 3D que ya disponen de geometria.
- Diseno de producto y prototipado: a partir de una imagen de concepto se genera una malla 3D texturizada que puede usarse para visualizacion o impresion 3D.
- Creacion de contenido para comercio electronico: generacion de modelos 3D texturizados de productos a partir de fotografias para vistas interactivas.
- Animacion y manipulacion de mallas: Hunyuan3D-Studio permite manipular y animar mallas generadas, adecuado para produccion de contenido animado.
- Investigacion en generacion 3D: el modelo y sus pesos safetensors permiten reproducir y extender la investigacion publicada en el paper, util para academicos que trabajan en difusion 3D.
- Generacion text-to-3D para conceptos rapidos: los tags del repositorio indican soporte text-to-3D, util para exploracion conceptual en fases tempranas de diseno.

## Benchmarks y rendimiento

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) |
|---|---|---|---|---|
| Top Open-source Model1 | 3.591 | 54.639 | 289.287 | 0.787 |
| Top Close-source Model1 | 3.600 | 55.866 | 305.922 | 0.779 |
| Top Close-source Model2 | 3.368 | 49.744 | 294.628 | 0.806 |
| Top Close-source Model3 | 3.218 | 51.574 | 295.691 | 0.799 |
| Hunyuan3D 2.0 | 3.193 | 49.165 | 282.429 | 0.809 |

Los datos muestran que Hunyuan3D 2.0 obtiene el mejor valor en las cuatro metricas frente a los baselines open-source y close-source comparados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 58,4 GB, lo que da una referencia del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye con la libreria hunyuan3d-2 y es compatible con diffusers; la model card describe instalacion via pip y compilacion de modulos de rasterizador y renderer diferenciable. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | CMMD (↓) | FID_CLIP (↓) | FID (↓) | CLIP-score (↑) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hunyuan3D 2.0 | 3.193 | 49.165 | 282.429 | 0.809 | tencent-hunyuan-community | Hugging Face (tencent/Hunyuan3D-2) |
| Top Open-source Model1 | 3.591 | 54.639 | 289.287 | 0.787 | no disponible | no disponible |
| Top Close-source Model1 | 3.600 | 55.866 | 305.922 | 0.779 | no disponible | no disponible |
| Top Close-source Model2 | 3.368 | 49.744 | 294.628 | 0.806 | no disponible | no disponible |
| Top Close-source Model3 | 3.218 | 51.574 | 295.691 | 0.799 | no disponible | no disponible |

Los nombres concretos de los modelos comparados no se detallan en la informacion proporcionada; la model card los etiqueta como "Top Open-source Model1" y "Top Close-source Model1/2/3".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta explicitamente; como modelo generativo de geometria y textura, puede producir resultados que no se alineen fielmente con la imagen de condicion.
- Limitaciones de idioma: solo se declaran ingles y chino como idiomas soportados.
- Restricciones de licencia: la licencia es tencent-hunyuan-community (categoria "other"), con un enlace a los terminos en el repositorio de Tencent. La model card indica `extra_gated_eu_disallowed: true`, lo que sugiere restricciones de acceso para usuarios de la Union Europea; es necesario revisar los terminos completos antes de uso comercial.
- Este repositorio (Rishav1001/Hunyuan3D-2) es una copia con 0 descargas y 0 likes; el repositorio oficial es tencent/Hunyuan3D-2.
- El repositorio ocupa 58,4 GB, lo que requiere espacio en disco considerable.
- Para uso en produccion es necesario compilar componentes nativos (custom_rasterizer y differentiable_renderer), lo que anade complejidad de despliegue.
- No se dispone de informacion sobre latencia, throughput ni requisitos de VRAM, por lo que la planificacion de infraestructura requiere pruebas propias.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/Rishav1001/Hunyuan3D-2
- Repositorio oficial en Hugging Face: https://huggingface.co/tencent/Hunyuan3D-2
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE.txt
- Paper Hunyuan3D 2.0: https://huggingface.co/papers/2501.12202
- Paper adicional (arxiv:2411.02293): https://arxiv.org/abs/2411.02293
- Repositorio GitHub: https://github.com/Tencent/Hunyuan3D-2
- Informe tecnico (PDF): https://github.com/Tencent/Hunyuan3D-2/blob/main/assets/report/Tencent_Hunyuan3D_2_0.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tencent/Hunyuan3D-2
- Pagina del proyecto: https://3d.hunyuan.tencent.com
- Pagina de modelos 3D: https://3d-models.hunyuan.tencent.com/
- Discord: https://discord.gg/GuaWYwzKbX
